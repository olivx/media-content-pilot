from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar

from sqlalchemy import Connection, Engine
from sqlalchemy.orm import Session, scoped_session, sessionmaker

from apps.libs.transaction import Transaction


class SessionFactory(Transaction):
    def __init__(self, bind: Engine | Connection) -> None:
        self._scope: ContextVar[object] = ContextVar("database_operation")
        self._sessions = scoped_session(
            sessionmaker(bind, expire_on_commit=False, join_transaction_mode="create_savepoint"),
            scopefunc=self._scope.get,
        )

    def session(self) -> Session:
        return self._sessions()

    def commit(self) -> None:
        self.session().commit()

    @contextmanager
    def operation(self) -> Iterator[None]:
        token = self._scope.set(object())
        try:
            yield
        except BaseException:
            if self._sessions.registry.has():
                self.session().rollback()
            raise
        finally:
            try:
                self._sessions.remove()
            finally:
                self._scope.reset(token)
