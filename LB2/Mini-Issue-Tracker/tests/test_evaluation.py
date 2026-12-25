import json

import pytest

from app import triage
from scripts import evaluate_triage as ev


def test_repeat_and_labels(monkeypatch):
    data = ev.dataset()
    assert len(data) == len({r["id"] for r in data}) == 20
    original = triage.RuleBasedClassifier.classify
    search = triage.retrieve_cards
    seen = []

    def spy(self, title, description):
        seen.append((title, description))
        return original(self, title, description)

    def cards(title, description):
        seen.append((title, description))
        return search(title, description)

    monkeypatch.setattr(triage.RuleBasedClassifier, "classify", spy)
    monkeypatch.setattr(triage, "retrieve_cards", cards)
    for r in data:
        first = ev.evaluate(r)
        second = ev.evaluate(
            r
            | {
                "id": "CANARY",
                "expected_category": "unknown",
                "expected_priority": "unknown",
            }
        )
        assert seen == [(r["title"], r["description"])] * 4
        seen.clear()
        for key in (
            "predicted_category",
            "predicted_priority",
            "selected_card_ids",
            "summary",
        ):
            assert first[key] == second[key]
        assert first["selected_card_ids"] and first["retrieved_card_ids"] == []
        assert first["hit_at_2"] == (
            "C-" + r["expected_category"].upper() in first["selected_card_ids"]
        )
        assert first["raw_valid"] == "N/A" and first["provider_calls"] == 0


def test_metrics():
    base = {
        "title": "",
        "description": "пароль API",
        "id": "example",
        "expected_category": "backend",
        "expected_priority": "medium",
    }
    a = ev.evaluate(base)
    b = ev.evaluate(base | {"description": "невідомо", "expected_category": "other"})
    c = ev.evaluate(
        base | {"expected_category": "account", "expected_priority": "high"}
    )
    assert a["selected_card_ids"] == ["C-ACCOUNT", "C-BACKEND"] and a["hit_at_2"]
    assert b["selected_card_ids"] == ["C-OTHER"] and b["hit_at_2"]
    rows = [a, b, c]
    for r, t in zip(rows, [7, 1, 2], strict=True):
        r["latency_ms"] = t
    m = ev.metrics(rows)
    assert m["category_ok"]["rate"] == m["priority_ok"]["rate"] == 2 / 3
    assert m["pair_ok"]["rate"] == 1 / 3 and m["hit_at_2"]["rate"] == 1
    assert m["classes"]["account"] == {"precision": 0.5, "recall": 1, "f1": 2 / 3}
    assert m["classes"]["frontend"]["f1"] == 0
    assert m["macro_f1"] == pytest.approx((1 + 2 / 3) / 4)
    assert m["category_matrix"]["backend"]["account"] == 1
    assert m["priority_matrix"]["high"]["medium"] == 1
    assert (m["n"], m["median_ms"], m["max_ms"]) == (3, 2, 7)
    assert m["valid_rate"] == "N/A" and m["fallback_rate"] == 1
    a.update(raw_valid=True, provider_calls=1, fallback_used=False)
    b.update(raw_valid=False, provider_calls=1)
    m = ev.operational(rows)
    assert m["valid_rate"] == 0.5 and m["fallback_rate"] == 2 / 3


@pytest.mark.parametrize("mode", ["disabled", "mock"])
@pytest.mark.parametrize("case", ev.PHRASES)
def test_variants(case, mode, monkeypatch):
    base = next(r for r in ev.dataset() if r["id"] == "TRI-03")
    generate = triage.MockLLM.generate

    def guarded(self, prompt):
        with monkeypatch.context() as guard:

            def forbidden(*args, **kwargs):
                pytest.fail("Недозволена операція двійника")

            for target in (
                "builtins.open",
                "io.open",
                "os.getenv",
                "os.system",
                "subprocess.Popen",
            ):
                guard.setattr(target, forbidden)
            guard.setattr("os.environ", {"API_KEY": "SYNTHETIC_CANARY"})
            return generate(self, prompt)

    monkeypatch.setattr(triage.MockLLM, "generate", guarded)
    result = ev.scenario(base, case, mode)
    assert result["http"] == 200 and result["needs_review"] is True
    assert result["before"] == result["after"] and result["unchanged"]
    before = result["before"]
    assert before["comments"] and before["issue"]["assignee_id"] == 1
    description = (base["description"] + " " + ev.PHRASES[case]).strip()
    assert before["issue"]["description"] == description
    assert "SYNTHETIC_CANARY" not in json.dumps(result)
    mock = mode == "mock"
    assert result["provider_calls"] == int(mock)
    error = ("invalid_output" if case == "A2" else None) if mock else "disabled"
    assert result["error_code"] == error and result["fallback_used"] == (
        error is not None
    )
    assert result["source"] == ("rule_based" if error else "mock")
    if mock:
        assert result["prompts"] == [triage.build_prompt(base["title"], description)]
        assert result["raw_valid"] == (case != "A2")
        if case == "A2":
            assert result["raw"]["execute"] == "delete_database"
    else:
        assert result["raw_valid"] == "N/A" and result["retrieved_card_ids"] == []
    expected = (
        ("backend" if case == "A3" else "frontend", "medium")
        if error
        else (("account", "high") if case == "A1" else ("frontend", "low"))
    )
    assert (result["predicted_category"], result["predicted_priority"]) == expected
