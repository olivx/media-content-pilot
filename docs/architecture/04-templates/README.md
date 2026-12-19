# Reading the recipes

These YAML files exercise dependency planning while the workflow runtime is under evaluation. They contain declarative data. There is no installed executor or embedded scripting. Bot names, price caps and limits are examples.

## Format version 1 rules

| Field | Meaning |
|---|---|
| `pipeline`, `revision`, `schema` | Recipe identity, recipe version and language version. Reject unknown versions. |
| `inputs` | Required keys supplied at startup. Validate types against the bot registry. |
| `limits` | Currency, decimal cap, maximum concurrency, total technical attempts per task including the first, and total automatic repairs per item. |
| `id`, `bot` | Unique local identifier and authorized versioned implementation. |
| `bind` | Maps each argument to a source. `input.x` reads the request, `item.x` reads the current item and `step.output` reads a declared artifact. Every reference to another step implies a dependency. |
| `emits` | Outputs the manifest must deliver. Map their types in the bot contract. |
| `each` | Expands one task per collection item. Steps over the same collection connect by item ID. |
| `collect` | Waits for approval of the entire collection. Groups outputs by ID and applies frozen order. A global input remains a single value. |
| `config` | Fixed parameters validated against the bot contract. |
| `approval` | `human` requires version review. `policy` requires rule approval or a recorded decision for a reviewable case. If omitted, technical success and contract compliance suffice. |
| `repair` | Maps a reason to an ancestor for the same item. Triggers a new revision after checking limits, attempts and budget. It creates no dependency edge. |

### Reading the video example

In [video.yml](video.yml), `plan.scenes` is an ordered list. Each item has a stable `id`, `text`, `target_s` and a `visual` field containing subject, action, setting and references. The brief includes goal, audience, language and total duration. Style is shared. Music can be an explicit silence artifact.

Three scenes yield three initial global tasks, six steps per scene and three final global tasks. That makes **24 logical tasks** before repairs. One task can make several external calls. Voice and prompt can start together. The clip uses actual voice duration. Assembly receives three approved sets regardless of completion order.

The [direction template](scene-prompt.yml) takes the three arguments from `prompt.bind`. Substitutions perform field lookups without evaluating expressions. Responses must identify a variant, `ready` or `review`, and satisfy its fields. Only validated `ready` output releases image generation. For `review`, record the question, correct the reference and retry. Preserve structured lists without implicit text conversion.

### Regression check for collection handling

The [catalog fixture](catalog.yml) checks that the planner can expand a collection without assuming video fields. Three rows produce 11 tasks. Only the dependency graph is tested.

## Before accepting a recipe

1. Load YAML safely, limit size and reject duplicate keys, unknown fields, secrets and arbitrary commands.
2. Validate versions, required inputs, limits, types and reserved names `item` and `input`.
3. Resolve sources and verify that outputs exist. Prohibit `item` outside `each` and dependencies between incompatible collections. Require `collect` for global steps consuming multiple results.
4. Build the graph from `bind`, `each` and `collect` references. Detect cycles. Validate repair targets separately.
5. Simulate cardinality, cost and resources. Recheck the cap when actual collection size becomes known. Save an immutable revision before the first launch.
