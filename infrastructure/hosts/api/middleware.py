from starlette.types import ASGIApp, Receive, Scope, Send

from apps.libs.database.session import SessionFactory


class SessionMiddleware:
    def __init__(self, app: ASGIApp, sessions: SessionFactory) -> None:
        self._app = app
        self._sessions = sessions

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self._app(scope, receive, send)
            return
        with self._sessions.operation():
            await self._app(scope, receive, send)
