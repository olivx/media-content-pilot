# Channel art direction and asset reuse

**Product decision · 2026-12-18.** Each channel owns its visual direction and creative assets. Scenes can combine separate layers and short, reusable animations. Preserve when, how often and in what context each element appears. The counting and review rules below are proposed MVP defaults for the [delivery plan](../planning/roadmap.md).

## MVP decision — AI-assisted channel setup

The creator describes the channel in their own words and can supply references. AI proposes one editable visual brief, including styles to avoid. The creator can keep, change or discard suggestions before approving the brief. Saving a draft leaves the active direction unchanged. Approval creates a version for future productions on that channel.

**Acceptance check** — Supply a channel description. Keep one suggested attribute, edit another and add an exclusion. Save and reopen the draft. Verify the current approved direction is unchanged. Approve the draft and check that a new storyboard inherits the edited choices, while earlier productions and other channels remain unchanged.

Generating test images during setup and comparing multiple visual proposals remain optional future experiments. The first production sample provides a visual review before the full batch.

## Set the direction before generating scenes

During channel setup, show a visual brief alongside approved examples and examples to avoid. Let the owner adjust it later. Record audience, illustration style, line weight, shapes, palette, texture, typography, degree of realism and motion preferences. Explain what matters in each reference. A genre label alone is ambiguous.

Test with two synthetic profiles that explicitly disagree on an attribute. For example, one requires photographic backgrounds and the other excludes them. The same proposed treatment should lead to different review decisions. Apply the approved brief to storyboard instructions, generated images, imports and reused elements. Review a representative sample before producing the rest. When a candidate conflicts with the brief, show the reason and offer replacement or revision. Start with operator review. Automated style classification can wait.

Freeze the approved direction with each production. Changing a channel's style affects future work. Existing productions keep their original direction until the operator explicitly adopts a revision and reviews affected scenes.

## Build scenes in layers

Use a background, one or more cutouts, editable text, captions and simple timed movements. Keep placement, scale and timing editable independently. Replacing a text layer should preserve the other layers and narration. General actions such as slide, fade and zoom can serve all channels. A particular illustrated sticker, branded transition or animation belongs to its channel.

Filter by channel before browsing, suggesting or using any creative asset, even when two channels share a brand. Enforce ownership on direct selection as well. Within that channel, check rights, fit with the current brief and past appearances. In the MVP, support tags, thumbnails and manual selection. Semantic search can follow once the library is large enough to measure a benefit.

## Show a usage history

For each selected appearance, record the asset and version, channel, production, scene, time range, visual role, subject or narrative context, and approval date. Track publication dates separately when available. Keep variations linked to their source so a recolor does not disguise repeated use.

Show appearance count, number of distinct videos, last use and recent contexts. Count one continuous placement as one appearance, even if the animation loops. Reopening, previewing or rendering the same selection does not add appearances. Count current approved placements and keep superseded placements in history. Drafts and rejected attempts remain separate from audience exposure.

**Example** — An icon loops four times in the opening of episode A, returns during its conclusion and appears once in episode B. The library shows three appearances across two videos. Opening the preview again leaves both totals unchanged.

## Refresh without losing identity

Distinguish signature elements such as a logo or recurring transition from scene illustrations and reactions. Repeating a signature can build recognition. Repeating the same reaction in consecutive openings can make episodes feel interchangeable.

Start with visible history and an operator choice to reuse, adapt or replace. Later, test suggestions to rest an element, rotate alternatives, create a variation or retire it from future suggestions. Preserve prior cuts and expenses. Set thresholds only after observing actual repetition and review feedback.

## Demonstration for the MVP

1. Configure two contrasting channels. Search for the same subject in both. Verify that neither channel can select the other's artwork, including by direct reference.
2. Supply an on-topic illustration in the wrong style. Request a revision against the brief before expanding the batch.
3. Change one layer, replay the preview and verify stable usage counts and unchanged audio. Confirm the example counts above.
4. Revise the channel's art direction and verify that the existing approved production still opens with its original references.
