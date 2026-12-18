---
name: py-host
description: Build a Python process entry point and manage startup and shutdown.
---

Validate the settings required by this process. Create its engine and session registry, initialize mappings once, configure Lagom, then register endpoints or handlers. Keep the owning context alive through execution. Stop accepting work, drain active operations and release resources in reverse order.

Use one operation scope per request, message or independent job. Keep business decisions out of startup hooks.

## Verify

Test startup with missing configuration and shutdown after partial initialization. Check that a worker needs no unrelated web settings.
