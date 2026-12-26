# 01 — Start a production

[Status](status.md) · [Entry template](../../README.md#history-entry)

## 2026-12-18 — Scope baseline

MVP delivery scope. See the [planning history](../../status.md#history) for the change in scope. MP-058 moved ahead of paid suggestions. MP-069 covers the editable visual brief. No implementation evidence yet.

## MP-053 review

### 2026-12-18 — Channel profile and production draft

- Expected an operator to save, edit and reopen two independent channel profiles and their drafts, reject inverted durations and retain edits after a failed save.
- Added the first local studio, channel use cases, version-checked writes, database migration and setup commands. Drafts belong to the channels module for this slice. Budget, approved production snapshots and media generation remain separate work.
- Seven unit tests passed using cached packages with Python 3.12. Ruff and the scoped mypy check passed on available dependencies. Compose configuration validation passed. Both reference examples retained their expected results.
- The sandbox could not resolve the Python or JavaScript registries. Docker socket access was denied. Full installation, dependency locks, API startup, Liquibase execution and PostgreSQL integration tests remain unverified.
- A local Firefox preview exercised the React screen with browser-local sample storage and cached MUI dependencies. Creation, editing, reload, two-channel separation, invalid duration, simulated save failure and mobile width checks passed. This preview bypassed the real query client and API. It cannot prove PostgreSQL persistence.
- Next run the [connected verification commands](../../../../README.md) on a host with registry and Docker access. Keep MP-053 in review pending those checks and owner review.

## Connected review

### 2026-12-19 — MP-053 — First review changes

- Reproduced `Cannot find module 'react/jsx-runtime'` before dependency installation. The Studio had no local dependencies. Registry access allowed uv and pnpm to install dependencies and generate both lockfiles. Node then resolved the module. The TypeScript check and production build passed.
- Separated data, validation, use cases, repository interfaces, SQL adapters, shared session scope and API delivery. Split the Studio into feature queries, API methods, forms, shared controls and theme. Removed the local proxy key. Both development servers remain bound to loopback.
- The existing root environment file contains entries rejected by the dotenv parser. Kept it untouched. Tested the copy-once setup in a temporary directory and confirmed that a second run preserved existing values.
- The sandbox initially blocked the Docker socket and package registries. With access granted, `make setup check unit integration` passed. Ruff, mypy, TypeScript, Prettier and board checks passed. Ten unit tests and five integration tests passed with PostgreSQL 16. Liquibase applied one changeset and found no pending changes on the second run.
- Playwright could not install its default Chromium headless shell on Ubuntu 20.04. Used `PLAYWRIGHT_CHANNEL=chrome make e2e` with installed Chrome, Vite, FastAPI and a separate disposable database. One browser test passed, covering two channels, an inverted range, edits preserved after an intercepted 503, draft updates and a reload at mobile width. Removed the test database after the run.
- The ticket remains in review. No implementation commit or change to shared coding standards was made.

## API review

### 2026-12-22 — MP-053 — Router, middleware and error handling

- In the working tree, ten unit tests, TypeScript and Prettier passed. Ruff flagged six lint issues and eight files for formatting. Strict mypy reported 16 errors. Importing the API and collecting integration tests failed with `ImportError: cannot import name 'channel_router'`.
- A separate copy reproduced the missing method receiver after removing the stale import. The shared router accumulated registrations across application instances. The middleware and repositories used separate session factories, causing a lookup failure. All four error constructors read an unset status code. FastAPI also rejected the message keyword.
- Tested a proposed change in the isolated copy. Build one router per application, include it once, inject the same session factory into middleware and repositories, and return HTTP error responses with a detail field.
- The first integration permission check timed out before execution. The retry passed all seven PostgreSQL integration tests, including two new cases for independent applications and a sanitized 503. Ten unit tests, Ruff, mypy and one connected Chrome journey also passed in the copy.
- The working tree still contains the reviewed implementation. Review the proposed corrections and repeat verification there before accepting MP-053.

## API corrections

### 2026-12-22 — MP-053 — Applied fixes and router contract

- Applied the reviewed corrections in the working tree. Each application registers its channel and draft routes once. Middleware and repositories share the same session factory. The error handlers return the expected HTTP status and detail.
- Added the Router interface (`infrastructure/hosts/api/ports.py`) to the API host. ChannelRouter implements `setup(container)`. A direct check confirmed that Python rejects subclasses missing this method.
- The regression tests (`tests/integration/test_api_registration.py`) check the six expected channel and draft operations across two applications and verify that a 503 omits the underlying database message.
- Reran `make check unit integration` after adding the interface. Quality checks, ten unit tests and seven integration tests passed. Liquibase applied one changeset and found no pending changes on the second run. The connected Chrome test passed against a separate disposable PostgreSQL database.
- Owner acceptance is pending. The implementation remains uncommitted.

## Reusable production modes

### 2026-12-22 — MP-053 — Channel identity and production preferences

- The previous form required video format and whole minutes to save any channel. A document had no meaningful duration and short clips could fall below the minimum. The owner chose reusable modes that refer to workflows. See [ADR 0006](../../../decisions/0006-production-modes.md).
- Keep the first screen focused on drafts and one optional default per channel. A document exercises the untimed path. The release demonstration still targets narrated video. Multiple simultaneous profiles, product links, runtime evaluation and publication remain outside this ticket. The original 8–14 h estimate is retained for comparison. Actual time is unmeasured.
- The initial strict type check reported `Unpacked dict entry 0 has incompatible type "Collection[str]"` when expanding a mixed test dictionary. Replaced that expansion with explicit video settings. Strict mypy then passed.
- Validated Liquibase on disposable PostgreSQL 16. Applied only changeset 001 with `update-count --count=1`, inserted a channel at version 3 with an 8–12 minute range and a draft at version 5, then ran `update` twice. The joined records retained their relationship, versions, format, voice and reference. The new profile used `narrated-video@1` with 480–720 seconds. The second update had no pending changes. The development database was untouched.
- The API tests (`tests/integration/test_channels.py`) cover mode changes, strict validation, stale writes and independent defaults. The Chrome journey (`web/studio/tests/channels.spec.ts`) covers no mode, document and video settings, recovery from a failed save, a mobile reload and draft retention after clearing the mode.
- Final checks passed in the working tree. `make check unit integration` verified formatting, lint, typing, board consistency, 16 unit tests and eight integration tests with a clean installation and a second migration pass. The Studio production build and one connected Chrome journey passed. The three reference tests passed and the example planner reported 24 video tasks and 11 catalog tasks. Those counts cover the reference lab only.
- Owner review remains open. No workflow execution, paid operation, product linking or publishing was attempted. Keep MP-053 uncommitted pending acceptance.

## Public review

### 2026-12-24 — MP-053 — Review scope and publication checks

- The initial working tree contained 104 paths, including 14 empty package markers. The two dependency locks account for 2,444 lines. Keep both for reproducibility and mark them as generated for review.
- Separate repository hygiene and issue conventions from product decisions, implementation and the final handoff. Use the [ticket ID](plan.md#mp-053) to connect the work. No remote issue number has been confirmed.
- The first remote check failed during DNS resolution. The first permission check timed out. A read-only retry returned no branch references. Check the remote again before publication.
- Checked local credential exclusions and the blank password in the example environment. Extended ignore rules for local credentials, database exports and operator files. The author metadata of existing commits needs privacy review before any public push. Changing future commit settings alone leaves previous metadata intact.
- The initial offline scanner invocation could not lock the read-only uv cache. Retried with cache access and inspected the high-entropy matches in the Studio dependency lock. They correspond to package integrity checksums. This check covers repository contents and reachable history, without external credential verification.
- The public repository reported `main` as its default branch, Issues enabled and no existing issues. The local base is `master`. Confirm how the initial base will be published before opening a feature pull request. The GitHub CLI was installed during review and reported no authenticated host.
- Prepared eleven local review groups. Applying them sequentially to a temporary copy of the base reproduced all 212 candidate files byte for byte. The offline preview passed Chrome checks for path filtering, diff expansion and the prefilled issue form. No public issue, remote branch or push was created.

### 2026-12-24 — MP-053 — Authenticated repository check

- The first GitHub CLI check failed at DNS lookup in the restricted environment. A network-enabled retry confirmed the active account and repository access. Issues are enabled. No open or closed ticket matched MP-053 at the time of the check.
- Reviewed the issue draft, its five acceptance checks and its local file references. The remote repository has no commits yet. Keep the draft's references as paths until the corresponding documents are available on GitHub. The ticket remains in review.

### 2026-12-24 — MP-053 — Issue published

- Checked open and closed issues for MP-053 before publishing the approved draft. Opened [GitHub issue #1](https://github.com/olivx/media-content-pilot/issues/1) and verified the saved title, scope, five acceptance checks and open state.
- Linked the issue from the plan, phase status and handoff. Use `Refs #1` in related commit bodies. The implementation remains uncommitted and in review. Add direct links back to the plan and evidence when the files are available on GitHub.

## Review branches

### 2026-12-24 — MP-077, MP-078 and MP-053

The owner requested smaller reviews after the first application change reached 108 files. The two supporting tickets split the existing estimate. No delivery was displaced. Compare each branch with the preceding base to isolate its changes.

| Ticket | Review branch | Base | Scope |
|---|---|---|---|
| MP-077 | `chore/mp-077-local-infrastructure` | `main` | 17 files for local setup, migrations, dependencies and configuration |
| MP-078 | `docs/mp-078-studio-quickstart` | `chore/mp-077-local-infrastructure` | 16 Markdown files including the README and issue template |
| MP-053 | `feature/mp-053-channel-drafts` | `docs/mp-078-studio-quickstart` | 75 application and test files pending owner review |

- Preserved the original working files before separating the changes. Kept both migration files with the Liquibase changelog so the setup can run independently. The API host under `infrastructure/hosts` belongs to the application.
- The first isolated check failed with `command not found: cp` because the shell loop changed the zsh path variable. Renamed the loop variable and repeated the check in a clean directory with only the 17 setup files. Compose validation passed. PostgreSQL started, Liquibase validated and applied both changesets, and a second update applied zero. Removed the disposable database.
- All 16 unit tests passed. The application remains under review. Keep the first push separate until the author metadata of the seven earlier commits has been reviewed.

### 2026-12-24 — Preparing the three pull requests

- The first permission check for repository access timed out. The retry confirmed that the public repository had no branches, used `main` as its default name and had only [issue #1](https://github.com/olivx/media-content-pilot/issues/1). Opened [MP-077](https://github.com/olivx/media-content-pilot/issues/2) and [MP-078](https://github.com/olivx/media-content-pilot/issues/3) for the supporting reviews.
- Kept a private backup before preparing the initial public history. Renamed the local base to `main` and used the GitHub noreply address for both author and committer. Verified identical file trees and timestamps across all nine original commits before updating issue references in the planning documents.
- Repeated `make check unit integration` and the connected Chrome journey on disposable databases. Quality checks, 16 unit tests, eight integration tests and the browser test passed. The reference lab retained three passing checks, 24 video tasks and 11 catalog tasks.
- The owner requested separate pull requests and will handle review and merge. Review MP-077 first, then MP-078, then MP-053. Check the base and file list of each remaining pull request after each merge.

### Issue board handoff

2026-12-26 · MP-077, MP-078 and MP-053

- The local phase table still showed three reviews. Verified that [PR #4](https://github.com/olivx/media-content-pilot/pull/4), [PR #5](https://github.com/olivx/media-content-pilot/pull/5) and [PR #6](https://github.com/olivx/media-content-pilot/pull/6) reached main. [Issue #2](https://github.com/olivx/media-content-pilot/issues/2), [issue #3](https://github.com/olivx/media-content-pilot/issues/3) and [issue #1](https://github.com/olivx/media-content-pilot/issues/1) were all closed as completed. Retained the existing acceptance evidence.
- Adopted [GitHub Issues for active work](../../../decisions/0007-issue-board.md). On [PR #9](https://github.com/olivx/media-content-pilot/pull/9), replacing a plain reference with a closing keyword registered [issue #8](https://github.com/olivx/media-content-pilot/issues/8) for closure. Its status stayed in Backlog. Updated the open issue to In review and confirmed it by reading the status again.
- Reconciled the snapshot with three completed tickets. The phase demonstration remains pending. MP-058 is next in the plan.
