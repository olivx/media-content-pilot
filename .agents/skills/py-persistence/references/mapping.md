# Tables and mappings

## Tables

Keep one MetaData for related tables in the adapter. Define key generation, nullability, foreign keys and indexes from actual access patterns. Use callable JSON defaults. Distinguish Python defaults from server defaults. FetchedValue describes a value produced by the database and requires matching DDL.

For binary UUID storage, isolate conversion in a TypeDecorator. Define byte order and round-trip format. Keep binary representations outside the domain.

### Verify

Compare generated metadata with migrated tables. Test UUID round trips, optional values, duplicate keys and referential integrity on a real database.

## Mappings

Share the schema MetaData with an ORM registry. Call map_imperatively once per class during initialization. Specify relationship ownership, loading and cascade semantics deliberately. Keep table objects and ORM imports outside the entity.

Select a loading strategy based on the fields needed by the use case. Keep server-generated timestamps out of manual update assignments.

### Verify

Persist and reload in distinct real sessions. Exercise absent and multiple children and access the returned result after cleanup without extra SQL.
