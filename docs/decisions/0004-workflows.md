# ADR 0004 — Evaluate existing orchestration tools first

**Accepted strategy. Runtime selection deferred.**

## Context

The same editorial idea should run through different recipes. Some tasks are deterministic, others require agents or human approval. A custom durable engine would consume significant effort before producing a video.

## Decision

Use Python capabilities and versioned YAML configuration. Evaluate existing tools at workflow implementation time using the [execution benchmark](../architecture/execution.md). Keep domain policy, cost controls and business contracts independent of runtime details. Start with graph inspection. Consider a visual editor later.

## Consequences and review

Compare licensing, local setup, resource use, persistence, restart recovery, branching, per-item retries, human review, agent limits, observability and exit costs. Record proof-of-concept evidence and a selection ADR. Adopt a second runtime or custom component only for a demonstrated gap. The sample YAML may evolve with that evidence.
