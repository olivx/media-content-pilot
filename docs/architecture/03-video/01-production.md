# Scene-by-scene production

The [MVP](../../planning/mvp.md) combines narration, editable captions and visual layers. The [sample recipe](../04-templates/video.yml) simplifies each scene to one shot for dependency testing. The operator can reuse, import or generate artwork for individual layers. Local composition provides motion and transitions.

## Before spending money on media

| Step | Deliverable | Acceptance checks |
|---|---|---|
| `research` | Facts and references linked to the brief | Flag unsupported claims and open questions. For fiction, substitute approved reference material. |
| `script` | Narration, structure, intent and facts used | Check sources, audience and estimated duration. Human approval freezes the version. |
| `plan` | Ordered scenes with stable IDs, text, target duration and visual direction | Check full script coverage, unique IDs, continuity and total duration. Block empty lists. |

Record the approved channel direction and the references each scene uses. Declare dependencies between scenes only when one consumes another’s output. Independent scenes can run in parallel.

## Inside a scene

```mermaid
flowchart LR
    P[Approved plan] --> D[Visual direction]
    P --> V[Voice]
    D --> I[Approved layers]
    I --> C[Composed scene]
    D --> C
    V -->|Duration| C
    V --> L[Captions]
    C --> Q[Inspection]
    L --> Q
    V --> Q
    Q --> A[Assembly after all scenes pass]
```

| Step | What to store | Quality control |
|---|---|---|
| `prompt` | Template version, resolved data, model and structured direction | Subject, action, camera, constraints and known references. Missing references require review. |
| `voice` | WAV, actual duration, language, voice and text version | Open the audio, detect speech and check for cuts. If duration differs significantly, revise text or adapt the plan. |
| `picture` | Layer sources, asset versions, rights and generation settings where applicable | Check channel ownership, permissions, decoding, aspect ratio and consistency with references. |
| `shot` | Layer placements, motion and rendered scene timed to the audio | Check decoding, duration, legibility and continuity. |
| `captions` | Dialogue cues with local start and end times | Check monotonic timestamps, text coverage and captions within audio bounds. |
| `check` | Assessment linked to clip, voice and caption hashes | Separate objective errors, suspected quality issues and artistic preferences. |

For generated layers, record which constraints came from the storyboard, approved channel brief and selected references. A change to one reference should reopen only the work that used it.

## Assessment and repair criteria

| Observation | Initial decision | Response |
|---|---|---|
| Unreadable clip | Block | Check download and integrity before requesting regeneration. If the source is invalid, rerun `shot`. |
| Last caption ends at 5.8 s on 5.0 s of audio | Fail synchronization | Rerun `captions` and reinspect. Preserve voice and visuals. |
| Black screen during a planned transition | Review context | Check editorial intent before paying for regeneration. |
| Possible visual identity mismatch | Request review | Show reference and frame side by side. Record decision and rationale. |
| Required measurement unavailable | Mark inconclusive | Repeat measurement or request assessment. Never treat missing signals as approval. |

Include rule and version, observed value, expected limit, unit, evidence, severity and recommended action in the assessment. Start with deterministic media checks. Add evaluation models once enough accepted and rejected examples exist for calibration. A model can suggest consistency issues. The operator retains creative control.

## From collection to final file

1. **Assembly.** `edit` receives items in plan order. It positions scenes using actual durations, gaps and overlaps. It converts local caption times to global timestamps. The timeline references exact versions of audio, clips, captions and soundtrack.
2. **Rendering.** `render` receives only the resolved timeline and output profile. Create a separate low-cost profile for frequent previews. Store parameters and the final file hash.
3. **Inspection.** `final` compares the file with the timeline and checks audio and video tracks, duration, resolution, synchronization, opening and ending segments. Display the assessment alongside the preview. Bind acceptance to the file hash.
4. **Delivery.** Package the approved file, title, description, thumbnail and cost report for manual upload. Export and recovery must never trigger publication.

### Reuse map

| Change | Preserve | Reconsider |
|---|---|---|
| New image for one scene | Script, voice, captions and other scenes | Clip, scene inspection, assembly and final output |
| New voice of equal duration | Image and clip if they depend only on duration | Alignment, inspection, mixing and final output |
| Music change | All per-scene files | Assembly, rendering and final inspection |
| Assessment rule change | Generated content | Assessments subject to the rule. Reopen approval if needed. |
| Scene reordering | Files for each stable ID | Continuity, timeline, global captions and final output |

A review decision can invalidate approval without changing the media. Revalidating the acceptance record may suffice. Regenerating the file would waste resources.
