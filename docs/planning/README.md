# Planning and session continuity

The [MVP agreement](mvp.md) describes acceptance. The [product roadmap](roadmap.md) defines release outcomes, priority and forecast assumptions. The [board](board.md) shows active scope. The [handoff](status.md) identifies where to resume. Review the business outcome before proposing any implementation.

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

## GitHub issues

Use one [issue](https://github.com/olivx/media-content-pilot/issues) per active ticket. Search open and closed issues by the exact ticket ID before creating one. Start the title with `[MP-053]` or the applicable ID. The issue number is assigned separately. Use the [ticket template](../../.github/ISSUE_TEMPLATE/ticket.md) to describe the outcome, acceptance and exclusions.

Link the issue in the phase status row and link back to the ticket heading in the plan. Put the ticket ID in each related commit subject. Reference the issue with `Refs #N` in the commit body or pull request, replacing N with the actual number. Record why the approach changed, what failed and how the fix was verified. Close the issue after the acceptance check and owner review.

Use issue discussion for review and the phase history for a brief record of decisions and evidence. The local board is generated from phase records. No separate GitHub project is needed. Keep credentials, private channel information and raw logs out of public issues and diffs.

## Where to write

Each phase owns four files. Tickets have stable IDs across all phases. Keep a ticket's scope small enough to verify independently.

- **spec.md** defines the outcome, prerequisites, exclusions, demonstration and acceptance check for each ticket.
- **plan.md** describes the work under a heading for each ticket. Before changing scope, record the previous approach and reason in history.
- **status.md** owns the live ticket table, next action and phase review. Record the precise blocker or link evidence from the last column. Update the next action after each change.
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

The board prioritizes blocked work, then active work, review, ready and backlog. Once every ticket passes, run the phase demonstration. Set the phase review line to **Phase review** — Accepted followed by a link to the dated result. Until then, a phase with all tickets done stays in review. Reopen the review when scope or evidence changes.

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
