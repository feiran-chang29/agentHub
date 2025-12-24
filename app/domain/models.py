# app/domain/models.py
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

from app.domain.enums import TaskStatus


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


@dataclass
class TaskError:
    code: str
    message: str
    detail: dict[str, Any] | None = None


@dataclass
class Task:
    id: str
    type: str
    status: TaskStatus

    created_at: datetime = field(default_factory=utc_now)
    updated_at: datetime = field(default_factory=utc_now)

    # Stored for later execution; Day 2 doesn't execute yet.
    input: dict[str, Any] = field(default_factory=dict)
    metadata: dict[str, Any] | None = None

    result: dict[str, Any] | None = None
    error: TaskError | None = None

    def touch(self) -> None:
        """Update the updated_at timestamp when state changes."""
        self.updated_at = utc_now()
