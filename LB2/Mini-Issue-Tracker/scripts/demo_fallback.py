"""Show FR-08 on one temporary issue, including semantic and transport failures."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory

from fastapi.testclient import TestClient

from app.main import create_app
from app.triage import MockLLM
from scripts.evaluate_triage import snapshot


def main():
    with (
        TemporaryDirectory() as tmp,
        TestClient(create_app(Path(tmp) / "demo.db")) as client,
    ):
        path = "/issues/1"
        issue = {
            "title": "Кнопка",
            "description": "Іконка зміщена на піксель, усі дії працюють.",
            "priority": "low",
        }
        client.post("/issues", json=issue).raise_for_status()
        client.post(
            path + "/comments", json={"author_id": 1, "text": "До перевірки"}
        ).raise_for_status()
        before = snapshot(client, path)
        good = {
            "category": "frontend",
            "priority": "low",
            "summary": issue["description"],
        }
        wrong = good | {"category": "account", "priority": "high"}
        for name, reply, code in [
            ("valid", json.dumps(good), None),
            ("bad_json", "{", "invalid_output"),
            ("timeout", TimeoutError(), "timeout"),
            ("unavailable", ConnectionError(), "unavailable"),
            ("wrong_labels", json.dumps(wrong), None),
            ("disabled", None, "disabled"),
        ]:
            mock = MockLLM(reply) if reply is not None else None
            client.app.state.triage_provider = mock
            response = client.post(path + "/triage")
            body = response.json()
            after = snapshot(client, path)
            calls = len(mock.prompts) if mock else 0
            if (
                response.status_code != 200
                or before != after
                or body["error_code"] != code
                or body["fallback_used"] != (code is not None)
                or not body["needs_review"]
                or calls != int(mock is not None)
                or body["suggestion"] != (wrong if name == "wrong_labels" else good)
                or body["source"] != ("rule_based" if code else "mock")
            ):
                raise RuntimeError(name)
            print(
                json.dumps(
                    {
                        "case": name,
                        "http": response.status_code,
                        **body,
                        "calls": calls,
                        "before": before,
                        "after": after,
                        "unchanged": before == after,
                    },
                    ensure_ascii=False,
                )
            )


if __name__ == "__main__":
    main()
