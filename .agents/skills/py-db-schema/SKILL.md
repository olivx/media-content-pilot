---
name: py-db-schema
description: Describe SQLAlchemy Core tables, keys, custom types and indexes.
---

Keep one MetaData for related tables in the adapter. Define key generation, nullability, foreign keys and indexes from actual access patterns. Use callable JSON defaults. Distinguish Python defaults from server defaults. FetchedValue describes a value produced by the database and requires matching DDL.

For binary UUID storage, isolate conversion in a TypeDecorator. Define byte order and round-trip format. Keep binary representations outside the domain.

## Verify

Compare generated metadata with migrated tables. Test UUID round trips, optional values, duplicate keys and referential integrity on a real database.
