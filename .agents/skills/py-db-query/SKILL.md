---
name: py-db-query
description: Write SQLAlchemy 2 repository queries with explicit cardinality and isolation.
---

Resolve the current session through the injected provider. Build select expressions with bound values and organization predicates. Use scalars for single-entity results and execute for projections. Use one_or_none for optional unique results and unique when joined eager collections multiply rows.

Share predicates between count and page queries. Apply stable ordering with a unique tie breaker. Preserve parents without children when the contract requires it. Keep commit out of reads.

## Verify

Test empty results, cross-organization isolation, ties and multiple children using real SQL. Check query counts on representative inputs.
