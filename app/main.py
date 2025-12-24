# app/main.py
from __future__ import annotations

import logging
from fastapi import FastAPI

from app.core.settings import get_settings
from app.observability.logging import configure_logging
from app.observability.middleware import RequestIdMiddleware
from app.api.tasks import router as tasks_router

logger = logging.getLogger(__name__)


def create_app() -> FastAPI:
    settings = get_settings()

    # Centralized logging config (JSON logs)
    configure_logging(service=settings.app_name, level=settings.log_level)

    app = FastAPI()
    app.add_middleware(RequestIdMiddleware)
    app.include_router(tasks_router)

    @app.get("/health")
    def health():
        # You can optionally include config-derived fields in structured logs
        logger.info(
            "health check",
            extra={
                "event": "health.check",
                "fields": {
                    "db_configured": bool(settings.db_url),
                    "redis_configured": bool(settings.redis_url),
                    "llm_configured": settings.llm_api_key is not None,
                },
            },
        )
        return {"status": "ok"}

    logger.info(
        "app created",
        extra={"event": "app.start", "fields": {"log_level": settings.log_level}},
    )
    return app


app = create_app()
