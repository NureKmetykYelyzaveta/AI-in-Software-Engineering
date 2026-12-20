import pytest
from pydantic import ValidationError

from app.schemas import CommentCreate, IssueCreate, IssuePatch, IssueStatusUpdate


@pytest.mark.parametrize(
    ("schema", "data"),
    [
        (IssueCreate, {"title": " aa "}),
        (IssueCreate, {"title": "a" * 121}),
        (IssueCreate, {"title": "abc", "description": "a" * 2001}),
        (IssueCreate, {"title": "abc", "priority": "HIGH"}),
        (IssueCreate, {"title": 123}),
        (IssuePatch, {}),
        (IssuePatch, {"title": None}),
        (IssuePatch, {"priority": None}),
        (IssuePatch, {"description": None}),
        (IssuePatch, {"assignee_id": True}),
        (IssuePatch, {"assignee_id": "1"}),
        (IssuePatch, {"status": "OPEN"}),
        (IssueStatusUpdate, {"status": "NEW"}),
        (CommentCreate, {"author_id": 3, "text": "ok"}),
        (CommentCreate, {"author_id": 1, "text": "  \t "}),
        (CommentCreate, {"author_id": 1, "text": "a" * 1001}),
    ],
)
def test_invalid(schema, data):
    with pytest.raises(ValidationError):
        schema.model_validate(data)


@pytest.mark.parametrize("key", ["id", "created_at", "status", "assignee_id", "other"])
def test_server_fields(key):
    with pytest.raises(ValidationError) as error:
        IssueCreate.model_validate({"title": "abc", key: 1})
    assert error.value.errors()[0]["type"] == "extra_forbidden"


def test_normalization():
    issue = IssueCreate(title=" abc ", description="  ")
    assert (issue.title, issue.description, issue.priority) == ("abc", "  ", "medium")
    assert len(IssueCreate(title="a" * 120, description="a" * 2000).description) == 2000
    assert CommentCreate(author_id=2, text=" " + "x" * 1000).text == "x" * 1000
    assert IssueStatusUpdate(status="CLOSED").status == "CLOSED"


def test_omitted_and_null():
    assert IssuePatch(assignee_id=None).model_dump() == {"assignee_id": None}
    assert IssuePatch(description="").model_dump() == {"description": ""}
