# app/observability/context.py
from __future__ import annotations

import contextvars

request_id_var: contextvars.ContextVar[str | None] = contextvars.ContextVar("request_id", default=None)
task_id_var: contextvars.ContextVar[str | None] = contextvars.ContextVar("task_id", default=None)
run_id_var: contextvars.ContextVar[str | None] = contextvars.ContextVar("run_id", default=None)


def set_request_id(value: str | None) -> None:
    request_id_var.set(value)


def get_request_id() -> str | None:
    return request_id_var.get()


def set_task_id(value: str | None) -> None:
    task_id_var.set(value)


def get_task_id() -> str | None:
    return task_id_var.get()


def set_run_id(value: str | None) -> None:
    run_id_var.set(value)


def get_run_id() -> str | None:
    return run_id_var.get()
