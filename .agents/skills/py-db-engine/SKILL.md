---
name: py-db-engine
description: Configure a SQLAlchemy engine, connection URL and pool for a Python process.
---

Create the URL from typed fields with URL.create. Keep credentials out of logs. Instantiate one engine per process in the host and pass it to the session factory. Configure pre-ping, checkout timeout, recycling and overflow according to the selected driver.

For a bounded pool, budget replicas times processes times the sum of pool size and overflow. Leave database capacity for migrations and other clients. Dispose after active work finishes.

## Verify

Use a disposable instance of the target database to check connectivity, a credential containing reserved characters and connection return after failure. Never mock the engine.
