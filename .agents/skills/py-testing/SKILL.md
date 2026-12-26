---
name: py-testing
description: Write or debug pytest unit tests, fixtures and integration checks for Python use cases, APIs, persistence and handlers.
---

Exercise observable behavior through a use case, mounted route or public handler. For a rejected transition assert the exception and unchanged state. Use concrete entities, readable case IDs and explicit port implementations. Intercept outbound APIs, block unexpected traffic and simulate spending.

## Fixtures

Place fixtures in the nearest shared conftest.py. Scope stable resources such as a disposable engine to the suite or worker. Scope transactions, entities, environment overrides and HTTP responses to each test. Build named scenario fixtures by composing dependencies.

Use yield with reliable cleanup. Reserve autouse for cross-cutting guarantees such as intercepting outbound HTTP. Never share a mutable session across tests.

## Database integration

Use a disposable database. Never mock engines, connections, sessions or SQL results. Bind test resources before resolving the app with Lagom. For sequential tests, bind the session factory to a connection inside an outer transaction with `create_savepoint` where supported. Roll back the outer transaction at teardown. Use independent connections for locking and concurrency. Run migrations only on isolated targets.

Test a successful commit and a failed write. Verify cleanup by running cases individually and together in a different order.
