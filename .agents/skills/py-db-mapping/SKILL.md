---
name: py-db-mapping
description: Map plain domain classes to existing SQLAlchemy tables imperatively.
---

Share the schema MetaData with an ORM registry. Call map_imperatively once per class during initialization. Specify relationship ownership, loading and cascade semantics deliberately. Keep table objects and ORM imports outside the entity.

Select a loading strategy based on the fields needed by the use case. Keep server-generated timestamps out of manual update assignments.

## Verify

Persist and reload in distinct real sessions. Exercise absent and multiple children and access the returned result after cleanup without extra SQL.
