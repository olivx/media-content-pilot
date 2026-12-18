"""Register only resources supplied by the composition root."""

from collections.abc import Mapping
from contextlib import asynccontextmanager
from typing import ClassVar, get_type_hints

from fastapi import Depends, FastAPI
from fastapi.routing import APIRoute
from lagom import Container
from security import Gate, Verifier

ACTIONS = {
    "list_items": ("GET", "", 200),
    "create": ("POST", "", 201),
    "get": ("GET", "/{revision_id:int}", 200),
    "replace": ("PUT", "/{revision_id:int}", 200),
    "update": ("PATCH", "/{revision_id:int}", 200),
    "delete": ("DELETE", "/{revision_id:int}", 204),
}


class Resource:
    path: ClassVar[str]
    permissions: ClassVar[Mapping[str, str]]


def application(
    container: Container, verifier: Verifier, *resources: type[Resource]
) -> FastAPI:
    gate = Gate(verifier)
    approved = []

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        if tuple(app.routes) != tuple(approved) or not all(
            isinstance(r, APIRoute) for r in app.routes
        ):
            raise RuntimeError("Unexpected route or mount")
        yield

    app = FastAPI(
        dependencies=[Depends(gate)],
        lifespan=lifespan,
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
        redirect_slashes=False,
    )
    for resource in resources:
        instance = container[resource]
        implemented = {key for key in ACTIONS if callable(getattr(instance, key, None))}
        if not implemented or implemented != set(instance.permissions):
            raise ValueError("Declare exactly one permission per implemented action")
        for action, (verb, suffix, status) in ACTIONS.items():
            if action not in implemented:
                continue
            method = getattr(instance, action)
            path = "/workspaces/{workspace_id:int}/" + instance.path + suffix
            gate.require(verb, path, instance.permissions[action])
            app.add_api_route(
                path,
                method,
                methods=[verb],
                status_code=status,
                response_model=None
                if status == 204
                else get_type_hints(method)["return"],
            )
            approved.append(app.routes[-1])
    return app
