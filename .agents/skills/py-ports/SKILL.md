---
name: py-ports
description: Design narrow Python contracts for repositories and external capabilities.
---

Define the smallest ABC or Protocol consumed by the use case. Use domain types, explicit absence semantics and named parameters. Express capabilities such as find_revision or reserve_slot. Keep SQL statements, HTTP responses and session objects inside adapters.

Document ownership of writes and the distinction between missing data, business conflict and an unavailable dependency.

## Verify

Read the interface from the caller's perspective. Changing the transport should leave the method signature and domain tests intact.
