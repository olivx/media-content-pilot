# Host settings

Group BaseSettings models by integration with distinct environment prefixes. Use SecretStr for secrets and bound ports, timeouts and pool sizes. Compose the host configuration with typed fields and default factories. Read the environment at startup. Pass only the required group into each adapter.

Use the project setup target when available. For the Studio copy `.env.example` to `.env.local` only if absent. Preserve existing files and keep secrets out of examples. Avoid Python scripts that rewrite operator settings. Require only fields consumed by enabled integrations. Use explicit names for units such as timeout_seconds.

## Verify

Use monkeypatch to test missing required values and invalid ranges. Check that diagnostics do not expose credentials and unrelated environment variables do not prevent startup.
