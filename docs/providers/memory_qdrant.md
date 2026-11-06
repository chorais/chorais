# Qdrant Memory Provider — Configuration Surface

Reference memory provider configuration surface, documented using the
[Provider Configuration Blueprint](provider_configuration_blueprint.md).
Evidence basis: ECOS-E-8A Reference Memory Provider Foundation validation
(2026-11-05).

## Provider Identity

```
provider:
  id: qdrant-memory     # registered per deployment via the memory registry
  family: qdrant-memory
  version: 1.0.0
```

Backend: `QdrantMemoryBackend` (`chorais/memory/backends/qdrant_memory.py`),
vector memory backend backed by a Qdrant collection (`MemoryBackend`
protocol). Capabilities: `supports_write`, `supports_filters`,
`supports_embedding`, `supports_vector_search: true`, `storage: qdrant`,
`network: true`, `similarity: cosine`, `persistence: durable`.

## Purpose

Vector, embedding-aware, similarity-oriented memory storage and retrieval.
Primary runtime role: memory provider backend for similarity retrieval.
Dependencies: a reachable Qdrant server (reference validation target
`localhost:6333`) and the `qdrant-client` package.

## Configuration Surface

| Key | Required | Consumed | Default | Behavioural Effect |
|---|---|---|---|---|
| endpoint | Yes (construction channel) | Yes (engine/deployment channel) | — | Qdrant server URL; bound at first connection |
| collection | Yes (construction channel) | Yes (engine/deployment channel) | — | Target collection; created on first write if absent |
| vector_size | No | Yes | 4 | Embedding dimensionality of the collection |
| top_k | No | Yes | 10 | Retrieval cardinality — `limit` of the vector search |
| source (filter) | No | Yes | — | Server-side payload filter on `source` |
| trust_level | Yes (security contract) | Yes (engine) | — | Memory-registry security contract (`security_contract.trust_level`) |

Construction-channel keys (`endpoint`, `collection`, `vector_size`) are
deployment-owned and bound when the backend is built. Declaration-channel
configuration reaches backend **operation** (retrieval), not construction —
the same recorded boundary as the SQLite reference provider (FC-003B
Validation Review).

## Required Keys

```
configuration_requirements:
  required: [endpoint, collection]
```

(Underscore-private attribute satisfaction is supported: the backend exposes
`_endpoint` / `_collection` for admission inspection.)

## Optional Keys

`vector_size` (construction channel); `top_k`, `source` (declaration channel).

## Consumed Keys

- `endpoint`, `collection`, `vector_size` — bound at construction/first
  connection; alter where and how the provider stores and reads memory.
- `top_k` — alters the vector-search limit.
- `source` — alters retrieval filtering (Qdrant `Filter` /
  `FieldCondition(key="source", match=MatchValue(...))`).

## Ignored Keys

None declared. Any key beyond the consumed set supplied in declaration
config is carried (merged and passed through) without behavioural effect —
disclosed here per the consumed-or-disclosed principle; no silent inertness.

## Admission Behaviour

- Missing Required: REJECT (`MemoryMetadataError`, e.g. missing `collection`)
- Malformed: REJECT (malformed requirement shapes fail loudly)
- Unknown: WARN (`X7A02`, status `admitted_with_warnings`)
- Ignored: DISCLOSED (this page)

Memory registrations additionally require a `security_contract` exposing
`trust_level`. The admission outcome is committed as a redacted
`configuration_admission` metadata domain (key names and status only; the
endpoint and collection values are never recorded).

## Provenance Surfaces

- Requirements: `configuration_requirements` on the registry entry.
- Admission Result: redacted `configuration_admission` (`redacted: True`).
- Hydration Result: declaration config enters via scenario execution and the
  canonical `MemoryContext.memory_declarations` field.
- Consumption Result: `memory_retrieve` consumes declaration config for the
  resolved backend; provenance log line
  `config_source=declaration:<alias> keys=[...]` (key names only).

## Runtime Effects

| Key | Runtime Effect |
|---|---|
| top_k | Alters vector-search cardinality (live: 1 entry vs 3 entries from the same collection) |
| source | Alters retrieval filtering (server-side payload filter) |
| vector_size | Fixes collection embedding dimensionality (collection creation) |

## Persistence Semantics

- Connection-restart: durable — a fresh backend instance (new client) reads
  the same collection contents (demonstrated in the E:8A suite).
- Server-restart: durable (Qdrant persistence); retention/recovery
  semantics are not assessed here — lifecycle behaviour belongs to
  ECOS-E:8D.

## Validation Evidence

- ECOS-E-8A Reference Memory Provider Foundation suite
  (`tests/unit/test_ecose8a_reference_memory_providers.py`): registration
  and admission (including `missing required values: collection`
  rejection), live declaration consumption (`top_k` 1 vs 3) against real
  `localhost:6333`, collection creation, vector write, real vector search
  (semantic ranking demonstrated), mutate (upsert overwrite),
  persistence-across-connections, `filters.source` server-side filtering,
  provenance visibility, secret redaction.
- Last validation date: 2026-11-05.

## Known disclosures

- Point identity uses `uuid5` of the entry id (Qdrant requires UUID/uint
  point ids); entry ids are preserved in the payload (`entry_id`).
- `memory_retrieve` against `MemoryBackend`-protocol backends without
  declarations fails with `MemoryRetrievalError` (pre-existing positional
  convention gap, FC-003B honest finding F-1 — recorded baseline evidence,
  not repaired here).
- Declaration config beyond the consumed set is carried, not filtered
  (Filtered posture is Reserved — Not Implemented).
- Retrieval is similarity-ranked (cosine) with index-state dependence —
  fidelity conditions are represented but not yet consumed (AE-7 — Remain
  Open; designated consumer ECOS-E:8).
