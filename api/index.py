import os
import sys

ROOT = os.path.dirname(os.path.dirname(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from main import app as idcs_app


class StripApiPrefix:
    """Allow /api/* Vercel requests to reach FastAPI routes such as /auth/login."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] in ("http", "websocket"):
            path = scope.get("path", "")
            if path == "/api":
                scope = dict(scope)
                scope["path"] = "/"
                scope["raw_path"] = b"/"
            elif path.startswith("/api/"):
                scope = dict(scope)
                stripped = path[4:] or "/"
                scope["path"] = stripped
                raw_path = scope.get("raw_path")
                if raw_path:
                    scope["raw_path"] = raw_path[4:] or b"/"
        await self.app(scope, receive, send)


app = StripApiPrefix(idcs_app)
