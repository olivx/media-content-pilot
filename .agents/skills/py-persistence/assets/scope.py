"""Operation-local persistence for SQLAlchemy 2 and synchronous repositories."""

from abc import ABC, abstractmethod
from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from typing import Generic, TypeVar

from sqlalchemy import Engine
from sqlalchemy.orm import Session, scoped_session, sessionmaker
from starlette.types import ASGIApp, Receive, Scope, Send


class SessionFactory:
    def __init__(self, engine: Engine) -> None:
        self._active: ContextVar[object] = ContextVar("active_work")
        self._pool = scoped_session(sessionmaker(engine), scopefunc=self._active.get)

    def session(self) -> Session:
        return self._pool()

    @contextmanager
    def operation(self) -> Iterator[None]:
        previous = self._active.set(object())
        try:
            yield
        except BaseException:
            if self._pool.registry.has():
                self.session().rollback()
            raise
        finally:
            try:
                self._pool.remove()
            finally:
                self._active.reset(previous)


class RequestBoundary:
    def __init__(self, app: ASGIApp, sessions: SessionFactory) -> None:
        self._next = app
        self._sessions = sessions

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self._next(scope, receive, send)
            return
        with self._sessions.operation():
            await self._next(scope, receive, send)


Payload = TypeVar("Payload")


class DeliveryHandler(ABC, Generic[Payload]):
    def __init__(self, sessions: SessionFactory) -> None:
        self._sessions = sessions

    def handle(self, payload: Payload) -> None:
        with self._sessions.operation():
            self.process(payload)

    @abstractmethod
    def process(self, payload: Payload) -> None: ...
