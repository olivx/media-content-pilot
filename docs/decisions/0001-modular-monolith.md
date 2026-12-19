# ADR 0001 — Modular monolith in a monorepo

**Accepted**

## Context

One operator wants to learn, change tools and deliver useful production features on one machine. Separate services from day one would add deployment and communication work to every experiment.

## Decision

Group code by domain and deliver vertical slices after a minimal foundation. Share one Python environment with uv across compatible backend modules. Use hexagonal boundaries pragmatically. Prefer injected ports for replaceable integrations and permit simple public imports between modules. Keep hosts separate from business logic.

## Consequences and review

This keeps calls local while making dependencies visible. Enforce ownership through public interfaces and tests. Extract a library for proven reuse. Isolate a bot or service when conflicting dependencies, hardware, failure isolation or independent deployment justify the overhead. Other languages remain possible.
