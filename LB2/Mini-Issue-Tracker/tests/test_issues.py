import sqlite3
from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from app import database
from app.main import create_app
from app.schemas import ErrorResponse


def check_error(response, status, code):
    assert response.status_code == status
    error = ErrorResponse.model_validate(response.json()).detail[0]
    assert error.type == code
    assert error.msg and error.loc


def test_t01_minimal(client):
    response = client.post("/issues", json={"title": "  Нова заявка  "})
    assert response.status_code == 201
    issue = response.json()
    datetime.strptime(issue["created_at"], "%Y-%m-%dT%H:%M:%S.%fZ")
    assert issue == {
        "id": 1, "title": "Нова заявка", "description": "", "priority": "medium",
        "assignee_id": None, "status": "OPEN", "created_at": issue["created_at"],
    }


@pytest.mark.parametrize("length,status", [(2,422), (3,201), (120,201), (121,422)])
def test_t02_trim(client, length, status):
    title = "ї" * length
    response = client.post("/issues", json={"title": "\t" + title + " "})
    assert response.status_code == status
    if status == 201:
        assert response.json()["title"] == title
    else:
        check_error(response, 422, "string_too_short" if length == 2 else "string_too_long")
        assert client.get("/issues").json() == []


def test_t03_read(client):
    assert client.get("/issues").json() == []
    payload = {"title": "O'Brien", "description": " " * 2000, "priority": "high"}
    first = client.post("/issues", json=payload).json()
    second = client.post("/issues", json={"title": "Друга"}).json()
    assert first.items() >= payload.items()
    assert first["id"] != second["id"]
    for path, expected in [("/issues", [first, second]), (f"/issues/{first['id']}", first)]:
        response = client.get(path)
        assert response.status_code == 200
        assert response.json() == expected
    check_error(client.get("/issues/999"), 404, "issue_not_found")


def test_order_with_ties(client, db_path):
    with database.connect(db_path) as db:
        db.executemany("INSERT INTO issues(title, created_at) VALUES (?, ?)",
                       [("Заявка", f"2026-01-0{day}T00:00:00.000000Z") for day in (2,1,1)])
    for _ in range(2):
        assert [i["id"] for i in client.get("/issues").json()] == [2,3,1]


def test_t13_restart(db_path):
    with TestClient(create_app(db_path)) as client:
        response = client.post("/issues", json={"title": "Перезапуск"})
        assert response.status_code == 201
        saved = response.json()
    with TestClient(create_app(db_path)) as client:
        assert client.get(f"/issues/{saved['id']}").json() == saved
        assert client.get("/issues").json() == [saved]


@pytest.mark.parametrize("fields,code", [
    ({"description":"a"*2001}, "string_too_long"),
    ({"title":None}, "null_not_allowed"),
    ({"title":123}, "invalid_type"),
    ({"priority":"urgent"}, "invalid_priority"),
    ({"priority":"HIGH"}, "invalid_priority"),
    *[({key:1}, "extra_forbidden") for key in ("id","status","assignee_id","created_at","other")],
])
def test_rejected_create(client, fields, code):
    result = client.post("/issues", json={"title":"Test", **fields})
    check_error(result, 422, code)
    assert client.get("/issues").json() == []


@pytest.mark.parametrize("value", ["0", "-1", "abc", "1.0", "+1"])
def test_bad_id(client, value):
    check_error(client.get(f"/issues/{value}"), 422, "invalid_issue_id")


def test_request_errors(client):
    check_error(client.post("/issues", json={}), 422, "missing")
    check_error(client.post("/issues", content="{}", headers={"Content-Type":"text/plain"}),
                415, "unsupported_media_type")
    check_error(client.post("/issues", content="{", headers={"Content-Type":"application/json"}),
                422, "json_invalid")
    check_error(client.get("/issues?other=1"), 422, "extra_forbidden")
    assert client.get("/issues").json() == []


