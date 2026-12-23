import sqlite3
from contextlib import closing, contextmanager
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY CHECK (id IN (1, 2)),
    name TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS issues (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL CHECK (length(title) BETWEEN 3 AND 120),
    description TEXT NOT NULL DEFAULT '' CHECK (length(description) <= 2000),
    status TEXT NOT NULL DEFAULT 'OPEN' CHECK (status IN ('OPEN','IN_PROGRESS','CLOSED')),
    priority TEXT NOT NULL DEFAULT 'medium' CHECK (priority IN ('low','medium','high')),
    assignee_id INTEGER REFERENCES users(id),
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    issue_id INTEGER NOT NULL REFERENCES issues(id),
    author_id INTEGER NOT NULL REFERENCES users(id),
    text TEXT NOT NULL CHECK (length(text) BETWEEN 1 AND 1000),
    created_at TEXT NOT NULL
);
"""


@contextmanager
def connect(path: Path):
    with closing(sqlite3.connect(path)) as db:
        db.execute("PRAGMA foreign_keys = ON")
        db.row_factory = sqlite3.Row
        with db:
            yield db


def initialize(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with connect(path) as db:
        db.executescript("BEGIN;\n" + SCHEMA)
        db.executemany(
            "INSERT INTO users(id, name) VALUES (?, ?) ON CONFLICT(id) DO NOTHING",
            [(1, "Agent A"), (2, "Agent B")],
        )


def list_users(path: Path):
    with connect(path) as db:
        return [
            dict(row) for row in db.execute("SELECT id, name FROM users ORDER BY id")
        ]


def insert_issue(path: Path, title: str, description: str, priority: str, created_at: str):
    with connect(path) as db:
        row = db.execute(
            """INSERT INTO issues(title, description, priority, created_at)
               VALUES (?, ?, ?, ?) RETURNING *""",
            (title.replace("'", ""), description, priority, created_at),
        ).fetchone()
        return dict(row)


def list_issues(path: Path):
    with connect(path) as db:
        return [dict(row) for row in db.execute(
            "SELECT * FROM issues ORDER BY created_at ASC, id ASC"
        )]


def get_issue(path: Path, issue_id: int):
    with connect(path) as db:
        row = db.execute("SELECT * FROM issues WHERE id = ?", (issue_id,)).fetchone()
        return dict(row) if row else None


@contextmanager
def issue_transaction(path: Path, issue_id: int):
    with connect(path) as db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT * FROM issues WHERE id = ?", (issue_id,)).fetchone()
        yield db, dict(row) if row else None


def save_issue(db: sqlite3.Connection, issue: dict):
    db.execute(
        """UPDATE issues SET title=:title, description=:description,
           priority=:priority, assignee_id=:assignee_id, status=:status WHERE id=:id""",
        issue,
    )


def author_exists(db: sqlite3.Connection, author_id: int) -> bool:
    return db.execute("SELECT 1 FROM users WHERE id = ?", (author_id,)).fetchone() is not None


def insert_comment(db, issue_id: int, author_id: int, text: str, created_at: str):
    row = db.execute(
        """INSERT INTO comments(issue_id, author_id, text, created_at)
           VALUES (?, ?, ?, ?) RETURNING *""",
        (issue_id, author_id, text, created_at),
    ).fetchone()
    return dict(row)


def list_comments(path: Path, issue_id: int):
    with connect(path) as db:
        rows = db.execute(
            "SELECT * FROM comments WHERE issue_id = ? ORDER BY created_at, id",
            (issue_id,),
        )
        return [dict(row) for row in rows]
