---
name: py-di
description: Configure Lagom dependency injection and object lifetimes in Python hosts.
---

Build a Container at the composition root. Bind each domain port to an adapter. Let Lagom resolve typed constructors for use cases and endpoints. Share process configuration, engine and contextual session factory. Resolve the concrete session only inside a running operation.

Pass the real engine or test connection to the container builder before registration. Bind each dependency once. Keep container lookups in the host and constructor injection in application code.

## Verify

Resolve the endpoint before the first request. Run two operations through it and verify that only process resources are shared.

## Example

The host supplies a concrete implementation of the publishing port. Resolve the operation at startup and inject its bound method into an endpoint.

```python
from typing import Protocol

from lagom import Container


class RevisionWriter(Protocol):
    def publish(self, workspace_id: int, revision_id: int) -> None: ...


class PublishRevision:
    def __init__(self, writer: RevisionWriter) -> None:
        self._writer = writer

    def execute(self, workspace_id: int, revision_id: int) -> None:
        self._writer.publish(workspace_id, revision_id)


def compose(writer: RevisionWriter) -> PublishRevision:
    services = Container()
    services[RevisionWriter] = writer
    return services[PublishRevision]
```
