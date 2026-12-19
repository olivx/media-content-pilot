# MVP visual generation cost review

**2026-12-18 · Research only.** No paid requests or provider commitments. Recheck prices, commercial rights, quotas and configuration support before a live trial. Prices below are API list prices in USD. Website subscriptions and tools connected to a chat do not establish application access.

## Recommendation for the [sample milestone](roadmap.md)

Keep GPT for writing and visual direction. Compare the existing OpenAI path with one economical still-image provider before adding another integration. Use local motion, labels and transitions for ordinary shots. Price generated motion separately and require explicit authorization before spending. Keep manual imports available.

| Capability | Published rate | Illustrative cost |
|---|---|---|
| [fal FLUX.1 schnell](https://fal.ai/models/fal-ai/flux/schnell) | $0.003 per MP, rounded up per image | 60 outputs at 1280×720 cost $0.18 |
| [fal Z-Image Turbo](https://fal.ai/models/fal-ai/z-image/turbo) | $0.005 per MP | 60 outputs at one billed MP each cost $0.30 |
| [Higgsfield Z-Image Turbo](https://open.higgsfield.ai/models/z-image/turbo/playground) | $0.015 per image at 1K or 2K | 60 outputs cost $0.90 |
| [Runway Gen-4 Image Turbo](https://docs.dev.runwayml.com/guides/pricing/) | 2 credits at $0.01 each | 60 outputs cost $1.20 |
| [OpenAI GPT-Image-2.6 Flare](https://developers.openai.com/api/docs/models/gpt-image-2.6-flare) | $30 per million output image tokens plus inputs | Measure actual request usage for the chosen settings |

Count all generated outputs including rejected versions. Models, resolution labels and editing capabilities vary. The first row assumes one billed megapixel per request. Higher resolution can change the ranking.

## Matched motion comparison

Wan 3.0 image-to-video at 720p, 5 seconds per clip, excluding source images and any extras.

| API | Per second | One clip | Four clips |
|---|---:|---:|---:|
| [Higgsfield](https://open.higgsfield.ai/models/alibaba/wan-3.0/image-to-video/playground) | $0.075 | $0.375 | $1.50 |
| [fal](https://fal.ai/models/alibaba/wan-3.0/image-to-video) | $0.10 | $0.50 | $2.00 |
| [Runway](https://docs.dev.runwayml.com/guides/pricing/) | $0.10 | $0.50 | $2.00 |

Higgsfield saves $0.50 on 20 seconds of matched output. Its [API billing guide](https://higgsfield.ai/creator-hub/help-center/integrations/what-is-the-higgsfield-api) describes a separate prepaid balance, a $5 minimum top-up and preflight estimates. Track deposits separately from actual consumption. Runway also lists Gen-4 Turbo at $0.05 per second, a different model that would need its own quality review.

## Trial when needed

Use three representative requests for a background, a cutout and a continuity-sensitive shot. Hold the brief and target framing constant. Compare OpenAI with one fal option first. Allow at most one correction per request within a preapproved total cap. Stop if the next cost is uncertain. Record usable results, artifacts requiring repair, retries, elapsed time, editing minutes and billing evidence. Divide all charges by accepted outputs. Flag zero approvals as unusable. Compare effort to integrate and maintain each option against projected savings at actual volume.

Keep the simpler existing route if the savings do not justify another integration. Only test motion when the creator identifies a scene that stills cannot convey. No fixed provider choice is required for the product roadmap.
