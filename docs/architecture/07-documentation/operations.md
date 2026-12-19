# Operating procedure — Timeout after a paid submission

**Scope** — Proposed behavior for a future paid adapter. Use fictional training data. This exercise requires no external access.

## Symptom

The attempt to generate the clip for `s02` ended without a response. A $0.80 reservation and submission intent exist. The interface received no file.

## Diagnosis and response

1. Move the operation into reconciliation and suspend equivalent launches. Keep the reservation.
2. Record attempt ID, operation key, time, provider and remote ID if available. Remove secrets from support logs.
3. Use the key or ID to check authorized provider history. A local timeout alone does not justify another paid call.
4. If generation finished, retrieve the file, verify the active revision and record the confirmed amount once. If still running, schedule another check.
5. If the provider confirms the request was never accepted, release the reservation and allow a technical retry under policy. If evidence is inconclusive, escalate for human review and keep the block in place.

## Closure

Verify that exactly one operation was accounted for, no abandoned reservation remains and the file belongs to the correct revision. Older output may be retained for reference without replacing the current selection.

**Sample incident record** — “Scene s02, attempt 3. Local response interrupted. Provider confirmed completion at $0.63. File recovered and validated. Closed the $0.80 reservation, increasing the available balance by $0.17. No new generation request was submitted.”
