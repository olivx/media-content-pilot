from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from lagom import Container
from sqlalchemy import Connection, Engine

from apps.libs.database.engine import create_database_engine
from apps.libs.database.session import SessionFactory
from apps.libs.database.settings import DatabaseSettings

from .channels.routes import ChannelRouter
from .dependencies import build_container
from .errors import register_error_handlers
from .middleware import SessionMiddleware
from .ports import Router


def build_middleware(app: FastAPI, sessions: SessionFactory) -> None:
    app.add_middleware(SessionMiddleware, sessions=sessions)


def build_routes(app: FastAPI, container: Container) -> None:
    routers: tuple[Router, ...] = (ChannelRouter(app),)
    for router in routers:
        router.setup(container)


def build_app(bind: Engine | Connection) -> FastAPI:
    sessions = SessionFactory(bind)
    container = build_container(sessions)

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        try:
            yield
        finally:
            if isinstance(bind, Engine):
                bind.dispose()

    app = FastAPI(lifespan=lifespan, openapi_url=None)
    build_middleware(app, sessions)
    register_error_handlers(app)
    build_routes(app=app, container=container)

    return app


def create_app() -> FastAPI:
    return build_app(create_database_engine(DatabaseSettings()))
