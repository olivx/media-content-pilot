---
name: py-domain
description: Model Python entities, value objects, state transitions and business errors.
---

Express a business rule as a named operation on the object that owns its state. Validate before mutating. Use a value object for a concept with meaningful constraints. Use explicit exceptions for invalid transitions and define what repeated commands mean.

For example, publishing a draft requires an approved revision. A repeated command for the same revision may be idempotent if the contract says so. Keep time and randomness explicit inputs to deterministic rules.

## Verify

Cover the valid transition, its boundary, rejection without partial mutation and repeated calls with pure tests.
