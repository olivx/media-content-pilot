# Execution, review and accounting

These are requirements for evaluating tools and designing contracts. The [local lab](06-examples/README.md) demonstrates only a subset.

## Describe a run

| Input | Responsibility |
|---|---|
| Production mode | Reusable media defaults and a workflow revision chosen for a channel. See [ADR 0006](../decisions/0006-production-modes.md). |
| Workflow YAML | Named steps, dependencies, inputs, outputs, approvals and collections |
| Capability | A registered, versioned bot or tool with typed input and output |
| Execution profile | Model and resource preferences for a particular experiment |
| Prompt | Versioned instructions and explicit context fields |
| Policy | Budget, permissions, quality thresholds, retry and review limits |

Let multiple YAML definitions process the same idea. Freeze resolved inputs, relevant configuration and implementation versions per run. Validate references, collections, cycles and limits before dispatch. Reject arbitrary imports, executable expressions and secrets in recipes. Use the [sample format](04-templates/README.md) as a test input while evaluating tools. The final syntax remains open.

Use deterministic steps for known operations, rules for measurable conditions and agents for bounded judgment. A director may choose among authorized tools for a scene. The runtime enforces spending, iteration, timeout and approval limits independently. Capture tool calls, results and concise decision reasons. Escalate when evidence or permissions are insufficient. Start with graph inspection. Visual editing can follow if it proves useful.

## Identify work and outcomes

A logical step belongs to a run, step identifier, item identifier and revision. A technical retry creates a new attempt. An explicit creative alternative creates a new revision even with unchanged text. Record the exact inputs and outputs of each attempt. A late result must never overwrite a newer selection.

| Signal | Example | Response |
|---|---|---|
| Technical failure | Missing output despite exit code zero | Keep dependents blocked and classify retry safety |
| Quality rejection | Inspection succeeded and found caption drift | Repair alignment, then reassess |
| Human review | Character likeness uncertain | Compare versions and record the operator's decision against the chosen hash |
| Unknown paid outcome | Timeout after submission | Hold the reservation and reconcile before another submission |

Use measured voice duration to time shots and align captions. Preserve scene IDs independently of order. Assembly needs approved results for every expected scene in editorial order. Reject an empty scene list early. Changing the soundtrack affects assembly and final checks. A caption change should invalidate only the affected assessment and downstream outputs that consume the change.

Compare authorized input hashes and versions of bots, models, parameters and prompts actually consumed. Restore an existing version by changing the selection and checking approval validity. Preserve earlier results and their costs.

## Control spending

1. Estimate the operation and reserve funds atomically against the available balance. Use decimal amounts with currency and unit. Keep database transactions short.
2. Record intent and a stable operation key before submission. Include project, item, step, creative revision, inputs, model and parameters. Pass the key to providers that support idempotency.
3. Persist remote IDs and measured usage as they arrive, including paid calls before later failures. Record input and output tokens, seconds, characters or images as appropriate.
4. Replace the reservation with confirmed spending exactly once. Available balance equals the cap minus confirmed charges minus open reservations. Keep estimates, simulated costs, subscription allocations and actual charges distinguishable.
5. On uncertainty, follow the [reconciliation example](07-documentation/operations.md). On cancellation, stop dependent work, reconcile remote effects and release unused funds. Preserve paid outputs and charge history. Make recovery actions safe to repeat.

## Workflow evaluation benchmark

Run the [three-scene example](06-examples/README.md) using local fixtures. The inspection succeeds technically while s02 ends at 5800 ms against 5000 ms of audio. Show the 800 ms overrun and block assembly. Correct the end to 4950 ms. Only s02 needs another assessment. The three approved scenes total 15300 ms without gaps or overlaps. Repeating the fix reuses all results.

A future proof of concept should also demonstrate restart recovery, duplicate submission protection, simulated accounting, restoration and a human approval pause. Use the [catalog recipe](04-templates/catalog.yml) to expose hidden video assumptions. The current planner counts 24 video and 11 catalog tasks for three items. Counts alone do not prove execution correctness.

## Recovery checks

Exercise these cases with simulated charges and local fixtures when evaluating a runtime.

| Interruption or conflict | Required outcome |
|---|---|
| Two workers claim the same task | Only one active attempt and one reservation exist. |
| A worker stops before submission | Recover the abandoned attempt and verify the operation state before retrying. |
| Two scenes compete for the last available funds | Combined reservations stay within the approved cap. |
| A paid call succeeds and a later step fails | Retain the receipt and reusable output. Retry only the failed step when safe. |
| A cancellation arrives twice | Reconcile each effect once. Keep pending amounts visible. |
| A previous revision finishes during review | Reject stale approval and preserve the selected version. |
| A workflow definition changes during a run | Continue with the frozen revision. |
| Another channel owns an asset with the same content hash | Require channel ownership and rights before lookup or reuse. |
