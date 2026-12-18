---
name: py-api-access
description: Enforce resource ownership and organization boundaries in Python APIs.
---

Use a route-level policy to verify membership against trusted identity. Treat path identifiers as untrusted input. Include the authorized organization in the repository predicate for reads and writes. Keep identity plumbing out of the action signature. Apply a consistent disclosure policy for forbidden or absent records.

## Verify

Create records for two organizations in a real database. Verify a caller cannot read or modify another organization's record even with a valid scope.

## Permission matrix

Use assets/access_cases.py to drive a mounted API test. Each identity must come from a test verifier. Include a valid identity whose grant applies only to another workspace. Combine workspace and permission in one grant to prevent mixing roles across memberships. Check resource ownership again in persistence. A workspace ID in a URL is only a requested target.
