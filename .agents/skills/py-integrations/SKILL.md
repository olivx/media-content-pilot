---
name: py-integrations
description: Build outbound Python HTTP clients and provider adapters with timeouts, retry rules and paid operation reconciliation.
---

Keep business ports independent of HTTP. Centralize timeout, authentication, headers and error translation. For requests, use HTTPAdapter with bounded retries for transient read failures. Require proven idempotency before replaying writes. For a paid request with an uncertain result, retain the operation ID and reconcile the provider outcome and charge before resubmission. Treat empty success responses separately from JSON.

For authenticated providers, obtain least-privilege tokens from an injected provider. If cached, partition by credential, audience and scope and expire before the token does. Redact sensitive headers, payloads and URL parameters.

## Verify

Use responses for requests or an equivalent intercepted transport. Cover timeout, malformed data, transient failure followed by success, denied credentials and no retry on unsafe writes. Block unexpected external traffic.
