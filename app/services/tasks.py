# app/services/tasks.py
from __future__ import annotations

from dataclasses import replace
from typing import Any
from uuid import uuid4

from app.domain.enums import TaskStatus
from app.domain.models import Task


class TaskService:
    """
    Orchestration layer for tasks.
    Day 2: in-memory storage only. Later: replace with DB-backed repository.
    """

    _default: "TaskService | None" = None

    def __init__(self) -> None:
        self._tasks: dict[str, Task] = {}

    @classmethod
    def get_default(cls) -> "TaskService":
        """
        Returns a per-process singleton service instance.
        Good enough for Day 2. In production you would use DI container or app state.
        """
        if cls._default is None:
            cls._default = cls()
        return cls._default

    def create_task(
        self,
        *,
        task_type: str,
        task_input: dict[str, Any],
        metadata: dict[str, Any] | None = None,
    ) -> Task:
        task_id = str(uuid4())
        task = Task(
            id=task_id,
            type=task_type,
            status=TaskStatus.PENDING,
            input=task_input,
            metadata=metadata,
        )
        self._tasks[task_id] = task
        return task

    def get_task(self, task_id: str) -> Task | None:
        return self._tasks.get(task_id)
