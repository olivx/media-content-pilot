---
name: py-code-style
description: Write, review or refactor Python code using hexagonal architecture, readable business rules and testable boundaries.
---

Start with one observable behavior. For a refactor, capture the current behavior in a test before changing the design. Keep the diff focused and preserve public contracts unless the task changes them.

Use entities for invariants, use cases for business workflows, ports for external capabilities, adapters for implementations and hosts for delivery. Wire constructors through Lagom in the host. Keep framework imports out of the domain. Route methods accept input data only. Middleware or a base message handler owns the database session scope.

Choose concrete business names, typed boundaries and small functions with one reason to change. Use keyword arguments for easily confused identifiers. Explain surprising decisions in comments. Extract an abstraction when it separates responsibilities or removes repeated policy.

Use pytest fixtures at the widest safe scope. Intercept every external API. Exercise persistence with real disposable databases and never mock database connections, engines, sessions or SQL results.

## Verify

Read the main path aloud. Can a maintainer identify the rule, the side effect and the failure outcome without following framework plumbing? Run focused tests and the configured checks. Report any unverified behavior.
