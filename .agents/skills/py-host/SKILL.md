---
name: py-host
description: Wire Python hosts with Lagom, startup, shutdown, typed settings and local CLI entry points.
---

Build the container at the host composition root. Validate only the settings this process consumes. Create shared resources, initialize mappings once, bind ports to adapters and resolve typed constructors before registering routes or handlers. Keep container lookups in the host. Use separate module containers only if bindings conflict.

When the process uses persistence, supply the engine or test connection before registration. Share one session factory across middleware, repositories and the transaction port. Open a scope per request, delivery or independent job. Resolve concrete sessions inside that scope.

On shutdown, drain active work and release resources in reverse order. Check startup failure, cleanup after partial initialization and isolation across two operations and two application instances.

- For environment changes, read [typed settings](references/settings.md).
- For command-line entry points, read [CLI operations](references/cli.md).
