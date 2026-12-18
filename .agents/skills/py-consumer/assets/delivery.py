"""Broker-neutral dispatch. Transport verifies sender before delivery."""

from abc import ABC, abstractmethod
from collections.abc import Callable
from contextlib import AbstractContextManager
from contextvars import ContextVar
from dataclasses import dataclass
from typing import Protocol

from lagom import Container

correlation: ContextVar[str] = ContextVar("correlation")


@dataclass(frozen=True)
class Notice:
    kind: str
    event_id: str
    correlation_id: str
    revision_id: int


class Work:
    def __init__(self, begin: Callable[[], AbstractContextManager]):
        self.begin = begin


class Delivery(ABC):
    def __init__(self, work: Work):
        self._work = work

    def handle(self, event: Notice) -> None:
        previous = correlation.set(event.correlation_id)
        try:
            with self._work.begin():
                self.process(event)
        finally:
            correlation.reset(previous)

    @abstractmethod
    def process(self, event: Notice) -> None: ...


class IndexRevision(Protocol):
    def execute(self, event_id: str, revision_id: int) -> None: ...


class Published(Delivery):
    def __init__(self, work: Work, index: IndexRevision):
        super().__init__(work)
        self._index = index

    def process(self, event: Notice) -> None:
        self._index.execute(event.event_id, event.revision_id)


def dispatch_map(container: Container) -> dict[str, Callable[[Notice], None]]:
    types = {"revision.published.v1": Published}
    return {name: container[handler].handle for name, handler in types.items()}
