from uuid import uuid4

from fastapi.testclient import TestClient

CHANNEL = dict(
    name="A",
    audience="Makers",
    language="en",
    references="reference",
)
VIDEO = dict(
    mode="short-video@1", format="Clip", video=dict(min_seconds=15, max_seconds=45, voice="calm")
)
BASE = "/api/channels"


def test_dto_validation_and_local_access(client: TestClient) -> None:
    assert client.get(BASE).status_code == 200
    for invalid in (
        {"production_profile": {**VIDEO, "video": {"min_seconds": "1", "max_seconds": 2}}},
        {"version": 1},
        {"unknown": "field"},
    ):
        assert client.post(BASE, json={**CHANNEL, **invalid}).status_code == 422
    assert client.get(BASE).json() == []
    created = client.post(BASE, json={**CHANNEL, "name": "  Travel "}).json()
    assert created["name"] == "Travel"
    assert client.put(f"{BASE}/{uuid4()}", json={**CHANNEL, "version": 1}).status_code == 404
    assert client.put(f"{BASE}/{created['id']}", json={**CHANNEL, "version": 0}).status_code == 422


def test_persist_edit_and_reject_stale_changes(client: TestClient) -> None:
    assert client.get(BASE).json() == []
    payload = {**CHANNEL, "production_profile": VIDEO}
    first = client.post(BASE, json=payload)
    assert first.status_code == 201
    a = first.json()
    b = client.post(BASE, json={**payload, "name": "B"}).json()
    path = f"{BASE}/{a['id']}"
    edit = {**CHANNEL, "version": 1}
    invalid = {**VIDEO, "video": {"min_seconds": 60, "max_seconds": 20}}
    assert client.put(path, json={**edit, "production_profile": invalid}).status_code == 422
    updated = {**VIDEO, "video": dict(min_seconds=15, max_seconds=60, voice="calm")}
    assert client.put(path, json={**edit, "production_profile": updated}).status_code == 200
    assert client.put(path, json=edit).status_code == 409
    assert client.get(BASE).json() == [{**a, "production_profile": updated, "version": 2}, b]
    modes = {m["id"]: m for m in client.get(f"{BASE}/modes").json()}
    assert modes["short-video@1"]["video"]["max_seconds"] == 45
    assert modes["short-video@1"]["workflow"] == modes["narrated-video@1"]["workflow"]


def test_change_mode_without_changing_identity_or_drafts(client: TestClient) -> None:
    identity = {**CHANNEL, "channel_type": "Shop", "preferred_platform": "Marketplace"}
    saved = client.post(BASE, json=identity).json()
    assert saved["production_profile"] is None
    path = f"{BASE}/{saved['id']}"
    draft = client.post(path + "/drafts", json={"title": "Workbook"}).json()
    document = dict(mode="illustrated-document@1", format="Book", video=None)
    for version, settings in enumerate([VIDEO, document, VIDEO, None], start=1):
        edit = {**identity, "version": version, "production_profile": settings}
        response = client.put(path, json=edit)
        assert response.status_code == 200
        assert client.get(BASE).json() == [
            {**saved, "production_profile": settings, "version": version + 1}
        ]
        assert client.get(path + "/drafts").json() == [draft]


def test_draft_ownership(client: TestClient) -> None:
    keys = [client.post(BASE, json={**CHANNEL, "name": name}).json()["id"] for name in ("A", "B")]
    first, second = [f"{BASE}/{key}/drafts" for key in keys]
    assert client.get(f"{BASE}/{uuid4()}/drafts").status_code == 404
    created = client.post(first, json={"title": "Draft"})
    assert created.status_code == 201
    suffix = "/" + created.json()["id"]
    data = dict(version=1, title="Edited", idea="A story")
    assert client.put(second + suffix, json=data).status_code == 404
    assert client.get(second).json() == []
    assert client.put(first + suffix, json=data).status_code == 200
    assert client.put(first + suffix, json=data).status_code == 409
    assert client.get(first).json() == [{**created.json(), **data, "version": 2}]
