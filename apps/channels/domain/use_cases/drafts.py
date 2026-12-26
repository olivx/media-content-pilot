from dataclasses import asdict
from uuid import UUID, uuid4

from apps.libs.transaction import Transaction

from ..entities import Draft, DraftContent
from ..errors import NotFound
from ..ports import ChannelRepository, DraftRepository
from .validation import validate_draft


class DraftUseCases:
    def __init__(
        self, channels: ChannelRepository, drafts: DraftRepository, transaction: Transaction
    ) -> None:
        self._channels = channels
        self._drafts = drafts
        self._transaction = transaction

    def _require_channel(self, channel_id: UUID) -> None:
        if not self._channels.exists(channel_id):
            raise NotFound

    def list_drafts(self, channel_id: UUID) -> list[Draft]:
        self._require_channel(channel_id)
        return self._drafts.list_drafts(channel_id)

    def create_draft(self, channel_id: UUID, content: DraftContent) -> Draft:
        validate_draft(content)
        self._require_channel(channel_id)
        draft = Draft(channel_id=channel_id, id=uuid4(), version=1, **asdict(content))
        self._drafts.insert(draft)
        self._transaction.commit()
        return draft

    def edit_draft(
        self, channel_id: UUID, draft_id: UUID, version: int, content: DraftContent
    ) -> Draft:
        validate_draft(content)
        self._require_channel(channel_id)
        draft = Draft(channel_id=channel_id, id=draft_id, version=version + 1, **asdict(content))
        self._drafts.update(draft, expected_version=version)
        self._transaction.commit()
        return draft
