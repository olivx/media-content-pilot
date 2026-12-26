---
name: py-api
description: Implement FastAPI routes, DTOs, views, request checks, error mapping and access controls for the Studio API.
---

Keep application assembly in `infrastructure/hosts/api/main.py`. Put Lagom bindings in dependencies, settings with their integration, and exception mapping in the host's errors module. Use middleware for the operation scope. Keep concrete sessions out of route parameters.

- In `routes.py`, implement the host's `Router` ABC. In `setup(container)`, resolve the views and register paths, methods, dependencies and response models once per application.
- In `schema.py`, name wire models by purpose with a `DTO` suffix, such as `EditDraftDTO` and `DraftDTO`. Convert validated input to domain dataclasses.
- In `views.py`, type path parameters such as `channel_id: UUID`. Use FastAPI's typed parameters for simple headers. Use a dependency receiving `Request` for request-dependent checks, attached at the narrowest applicable route or router. Pass only validated values to use cases.
- Keep views stateless. Call the use case and return its data for serialization. Map business errors centrally. An invalid UUID fails before a repository lookup. Whether a draft belongs to that channel is checked by the operation and scoped query.

The trusted single-operator Studio runs on loopback. Preserve that boundary. Scope child reads and writes to the channel in the path. Test a valid draft ID belonging to a different channel and confirm no data leaks or changes. Read [authentication and grants](references/auth.md) only for protected endpoints or an exposure change.

## Verify

Exercise the mounted routes. Check malformed input before dispatch, missing records, successful DTO serialization, stale edits where applicable. Build two app instances to detect shared registrations.
