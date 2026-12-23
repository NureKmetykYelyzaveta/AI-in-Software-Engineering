"""AC-03-08. Формулювання сценарію — Кметик Єлизавета, реалізація — Codex."""

import pytest


@pytest.mark.parametrize("body", [b"", b"null"], ids=["no-body", "json-null"])
def test_patch_without_object_preserves_existing_issue(client, body):
    fields = {
        "title": "Перевірка PATCH",
        "description": "Опис має зберегтися після відхилення запиту",
        "priority": "high",
    }
    created = client.post("/issues", json=fields)
    assert created.status_code == 201
    url = f"/issues/{created.json()['id']}"
    before = client.get(url)
    assert before.status_code == 200
    assert before.json()["status"] == "OPEN"
    assert before.json().items() >= fields.items()

    response = client.patch(url, content=body, headers={"Content-Type": "application/json"})
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] in {"missing", "null_not_allowed", "invalid_type"}

    after = client.get(url)
    assert after.status_code == 200
    assert after.json() == before.json()
