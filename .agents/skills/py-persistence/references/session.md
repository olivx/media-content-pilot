# Engine and session scope

## Engine

Create the URL from typed fields with URL.create. Keep credentials out of logs. Instantiate one engine per process in the host and pass it to the session factory. Configure pre-ping, checkout timeout, recycling and overflow according to the selected driver.

For a bounded pool, budget replicas times processes times the sum of pool size and overflow. Leave database capacity for migrations and other clients. Dispose after active work finishes.

### Verify

Use a disposable instance of the target database to check connectivity, a credential containing reserved characters and connection return after failure. Never mock the engine.

## Session scope

Share a scoped_session registry through Lagom. Use an opaque ContextVar key per operation without a default. Repositories receive the registry wrapper and resolve the current session at method execution. Keep route arguments free of database objects.

Open the scope before dispatch. Roll back on failure, propagate the exception, remove the session while its key is active and restore the previous context in finally. Leave commit to the business operation. A child task inherits context and needs its own scope for independent work.

Treat [the operation scope example](../assets/scope.py) as a minimal synchronous SQLAlchemy 2 template for HTTP and messages. It assumes sequential use of each session. Adapt names and message types to the application.

### Verify

Use real connections. Verify shared identity within an operation, distinct sessions for overlapping operations, failure outside scope and rollback after a flushed change. Check cleanup after cancellation.
