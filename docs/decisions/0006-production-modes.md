# ADR 0006 — Separate channel identity from production modes

**Accepted direction · 2026-12-22** · [MP-053](../planning/phases/01-brief/plan.md#mp-053)

## Context

A creator can start with an idea, plan a printable product and later promote it with a clip. The audience, identity and creative library can stay the same. Requiring a platform account or video duration during intake prevents this sequence.

## Decision

A channel owns its identity, references and drafts. Type is an optional description of the initiative. A preferred platform is a planning hint. Neither selects a workflow.

A **mode** is a reusable preset with an identifier and revision, media type, workflow revision and default settings. Multiple modes can use one workflow. A **production profile** records a channel's choice of mode and its own editable settings. A channel can start without a profile. The quickstart supports one current profile. Only video modes use timed settings and an optional voice.

```mermaid
flowchart LR
    C[Channel] -->|owns| D[Drafts]
    C -->|zero or one| P[Production profile]
    P -->|selects| M[Reusable mode revision]
    M --> T[Media type]
    M -->|references| W[Workflow revision]
    M -->|supplies defaults| S[Format and media settings]
    P -->|saves a local copy| S
    C -. future links .-> A[Products]
    C -. future connections .-> B[Platform accounts]
```

Solid links describe configuration available for review. Workflow references are identifiers only. Dashed links describe future relationships. A product may relate to several channels, and a channel may promote several products. Sharing a mode or product grants no access to another channel's assets.

## Alternatives

- Grouping channels by media type would duplicate identity when one initiative uses several formats.
- Treating each platform account as a channel would require early distribution choices.
- Storing an executable workflow on each channel would duplicate definitions and complicate upgrades.

## Consequences and review

Append revisions to the [catalog](../../apps/workflows/modes.yaml) and retain referenced entries. Stored settings are channel-specific. Saving a replacement or clearing the profile replaces the current preferences. Drafts keep their own identity and text. At production approval, capture the resolved mode, workflow and settings with the brief so later edits cannot change approved work.

Revisit the single-profile limit when an operator needs simultaneous outputs. Evaluate workflow resolution and execution under [ADR 0004](0004-workflows.md). Before dispatch, check that the requested revision exists and supports the selected media type. Keep product links and distribution accounts separate from this choice.

## Local upgrade

Stop the old API and back up the local database before applying [changeset 002](../../apps/channels/migrations/002-production-profiles.sql). It locks the channel table while moving existing settings into separate tables in one transaction. Each previous row gets the narrated video mode, its original format and voice, and durations converted to seconds. Drafts retain their channel IDs. Use this migration for the small, offline quickstart database. For a live deployment, stage the backfill and retire old columns after migrating callers.

The former schema cannot represent untimed channels or fractional minutes. To revert, restore the pre-upgrade backup with the previous application version. Preserve any newer work separately before restoring.
