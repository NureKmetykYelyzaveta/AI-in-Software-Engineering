from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from app import database
from app.main import create_app
from app.schemas import ErrorResponse

URL = "/issues/1/comments"
VALID = {"author_id": 2, "text": "Готово"}


@pytest.fixture
def issue(client):
    return client.post("/issues", json={"title": "Заявка"}).json()


def check_error(response, status, code):
    assert response.status_code == status
    detail = ErrorResponse.model_validate(response.json()).detail[0]
    assert detail.type == code
    assert detail.loc and detail.msg


@pytest.mark.parametrize("text", ["Я", "а" * 1000, "два  слова"])
def test_t11_comment(client, issue, text):
    empty = client.get(URL)
    assert empty.status_code == 200 and empty.json() == []
    response = client.post(URL, json={"author_id": 1, "text": "\t " + text + "\n"})
    assert response.status_code == 201
    comment = response.json()
    datetime.strptime(comment["created_at"], "%Y-%m-%dT%H:%M:%S.%fZ")
    assert comment == {
        "id": 1, "issue_id": issue["id"], "author_id": 1,
        "text": text, "created_at": comment["created_at"],
    }
    assert client.get(URL).json() == [comment]


@pytest.mark.parametrize("fields,code", [
    ({"text": ""}, "string_too_short"),
    ({"text": " \t\n"}, "string_too_short"),
    ({"text": "а" * 1001}, "string_too_long"),
    ({"text": None}, "null_not_allowed"),
    ({"author_id": 3}, "invalid_author"),
    ({"author_id": True}, "invalid_type"),
    ({"author_id": "1"}, "invalid_type"),
    ({"issue_id": 1}, "extra_forbidden"),
    ({"PRIVATE_MARKER": "PRIVATE_MARKER"}, "extra_forbidden"),
])
def test_t11_rejected(client, issue, fields, code):
    response = client.post(URL, json=VALID | fields)
    check_error(response, 422, code)
    assert "PRIVATE_MARKER" not in response.text
    if code.startswith("string_"):
        assert "коментар" in response.json()["detail"][0]["msg"]
    assert client.get(URL).json() == []


def test_t12_missing(client):
    check_error(client.get(URL), 404, "issue_not_found")
    check_error(client.post(URL, json=VALID), 404, "issue_not_found")
    check_error(client.post(URL, json=VALID | {"author_id": 3}), 422, "invalid_author")


def test_t12_closed_restart(db_path):
    with TestClient(create_app(db_path)) as client:
        client.post("/issues", json={"title": "Заявка"})
        client.patch("/issues/1", json={"priority": "high", "assignee_id": 1})
        closed = client.patch("/issues/1/status", json={"status": "CLOSED"}).json()
        assert (closed["status"], closed["priority"], closed["assignee_id"]) == ("CLOSED", "high", 1)
        response = client.post(URL, json=VALID)
        assert response.status_code == 201
        assert client.get("/issues/1").json() == closed
    with TestClient(create_app(db_path)) as client:
        assert client.get("/issues/1").json() == closed
        assert client.get(URL).json() == [response.json()]
        assert [u["id"] for u in client.get("/users").json()] == [1, 2]
        assert client.get("/health").status_code == 200


def test_order_and_isolation(client, issue, db_path):
    client.post("/issues", json={"title": "Інша"})
    with database.connect(db_path) as db:
        db.executemany(
            "INSERT INTO comments(issue_id, author_id, text, created_at) VALUES (?, ?, ?, ?)",
            [(key, 1, "Текст", f"2026-01-0{day}T00:00:00.000000Z")
             for key, day in [(1, 2), (2, 1), (1, 1), (1, 1)]],
        )
    assert [c["id"] for c in client.get(URL).json()] == [3, 4, 1]


def test_bad_requests(client, issue):
    check_error(client.get("/issues/0/comments"), 422, "invalid_issue_id")
    check_error(client.get(URL + "?x=1"), 422, "extra_forbidden")
    check_error(client.post(URL, json={"text": "Текст"}), 422, "missing")
    check_error(client.post(URL, content="{}", headers={"Content-Type": "text/plain"}),
                415, "unsupported_media_type")
