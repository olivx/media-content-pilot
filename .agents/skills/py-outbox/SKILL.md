---
name: py-outbox
description: Persist and publish transactional outbox messages from a Python service.
---

Write the domain change and pending event in one transaction. Include a stable event ID, payload version and creation time. Claim limited batches safely across publishers. Record completion after broker confirmation and recover expired claims.

A crash between publication and marking completion can duplicate delivery. Design a deduplication contract and bounded retries for failed events.

## Verify

Exercise rollback before commit, two competing workers and a crash after publication using a real database and intercepted external effects.
