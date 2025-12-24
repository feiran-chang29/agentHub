# app/observability/middleware.py
from __future__ import annotations

from uuid import uuid4

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.responses import Response

from app.observability.context import set_request_id


class RequestIdMiddleware(BaseHTTPMiddleware):
    """
    - Reads X-Request-ID if provided (e.g., from a reverse proxy).
    - Otherwise generates one.
    - Stores it in contextvars so all logs automatically include request_id.
    - Returns it in response headers.
    """

    header_name = "X-Request-ID"

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        rid = request.headers.get(self.header_name) or str(uuid4())
        set_request_id(rid)

        response = await call_next(request)
        response.headers[self.header_name] = rid
        return response
