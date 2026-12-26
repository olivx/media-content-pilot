---
name: py-architecture
description: Organize Python packages, module boundaries and shared code when adding or splitting a backend capability.
---

Keep one vertical slice under `apps/<module>/`. Create files only as behavior needs them.

- Keep domain records, ports, errors and use cases together under `domain/`.
- Group concrete adapters by technology. Keep SQL schema, mapper and repositories in `adapters/sql/` and migrations in the owning module.
- Put entry points in `infrastructure/hosts/`. Keep API imports out of workers and framework imports out of business code. Share engine and session infrastructure under `apps/libs/database/` and the transaction contract under `apps/libs/`.
- Promote code to a library when real consumers share the same policy. Choose concrete names and separate responsibilities that change independently. Capture observable behavior before moving existing code.

Call a stable public operation directly for simple local coordination. Keep another module's ORM, sessions and private tables inaccessible. For replaceable dependencies use a caller-owned port and a [local bridge](assets/boundary.py). Check import direction and exercise the public contract.

When extracting a service, move its migrations with it. Test the local and intercepted remote implementations against the same contract, including identity, deadlines, idempotency and failure semantics. Keep transactions local.