def test_validation_privacy(client):
    marker = "PRIVATE_MARKER"
    for response, code, loc in [
        (client.post("/issues", json={"title": "Test", marker: marker}),
         "extra_forbidden", ["body"]),
        (client.get("/issues", params={marker: marker}), "extra_forbidden", ["query"]),
        (client.post("/issues", json={"title": "Test", "priority": marker}),
         "invalid_priority", ["body", "priority"]),
        (client.post("/issues", json={"title": {"nested": marker}}),
         "invalid_type", ["body", "title"]),
    ]:
        check_error(response, 422, code)
        assert marker not in response.text
        assert set(response.json()) == {"detail"}
        detail, = response.json()["detail"]
        assert set(detail) == {"type", "loc", "msg"}
        assert detail["loc"] == loc
        assert any("а" <= c <= "я" for c in detail["msg"])
        assert all(s not in response.text for s in ("Traceback", "ValueError", "pydantic", "SQL"))


@pytest.fixture
def issue(client):
    return client.post("/issues", json={"title": "Заявка", "description": "Опис"}).json()


def test_t07_partial(client, issue):
    expected = issue
    for patch in ({"title": "Нова"}, {"description": "", "priority": "high"},
                  {"priority": "high"}):
        expected = expected | patch
        response = client.patch("/issues/1", json=patch)
        assert response.status_code == 200
        assert response.json() == expected
        assert client.get("/issues/1").json() == expected


@pytest.mark.parametrize("field", ["title", "description", "priority"])
def test_t07_null(client, issue, field):
    check_error(client.patch("/issues/1", json={field: None}), 422, "null_not_allowed")
    assert client.get("/issues/1").json() == issue


def test_t08_assignment(client, issue):
    for value in (1, 2, None, None):
        response = client.patch("/issues/1", json={"assignee_id": value})
        assert response.status_code == 200
        expected = issue | {"assignee_id": value}
        assert response.json() == expected
        for invalid in (0, -1, 3):
            result = client.patch("/issues/1", json={"assignee_id": invalid})
            check_error(result, 422, "invalid_assignee")
            assert client.get("/issues/1").json() == expected


@pytest.mark.parametrize("source,target,allowed", [
    ("OPEN", "OPEN", True),
    ("OPEN", "IN_PROGRESS", True),
    ("OPEN", "CLOSED", True),
    ("IN_PROGRESS", "OPEN", False),
    ("IN_PROGRESS", "IN_PROGRESS", True),
    ("IN_PROGRESS", "CLOSED", True),
    ("CLOSED", "OPEN", False),
    ("CLOSED", "IN_PROGRESS", False),
    ("CLOSED", "CLOSED", True),
])
def test_t09_t10_transitions(client, issue, source, target, allowed):
    url = "/issues/1/status"
    assert client.patch(url, json={"status": source}).status_code == 200
    result = client.patch(url, json={"status": target})
    expected = issue | {"status": target if allowed else source}
    if allowed:
        assert result.status_code == 200
        assert result.json() == expected
    else:
        check_error(result, 409, "invalid_status_transition")
    assert client.get("/issues/1").json() == expected


def test_closed(client, issue):
    client.patch("/issues/1", json={"assignee_id": 1})
    closed = client.patch("/issues/1/status", json={"status": "CLOSED"}).json()
    for data in ({"title": issue["title"]}, {"assignee_id": 2}, {"assignee_id": None},
                 {"priority": "low"}, {"description": ""}):
        check_error(client.patch("/issues/1", json=data), 409, "issue_closed")
    check_error(client.patch("/issues/1", json={"priority": "bad"}), 422, "invalid_priority")
    assert client.get("/issues/1").json() == closed


@pytest.mark.parametrize("data,code", [
    ({}, "empty_patch"), ([], "invalid_type"),
    ({"status": "OPEN"}, "extra_forbidden"),
    ({"title": "Нова", "priority": "urgent"}, "invalid_priority"),
    *[({"title": "Нова", key: "x"}, "extra_forbidden") for key in ("id","created_at","category")],
])
def test_t14_invalid_patch(client, issue, data, code):
    check_error(client.patch("/issues/1", json=data), 422, code)
    assert client.get("/issues/1").json() == issue


