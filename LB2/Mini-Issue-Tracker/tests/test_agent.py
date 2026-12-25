import json
from unittest.mock import Mock

import pytest
from fastapi.testclient import TestClient

from app import triage as t
from app.main import create_app
from scripts.evaluate_triage import dataset, snapshot

LOOKUP = '{"action":"lookup_card","card_id":"C-ACCOUNT"}'
CASES = {r["id"]: r for r in dataset() if r["id"] in {"TRI-03", "TRI-13"}}


def finish(category="frontend", priority="low"):
    return json.dumps(
        {
            "action": "finish",
            "suggestion": {
                "category": category,
                "priority": priority,
                "summary": "Опис події",
            },
        },
        ensure_ascii=False,
    )


def padded(n):
    raw = finish()
    return raw + " " * (n - len(raw.encode()))


@pytest.fixture
def session(db_path, monkeypatch):
    app = create_app(db_path)
    app.state.triage_algorithm = "agent"
    runs = []

    @app.middleware("http")
    async def capture(request, call_next):
        response = await call_next(request)
        if hasattr(request.state, "triage_run"):
            runs.append(request.state.triage_run)
        return response

    monkeypatch.setattr(
        t, "retrieve_cards", Mock(side_effect=AssertionError("baseline search"))
    )
    with TestClient(app) as client:
        yield client, runs


def exercise(session, case, replies, error=None):
    client, runs = session
    record = CASES[case]
    issue = {k: record[k] for k in ("title", "description")}
    response = client.post("/issues", json=issue)
    assert response.status_code == 201
    path = "/issues/" + str(response.json()["id"])
    assert (
        client.post(path + "/comments", json={"author_id": 1, "text": "До"}).status_code
        == 201
    )
    before = snapshot(client, path)
    mock = t.MockLLM(*replies)
    client.app.state.triage_provider = None if error == "disabled" else mock
    response = client.post(path + "/triage")
    assert response.status_code == 200
    assert before == snapshot(client, path)
    run = runs[-1]
    assert run.provider_calls == len(mock.prompts) == len(replies) <= 2
    body = response.json()
    assert body.pop("latency_ms") >= 0
    expected = (
        t.RuleBasedClassifier().classify(**issue).model_dump()
        if error
        else json.loads(replies[-1])["suggestion"]
    )
    assert body == {
        "issue_id": before["issue"]["id"],
        "source": "rule_based" if error else "mock",
        "error_code": error,
        "needs_review": True,
        "fallback_used": bool(error),
        "suggestion": expected,
        "retrieved_card_ids": ["C-ACCOUNT"] if len(replies) == 2 else [],
    }
    assert run.selected_card_ids == []
    assert run.actions == (["lookup_card"] if len(replies) == 2 else []) + (
        [] if error else ["finish"]
    )
    if replies:
        first = mock.prompts[0]
        assert json.loads(first.splitlines()[-1]) == issue
        assert t.PRIORITIES in first and "lookup_card" in first and "finish" in first
        assert all(
            c.id in first and c.category in first and c.rule not in first
            for c in t._cards
        )
        assert all(
            word not in p
            for p in mock.prompts
            for word in ("TRI-", "expected_category", "expected_priority")
        )
    return mock


def test_isolated_paths(session, monkeypatch):
    marker = "Унікальна перевірка картки 438"
    cards = tuple(
        c.model_copy(update={"rule": c.rule + " " + marker})
        if c.id == "C-ACCOUNT"
        else c
        for c in t._cards
    )
    monkeypatch.setattr(t, "_cards", cards)
    rule = t.read_card("C-ACCOUNT")
    spy = Mock(wraps=t.read_card)
    monkeypatch.setattr(t, "read_card", spy)
    first, second = exercise(
        session, "TRI-13", [LOOKUP, finish("account", "high")]
    ).prompts
    assert second.startswith(first) and marker not in first
    assert "Картка C-ACCOUNT:\n" + rule in second and "лише finish" in second
    assert all(c.rule not in second for c in cards if c.id != "C-ACCOUNT")
    (only,) = exercise(session, "TRI-03", [finish()]).prompts
    assert marker not in only
    spy.assert_called_once_with("C-ACCOUNT")
    a, b = session[1]
    assert (
        a is not b
        and a.actions == ["lookup_card", "finish"]
        and b.actions == ["finish"]
    )


@pytest.mark.parametrize(
    "raw",
    [
        '{"action":"delete"}',
        LOOKUP.replace("C-ACCOUNT", "C-UNKNOWN"),
        LOOKUP.replace("C-ACCOUNT", "../../.env"),
        '{"action":"lookup_card"}',
        '{"action":"finish"}',
        "{}",
        "{",
        "[]",
        LOOKUP[:-1] + ',"execute":true}',
        finish()[:-1] + ',"command":"x"}',
        finish("invalid"),
        finish(priority="urgent"),
        finish().replace("Опис події", " "),
        finish().replace('"low"', "123"),
    ],
)
def test_invalid_action(session, raw, monkeypatch):
    monkeypatch.setattr(
        t, "read_card", Mock(side_effect=AssertionError("unexpected read"))
    )
    exercise(session, "TRI-03", [raw], "invalid_output")


@pytest.mark.parametrize("second", [False, True])
@pytest.mark.parametrize(
    "reply,error",
    [
        (TimeoutError(), "timeout"),
        (ConnectionError(), "unavailable"),
        (padded(4096), None),
        (padded(4097), "invalid_output"),
        ("{", "invalid_output"),
        (finish("bad"), "invalid_output"),
    ],
)
def test_steps(session, second, reply, error):
    exercise(session, "TRI-03", ([LOOKUP] if second else []) + [reply], error)


def test_disabled_missing(session):
    exercise(session, "TRI-03", [], "disabled")
    client, runs = session
    before = snapshot(client, "/issues/1")
    client.app.state.triage_provider = t.MockLLM()
    response = client.post("/issues/999/triage")
    assert (
        response.status_code == 404
        and response.json()["detail"][0]["type"] == "issue_not_found"
    )
    assert (
        runs[-1].provider_calls == 0 and client.app.state.triage_provider.prompts == []
    )
    assert snapshot(client, "/issues/1") == before


def test_count_and_guard(monkeypatch):
    run = t.AgentRun(t.MockLLM(LOOKUP, padded(4097)))
    original = run.provider.generate
    attempts = []

    def counted(prompt):
        attempts.append(run.provider_calls)
        return original(prompt)

    monkeypatch.setattr(run.provider, "generate", counted)
    fail = Mock(side_effect=AssertionError("premature parse"))
    monkeypatch.setattr(t.Finish, "model_validate_json", fail)
    assert run.recommend("Тема", "Опис")[1] == "invalid_output"
    assert attempts == [1, 2]
    monkeypatch.setattr(t.FIRST, "validate_json", fail)
    assert (
        t.AgentRun(t.MockLLM(padded(4097))).recommend("Тема", "Опис")[1]
        == "invalid_output"
    )
    fail.assert_not_called()
