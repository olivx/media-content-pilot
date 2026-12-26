import secrets
import sqlite3
from contextlib import closing
from typing import ClassVar

import pytest
from fastapi.testclient import TestClient
from lagom import Container
from provider import Provider, VerifiedSubject
from resources import application
from revisions import CatalogRepository, Revision, Revisions
from security import Identity, LocalKey, Verifier

CALLER = Identity("editor", frozenset({(5, "revision.read")}))


class SqlCatalogRepository(CatalogRepository):
    def __init__(self, path):
        self.path = path

    def fetch(self, workspace_id, revision_id):
        with closing(sqlite3.connect(self.path)) as db:
            row = db.execute(
                "SELECT id,title FROM revisions WHERE workspace=? AND id=?",
                (workspace_id, revision_id),
            ).fetchone()
            return Revision(*row)


@pytest.fixture
def catalog(tmp_path):
    path = tmp_path / "catalog.db"
    with closing(sqlite3.connect(path)) as db:
        db.execute("CREATE TABLE revisions (workspace INTEGER, id INTEGER, title TEXT)")
        db.execute("INSERT INTO revisions VALUES (5, 9, 'Draft')")
        db.commit()
    return SqlCatalogRepository(path)


def test_incomplete_port():
    with pytest.raises(TypeError):
        Verifier()


def external_verifier():
    subject = VerifiedSubject("issuer", "editor")
    return Provider(
        lambda token: subject if token == "verified" else None,
        lambda user: CALLER if user == subject else None,
    )


def build(provider, catalog):
    container = Container()
    container[CatalogRepository] = catalog
    return application(container, provider, Revisions)


@pytest.mark.parametrize("local", [True, False])
def test_providers(local, catalog):
    key = secrets.token_urlsafe() if local else "verified"
    auth = {"Authorization": f"Bearer {key}"}
    with TestClient(
        build(LocalKey(key, CALLER) if local else external_verifier(), catalog)
    ) as client:
        path = "/workspaces/5/revisions/9"
        assert client.get(path).status_code == 401
        assert (
            client.get(path, headers={"Authorization": "Bearer wrong"}).status_code
            == 401
        )
        assert client.get(path.replace("/5/", "/6/"), headers=auth).status_code == 403
        assert client.get(path, headers=auth).json()["id"] == 9
        assert client.get("/docs").status_code == 404


def test_policy_required():
    class Missing(Revisions):
        permissions: ClassVar[dict[str, str]] = {}

    with pytest.raises(ValueError):
        application(Container(), external_verifier(), Missing)


def test_unregistered_route(catalog):
    app = build(external_verifier(), catalog)
    app.get("/extra")(lambda: "unexpected")
    with pytest.raises(RuntimeError, match="Unexpected route"), TestClient(app):
        pass


def test_cross_workspace_grants(catalog):
    key = secrets.token_urlsafe()
    caller = Identity(
        "reader", frozenset({(5, "revision.write"), (6, "revision.read")})
    )
    with TestClient(build(LocalKey(key, caller), catalog)) as client:
        response = client.get(
            "/workspaces/5/revisions/9", headers={"Authorization": f"Bearer {key}"}
        )
        assert response.status_code == 403


def test_blank_key():
    with pytest.raises(ValueError):
        LocalKey("", CALLER)
