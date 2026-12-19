# Pipeline specification — Narrated video, revision 1

**Status** — Specified. The [YAML recipe](../04-templates/video.yml) defines dependencies. The [lab](../06-examples/README.md) demonstrates only one rule and the approval gate.

## Request and deliverables

Accept a brief, style, voice and music. Preserve supporting facts and the script revision. Produce a master file and inspection report. Bind final human approval to the inspected master's hash.

## Planning

Three global steps precede scene processing, six run per scene and three finish production. For N scenes, the basic plan contains 6 + 6N tasks. Expansion waits for human script approval. Assembly waits for assessments of all IDs in plan order.

## Limits and exceptions

The example allows $12, three concurrent tasks, three technical attempts per task and one automatic repair per item. These values are fictional. The billing service must reserve the estimate before calling the provider and reconcile the confirmed amount afterward.

A mistimed caption requires another alignment attempt in a new revision. An unreadable clip requires an integrity check before paid regeneration. Follow the [reconciliation procedure](operations.md) for uncertain provider responses.

## Acceptance

Record each step's inputs and outputs, bot version, selected artifacts, cost per scene and final assessment. Test changing music without regenerating clips. Verify that a missing scene blocks assembly.
