from uuid import uuid4

import pytest
from sqlalchemy import Connection, select

from apps.channels.adapters.sql.schema import profiles
from apps.libs.database.session import SessionFactory


def test_operation_session_lifetime(connection: Connection) -> None:
    sessions = SessionFactory(connection)
    with pytest.raises(LookupError):
        sessions.session()
    with sessions.operation():
        first = sessions.session()
        assert sessions.session() is first
        with sessions.operation():
            assert sessions.session() is not first
        assert sessions.session() is first
    with pytest.raises(LookupError):
        sessions.session()


def test_failed_operation_rolls_back(connection: Connection) -> None:
    sessions = SessionFactory(connection)
    with pytest.raises(RuntimeError, match="cancelled"), sessions.operation():
        sessions.session().execute(
            profiles.insert().values(
                id=uuid4(),
                name="Travel",
                audience="Hikers",
                language="en",
                references="",
                version=1,
            )
        )
        raise RuntimeError("cancelled")
    with sessions.operation():
        assert sessions.session().scalar(select(profiles.c.id)) is None
