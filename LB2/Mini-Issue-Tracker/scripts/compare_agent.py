"""Four paired, synthetic HTTP runs, with request-scoped traces."""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from fastapi.testclient import TestClient

from app.main import create_app
from app.triage import MockLLM
from scripts.evaluate_triage import dataset, save, snapshot


def responses(case, algorithm):
    if case == "TRI-03":
        suggestion = {
            "category": "frontend",
            "priority": "low",
            "summary": "Колір рамки кнопки відрізняється від макета.",
        }
    else:
        suggestion = {
            "category": "account",
            "priority": "high",
            "summary": "Користувач бачить чужі приватні заявки.",
        }
    if algorithm == "baseline":
        return [suggestion]
    steps = []
    if case == "TRI-13":
        steps.append({"action": "lookup_card", "card_id": "C-ACCOUNT"})
    return [*steps, {"action": "finish", "suggestion": suggestion}]


def compare(db):
    app = create_app(db)
    traces = []
    rows = []
    prompts = {}
    states = {}

    @app.middleware("http")
    async def capture(request, call_next):
        response = await call_next(request)
        if hasattr(request.state, "triage_run"):
            traces.append(request.state.triage_run)
        return response

    with TestClient(app) as client:
        for item in dataset():
            case = item["id"]
            if case not in ("TRI-03", "TRI-13"):
                continue
            issue = {key: item[key] for key in ("title", "description")}
            result = client.post("/issues", json=issue | {"priority": "low"})
            result.raise_for_status()
            path = "/issues/" + str(result.json()["id"])
            client.post(
                path + "/comments",
                json={"author_id": 1, "text": "Перевірка незмінності"},
            ).raise_for_status()
            original = snapshot(client, path)
            for algorithm in ("baseline", "agent"):
                key = f"{case}-{algorithm}"
                mock = MockLLM(
                    *(
                        json.dumps(x, ensure_ascii=False)
                        for x in responses(case, algorithm)
                    )
                )
                app.state.triage_provider = mock
                app.state.triage_algorithm = algorithm
                before = snapshot(client, path)
                response = client.post(path + "/triage")
                response.raise_for_status()
                body = response.json()
                after = snapshot(client, path)
                run = traces.pop()
                states[key] = {"before": before, "after": after}
                prompts[key] = mock.prompts
                if (
                    before != after
                    or before != original
                    or len(mock.prompts) != run.provider_calls
                ):
                    raise RuntimeError(key)
                if (
                    body["fallback_used"]
                    or not body["needs_review"]
                    or "action" in body
                ):
                    raise RuntimeError("Несподівана відповідь " + key)
                rows.append(
                    {
                        "run_id": key,
                        "id": case,
                        "algorithm": algorithm,
                        "provider": "mock",
                        "synthetic": True,
                        "model_decision_quality": "N/A",
                        **body.pop("suggestion"),
                        **body,
                        "raw_valid": True,
                        "actions": run.actions,
                        "selected_card_ids": run.selected_card_ids,
                        "provider_calls": run.provider_calls,
                        "db_unchanged": before == after,
                    }
                )
    return rows, prompts, states


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as tmp:
        rows, prompts, states = compare(Path(tmp) / "pair.db")
    save(out, "comparison", rows)
    logs = [
        {
            k: r[k]
            for k in (
                "run_id",
                "actions",
                "retrieved_card_ids",
                "provider_calls",
                "error_code",
            )
        }
        for r in rows
    ]
    for name, value in (
        ("comparison", rows),
        ("actions", logs),
        ("prompts", prompts),
        ("states", states),
    ):
        (out / (name + ".json")).write_text(
            json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf8"
        )
    table = [
        "# Парні HTTP-прогони · MockLLM (синтетично)",
        "",
        "| Запуск | Пара | Дії | Вибрано | Передано | Спроб | мс | БД незмінна |",
        "|---|---|---|---|---|---:|---:|---|",
    ]
    for r in rows:
        fields = [r["run_id"], r["category"] + "/" + r["priority"]]
        fields.extend(
            " → ".join(r[k]) or "—"
            for k in ("actions", "selected_card_ids", "retrieved_card_ids")
        )
        fields.extend(
            [
                str(r["provider_calls"]),
                f"{r['latency_ms']:.4f}",
                "так" if r["db_unchanged"] else "ні",
            ]
        )
        table.append("| " + " | ".join(fields) + " |")
    text = "\n".join(table) + "\n"
    (out / "comparison.md").write_text(text, "utf8")
    print(text)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("reports/lr4/agent-replay"))
    main(parser.parse_args().out)
