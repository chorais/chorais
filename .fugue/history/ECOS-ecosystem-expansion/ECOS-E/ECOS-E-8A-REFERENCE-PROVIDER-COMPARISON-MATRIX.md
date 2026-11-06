# ECOS-E:8A — Reference Provider Comparison Matrix

Addendum A3 template, fully populated with evidence-backed results
(2026-11-05). Every commission `TBD` is replaced by an evidenced value or
an explicit evidence-backed deferral to the stage that owns the concern.

| Capability | SQLite | Redis | Qdrant |
|---|---|---|---|
| Local Execution | ✓ (file-backed; no service) | Optional (server can run locally; provider is network client) | Optional (same posture) |
| Remote Execution | ✗ (construction-channel path only) | ✓ (`localhost:6379` live-validated) | ✓ (`localhost:6333` live-validated) |
| Durable Storage | ✓ (file on disk; reopen-from-disk proven) | Configurable (connection-restart proven; server-restart depends on Redis RDB/AOF config — E:8D) | ✓ (collection survives fresh-client read-back) |
| Hot Memory | Limited (durable, recency-ordered) | ✓ (hot, shared, network-backed) | ✓ (hot, similarity-oriented) |
| Structured Records | ✓ (row schema: id/text/source/timestamp/embedding/metadata) | ✓ (JSON entry records + timestamp index) | Limited (payload map; point ids are uuid5-of-entry-id, entry id preserved in payload) |
| Vector Retrieval | ✗ (deterministic hash embed stored; not searched) | Optional (not implemented — `supports_vector_search: false`, disclosed) | ✓ (cosine vector search; semantic ranking demonstrated) |
| Similarity Search | ✗ | Optional (same posture) | ✓ (cosine; nearest entry ranked first under live search) |
| Replay Support | Not exercised — replay interaction is E:8D scope (zset/row storage carries no replay semantics; nothing demonstrated) | Same evidence posture | Same evidence posture |
| Mutation Support | ✓ (same-id upsert overwrite demonstrated) | ✓ (same-id upsert overwrite demonstrated, live) | ✓ (same-id point upsert demonstrated, live) |
| Provenance Visibility | ✓ (redacted admission domain + declaration-origin consumption log lines) | ✓ (same; host value verified absent from serialized metadata) | ✓ (same; endpoint/collection values verified absent) |
| Admission Validation | ✓ (missing-required REJECT; malformed REJECT; undeclared WARN `X7A02`; redacted outcome) | ✓ (missing `host` REJECT demonstrated) | ✓ (missing `collection` REJECT demonstrated) |
| Configuration Consumption | ✓ (declaration `top_k` 1-vs-3 behavioural change) | ✓ (live declaration `top_k` 1-vs-3 behavioural change) | ✓ (live declaration `top_k` 1-vs-3 behavioural change) |
| FC-004 Governance | ✓ (Reject/Warn adopted; Ignore disclosed; Filtered Reserved — carried-not-filtered disclosed in blueprint) | ✓ (same posture) | ✓ (same posture) |
| Blueprint Produced | ✓ (`docs/providers/memory_sqlite.md`) | ✓ (`docs/providers/memory_redis.md`) | ✓ (`docs/providers/memory_qdrant.md`) |

## Notes

- **Replay Support** is the only row whose evidence is a scoped deferral
  rather than a demonstrated behaviour: no reference backend implements
  replay semantics, and replay×memory interaction is commissioned to
  ECOS-E:8D. The row is populated with that evidence-backed deferral, not
  a `TBD`.
- **Vector/Similarity for Redis** is recorded as Optional-and-Not-
  Implemented: the `MemoryBackend` protocol surface permits it
  (embeddings are stored) but the reference provider does not consume the
  query text — disclosed in its blueprint (consistent with the AE-7
  pressure family; Remain Open).
- Cross-provider embedding comparability is preserved: all three backends
  use the identical deterministic hash-embedding algorithm (same 4-dim
  construction), so scores are comparable across providers in future
  composition/sharing work (E:8C).
