---
name: py-console
description: Add Click commands that invoke Python module use cases through Lagom with explicit operation scopes.
---

Read assets/commands.py. Keep the group in the command host and each command factory in its own module as the CLI grows. Load only CLI settings. Resolve the use case from Lagom once and pass the session scope factory to the command builder. Keep argument parsing, operator feedback and exit codes in Click. Keep transaction decisions in the business operation.

Enforce operator permissions in the host and validate resource ownership. A local CLI has no HTTP authentication context. For bulk mutations, preview by default, require an explicit execution flag and use bounded, restartable batches.

## Verify

Use Click's CliRunner for invalid input, preview, successful execution and failure. Verify each invocation has a fresh operation scope. Test persisted changes against a disposable real database.
