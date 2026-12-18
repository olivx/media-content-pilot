---
name: py-integration-tests
description: Test Python persistence, mounted APIs and handlers with real disposable databases.
---

Use a real engine and schema. For sequential tests, open an outer transaction per test and bind the application session factory to its connection with create_savepoint where supported. Roll back the outer transaction during teardown. Run migrations, locking and concurrent transactions against an isolated target database with separate connections.

Resolve the application through Lagom after binding test resources. Intercept all outbound APIs. Never mock database infrastructure.

## Verify

Test a successful commit and a failed write, then demonstrate the next test starts clean. Verify behavior through the mounted route or public handler.
