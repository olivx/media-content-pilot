# Product vision

Media Pilot helps a creator turn an idea into publishable media, measure production costs and decide what to make next. The first release supports one operator working locally across independent channel profiles.

## Why build it?

Regenerating an entire video to fix a caption wastes time and money. Repeating the same visual treatment across channels erodes their identity. The studio should let the creator repair one part, see the additional cost and reuse approved work within the right channel.

## What varies by channel

A channel brings together an audience, language, creative direction and ideas. A creator can save drafts before choosing a medium, product or platform. An optional [production mode](../decisions/0006-production-modes.md) supplies a workflow reference and editable defaults. Two channels can use the same mode with different settings. For example, a printable booklet needs a format while a narrated clip also needs a duration range. A production records the approved settings it uses, its topic, references and budget. Later edits to a channel leave earlier productions intact.

The [MVP](../planning/mvp.md) supports one landscape video format and manual upload. YouTube is the first intended destination. The creator can prepare an export without linking an account.

## Intended operator experience

1. **Set up a channel.** Supply a name, genre and goals. Review suggested descriptions, audience, language, tone, editorial constraints, visual and sound references, formats, budget and platform settings. Save an approved version. Connecting a platform account is a separate action.
2. **Choose a story.** Research relevant trends, competing coverage, sources and potential product links. Identify an enduring question behind a short-lived trend. Approve a pitch before spending on production.
3. **Direct the episode.** Review the script, creative direction and storyboard. Assign specialized tools to research, writing, narration, visual assets and quality checks. Mark emphasis, pauses and emotional intent. Use measured narration timestamps for captions and scene timing.
4. **Review scenes.** Compare variants against references, inspect failures, preview the effects of a change and approve or restore exact versions. Keep useful assets for later episodes within the same channel. Check [art direction and appearance history](art-direction.md) before selecting a reusable element.
5. **Assemble and distribute.** Edit approved scenes in order, inspect the master and approve the exact exported version. Prepare platform-specific metadata, thumbnail and delivery settings. Immediate release and scheduling both require an explicit publishing decision.
6. **Learn from results.** Compare production time, actual cost, discarded work and audience response. Use that evidence to decide whether to change the process, invest in quality or start another channel.

This describes the intended experience. See [current status](../planning/status.md) for implemented behavior.

## What to measure

| Question | Evidence |
|---|---|
| Can we afford another episode? | Confirmed spend by provider and episode, outstanding reservations, subscription usage and separately estimated local costs |
| Which approach works better? | Same idea and inputs across recorded workflow variants, time to approval, attempts and human interventions |
| Does selective repair work? | Changed artifact IDs, unchanged approved outputs and additional charges per correction |
| Is the visual identity consistent? | Reference comparisons, approval rationale and reuse of licensed assets |
| Is the channel viable? | Once published, audience retention, reach, attributed revenue and production cost by release |

Avoid counting a shared charge twice. Record estimated savings separately and explain the comparison baseline. Set performance targets after measuring the first productions.

## Horizon

After validating the cost and quality of repeated productions, explore publishing integrations, market and niche analysis, affiliate and owned products, product-to-video matching in both directions and distinct strategies for TikTok and Instagram. Revenue can fund recurring characters, richer animation and cinematic short series.

Multi-tenant SaaS, dedicated GPU infrastructure and autonomous public posting are outside the initial scope.

See [domain vocabulary](domains.md) and the [delivery roadmap](../planning/roadmap.md).
