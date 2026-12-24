from datetime import UTC, datetime
from pathlib import Path
from time import perf_counter

from app import database, schemas, triage


def create_issue(path: Path, data: schemas.IssueCreate):
    created_at = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    return database.insert_issue(path, data.title, data.description, data.priority, created_at)


def list_issues(
    path: Path, status: schemas.Status | None = None, priority: schemas.Priority | None = None
):
    return [
        issue for issue in database.list_issues(path)
        if matches_status(issue, status) and matches_priority(issue, priority)
    ]


def get_issue(path: Path, issue_id: int):
    # A positive key outside SQLite's signed INTEGER range cannot exist.
    if issue_id > 2**63 - 1:
        return None
    return database.get_issue(path, issue_id)


class IssueClosed(Exception):
    pass


class InvalidTransition(Exception):
    pass


TRANSITIONS = {
    "OPEN": {"IN_PROGRESS", "CLOSED"},
    "IN_PROGRESS": {"CLOSED"},
    "CLOSED": set(),
}


def update_issue(
    path: Path, issue_id: int, patch: schemas.IssuePatch | schemas.IssueStatusUpdate
):
    if issue_id > 2**63 - 1:
        return None
    with database.issue_transaction(path, issue_id) as (db, current):
        if current is None:
            return None
        status = current["status"]
        if isinstance(patch, schemas.IssueStatusUpdate):
            if patch.status == status:
                return current
            if patch.status not in TRANSITIONS[status]:
                raise InvalidTransition
        elif status == "CLOSED":
            raise IssueClosed

        updated = current | patch.model_dump(exclude_unset=True)
        if updated != current:
            database.save_issue(db, updated)
        return updated


class InvalidAuthor(Exception):
    pass


def create_comment(path: Path, issue_id: int, data: schemas.CommentCreate):
    if issue_id > 2**63 - 1:
        return None
    with database.issue_transaction(path, issue_id) as (db, issue):
        if not database.author_exists(db, data.author_id):
            raise InvalidAuthor
        if issue is None:
            return None
        created_at = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
        return database.insert_comment(db, issue_id, data.author_id, data.text, created_at)


def list_comments(path: Path, issue_id: int):
    if get_issue(path, issue_id) is None:
        return None
    return database.list_comments(path, issue_id)


def matches_status(issue, value):
    return value is None or issue["status"] == value


def matches_priority(issue, value):
    return value is None or issue["priority"] == value


def recommend_issue(path: Path, issue_id: int, provider: triage.TextProvider | None):
    started = perf_counter()
    issue = get_issue(path, issue_id)
    if issue is None:
        return None
    run = triage.TriageRun(provider)
    suggestion, error = run.recommend(issue["title"], issue["description"])
    return triage.TriageResponse(
        issue_id=issue_id,
        suggestion=suggestion,
        source="rule_based" if error else "mock",
        fallback_used=error is not None,
        error_code=error,
        needs_review=True,
        retrieved_card_ids=run.retrieved_card_ids,
        latency_ms=(perf_counter() - started) * 1000,
    )
