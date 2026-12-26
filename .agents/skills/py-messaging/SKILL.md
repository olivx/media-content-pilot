---
name: py-messaging
description: Implement Python queue consumers, acknowledgments, replay handling and transactional outbox delivery.
---

Use this workflow when message delivery is part of the requested behavior. Separate the stable event ID used for deduplication from a fresh operation scope for each attempt.

## Consumers

Validate sender, envelope, schema and version before dispatch. Reject unknown message types. Register the base handler's public handle method and translate validated payloads into use-case inputs. For Lagom, adapt [the dispatch example](assets/delivery.py). Bind Work to the session boundary and IndexRevision to the business operation.

Record deduplication atomically with the effect. Acknowledge after durable success. On failure propagate the error to the boundary for rollback and distinguish poison messages from retryable failures. Log correlation IDs and failure counts without payloads. Test duplicate delivery and recovery on a clean session.

## Transactional outbox

When an external event must be recorded atomically with a state change, persist a pending message in the same transaction. Include an event ID, payload version and creation time. Claim bounded batches, recover expired claims and mark completion after broker confirmation.

Exercise rollback, concurrent publishers and a crash after publication using a disposable database and intercepted effects. Confirm replay does not duplicate the business effect.
