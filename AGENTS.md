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

## Project skills

Use [github-delivery](.agents/skills/github-delivery/SKILL.md) for ticket intake, native GitHub issue status changes, branch splits and PRs. Track active work on [GitHub Issues](https://github.com/olivx/media-content-pilot/issues). Follow the [PR linking rules](.agents/skills/github-delivery/references/publication.md) so the completing merge closes the ticket. Use [codex-pr-review](.agents/skills/codex-pr-review/SKILL.md) to check or request a GitHub review. Use [studio-react](.agents/skills/studio-react/SKILL.md) for Studio changes. Select skills by the requested behavior. Read only the supporting references needed for that task. Examples for future integrations do not add requirements to a delivery.

## Code Review Rules

For GitHub reviews, compare the PR head with its declared base. In a stack, check the current diff against its stated scope. Leave work assigned to later PRs out of the findings. Review only, without editing files or updating the board.

Report concrete P0/P1 defects introduced by changed lines. For each finding, identify the trigger, impact and smallest safe correction. Never quote credentials, signed URLs or private content in a comment.

- **Local access and secrets.** Keep host ports for the local Studio, API and database on loopback. Internal Compose traffic is expected. Flag changes that expose them to other hosts or leak sensitive data through examples, logs, errors or client bundles. Empty placeholders and synthetic fixtures are expected.
- **Channel isolation and data loss.** Check direct reads, writes and cached results with two channels. Sharing a mode must preserve independent settings, drafts and assets. Flag stale writes that overwrite newer edits, failed saves that discard input, and migrations that break existing ownership or values.
- **Side effects and approval.** Flag retries that can duplicate a charge before reconciliation, publishing without explicit approval, and changes that overwrite unrelated approved work. Tests must use simulated spending and isolated data. Check setup and recovery instructions for commands that could target the operator's database.

## Verify and hand off

Run checks relevant to the change. For the reference lab use the [root commands](README.md). Keep the three-scene correction and catalog counts as regression cases for workflow evaluation. Add application tests for new behavior.

Update the [handoff](docs/planning/status.md) when scope, progress, blockers or next steps change. Preserve history and link evidence. Follow the [planning conventions](docs/planning/README.md). Append attempts, errors, causes, decisions and retest results to the phase history. Update its ticket table and next action, then regenerate the [phase snapshot](docs/planning/board.md) with `python -B docs/planning/board.py --write` and verify with `python -B docs/planning/board.py`. Report what was verified and what remains untested.
