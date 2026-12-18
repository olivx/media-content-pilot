from dataclasses import dataclass
from typing import ClassVar

from resources import Resource


@dataclass(frozen=True)
class Revision:
    id: int
    title: str


class ReadRevision:
    def __init__(self, catalog: "Catalog"):
        self._catalog = catalog

    def execute(self, workspace_id: int, revision_id: int) -> Revision:
        return self._catalog.fetch(workspace_id, revision_id)


class Catalog:
    def fetch(self, workspace_id: int, revision_id: int) -> Revision:
        raise NotImplementedError


class Revisions(Resource):
    path = "revisions"
    permissions: ClassVar[dict[str, str]] = {"get": "revision.read"}

    def __init__(self, read: ReadRevision):
        self._read = read

    def get(self, workspace_id: int, revision_id: int) -> Revision:
        return self._read.execute(workspace_id, revision_id)
