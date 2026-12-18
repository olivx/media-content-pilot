---
name: py-db-transaction
description: Define atomic write boundaries, commits and rollback for Python use cases.
---

Let the use case decide when a business operation is complete through a port. All participating repositories resolve the same contextual session. Flush when generated values are needed. Commit once after all atomic writes. On failure roll back pending work and propagate the error.

Use a database constraint, optimistic version or lock for competing changes according to the invariant. A read followed by a write alone cannot guarantee exclusivity.

## Verify

Force failure between writes after flush and inspect committed state in a separate connection. Exercise concurrency using independent real connections.
