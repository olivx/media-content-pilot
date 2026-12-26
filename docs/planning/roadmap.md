# Media Pilot delivery roadmap

**MVP baseline · 2026-12-18** — [Release agreement](mvp.md) · [Board](board.md) · [Handoff](status.md)

Phases 1–5 deliver the semi-automatic MVP. Phases 6–9 are forecasts to revisit after observing the first production.

**Product promise** — A creator starts with an idea and a channel profile, reviews batches of work and exports a finished video with known costs. They can fix one scene without paying to recreate the others.

## The smallest useful workflow

Save ideas independently of the production mode. The first end-to-end workflow targets narrated videos using still images, simple motion and captions. A document preset exercises setup only. Channel identity, language, duration, voice and spending limit are inputs. Test the same workflow with two independent profiles. Changing the duration, language or creative direction of one channel must leave the other unchanged.

The creator approves the script, scene plan, media sample and final cut. Each approval lets the next group of tasks run together within the approved budget. Manual replacement of media is always available. The creator decides whether to publish.

## Visual identity across deliveries

Use [channel art direction and asset history](../product/art-direction.md) from channel setup onward. AI drafts one visual brief from the creator's description. The creator edits and approves it before use. The owner accepted layered composition, channel-specific libraries and usage tracking. Start with manual review and simple movement. Defer automated rotation and semantic search. The current estimates include channel setup, a small asset library and usage history.

## Delivery sequence

| Phase | What the creator gets | Demonstration before moving on | Added hours |
|---|---|---|---:|
| [1. Start a production](phases/01-brief/spec.md) | Describe the channel, edit the AI-proposed visual direction and approve it. Save the format, references, budget and idea. Optionally compare supplied topics for fit, longevity and effort. | Confirm that only approved edits reach new productions. Start directly from a chosen idea or explain why one candidate was selected. | 20–38 |
| [2. Approve the story](phases/02-story/spec.md) | Generate an editable script, review its sources and approve it. Automatically divide it into ordered scenes with narration, visual instructions tied to the channel brief and timing estimates. | Edit one passage, reorder two scenes and approve the new plan. See cost from the first assisted action. | 12–20 |
| [3. See a working sample](phases/03-sample/spec.md) | Generate narration and timed captions. Combine generated stills, imported files and reused channel assets in a three-scene sample. Preview channel-owned layers with editable text and timed motion against the approved visual brief. | Play a synchronized sample and review style, legibility, actual cost and estimated remaining spend. Stop or adjust before generating the rest. | 32–56 |
| [4. Finish and repair scenes](phases/04-review/spec.md) | Produce the remaining approved batch, inspect appearance counts, dates and context, replace or rerun a specific layer and keep previous versions. | Correct a caption while retaining the approved voice and visuals. Verify the additional cost and retry a failed scene without losing earlier work. | 20–34 |
| [5. Export the MVP](phases/05-export/spec.md) | Assemble the approved scenes automatically. Review a complete video and export a playable file with an editable title, description, thumbnail and cost report. | Watch the whole file outside the studio. Confirm it can be uploaded manually without reopening a separate editor. Record approved output and publication separately. | 16–32 |
| [6. Repeat production](phases/06-repeat/spec.md) | Reuse the channel style and permitted assets, resume interrupted work and identify repeated manual effort. | Deliver a second complete video and compare hands-on time, discarded work, spend and reuse. | 24–40 |
| [7. Learn from the first releases · Beta](phases/07-learn/spec.md) | Compare published results entered by the creator with production cost. Use evidence to prioritize the next topic and fix the most costly recurring obstacle. | Explain one change to the next production using observed data. Distinguish missing audience evidence from zero performance. | 16–30 |
| [8. Run a channel](phases/08-channel/spec.md) | Plan the queue, track deadlines, editions, release decisions and confirmed publications. Compare costs and results over matching periods. | Reschedule an episode, trace a release to its approved file and compare two real releases without counting costs twice. | 24–40 |
| [9. Operate independently · V1](phases/09-v1/spec.md) | Address critical issues from beta, restore a saved production and document the operating routine. | Complete a third production without developer intervention, recover saved work and use channel evidence to decide what to make next. | 16–30 |

**Financial controls start with the first paid action.** Preview spend, record usage by provider and include failed attempts. Stop at the approved ceiling. Reconcile an uncertain submission before repeating it. Record manually purchased assets separately. Test these controls without live charges.

## Milestones and planning assumptions

| Earliest use | Cumulative focused hours | At 10 hours/week | At 20 hours/week |
|---|---:|---:|---:|
| Choose a topic and save a brief | 20–38 | 2–4 weeks | 1–2 weeks |
| Review a script and storyboard | 32–58 | 4–6 weeks | 2–3 weeks |
| Play the three-scene sample | 64–114 | 7–12 weeks | 4–6 weeks |
| MVP · ready for manual upload | 100–180 | 10–18 weeks | 5–9 weeks |
| Beta · repeat and learn | 140–250 | 14–25 weeks | 7–13 weeks |
| V1 · routine operation | 180–320 | 18–32 weeks | 9–16 weeks |

These are provisional effort ranges for one creator with coding assistance, starting from the current documentation and examples. They include development, integration, testing, review and routine fixes. They assume one production format, one working option per generation task, existing tools and manual publishing. No delivery velocity has been measured. Waiting for provider access, publication and audience observations adds elapsed time. No revenue target is a release condition.

The [planning history](status.md#history) explains the revised scope and estimates. Reforecast after phases 2 and 3 using measured effort. Additional provider evaluation or novel orchestration work may require separate spikes.

## Priorities

Allow a supplied idea to bypass comparison. Keep automated search optional for later. Prioritize the cheapest acceptable result over a larger model catalog. The economy profile targets $3 with a $5 ceiling per episode including discarded attempts. See the [MVP defaults](mvp.md) and [visual cost comparison](visual-costs.md).

After V1, rank configurable workflows, direct scheduling, automated research, additional platforms, product matching and cinematic production by observed workload, demand and available funds.
