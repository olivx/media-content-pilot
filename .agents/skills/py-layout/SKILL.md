---
name: py-layout
description: Organize Python packages when adding a feature or separating architectural layers.
---

Place entities, errors, ports and use_cases under domain. Group concrete integrations under adapters by technology. Put entry points under host/api, host/consumer or host/console. Share typed settings only when multiple processes need them.

For a publishing workflow, the policy belongs in domain/entities, the publish operation in domain/use_cases, the storage contract in domain/ports and SQL in adapters/sql. Create directories only when adding a real module.

## Verify

Check that imports point inward toward business contracts. A worker should start without importing the API.

For multiple business capabilities, put the hexagonal layout inside each module. Expose explicit contracts and register hosts from the composition root. Keep dependencies between modules behind caller-owned ports so local calls can move to a remote implementation independently.
