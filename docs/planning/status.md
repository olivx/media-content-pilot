# Current handoff

**State** — [MP-077, MP-078 and MP-053](phases/01-brief/history.md#issue-board-handoff) are complete. Use [GitHub Issues](https://github.com/olivx/media-content-pilot/issues) for active tickets and the [phase snapshot](board.md) for release progress.

**Next action** — When starting the next delivery, check for an existing [MP-058](phases/01-brief/plan.md#mp-058) issue and follow the [board procedure](README.md#github-issues-board). Production spending controls remain in backlog.

**Working agreement** — The owner confirmed hybrid assets and delegated remaining MVP defaults. Proceed on reversible product choices, record the reasoning and revisit based on evidence. Keep approvals for real spend and publishing separate. Provider selection and actual weekly capacity remain open.

## What is available

- [Product direction](../product/README.md), [channel settings and asset history](../product/art-direction.md) and [domain vocabulary](../product/domains.md).
- [System architecture](../architecture/README.md), [accepted decisions](../decisions/README.md) and [engineering guide](../engineering/README.md).
- [Python lab](../architecture/06-examples/README.md) and sample recipes. The channel API, studio, mode catalog and two migrations are on main. Workflow execution remains future work.

## History

### 2026-12-17 — Product and architecture

The creator needs selective revisions, visible costs and reusable channel assets. The [decision register](../decisions/README.md) records the local modular architecture, independent API and studio, persistence and workflow evaluation strategy.

### Reference checks

On 2026-12-17 and 2026-12-18 the three [local tests](../architecture/06-examples/README.md) passed. During MP-008 the planner failed with `ModuleNotFoundError: No module named 'yaml'` in the default environment. Making a cached PyYAML installation available to the command restored the expected 24 video and 11 catalog tasks. These checks validate the examples only. No runtime was selected.

### 2026-12-18 — Delivery scope

- The initial 17-phase technical plan put infrastructure ahead of the first useful production. Its 52 ticket IDs remain reserved. The four-delivery revision introduced MP-053 through MP-068 and grouped the work by creator outcomes.
- The creator chose automatic batches with explicit reviews. A supplied idea can bypass topic comparison. A three-scene preview tests quality and cost before a full batch. Manual upload keeps account integration outside the MVP.
- The creator approved one editable AI proposal for visual direction, per-channel libraries, hybrid sourcing and usage history. The [cost review](visual-costs.md) records provider candidates. No paid trials or vendor commitments were made.
- The [nine-phase roadmap](roadmap.md) retains MP-053 through MP-068 and adds MP-069 through MP-076. MP-058 precedes paid assistance. The MVP forecast grew from 80–140 to 100–180 hours to cover assisted setup and budget controls (8–18 hours), hybrid assets and layered previews (8–16) and reuse tracking and selective repairs (4–6).

### 2026-12-18 — MP-053 implementation review

The initial screen now covers independent channel profiles and draft productions. No external model or paid operation is involved. See the [phase history](phases/01-brief/history.md) for what passed, the offline preview boundary and remaining verification.

### 2026-12-19 — Documentation scope

Consolidated superseded plans and workflow research. Channel preferences are operator inputs. The export demonstration checks two configured duration ranges. The nine phases, 24 tickets and release estimates remain unchanged.

### 2026-12-19 — MP-053 review pass

Revised the backend and Studio after the first code review. Dependency installation, database migrations, API integration and a connected browser run succeeded. See [test evidence](phases/01-brief/history.md#connected-review). Owner review remains open.

### 2026-12-22 — MP-053 API review

The current API fails during import. A proposed correction was tested separately to preserve the owner's edits. See [review findings](phases/01-brief/history.md#api-review). The ticket remains in review.

### 2026-12-22 — MP-053 API corrections

Applied the reviewed fixes and introduced the router interface in the API host. All 18 tests passed in the working tree. See [verification evidence](phases/01-brief/history.md#api-corrections).

### 2026-12-22 — MP-053 production modes

Channel identity and drafts can be saved independently of media type. The [mode catalog](../../apps/workflows/modes.yaml) supplies planning defaults and versioned workflow references. One channel can select one current mode. See [verification evidence](phases/01-brief/history.md#reusable-production-modes). Product links and workflow execution remain future work.

### 2026-12-24 — Public review preparation

Prepared a [ticket template](../../.github/ISSUE_TEMPLATE/ticket.md) and [issue conventions](README.md#github-issues). The phase table links to a ticket search pending a confirmed issue number. The local board remains a generated index. See the [review evidence](phases/01-brief/history.md#public-review).

### 2026-12-24 — Authenticated repository check

GitHub CLI access is confirmed. No existing MP-053 issue was found. See the [public review record](phases/01-brief/history.md#public-review). The initial push and commit author privacy review remain separate from issue tracking.

### 2026-12-24 — MP-053 issue linked

[GitHub issue #1](https://github.com/olivx/media-content-pilot/issues/1) is open for [MP-053](phases/01-brief/plan.md#mp-053). The owner review is pending. See the [publication record](phases/01-brief/history.md#public-review).

### 2026-12-24 — Separate setup, documentation and application review

Split the 108 pending paths into [three reviews](phases/01-brief/history.md#review-branches). MP-077 and MP-078 account for work already included in MP-053. The board now tracks 26 tickets across the same nine phases. Release scope and estimates are unchanged.

### 2026-12-24 — Pull request review

Review [local infrastructure](https://github.com/olivx/media-content-pilot/issues/2), [documentation](https://github.com/olivx/media-content-pilot/issues/3) and [application behavior](https://github.com/olivx/media-content-pilot/issues/1) in that order. The [branch table](phases/01-brief/history.md#review-branches) identifies each comparison base. Manual acceptance and merge remain with the owner.

### 2026-12-26 — Issue board handoff

[ADR 0007](../decisions/0007-issue-board.md) records the move to native issue statuses. [Closure evidence and next action](phases/01-brief/history.md#issue-board-handoff) supersede the earlier branch review instructions.
