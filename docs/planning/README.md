# Planning and session continuity

The [MVP agreement](mvp.md) describes acceptance. The [product roadmap](roadmap.md) defines release outcomes, priority and forecast assumptions. Use [GitHub Issues](https://github.com/olivx/media-content-pilot/issues) for current work and the [phase snapshot](board.md) for release coverage. The [handoff](status.md) identifies where to resume. Review the business outcome before proposing any implementation.

## Intake and priorities

Start with the release demonstration. Add a ticket only when its contribution to that outcome can be explained. Keep implementation details in the ticket plan or a linked decision record. MP-001 through MP-052 remain reserved for the [retired technical plan](status.md#history). Active IDs start at MP-053. Use the next unused ID across all phases.

| Type | Minimum information | Completion evidence |
|---|---|---|
| Feature | Operator action, value and boundaries | Demonstrated outcome and acceptance check |
| Bug | Expected and observed behavior, impact and reproduction | Regression check and retest of the affected journey |
| Improvement | Observed friction, baseline and expected benefit | Before and after comparison |
| Spike | Question blocking a named ticket, alternatives and time limit | Evidence, decision or remaining uncertainty and next action |

Use **P0** for loss, unintended charges, release safety and other critical blockers, **P1** for required scope of the current delivery and **P2** for optional improvements. The initial tickets are features required within their respective releases. Later releases remain in backlog. A spike can finish without shipping a feature.

For new work, add the ID to the appropriate phase files below. Prefix the work label with the type and priority when different from a normal release feature. Record discovery date, affected ticket, impact, estimate and any displaced work in history. If priorities change, preserve the previous plan and explain the difference. Check prerequisites before promoting a ticket. At each review record actual effort, manual production time, waiting time and revised forecast.

## GitHub Issues board

Use one [issue](https://github.com/olivx/media-content-pilot/issues) per active ticket. Search open and closed issues before creating one. Use the [ticket template](../../.github/ISSUE_TEMPLATE/ticket.md). Prefix planned work with its existing ID, such as `[MP-053]`. Link the issue to its phase plan and add its URL to the phase status row. Track standalone repository maintenance by issue number without assigning a product phase.

Use native issue statuses for daily work. Map local Ready to Todo. Keep the last open GitHub status for a blocked ticket and record the blocker and recovery condition. Keep the local Blocked marker visible in the phase snapshot. Follow the [status procedure](../../.agents/skills/github-delivery/references/issues.md) when opening a ticket, starting work, requesting review or reconciling a merge.

Include the MP ID in planned commit subjects. Commit bodies and partial PRs use `Refs #N`. The PR delivering the completed ticket to the default branch uses `Closes #N` for features and maintenance or `Fixes #N` for bugs in its description. Use the GitHub issue number, including when it differs from the MP ID. [Check closing links](../../.agents/skills/github-delivery/references/publication.md) before the owner merges. Verify Done afterward. A closed duplicate or declined issue is not evidence of delivery.

Use issue discussion for review. Record decisions, failures, retests and evidence in the phase history. Keep sensitive data and raw logs out of public artifacts. The [phase snapshot](board.md) is generated offline at handoff. It includes planned work without active issues. See [ADR 0007](../decisions/0007-issue-board.md).

## Where to write

Each phase owns four files. Tickets have stable IDs across all phases. Keep a ticket's scope small enough to verify independently.

- **spec.md** defines the outcome, prerequisites, exclusions, demonstration and acceptance check for each ticket.
- **plan.md** describes the work under a heading for each ticket. Before changing scope, record the previous approach and reason in history.
- **status.md** records the latest verified phase snapshot, next action and phase review. Record the precise blocker or link evidence from the last column. Update the next action after each change.
- **history.md** preserves dated attempts, including unsuccessful ones. Append corrections instead of rewriting previous observations. Link cross-phase decisions to the [ADR register](../decisions/README.md).

Keep IDs unique when splitting or adding work. Add the same ID in the same order across the three ticket lists. Keep past IDs and evidence when work moves. Reopen a ticket if its acceptance check regresses.

## Status rules

| State | Meaning |
|---|---|
| Backlog | Planned, waiting for priority or prerequisites |
| Ready | Dependencies met and the next action is clear |
| In progress | Work underway with a recorded starting point |
| Blocked | Cannot proceed. Name the blocker, attempted recovery and unblocking condition. |
| In review | Awaiting verification or operator evaluation |
| Done | Acceptance observed, relevant regression checks passed and evidence linked |

The phase snapshot prioritizes blocked work, then active work, review, ready and backlog. Once every ticket passes, run the phase demonstration. Set the phase review line to **Phase review** — Accepted followed by a link to the dated result. Until then, a phase with all tickets done stays in review. Reopen the review when scope or evidence changes.

## History entry

Copy this structure into the relevant phase history for each meaningful attempt. Use distinct headings for retries on the same date.

```markdown
## YYYY-MM-DD — MP-000 — Attempt 1 — Short description

- Expected outcome and initial state
- Approach, versions, inputs and reproducible command
- Observed result and evidence, including exact sanitized errors
- Diagnosis, distinguishing confirmed causes from hypotheses
- Decision and change made because of this result, with alternatives or ADR link
- Retest result, regressions checked and remaining uncertainty
- Next action, owner or condition to resume
```

For an example of a dependency issue, see the [reference checks](status.md#reference-checks). Exclude secrets, private prompts and signed links. Record unsuccessful checks even when a workaround succeeds.

## End a session

1. Append evidence and decisions in the phase history. Update ticket states and the next action. Do not infer completion from code presence.
2. Update [status.md](status.md) with the active ticket, unfinished work, blockers and the next executable step. Append a short entry with links when direction changes.
3. From the root, regenerate and check the board. The script uses the Python standard library. The second command is read-only.

```sh
python -B docs/planning/board.py --write
python -B docs/planning/board.py
```

The checker compares ticket IDs, order and state labels, requires a nonempty evidence or blocker cell for Done or Blocked, and catches a stale board. Reviewers still verify evidence, dependencies and acceptance outcomes.
