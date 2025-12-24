# app/api/tasks_schemas.py
from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Any

from app.domain.enums import TaskStatus

from pydantic import BaseModel, ConfigDict, Field


class TaskError(BaseModel):
    code: str
    message: str
    detail: dict[str, Any] | None = None

    model_config = ConfigDict(extra="forbid")


class CreateTaskRequest(BaseModel):
    """
    API contract for POST /tasks.
    Keep it stable; internal execution details should NOT leak here.
    """
    type: str = Field(min_length=1, description="Task type, e.g. 'agent.run'")
    input: dict[str, Any] = Field(default_factory=dict, description="Task input payload")
    metadata: dict[str, Any] | None = Field(default=None, description="Optional metadata for debugging/auditing")

    model_config = ConfigDict(extra="forbid")


class CreateTaskResponse(BaseModel):
    task_id: str
    status: TaskStatus

    model_config = ConfigDict(extra="forbid")


class TaskResponse(BaseModel):
    """
    API contract for GET /tasks/{id}.
    This is the canonical shape the frontend/worker rely on.
    """
    id: str
    type: str
    status: TaskStatus
    created_at: datetime
    updated_at: datetime
    result: dict[str, Any] | None = None
    error: TaskError | None = None

    model_config = ConfigDict(extra="forbid")
