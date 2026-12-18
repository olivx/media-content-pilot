---
name: py-fixtures
description: Design reusable pytest fixtures with broad safe lifetimes and isolated mutable state.
---

Place fixtures in the nearest shared conftest.py. Scope stable resources such as a disposable engine to the suite or worker. Scope transactions, entities, environment overrides and HTTP responses to each test. Build named scenario fixtures by composing dependencies.

Use yield with reliable cleanup. Reserve autouse for cross-cutting guarantees such as intercepting outbound HTTP. Never share a mutable session across tests. Use real database connections.

## Verify

Run cases independently and in a changed order. Check cleanup when setup fails halfway and isolate parallel workers by database or schema.
