---
name: py-settings
description: Configure typed Python environments with pydantic-settings and process-specific groups.
---

Group BaseSettings models by integration with distinct environment prefixes. Use SecretStr for secrets and bound ports, timeouts and pool sizes. Compose the host configuration with typed fields and default factories. Read the environment at startup. Pass only the required group into each adapter.

For example, a worker can load DB_ and QUEUE_ fields while an API loads DB_ and AUTH_ fields. Use explicit names for units such as timeout_seconds.

## Verify

Use monkeypatch to test missing required values and invalid ranges. Check that diagnostics do not expose credentials and unrelated environment variables do not prevent startup.
