from dataclasses import fields
from uuid import UUID, uuid4

from apps.libs.transaction import Transaction

from ..entities import Channel, Mode, Profile
from ..ports import ChannelRepository, ModeCatalog
from .validation import validate_profile


class ChannelUseCases:
    def __init__(
        self, channels: ChannelRepository, transaction: Transaction, modes: ModeCatalog
    ) -> None:
        self._channels = channels
        self._transaction = transaction
        self._modes = modes

    def list_modes(self) -> list[Mode]:
        return self._modes.list_modes()

    def _build_channel(self, channel_id: UUID, version: int, profile: Profile) -> Channel:
        validate_profile(profile, self._modes)
        attributes = {field.name: getattr(profile, field.name) for field in fields(Profile)}
        return Channel(id=channel_id, version=version, **attributes)

    def list_channels(self) -> list[Channel]:
        return self._channels.list_channels()

    def create_channel(self, profile: Profile) -> Channel:
        channel = self._build_channel(uuid4(), 1, profile)
        self._channels.insert(channel)
        self._transaction.commit()
        return channel

    def edit_channel(self, channel_id: UUID, version: int, profile: Profile) -> Channel:
        channel = self._build_channel(channel_id, version + 1, profile)
        self._channels.update(channel, expected_version=version)
        self._transaction.commit()
        return channel
