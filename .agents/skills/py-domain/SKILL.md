---
name: py-domain
description: Implement Python domain entities, use cases, business validation, repository interfaces and other ports.
---

Place the following files together under `apps/<module>/domain/`. Keep `entities.py` limited to data-only dataclasses. Put exceptions in `errors.py`. Keep validation, normalization, state transitions and side effects out of constructors and `__post_init__`.

Define narrow contracts in `ports.py` using `ABC` and `@abstractmethod`. Adapters and test doubles explicitly inherit their port. Use the `Repository` suffix for persistence contracts and implementations, including test doubles. For example, pair `DraftRepository` with `SqlDraftRepository` or `InMemoryDraftRepository`. Specify absence, conflict and dependency failure separately. Use domain types at the boundary.

Inject dependencies through constructors. In `use_cases/`, load the relevant state, apply business checks before mutation and persist the change. Extract shared rules into `use_cases/validation.py`.

For writes, inject a separate `Transaction` port alongside the repository. Reuse `apps/libs/transaction.py` or define the minimal abstract contract if missing. The repository stages changes. The use case calls `transaction.commit()` once after successful writes. Verify one commit on success and none on reads, rejection or save failure. Keep transport status codes, sessions and ORM lazy loads out of results.

Verify acceptance, rejection without partial changes, missing state and repeated calls. Check that incomplete implementations cannot be instantiated and type-check method signatures separately.
