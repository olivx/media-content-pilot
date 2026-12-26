from abc import ABC, abstractmethod
from uuid import UUID

from .entities import Channel, Draft, Mode


class ModeCatalog(ABC):
    @abstractmethod
    def list_modes(self) -> list[Mode]: ...


class ChannelRepository(ABC):
    @abstractmethod
    def list_channels(self) -> list[Channel]: ...

    @abstractmethod
    def exists(self, channel_id: UUID) -> bool: ...

    @abstractmethod
    def insert(self, channel: Channel) -> None: ...

    @abstractmethod
    def update(self, channel: Channel, *, expected_version: int) -> None: ...


class DraftRepository(ABC):
    @abstractmethod
    def list_drafts(self, channel_id: UUID) -> list[Draft]: ...

    @abstractmethod
    def insert(self, draft: Draft) -> None: ...

    @abstractmethod
    def update(self, draft: Draft, *, expected_version: int) -> None: ...
