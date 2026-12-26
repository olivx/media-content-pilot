from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Connection, Engine

from apps.libs.database.engine import create_database_engine
from apps.libs.database.settings import DatabaseSettings
from infrastructure.hosts.api.main import build_app


@pytest.fixture(scope="session")
def engine() -> Iterator[Engine]:
    settings = DatabaseSettings()
    if settings.name != "media_pilot_test":
        pytest.fail("Use make integration with an isolated test database")
    engine = create_database_engine(settings)
    try:
        yield engine
    finally:
        engine.dispose()


@pytest.fixture
def connection(engine: Engine) -> Iterator[Connection]:
    with engine.connect() as connection:
        transaction = connection.begin()
        try:
            yield connection
        finally:
            transaction.rollback()


@pytest.fixture
def client(connection: Connection) -> Iterator[TestClient]:
    with TestClient(build_app(connection)) as api:
        yield api
