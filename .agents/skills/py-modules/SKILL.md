---
name: py-modules
description: Design a modular Python monolith and extract a business module into a separately deployed service.
---

Start with business capabilities. Give each module its own domain, use cases, ports, adapters, host registrations and migrations. Publish a narrow contract. Keep tables, entities, ORM sessions and internal handlers private. A single process can host many modules. Use a separate Lagom container per module if bindings overlap.

Use assets/boundary.py as a caller-owned port. Bind the local bridge to the owning module's public operation. Supply the trusted caller context and enforce permissions on internal entry too. Do not introduce HTTP just to cross a package boundary. Share the API registry and verifier at the process boundary. Isolate deployment settings from business logic.

## Extraction

Move the owner and its migrations together. Replace only the caller's bridge with an authenticated transport adapter. Preserve DTO semantics, deadlines, errors and idempotency. Use an outbox for durable event delivery when needed. Keep transactions local. Recheck audience, service identity and delegated workspace access at the receiving boundary.

## Verify

Run the same contract cases against the local bridge and an intercepted remote transport. Test denial, absence, timeout and duplicates. Check imports for cross-module ORM access. Verify one module starts without another module's private settings.
