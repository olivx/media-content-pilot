# Media Pilot

Work in Portuguese with the owner and write repository content in English. During interviews ask one question at a time. Preserve user-facing creative material in its intended language.

## Start a session

1. Read the [product roadmap](docs/planning/roadmap.md), [handoff](docs/planning/status.md), [product vision](docs/product/README.md) and [architecture](docs/architecture/README.md).
2. Check the [decision register](docs/decisions/README.md), the relevant domain documents and any linked active specification, plan and status. Inspect actual files before scaffolding or reporting progress.
3. Use the examples and YAML files under docs only for verification. Keep application code outside docs. Only scaffold components required for the current work.

## Build incrementally

- Plan around operator outcomes. Keep the archived technical inventory out of active scope. Link a time-limited spike to a delivery only when a decision blocks it. Track bugs, improvements and forecast changes in the relevant phase.
- Use a modular monolith and vertical slices. Keep business rules independent of frameworks. Prefer constructor injection and ports for replaceable integrations. Public module calls are fine when simpler. Keep Lagom wiring in hosts.
- Use Python with uv, FastAPI and SQLAlchemy. Choose sync or async per workload. Use PostgreSQL schemas by domain and Liquibase for migrations. Build the studio with React, TypeScript, TanStack Query and MUI.
- Follow [engineering conventions](docs/engineering/README.md) and relevant project skills. Record durable changes with an ADR. Distinguish accepted choices, candidates and implementation evidence.
- Keep workflow coordination independent of video rules. Evaluate existing orchestration tools before building infrastructure. Keep channel identities, editorial briefs and episode ideas in operator data. Document configurable behavior and use synthetic examples for tests.
- Version inputs, outputs and workflow definitions. Track attempts, artifacts, reviews, provider operations and costs. Separate process success, quality and human approval. Reconcile uncertain paid operations before resubmitting.
- Use local fixtures and simulated spending for development checks. Intercept external APIs in tests. Never commit secrets, signed URLs or private media.

## Verify and hand off

Run checks relevant to the change. For the reference lab use the [root commands](README.md). Keep the three-scene correction and catalog counts as regression cases for workflow evaluation. Add application tests for new behavior.

Update the [handoff](docs/planning/status.md) when scope, progress, blockers or next steps change. Preserve history and link evidence. Follow the [planning conventions](docs/planning/README.md). Append attempts, errors, causes, decisions and retest results to the phase history. Update its ticket table and next action, then regenerate the [board](docs/planning/board.md) with `python -B docs/planning/board.py --write` and verify with `python -B docs/planning/board.py`. Report what was verified and what remains untested.
