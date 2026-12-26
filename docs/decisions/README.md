# Architecture decision register

The owner accepted this direction during the product interview. Acceptance records a design choice. Implementation progress belongs in the [handoff](../planning/status.md).

| ID | Decision | State |
|---|---|---|
| [ADR 0001](0001-modular-monolith.md) | Organize a modular monolith in one repository | Accepted |
| [ADR 0002](0002-application-stack.md) | Separate the Python API and React studio | Accepted |
| [ADR 0003](0003-data.md) | Share PostgreSQL and manage domain schemas through Liquibase | Accepted |
| [ADR 0004](0004-workflows.md) | Adopt existing workflow tools after evaluation | Accepted strategy, runtime open |
| [ADR 0005](0005-local-first.md) | Start locally and track cost by operation | Accepted |
| [ADR 0006](0006-production-modes.md) | Separate channel identity from reusable production modes | Accepted direction |
| [ADR 0007](0007-issue-board.md) | Track active tickets in GitHub Issues and verify closure on merge | Accepted |

## Maintaining decisions

For a durable change, add the next numbered record with status, context, decision, alternatives, consequences and conditions for review. Link related specs and evidence when available. When reversing a decision, preserve the previous rationale and link both records with their supersession status. Keep candidates out of the accepted stack until selected.
