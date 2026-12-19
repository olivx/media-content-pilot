# Domain vocabulary and ownership

These are conceptual boundaries for design discussions. Split packages, schemas and processes as implementation requires.

| Area | Owns | Boundary example |
|---|---|---|
| Channels | Brand, platform account, channel settings and editorial preferences | Keep approved art direction and references specific to each channel, including accounts under the same brand |
| Editorial | Ideas, sources, pitches and approval | A trend can inspire several evergreen angles |
| Production | Script revisions, storyboard, scene IDs, timeline and master selection | Reordering a scene preserves its identity |
| Assets | Immutable files, provenance, rights, reference sets and usage links | Reuse one approved background without copying its cost |
| Workflows | Definitions, runs, steps, attempts and execution events | A workflow can process an ordered collection of scenes or assets |
| Usage | Budgets, reservations, provider operations and ledger entries | A retry may refer to an existing billable operation |
| Publishing | Platform-specific editions, metadata, schedules and delivery receipts | A single approved master can have several distribution variants |
| Intelligence | Future market research and performance analysis | Compare an opportunity with the channel's actual production economics |

## Relationships

A **brand** carries creative identity. A **platform** is a distribution service. A **channel** represents a presence on one platform. A **format** describes editorial constraints such as long-form or clips. Duration preferences belong to that context.

An **idea** can lead to multiple **productions**. A production groups creative choices and approved outputs. A **run** records execution of one workflow revision against specific inputs. One production can require many runs. An **experiment** groups comparable runs, recording what changed and which inputs were held constant.

An **artifact** is an immutable output of an attempt. An **asset** is material available for use, including imported references and selected artifacts. Store author, source, license or permission, scope and usage history. Each creative asset belongs to one channel. Series, production and scene restrictions can narrow its use further. Check rights and the [channel visual brief](art-direction.md) before reuse.

An **assessment** records findings against an artifact version. A **review** records a human decision and rationale. A **publication** records delivery of a selected edition to a channel. These records answer different questions even when the same operator owns all of them.
