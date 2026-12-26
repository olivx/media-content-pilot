---
name: py-persistence
description: Implement SQLAlchemy repository queries, mappings, transactions, engines and sync or async sessions.
---

Keep repository implementations in the owning module. Reuse the session factory in `apps/libs/database/`. Resolve the current session inside each operation. Keep commits in the use case through its transaction port. Return domain data usable after session cleanup.

Read the reference for the task at hand.

- [Queries and atomic updates](references/queries.md) covers ownership filters, cardinality, version checks and concurrency.
- [Tables and mappings](references/mapping.md) covers metadata and imperative ORM mapping. For a database migration use [py-liquibase](../py-liquibase/SKILL.md).
- [Engine and session lifetime](references/session.md) covers pooling, scope cleanup and rollback.
- [Async sessions](references/async.md) applies when the driver and workload require asynchronous database access.

Check persistence against a disposable database with real connections.
