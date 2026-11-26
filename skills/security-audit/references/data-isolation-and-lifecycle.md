# Data isolation and lifecycle

## Control checks

- Bind tenant and object ownership to the authenticated principal. Apply the same scope to list, search, direct lookup, bulk operations, and background work.
- Preserve access scope in caches, indexes, analytics, exports, and other derived data. Review cache keys, queries, generated links, and any fields returned by serializers.
- Authorize backup, restore, migration, and export against their source and destination scopes. Track ownership, retention, and encryption across copied data.
- Apply deletion and revocation to derived records, shared links, queued work, and restored data according to the documented lifecycle. Check ordering and retry behavior where a change spans storage systems.

## Source evidence

Read data access code, row policies, serializers, job definitions, migration scripts, and existing lifecycle assertions. Record unknown database grants, backup schedules, and external retention settings.
