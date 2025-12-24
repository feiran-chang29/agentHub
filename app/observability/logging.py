# app/observability/logging.py
from __future__ import annotations

import json
import logging
import sys
from datetime import datetime, timezone
from typing import Any

from app.observability.context import get_request_id, get_run_id, get_task_id


class JsonFormatter(logging.Formatter):
    """
    Minimal JSON log formatter.
    Produces a stable schema so logs are machine-parseable from Day 1.
    """

    def __init__(self, service: str) -> None:
        super().__init__()
        self.service = service

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "service": self.service,
            "logger": record.name,
            "msg": record.getMessage(),
            # event is expected to be passed via `extra={"event": "..."}`
            "event": getattr(record, "event", None),
            # context (auto-injected if present)
            "request_id": get_request_id(),
            "task_id": get_task_id(),
            "run_id": get_run_id(),
        }

        # Attach exception info if present
        if record.exc_info:
            payload["exc_info"] = self.formatException(record.exc_info)

        # Optional: include arbitrary structured fields passed via `extra={"fields": {...}}`
        fields = getattr(record, "fields", None)
        if isinstance(fields, dict):
            payload.update(fields)

        return json.dumps(payload, ensure_ascii=False)


def configure_logging(*, service: str, level: str = "INFO") -> None:
    """
    Single entrypoint to configure logging for the whole app.
    Call once during startup (e.g., in app/main.py).
    """
    root = logging.getLogger()
    root.setLevel(level)

    # Avoid duplicate handlers if reload/re-import happens
    root.handlers.clear()

    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(level)
    handler.setFormatter(JsonFormatter(service=service))
    root.addHandler(handler)

    # Make uvicorn loggers propagate to root so they use our JSON formatter
    for name in ("uvicorn", "uvicorn.error", "uvicorn.access"):
        logger = logging.getLogger(name)
        logger.handlers.clear()
        logger.propagate = True
        logger.setLevel(level)
