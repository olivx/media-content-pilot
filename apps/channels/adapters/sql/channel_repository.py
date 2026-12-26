from uuid import UUID

from sqlalchemy import select

from apps.libs.database.session import SessionFactory

from ...domain.entities import Channel
from ...domain.errors import NotFound, StaleVersion
from ...domain.ports import ChannelRepository
from .schema import profiles


class SqlChannelRepository(ChannelRepository):
    def __init__(self, sessions: SessionFactory) -> None:
        self._sessions = sessions

    def list_channels(self) -> list[Channel]:
        query = select(Channel).order_by(profiles.c.name, profiles.c.id)
        return list(self._sessions.session().scalars(query))

    def exists(self, channel_id: UUID) -> bool:
        query = select(profiles.c.id).where(profiles.c.id == channel_id)
        return self._sessions.session().scalar(query) is not None

    def insert(self, channel: Channel) -> None:
        self._sessions.session().add(channel)

    def update(self, channel: Channel, expected_version: int) -> None:
        session = self._sessions.session()
        # Claim the version before merging the channel and its optional child rows.
        statement = (
            profiles.update()
            .where(profiles.c.id == channel.id, profiles.c.version == expected_version)
            .values(version=channel.version)
            .returning(profiles.c.id)
        )
        if session.scalar(statement) is None:
            if not self.exists(channel.id):
                raise NotFound
            raise StaleVersion
        session.merge(channel)
