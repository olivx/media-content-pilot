from uuid import UUID

from apps.channels.domain.entities import Channel, Draft, Mode, VideoSettings
from apps.channels.domain.errors import StaleVersion
from apps.channels.domain.ports import ChannelRepository, DraftRepository, ModeCatalog
from apps.libs.transaction import Transaction


class InMemoryChannelRepository(ChannelRepository):
    def __init__(self) -> None:
        self.items: dict[UUID, Channel] = {}

    def list_channels(self) -> list[Channel]:
        return list(self.items.values())

    def exists(self, channel_id: UUID) -> bool:
        return channel_id in self.items

    def insert(self, channel: Channel) -> None:
        self.items[channel.id] = channel

    def update(self, channel: Channel, *, expected_version: int) -> None:
        if self.items[channel.id].version != expected_version:
            raise StaleVersion
        self.items[channel.id] = channel


class InMemoryDraftRepository(DraftRepository):
    def __init__(self) -> None:
        self.items: dict[UUID, Draft] = {}

    def list_drafts(self, channel_id: UUID) -> list[Draft]:
        return [item for item in self.items.values() if item.channel_id == channel_id]

    def insert(self, draft: Draft) -> None:
        self.items[draft.id] = draft

    def update(self, draft: Draft, *, expected_version: int) -> None:
        if self.items[draft.id].version != expected_version:
            raise StaleVersion
        self.items[draft.id] = draft


class CountCommits(Transaction):
    def __init__(self) -> None:
        self.count = 0

    def commit(self) -> None:
        self.count += 1


class SampleModes(ModeCatalog):
    def list_modes(self) -> list[Mode]:
        return [
            Mode(
                id="clip@1",
                name="Clip",
                media_type="video",
                workflow="story@1",
                format="Narrated",
                video=VideoSettings(min_seconds=15, max_seconds=45),
            ),
            Mode(
                id="book@1", name="Book", media_type="document", workflow="pages@1", format="Print"
            ),
        ]
