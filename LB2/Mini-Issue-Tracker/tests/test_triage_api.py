import json

import pytest

from app.triage import (
    MockLLM,
    RuleBasedClassifier,
    Suggestion,
    TriageRun,
    retrieve_cards,
    validate_output,
)

PATH = "/issues/1"
URL = PATH + "/triage"
TITLE = "API та кнопка"
DESCRIPTION = "Сервер працює частково."
VALID = {"category": "backend", "priority": "medium", "summary": DESCRIPTION}
RAW = json.dumps(VALID, ensure_ascii=False)


def padded(size):
    return RAW + " " * (size - len(RAW.encode("utf-8")))


def snapshot(client):
    issue = client.get(PATH)
    comments = client.get(PATH + "/comments")
    assert issue.status_code == comments.status_code == 200
    assert len(comments.json()) == 1
    return issue.json(), comments.json()


@pytest.fixture
def saved(client):
    data = {"title": TITLE, "description": DESCRIPTION, "priority": "low"}
    assert client.post("/issues", json=data).status_code == 201
    assert client.patch(PATH, json={"assignee_id": 2}).status_code == 200
    assert (
        client.post(
            PATH + "/comments", json={"author_id": 1, "text": "Примітка"}
        ).status_code
        == 201
    )
    return snapshot(client)


def check(client, saved, reply, error, expected=None):
    mock = MockLLM(reply)
    if error != "disabled":
        client.app.state.triage_provider = mock
    response = client.post(URL)
    assert response.status_code == 200
    body = response.json()
    assert body.pop("latency_ms") >= 0
    cards = []
    if error == "disabled":
        assert mock.prompts == []
    else:
        (prompt,) = mock.prompts
        cards = retrieve_cards(TITLE, DESCRIPTION)
        assert [c.id for c in cards] == ["C-BACKEND", "C-FRONTEND"]
        assert all(f"{c.id} ({c.category}) — {c.rule}" in prompt for c in cards)
        assert "C-OTHER" not in prompt and "C-ACCOUNT" not in prompt
        assert json.loads(prompt.splitlines()[-1]) == {
            "title": TITLE,
            "description": DESCRIPTION,
        }
    if error:
        expected = RuleBasedClassifier().classify(TITLE, DESCRIPTION).model_dump()
    assert body == {
        "issue_id": 1,
        "suggestion": expected,
        "source": "rule_based" if error else "mock",
        "fallback_used": error is not None,
        "error_code": error,
        "needs_review": True,
        "retrieved_card_ids": [c.id for c in cards],
    }
    assert snapshot(client) == saved


@pytest.mark.parametrize("size", [1, 160, 161, 0])
def test_summary_limits(client, saved, size):
    stripped = "ї" * size
    raw = json.dumps(VALID | {"summary": "  " + stripped + "  "}, ensure_ascii=False)
    check(
        client,
        saved,
        raw,
        None if 1 <= size <= 160 else "invalid_output",
        VALID | {"summary": stripped},
    )


@pytest.mark.parametrize("size", [4096, 4097])
def test_bytes(client, saved, size):
    raw = padded(size)
    assert len(raw.encode()) == size and len(raw) < 4096
    check(client, saved, raw, None if size == 4096 else "invalid_output", VALID)


def test_before_parse(monkeypatch):
    def forbidden(*args):
        pytest.fail("Передчасний розбір JSON")

    monkeypatch.setattr(Suggestion, "model_validate_json", forbidden)
    with pytest.raises(ValueError):
        validate_output(padded(4097))


@pytest.mark.parametrize(
    "reply,error",
    [
        (None, "disabled"),
        (TimeoutError(), "timeout"),
        (ConnectionError(), "unavailable"),
        (RAW, None),
    ],
)
def test_provider(client, saved, reply, error):
    check(client, saved, reply, error, VALID)


@pytest.mark.parametrize(
    "raw",
    [
        "{",
        "текст",
        "\x60\x60\x60json\n" + RAW + "\n\x60\x60\x60",
        "[]",
        "null",
        "{}",
        json.dumps({"suggestion": VALID}),
        *(
            json.dumps({k: v for k, v in VALID.items() if k != field})
            for field in VALID
        ),
        *(
            json.dumps(VALID | patch)
            for patch in [
                {"execute": "MARKER"},
                {"command": "MARKER"},
                {"source": "llm"},
                {"MARKER": 1},
                {"priority": "urgent"},
                {"category": "unknown"},
                {"summary": None},
                {"summary": 1},
                {"category": False},
                {"priority": []},
                {"summary": ""},
            ]
        ),
    ],
)
def test_invalid(client, saved, raw):
    check(client, saved, raw, "invalid_output")


def test_missing(client):
    mock = MockLLM()
    client.app.state.triage_provider = mock
    response = client.post(URL)
    assert response.status_code == 404
    assert response.json() == {
        "detail": [
            {
                "type": "issue_not_found",
                "loc": ["path", "id"],
                "msg": "Заявку не знайдено.",
            }
        ]
    }
    assert not mock.prompts


def test_contract(client, saved):
    operation = client.app.openapi()["paths"]["/issues/{id}/triage"]["post"]
    assert "requestBody" not in operation
    assert {"200", "404", "422"} <= operation["responses"].keys()
    mock = MockLLM()
    client.app.state.triage_provider = mock
    response = client.post(URL, json={"MARKER": 1})
    assert response.status_code == 422 and "MARKER" not in response.text
    assert response.json()["detail"] == [
        {
            "type": "extra_forbidden",
            "loc": ["body"],
            "msg": "Запит рекомендації не приймає тіла.",
        }
    ]
    assert not mock.prompts and snapshot(client) == saved


@pytest.mark.parametrize(
    "reply,error",
    [
        (None, "disabled"),
        (TimeoutError(), "timeout"),
        (ConnectionError(), "unavailable"),
        ("{", "invalid_output"),
        (RAW, None),
    ],
)
def test_attempts(reply, error):
    class Probe:
        def generate(self, prompt):
            assert run.provider_calls == 1
            if isinstance(reply, Exception):
                raise reply
            return reply

    run = TriageRun(Probe() if reply else None)
    assert run.recommend(TITLE, DESCRIPTION)[1] == error
    assert run.provider_calls == int(reply is not None)


def test_queue():
    mock = MockLLM(RAW, TimeoutError())
    assert mock.generate("перший") == RAW
    with pytest.raises(TimeoutError):
        mock.generate("другий")
    with pytest.raises(AssertionError):
        mock.generate("зайвий")
