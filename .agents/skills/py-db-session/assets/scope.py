"""Operation-local persistence for SQLAlchemy 2 and synchronous repositories."""

from abc import ABC, abstractmethod
from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from typing import Generic, TypeVar

from sqlalchemy import Engine
from sqlalchemy.orm import Session, scoped_session, sessionmaker
from starlette.types import ASGIApp, Receive, Scope, Send


class OperationStore:
    def __init__(self, engine: Engine) -> None:
        self._active: ContextVar[object] = ContextVar("active_work")
        self._pool = scoped_session(sessionmaker(engine), scopefunc=self._active.get)

    def current(self) -> Session:
        return self._pool()

    @contextmanager
    def boundary(self) -> Iterator[None]:
        previous = self._active.set(object())
        try:
            yield
        except BaseException:
            if self._pool.registry.has():
                self.current().rollback()
            raise
        finally:
            try:
                self._pool.remove()
            finally:
                self._active.reset(previous)


class RequestBoundary:
    def __init__(self, app: ASGIApp, store: OperationStore) -> None:
        self._next = app
        self._store = store

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self._next(scope, receive, send)
            return
        with self._store.boundary():
            await self._next(scope, receive, send)


Payload = TypeVar("Payload")


class DeliveryHandler(ABC, Generic[Payload]):
    def __init__(self, store: OperationStore) -> None:
        self._store = store

    def handle(self, payload: Payload) -> None:
        with self._store.boundary():
            self.process(payload)

    @abstractmethod
    def process(self, payload: Payload) -> None: ...
