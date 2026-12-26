# ADR 0007 — GitHub Issues as the delivery board

**Accepted** · 2026-12-26

## Context

[The first three tickets](../planning/phases/01-brief/history.md#issue-board-handoff) were completed on GitHub while the phase files still showed them in review. A plain PR reference preserved history but required a separate closure step.

## Decision

Use native [issue statuses](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses) for active work. Follow the [ticket and PR conventions](../planning/README.md#github-issues-board). The owner reviews and merges the completing PR. Verify the closing link and issue status independently. Keep the release plan, operator acceptance evidence and phase history in the repository.

## Alternatives and consequences

A separate Project would add another status surface. Relying solely on checked-in tables would hide changes until the next commit. The offline snapshot can lag between handoffs, so reconcile it with GitHub before resuming work. A ticket merge alone cannot accept a release.

## Review

Revisit synchronization or a Project if manual updates drift repeatedly or the team needs cross-repository planning. This decision adds no automation.
