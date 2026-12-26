# Queries and transactions

## Queries

Build select expressions with bound values and ownership predicates for scoped records. For versioned writes include the expected version in the update and check the affected rows. Use scalars for single-entity results and execute for projections. Use one_or_none for optional unique results and unique when joined eager collections multiply rows.

Share predicates between count and page queries. Apply stable ordering with a unique tie breaker. Preserve parents without children when the contract requires it. Keep commit out of reads.

### Verify

Test empty results, cross-channel isolation, ties and multiple children using real SQL. Check query counts on representative inputs.

## Transactions

Let the use case decide when a business operation is complete through a port. All participating repositories resolve the same contextual session. Flush when generated values are needed. Commit once after all atomic writes. On failure roll back pending work and propagate the error.

Use a database constraint, optimistic version or lock for competing changes according to the invariant. A read followed by a write alone cannot guarantee exclusivity.

### Verify

Force failure between writes after flush and inspect committed state in a separate connection. Exercise concurrency using independent real connections.
