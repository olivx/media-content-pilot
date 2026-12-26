# 01 — Start a production

**Estimated effort** — 20–38 hours including implementation, review and verification. Revisit after the demonstration. Capture actual effort and failed attempts in [history](history.md).

## MP-077

**Prepare the local Studio environment** · Included in the MP-053 estimate · [GitHub issue #2](https://github.com/olivx/media-content-pilot/issues/2)

Review the local commands, environment example, repository exclusions, PostgreSQL and Liquibase setup, mode catalog, dependency locks and Studio tooling together. Check the database startup and migrations in isolation. Running the application and its tests also requires MP-053.

## MP-078

**Document Studio setup and review** · Included in the MP-053 estimate · [GitHub issue #3](https://github.com/olivx/media-content-pilot/issues/3)

Explain setup, the choice of an optional production mode, upgrade considerations and the acceptance journey. Keep the issue template, design decisions, planning records and README together. Review this change against MP-077 so its diff contains only Markdown.

## MP-053

**Save a channel and draft production** · 8–14 h including MP-077 and MP-078 · [GitHub issue #1](https://github.com/olivx/media-content-pilot/issues/1)

Create, edit and reopen a channel and drafts using name, audience and language. Allow optional type, references and preferred platform. Let the creator select one [reusable mode](../../../decisions/0006-production-modes.md), customize it per channel or remove it. Show duration and voice only for videos. Keep draft titles and ideas independent of the selection. Include the minimal setup needed to run this first screen. Defer execution, product links and account connections.

## MP-058

**Control production spending** · 5–10 h · After MP-053

Save a per-production target and cap. Estimate each batch before approval, reserve funds, track provider receipts and manual costs, and hold uncertain submissions for reconciliation. Start with simulated charges.

## MP-069

**Approve an AI-assisted visual brief** · 3–6 h · After MP-058

Draft one editable suggestion for palette, line weight, realism, typography, motion and exclusions. Preserve supplied references. Show cost before assistance and allow direct editing if suggestions fail.

## MP-054

**Compare supplied topics** · 2–4 h · After MP-069

Offer an optional side-by-side comparison of dated references, audience fit, longevity, distinctiveness and likely effort. Allow the creator to skip it.

## MP-055

**Approve a production brief** · 2–4 h · After MP-054

Save a chosen angle, hook, sources, constraints and reason for selection together with the approved channel revision. Allow the creator to defer a pitch.

Use the [acceptance checks](spec.md) before marking work done. These dependencies describe delivery order. Optional user actions can be skipped during production.

[Roadmap](../../roadmap.md) · [Board](../../board.md) · [Spec](spec.md) · [Plan](plan.md) · [Status](status.md) · [History](history.md)
