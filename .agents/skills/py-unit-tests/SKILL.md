---
name: py-unit-tests
description: Write focused pytest unit tests for Python business rules and external adapters.
---

Test observable outcomes with concrete entities. For a rejected transition check both the exception and unchanged state. Parameterize related boundary cases with readable IDs. Keep setup in small fixtures.

Intercept all external APIs at the network boundary. If behavior requires SQL, move it to a real database integration test. Never mock the engine, session, connection or query results.

## Verify

Run each test alone and in the suite. Ensure unexpected network requests fail immediately and assertions survive an internal refactor.
