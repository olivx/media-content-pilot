# Bot contract — Caption inspection

**Identifier** — `demo.inspect_caption@1`. See the executable example in [demo.py](../06-examples/demo.py). This is one possible rule for the future scene evaluator.

## Reproducible input

```json
{"id":"s02","duration_ms":5000,"caption_end_ms":5800}
```

The ID is stable. Both times are integers in milliseconds. The application must validate the schema before dispatch. The demo assumes trusted data.

## Expected output

```json
{"item":"s02","duration_ms":5000,"decision":"fail","reasons":["caption_drift"]}
```

A caption passes if its end time is positive and within the audio duration. The bot checks only the final timestamp. It does not assess spoken content or individual word timing.

## Effects and recovery

Measurement uses no paid services. The cache key includes the scene record and bot version. A failed check calls for caption adjustment. Missing required fields or invalid output constitute technical failure. The coordinator retains the previous version's assessment.

## Contract cases

| Caption end | Duration | Expected result |
|---|---|---|
| 0 | 5000 | Fail |
| 4950 | 5000 | Pass |
| 5000 | 5000 | Pass |
| 5800 | 5000 | Fail |

Changing units or tolerance requires reviewing the contract version and recalculating affected assessments.
