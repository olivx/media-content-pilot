---
name: py-consumer
description: Build Python message handlers with per-delivery scope and explicit acknowledgment.
---

Register the base handler's public handle method. It opens a fresh operation scope and invokes the concrete handler. Validate the envelope and sender, translate the payload into use-case arguments and acknowledge according to transport semantics after durable success.

Keep a stable deduplication key across deliveries and a different session key on each attempt. Distinguish transient failures from invalid messages.

## Verify

Deliver the same event twice and verify one durable effect. Inject a failure before commit and process another message in the same worker with a clean session.

## Dispatch template

Adapt assets/delivery.py with Lagom. Bind Work to the contextual session boundary and IndexRevision to the business operation. Validate sender, workspace, schema and version before constructing Notice. Reject unknown types. Register the bound handle method. Acknowledge only after successful return. The use case owns the commit. Raise on application failure so the boundary can roll back. Treat poison messages separately from retryable errors. Record handler name, correlation ID and failure counts without logging payloads. Deduplicate the stable event ID atomically with the effect.
