from uuid import UUID

from apps.channels.domain.entities import Channel, Draft, Mode
from apps.channels.domain.use_cases.channels import ChannelUseCases
from apps.channels.domain.use_cases.drafts import DraftUseCases

from .schema import DraftContentDTO, EditChannelDTO, EditDraftDTO, ProfileDTO


class ChannelViews:
    def __init__(self, channels: ChannelUseCases) -> None:
        self._channels = channels

    def list_modes(self) -> list[Mode]:
        return self._channels.list_modes()

    def list_channels(self) -> list[Channel]:
        return self._channels.list_channels()

    def create_channel(self, body: ProfileDTO) -> Channel:
        return self._channels.create_channel(body.to_profile())

    def edit_channel(self, channel_id: UUID, body: EditChannelDTO) -> Channel:
        return self._channels.edit_channel(channel_id, body.version, body.to_profile())


class DraftViews:
    def __init__(self, drafts: DraftUseCases) -> None:
        self._drafts = drafts

    def list_drafts(self, channel_id: UUID) -> list[Draft]:
        return self._drafts.list_drafts(channel_id)

    def create_draft(self, channel_id: UUID, body: DraftContentDTO) -> Draft:
        return self._drafts.create_draft(channel_id, body.to_content())

    def edit_draft(self, channel_id: UUID, draft_id: UUID, body: EditDraftDTO) -> Draft:
        return self._drafts.edit_draft(
            channel_id=channel_id,
            draft_id=draft_id,
            version=body.version,
            content=body.to_content(),
        )
