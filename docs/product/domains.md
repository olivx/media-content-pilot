# Domain vocabulary and ownership

These are conceptual boundaries for design discussions. Split packages, schemas and processes as implementation requires.

| Area | Owns | Boundary example |
|---|---|---|
| Channels | Identity, references, drafts and optional production preferences | Keep creative direction and assets local to each channel even when two channels share a mode |
| Editorial | Ideas, sources, pitches and approval | A trend can inspire several evergreen angles |
| Production | Script revisions, storyboard, scene IDs, timeline and master selection | Reordering a scene preserves its identity |
| Assets | Immutable files, provenance, rights, reference sets and usage links | Reuse one approved background without copying its cost |
| Workflows | Definitions, runs, steps, attempts and execution events | A workflow can process an ordered collection of scenes or assets |
| Usage | Budgets, reservations, provider operations and ledger entries | A retry may refer to an existing billable operation |
| Products (future) | Product information and optional channel links | One product can appear in several channels without sharing creative libraries |
| Publishing | Platform accounts, editions, metadata, schedules and delivery receipts | A single approved master can have several distribution variants |
| Intelligence | Future market research and performance analysis | Compare an opportunity with the channel's actual production economics |

## Relationships

A **channel** is an editorial or commercial initiative with its own audience, language and creative identity. A **platform** is a possible distribution destination. A **product** can be created or promoted through several channels. A channel can exist before any product or destination has been chosen.

A **mode** supplies a media type, a workflow revision and defaults. A **production profile** stores a channel’s selected mode revision and editable settings. A **format** describes the intended output, such as a booklet or clip. Video duration and voice belong to video settings. See the [relationship diagram](../decisions/0006-production-modes.md#decision).

An **idea** can lead to multiple **productions**. A production groups creative choices and approved outputs. A **run** records execution of one workflow revision against specific inputs. One production can require many runs. An **experiment** groups comparable runs, recording what changed and which inputs were held constant.

An **artifact** is an immutable output of an attempt. An **asset** is material available for use, including imported references and selected artifacts. Store author, source, license or permission, scope and usage history. Each creative asset belongs to one channel. Series, production and scene restrictions can narrow its use further. Check rights and the [channel visual brief](art-direction.md) before reuse.

An **assessment** records findings against an artifact version. A **review** records a human decision and rationale. A **publication** records delivery of a selected edition to a distribution destination. These records answer different questions even when the same operator owns all of them.
