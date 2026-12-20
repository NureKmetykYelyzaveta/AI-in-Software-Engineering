from typing import Annotated, Literal

from pydantic import (
    MISSING,
    BaseModel,
    ConfigDict,
    Field,
    StringConstraints,
    model_validator,
)

Title = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=3, max_length=120)
]
Description = Annotated[str, Field(max_length=2000)]
CommentText = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=1000)
]
Priority = Literal["low", "medium", "high"]
Status = Literal["OPEN", "IN_PROGRESS", "CLOSED"]
UserId = Annotated[int, Field(ge=1, le=2)]
Timestamp = Annotated[str, Field(pattern=r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{6}Z$")]


class Schema(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")


class IssueCreate(Schema):
    title: Title
    description: Description = ""
    priority: Priority = "medium"


class IssuePatch(Schema):
    title: Title | MISSING = MISSING
    description: Description | MISSING = MISSING
    priority: Priority | MISSING = MISSING
    assignee_id: UserId | None | MISSING = MISSING

    @model_validator(mode="after")
    def require_change(self):
        if not self.model_fields_set:
            raise ValueError("Потрібне хоча б одне поле.")
        return self


class IssueStatusUpdate(Schema):
    status: Status


class CommentCreate(Schema):
    author_id: UserId
    text: CommentText


class HealthResponse(Schema):
    status: Literal["ok"]


class UserResponse(Schema):
    id: UserId
    name: str


class IssueResponse(Schema):
    id: int = Field(gt=0)
    title: Title
    description: Description
    status: Status
    priority: Priority
    assignee_id: UserId | None
    created_at: Timestamp


class CommentResponse(CommentCreate):
    id: int = Field(gt=0)
    issue_id: int = Field(gt=0)
    created_at: Timestamp


class ErrorDetail(Schema):
    type: str
    loc: list[str | int]
    msg: str


class ErrorResponse(Schema):
    detail: list[ErrorDetail] = Field(min_length=1)
