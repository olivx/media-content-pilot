# System architecture

**Accepted direction** — Build a modular monolith in a monorepo. The first deployment target is one local machine. The [decision register](../decisions/README.md) explains the choices and their revision triggers. See [status](../planning/status.md) for implementation progress.

## Intended system

```mermaid
flowchart TD
    User[Operator] --> Studio[React studio]
    Studio --> API[FastAPI host]
    CLI[Command host] --> Use[Application use cases]
    API --> Use
    Use --> Domains[Domain rules]
    Use --> Ports[Ports]
    Adapters[Adapters] -. implement .-> Ports
    Adapters --> DB[(PostgreSQL)]
    Adapters --> Files[Local storage]
    Adapters --> Run[Workflow runtime to evaluate]
    Run --> Bots[Local capabilities and isolated bots]
    Bots --> Providers[Proxy or direct provider APIs]
```

Hosts construct adapters and inject them into use cases. Diagram arrows show responsibilities and runtime interactions. The [domain map](../product/domains.md) defines ownership independently of process boundaries.

## Boundaries

- Keep entities as data-only dataclasses. Use cases enforce business rules, with dedicated validation functions where useful. Define replaceable capabilities through abstract base classes. Infrastructure implements the ports. Hosts own wiring, lifecycle and delivery.
- Prefer consumer-defined ports for cross-domain reads that need isolation. A direct import of a stable public interface is acceptable for simple local calls. Avoid cycles and reads of another module's private tables.
- Use one Python environment for compatible backend modules. A bot may run in process, in a separate environment or through a remote adapter. Introduce a separate deployment or language only for a measured dependency, performance or operational need.
- Keep framework details out of domain contracts. Expose API data through explicit schemas. The studio consumes the API. Consider client generation from OpenAPI when the contract stabilizes.

## Local operations

Use Docker Compose for local infrastructure. Start with PostgreSQL and local storage. Store logical references, content hashes, media type and size in the database. Resolve physical paths in the storage adapter. Stage files, validate them and publish references only after verification. Check references before cleanup. A future object store can implement the same capabilities.

Local resources favor inexpensive composition, inspection and editing. Evaluate external model calls first, including CLIProxyAPI where compatible. Compare direct APIs, rented compute and owned hardware by cost per accepted result. Keep credentials outside prompts, logs and versioned settings. Revisit authentication, network exposure and access controls before remote use.

## Reading path

- [Execution, review and accounting](execution.md)
- [Engineering conventions and proposed layout](../engineering/README.md)
- [Sample recipes](04-templates/README.md) and [runnable lab](06-examples/README.md)
- [Scene production and selective repair](03-video/01-production.md)
- [Example contracts and procedures](07-documentation/README.md)
