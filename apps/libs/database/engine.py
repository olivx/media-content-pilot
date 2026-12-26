from sqlalchemy import URL, Engine, create_engine

from .settings import DatabaseSettings


def create_database_engine(settings: DatabaseSettings) -> Engine:
    database_url = URL.create(
        drivername=settings.drivename,
        username=settings.user,
        password=settings.password.get_secret_value(),
        host="127.0.0.1",
        port=settings.port,
        database=settings.name,
    )
    return create_engine(
        url=database_url, pool_pre_ping=True, pool_timeout=5, connect_args={"connect_timeout": 5}
    )
