import sqlite3

import pytest
from fastapi.testclient import TestClient

from app import database
from app.main import create_app
from app.schemas import ErrorResponse

USERS = [{"id": 1, "name": "Agent A"}, {"id": 2, "name": "Agent B"}]


@pytest.mark.parametrize(
    ("path", "body"), [("/health", {"status": "ok"}), ("/users", USERS)]
)
def test_routes(client, path, body):
    response = client.get(path)
    assert response.status_code == 200
    assert response.json() == body
    error = client.get(path, params={"other": "1"})
    assert error.status_code == 422
    detail = ErrorResponse.model_validate(error.json()).detail[0]
    assert detail.loc == ["query", "other"]
    assert detail.type == "extra_forbidden"


def test_restart(db_path):
    with TestClient(create_app(db_path)) as client:
        assert client.get("/users").json() == USERS
        with database.connect(db_path) as db:
            stamp = "2026-01-01T00:00:00.000000Z"
            db.execute(
                "INSERT INTO issues(title, created_at) VALUES (?, ?)", ("Test", stamp)
            )
            db.execute(
                "INSERT INTO comments(issue_id, author_id, text, created_at) VALUES (?,?,?,?)",
                (1, 2, "Text", stamp),
            )
    with TestClient(create_app(db_path)) as client:
        assert client.get("/users").json() == USERS
        with database.connect(db_path) as db:
            row = db.execute(
                "SELECT title, text FROM issues JOIN comments ON issues.id=issue_id"
            ).fetchone()
            assert tuple(row) == ("Test", "Text")


def test_foreign_keys(client, db_path):
    with database.connect(db_path) as db:
        assert db.execute("PRAGMA foreign_keys").fetchone()[0] == 1
        with pytest.raises(sqlite3.IntegrityError, match="FOREIGN KEY"):
            db.execute(
                "INSERT INTO issues(title, assignee_id, created_at) VALUES (?,?,?)",
                ("Test", 3, "2026-01-01T00:00:00.000000Z"),
            )
        assert len(db.execute("PRAGMA foreign_key_list(comments)").fetchall()) == 2


def test_storage_error(client, monkeypatch):
    def fail(path):
        raise sqlite3.DatabaseError("private SQL")

    monkeypatch.setattr(database, "list_users", fail)
    response = client.get("/users")
    assert response.status_code == 500
    assert "private" not in response.text
    assert (
        ErrorResponse.model_validate(response.json()).detail[0].type == "internal_error"
    )
