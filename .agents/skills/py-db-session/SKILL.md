---
name: py-db-session
description: Manage synchronous SQLAlchemy session lifetimes in ASGI middleware and base message handlers.
---

Share a scoped_session registry through Lagom. Use an opaque ContextVar key per operation without a default. Repositories receive the registry wrapper and resolve the current session at method execution. Keep route arguments free of database objects.

Open the scope before dispatch. Roll back on failure, propagate the exception, remove the session while its key is active and restore the previous context in finally. Leave commit to the business operation. A child task inherits context and needs its own scope for independent work.

Use assets/scope.py as a minimal synchronous SQLAlchemy 2 template for HTTP and messages. It assumes sequential use of each session. Adapt names and message types to the application.

## Verify

Use real connections. Verify shared identity within an operation, distinct sessions for overlapping operations, failure outside scope and rollback after a flushed change. Check cleanup after cancellation.
