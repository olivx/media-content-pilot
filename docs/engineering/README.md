# Engineering guide

## Proposed repository layout

Keep shared project configuration and the local Compose file at the repository root. Create directories as features need them.

```text
apps/
  <domain>/             domain, use cases, ports, adapters and migrations
  libs/                 code shared by actual consumers
  workflows/            workflow integration and definitions
bots/                   isolated capabilities when needed
web/studio/             React application organized by feature
tools/                  local tool settings, wrappers and extensions
infrastructure/
  hosts/                API, command and future worker entry points
  server/               future provisioning
  database/             Liquibase root changelog and configuration
tests/                  unit and integration suites
docs/                   product, architecture, decisions, engineering and planning
```

Keep domain-specific implementations close to their owners. Avoid a package per folder and speculative shared libraries. Prefer versioned dependencies or images over copying external tools into the repository.

## Backend lifecycle

Use uv for the shared Python environment. FastAPI handles HTTP. Lagom resolves constructor dependencies at the host composition root. Each process loads only the Pydantic Settings groups it needs. Validate ranges and time units, redact secrets and publish only safe sample values. Never place real credentials in examples.

Initialize mappings and shared engine resources once per process. Resolve a session inside each operation. Use short transactions and release resources on shutdown or partial startup failure. Select SQLAlchemy sync or async paths according to workload. Avoid duplicating both paths by default.

Each domain owns its PostgreSQL schema and Liquibase changes. Prefer SQL changesets and YAML changelogs with one inclusion path. Keep applied history immutable, isolate development seeds and plan recovery for destructive changes. Check ORM mappings against the migrated schema.

## Studio

Use React, TypeScript, TanStack Query and MUI. Start with free components and a shared theme. Vite and pnpm are the initial tooling choices. Organize by user feature and isolate API access. Build working administrative screens as each slice lands. Add comparison views, graph inspection and timelines when supported by real data.

## Quality and verification

| Area | Practice |
|---|---|
| Python | Ruff formatting and lint checks, mypy and pytest. Use typed boundaries and test observable outcomes. |
| External services | Intercept outbound calls. Unexpected requests should fail tests. Use deterministic fixtures for provider responses. |
| Persistence | Use real disposable PostgreSQL databases. Check failed writes, rollback and isolation. Use independent connections for concurrency. |
| Migrations | Validate clean creation, upgrade with existing rows and a second update with no pending changes. |
| Frontend | Strict TypeScript, ESLint, Prettier, Vitest and Playwright as the studio takes shape. |
| Developer commands | Expose read-only checks and explicit fixes through Make. Keep unit and integration runs separate and propagate failure codes. |

Apply the relevant project skills in [.agents/skills](../../.agents/skills) when implementing these conventions. The [root README](../../README.md) lists commands that work today. Add setup, migration, run and test instructions alongside each implemented capability.
