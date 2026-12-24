import warnings

from fastapi.testclient import TestClient
from sqlalchemy import Connection
from sqlalchemy.exc import SQLAlchemyError

from infrastructure.hosts.api.main import build_app


def test_app_instances_register_each_operation_once(connection: Connection) -> None:
    first = build_app(connection)
    second = build_app(connection)
    for app in (first, second):
        with warnings.catch_warnings():
            warnings.filterwarnings("error", message="Duplicate Operation ID.*")
            paths = app.openapi()["paths"]
        assert {"get", "post"} <= paths["/api/channels"].keys()
        assert "get" in paths["/api/channels/modes"]
        assert "put" in paths["/api/channels/{channel_id}"]
        assert {"get", "post"} <= paths["/api/channels/{channel_id}/drafts"].keys()
        assert "put" in paths["/api/channels/{channel_id}/drafts/{draft_id}"]
        with TestClient(app) as client:
            assert client.get("/api/channels").json() == []


def test_storage_error_returns_safe_detail(connection: Connection) -> None:
    app = build_app(connection)

    @app.get("/test-storage-error")
    def fail() -> None:
        raise SQLAlchemyError("Private database message")

    with TestClient(app) as client:
        response = client.get("/test-storage-error")
    assert response.status_code == 503
    assert response.json() == {"detail": "Storage unavailable. Check the database and retry."}
