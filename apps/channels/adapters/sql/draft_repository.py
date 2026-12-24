from uuid import UUID

from sqlalchemy import select

from apps.libs.database.session import SessionFactory

from ...domain.entities import Draft
from ...domain.errors import NotFound, StaleVersion
from ...domain.ports import DraftRepository
from .schema import drafts


class SqlDraftRepository(DraftRepository):
    def __init__(self, sessions: SessionFactory) -> None:
        self._sessions = sessions

    def list_drafts(self, channel_id: UUID) -> list[Draft]:
        query = (
            select(Draft)
            .where(drafts.c.channel_id == channel_id)
            .order_by(drafts.c.title, drafts.c.id)
        )
        return list(self._sessions.session().scalars(query))

    def insert(self, draft: Draft) -> None:
        self._sessions.session().add(draft)

    def update(self, draft: Draft, *, expected_version: int) -> None:
        session = self._sessions.session()
        identity = (drafts.c.id == draft.id) & (drafts.c.channel_id == draft.channel_id)
        statement = (
            drafts.update()
            .where(identity, drafts.c.version == expected_version)
            .values(title=draft.title, idea=draft.idea, version=draft.version)
            .returning(drafts.c.id)
        )
        if session.scalar(statement) is None:
            if session.scalar(select(drafts.c.id).where(identity)) is None:
                raise NotFound
            raise StaleVersion
