"""ЛР3. Первинна пропозиція AI для tests/test_lr3_ai.py."""

import re
from datetime import datetime

import pytest

from app import database


def read_issue(client, url):
    result = client.get(url)
    assert result.status_code == 200
    return result.json()


def reject(response, status, code):
    assert response.status_code == status
    assert response.json()["detail"][0]["type"] == code


@pytest.fixture
def assigned(client):
    result = client.post("/issues", json={"title": "Заявка", "description": "Опис"})
    assert result.status_code == 201
    url = f"/issues/{result.json()['id']}"
    assert client.patch(url, json={"assignee_id": 1}).status_code == 200
    before = read_issue(client, url)
    assert before == result.json() | {"assignee_id": 1}
    assert (before["status"], before["priority"], before["description"]) == ("OPEN", "medium", "Опис")
    return url, before


def test_explicit_high(client):
    # AC-01-01, AC-02-02
    payload = {"title": "O'Brien", "description": "Форма входу", "priority": "high"}
    response = client.post("/issues", json=payload)
    assert response.status_code == 201
    item = response.json()
    assert type(item["id"]) is int and item["id"] > 0
    assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{6}Z", item["created_at"])
    datetime.fromisoformat(item["created_at"])
    assert item.items() >= (payload | {"status": "OPEN", "assignee_id": None}).items()
    assert read_issue(client, f"/issues/{item['id']}") == item


def test_rename_assigned(client, assigned):
    # AC-03-01
    url, before = assigned
    change = {"title": "Нова назва"}
    result = client.patch(url, json=change)
    assert result.status_code == 200
    assert result.json() == read_issue(client, url) == before | change


def test_edit_in_progress(client, assigned):
    # AC-03-02
    url, before = assigned
    assert client.patch(url + "/status", json={"status": "IN_PROGRESS"}).status_code == 200
    active = before | {"status": "IN_PROGRESS"}
    assert read_issue(client, url) == active
    change = {"description": "Новий опис", "priority": "high"}
    result = client.patch(url, json=change)
    assert result.status_code == 200
    assert result.json() == read_issue(client, url) == active | change


def test_clear_only_description(client, assigned):
    # AC-03-03
    url, before = assigned
    result = client.patch(url, json={"description": ""})
    assert result.status_code == 200
    assert result.json() == read_issue(client, url) == before | {"description": ""}


def test_rename_closed(client, assigned):
    # AC-03-05
    url, before = assigned
    assert client.patch(url + "/status", json={"status": "CLOSED"}).status_code == 200
    closed = before | {"status": "CLOSED"}
    assert read_issue(client, url) == closed
    reject(client.patch(url, json={"title": "Інша назва"}), 409, "issue_closed")
    assert read_issue(client, url) == closed


def test_unknown_status_on_open(client, assigned):
    # AC-04-07
    url, before = assigned
    reject(client.patch(url + "/status", json={"status": "NEW"}), 422, "invalid_status")
    assert read_issue(client, url) == before


def test_priority_and_unknown_assignee(client, assigned):
    # AC-05-04, PATCH-11–13
    url, before = assigned
    assert 999 not in {user["id"] for user in client.get("/users").json()}
    result = client.patch(url, json={"priority": "high", "assignee_id": 999})
    reject(result, 422, "invalid_assignee")
    assert read_issue(client, url) == before


def test_missing_parent_no_comment(client, db_path):
    # AC-06-07
    url = f"/issues/{2**63}/comments"
    reject(client.post(url, json={"author_id": 1, "text": "Деталі"}), 404, "issue_not_found")
    reject(client.get(url), 404, "issue_not_found")
    with database.connect(db_path) as db:
        assert db.execute("SELECT COUNT(*) FROM comments").fetchone()[0] == 0
