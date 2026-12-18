---
name: py-liquibase
description: Create and validate incremental Liquibase database migrations.
---

Identify the effective changelog and inclusion order. Add a uniquely identified changeset, preserving applied history. Use a single inclusion mechanism. Keep environment-only seed data separate. For incompatible changes, expand first, backfill in bounded batches, migrate callers and contract later.

Estimate locks, index build cost and data loss on reversal. Provide a recovery plan. Keep ORM metadata aligned with the actual database.

## Verify

Run validation, clean creation, upgrade with existing rows and a second update on a disposable target engine. Check that the second update has no pending changes.
