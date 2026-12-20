"""Run explicitly for one participant at a time."""

from unittest.mock import Mock

import pytest

from app import service


@pytest.mark.parametrize("name", ["matches_status", "matches_priority"])
@pytest.mark.parametrize(
    "status,priority,values,expected",
    [
        ("OPEN", "high", (None, None), True),
        ("OPEN", "high", ("OPEN", "high"), True),
        ("OPEN", "high", ("CLOSED", "low"), False),
        ("CLOSED", "low", ("CLOSED", "low"), True),
        ("IN_PROGRESS", "medium", ("IN_PROGRESS", "medium"), True),
        ("IN_PROGRESS", "medium", ("OPEN", "high"), False),
        ("OPEN", "high", ("open", "HIGH"), False),
        ("OPEN", "high", ("OPEN ", "high "), False),
        ("OPEN", "high", ("", ""), False),
        ("OPEN", "high", ("high", "OPEN"), False),
    ],
)
def test_contract(name, status, priority, values, expected, monkeypatch):
    issue = {
        "id": 7, "title": "Заявка", "description": "", "status": status,
        "priority": priority, "assignee_id": None, "created_at": "2026-01-01T00:00:00.000000Z",
    }
    before = issue.copy()
    connect = Mock(side_effect=AssertionError("SQLite access"))
    monkeypatch.setattr("sqlite3.connect", connect)
    value = dict(zip(("matches_status", "matches_priority"), values, strict=True))[name]
    result = getattr(service, name)(issue, value)
    connect.assert_not_called()
    assert issue == before
    assert result is expected
