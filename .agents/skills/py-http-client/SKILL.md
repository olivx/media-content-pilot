---
name: py-http-client
description: Build Python adapters for outbound HTTP with requests, timeouts and safe retries.
---

Keep business ports independent of HTTP. Centralize timeout, authentication, headers and error translation. Use HTTPAdapter with a bounded Retry policy for transient read failures. Require proven idempotency before replaying writes. Treat empty success responses separately from JSON.

Obtain least-privilege tokens from an injected provider. If cached, partition by credential, audience and scope and expire before the token does. Redact sensitive headers, payloads and URL parameters.

## Verify

Use responses for requests or an equivalent intercepted transport. Cover timeout, malformed data, transient failure followed by success, denied credentials and no retry on unsafe writes. Block unexpected external traffic.