def test_patch_precedence(client, issue):
    for suffix, valid, invalid, code in [
        ("", {"title": "Test"}, {"priority": "x"}, "invalid_priority"),
        ("/status", {"status": "OPEN"}, {"status": "NEW"}, "invalid_status"),
    ]:
        url = "/issues/999" + suffix
        check_error(client.patch(url, json=valid), 404, "issue_not_found")
        check_error(client.patch(url, json=invalid), 422, code)
        check_error(client.patch(url, content="{}", headers={"Content-Type": "text/plain"}),
                    415, "unsupported_media_type")
        check_error(client.patch(url), 422, "missing")
        assert client.patch(url, content="null", headers={"Content-Type": "application/json"}).status_code == 422
    assert client.get("/issues/1").json() == issue


def test_patch_atomicity(db_path, monkeypatch):
    original = database.save_issue

    def fail_after_write(db, updated):
        original(db, updated)
        raise sqlite3.OperationalError("private SQL")

    with TestClient(create_app(db_path)) as client:
        before = client.post("/issues", json={"title": "Test"}).json()
        invalid = client.patch("/issues/1", json={"description": "new", "title": "xx"})
        check_error(invalid, 422, "string_too_short")
        assert client.get("/issues/1").json() == before
        monkeypatch.setattr(database, "save_issue", fail_after_write)
        failed = client.patch("/issues/1", json={"description": "new", "priority": "low"})
        check_error(failed, 500, "internal_error")
        assert "private" not in failed.text
        assert client.get("/issues/1").json() == before
    with TestClient(create_app(db_path)) as client:
        assert client.get("/issues/1").json() == before


@pytest.fixture
def filter_issues(client, db_path):
    with database.connect(db_path) as db:
        db.executemany(
            """INSERT INTO issues(title, status, priority, created_at)
               VALUES ('Заявка', ?, ?, ?)""",
            [(status, priority, f"2026-01-0{day}T00:00:00.000000Z")
             for status, priority, day in [
                 ("OPEN", "high", 2), ("OPEN", "low", 1),
                 ("IN_PROGRESS", "high", 2), ("IN_PROGRESS", "low", 1),
             ]],
        )
    return client.get("/issues").json()


def test_t04_status(client, filter_issues):
    assert [row["id"] for row in filter_issues] == [2, 4, 1, 3]
    result = client.get("/issues?status=OPEN")
    assert result.status_code == 200
    assert result.json() == [filter_issues[0], filter_issues[2]]
    empty = client.get("/issues?status=CLOSED")
    assert empty.status_code == 200 and empty.json() == []


def test_t05_priority(client, filter_issues):
    result = client.get("/issues?priority=high")
    assert result.status_code == 200
    assert result.json() == filter_issues[2:]
    check_error(client.get("/issues?priority=urgent"), 422, "invalid_filter")


def test_t06_intersection(client, filter_issues):
    result = client.get("/issues?priority=high&status=OPEN")
    assert result.status_code == 200
    assert result.json() == [filter_issues[2]]


@pytest.mark.parametrize("query,field", [
    ("status=INVALID", "status"), ("priority=HIGH", "priority"),
    ("status=open", "status"), ("priority=null", "priority"),
    ("status=", "status"), ("priority=", "priority"),
    ("status=OPEN&status=OPEN", "status"),
    ("priority=low&priority=high", "priority"),
    ("status=OPEN&priority=PRIVATE_MARKER", "priority"),
    ("status=OPEN&PRIVATE_MARKER=PRIVATE_MARKER", None),
])
def test_invalid_filters(client, filter_issues, query, field):
    result = client.get("/issues?" + query)
    check_error(result, 422, "invalid_filter" if field else "extra_forbidden")
    detail, = result.json()["detail"]
    assert detail["loc"] == (["query", field] if field else ["query"])
    assert any("а" <= char <= "я" for char in detail["msg"])
    assert "PRIVATE_MARKER" not in result.text
    assert client.get("/issues").json() == filter_issues
