from abc import ABC, abstractmethod
from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class TitleQuery:
    actor_id: str
    workspace_id: int
    revision_id: int


class Titles(ABC):
    @abstractmethod
    def lookup(self, query: TitleQuery) -> str | None: ...


class LocalTitles(Titles):
    def __init__(self, authorized_lookup: Callable[[str, int, int], str | None]):
        self._read = authorized_lookup

    def lookup(self, query: TitleQuery) -> str | None:
        return self._read(query.actor_id, query.workspace_id, query.revision_id)
