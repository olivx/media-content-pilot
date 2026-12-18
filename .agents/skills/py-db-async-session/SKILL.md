---
name: py-db-async-session
description: Manage SQLAlchemy AsyncSession when an async database driver is required.
---

Use create_async_engine and async_sessionmaker at startup. Open an AsyncSession per independent task in the middleware or handler. Resolve it through an operation-local provider in adapters. Await rollback on failure and close on every exit. Avoid sharing a session across gather calls.

Load required relationships before returning. Dispose the async engine during shutdown. Select this design based on the driver and workload, not the presence of async endpoints alone.

## Verify

Run overlapping tasks with separate real connections. Cancel one during a write and confirm the other remains usable and no pending row survives.
