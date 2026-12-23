"""Додаткова перевірка AC-03-08 від Codex, окремо від первинного пакета AI."""

import pytest


@pytest.mark.parametrize("body", [b"", b"null"], ids=["no-body", "json-null"])
def test_patch_without_object_preserves_existing_issue(client, body):
    created = client.post("/issues", json={"title": "Перевірка PATCH", "priority": "high"})
    assert created.status_code == 201
    url = f"/issues/{created.json()['id']}"
    before = client.get(url)
    assert before.status_code == 200
    assert before.json()["status"] == "OPEN"

    response = client.patch(url, content=body, headers={"Content-Type": "application/json"})
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] in {"missing", "null_not_allowed", "invalid_type"}

    after = client.get(url)
    assert after.status_code == 200
    assert after.json() == before.json()
