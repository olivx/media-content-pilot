# ADR 0002 — Python API and React studio

**Accepted**

## Context

The original proposal favored rapid administration with Django. The owner prefers explicit application boundaries, reusable Python conventions and independent development of specialized review screens.

## Decision

Use FastAPI, SQLAlchemy, Pydantic Settings and Lagom in the backend. Wire dependencies in hosts and choose sync or async per operation. Use React with TypeScript, TanStack Query and Material UI for an incremental administrative studio. Start with Vite and pnpm.

## Consequences and review

The team owns the API contract and administrative screens. Each vertical slice should expose the necessary operator controls and tests. Reevaluate container or UI libraries if their lifecycle, licensing or component constraints become limiting. Keep framework changes outside business rules.
