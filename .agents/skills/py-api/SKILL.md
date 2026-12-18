---
name: py-api
description: Register FastAPI resource classes with centralized authentication and explicit permission coverage for each action.
---

Read the example templates in assets together. Use them as sibling modules or update imports for the target package. They require FastAPI and Lagom. Run pytest on assets/test_resources.py with httpx installed.

## Resource registration

Bind the business port to a real adapter in Lagom. Resolve resource classes once during assembly. Keep the endpoint stateless. Only request data goes into action arguments. Map domain exceptions centrally. Install the session middleware at the host boundary. Resolve the current session in repositories.

Adapt the member path converters and action table to each module. Declare permissions for exactly the methods implemented. Keep one registry across modules. The global gate checks the matched route template and method. The startup inventory rejects additions outside the registry. Always run ASGI lifespan. Disable runtime route mutation. Mounted apps, raw Starlette routes, WebSockets and docs require separate protection. This template exposes none of them.

## Verification

Exercise every registered method without credentials and with the wrong workspace. Require an explicit reviewed change to introduce a public surface. Test a forgotten policy and an extra route. Swap the verifier at assembly and run the same route suite again.
