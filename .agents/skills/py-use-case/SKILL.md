---
name: py-use-case
description: Implement a Python application workflow shared by HTTP, CLI or message handlers.
---

Inject ports through the constructor. Give the public method explicit inputs. Load the relevant state, invoke entity rules, persist changes and commit through the transaction contract at the business boundary. For reads, return a domain result without committing.

Keep response codes and acknowledgment rules in the host. Avoid exposing ORM lazy loads after scope cleanup. When recording an external effect must be atomic with a change, persist an outbox entry in the same transaction.

## Verify

Exercise success, missing state and a failure before commit. Verify the same workflow can run without an HTTP request object.
