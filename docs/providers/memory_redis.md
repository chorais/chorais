# Redis Memory Provider — Configuration Surface

Reference memory provider configuration surface, documented using the
[Provider Configuration Blueprint](provider_configuration_blueprint.md).
Evidence basis: ECOS-E-8A Reference Memory Provider Foundation validation
(2026-11-05).

## Provider Identity

```
provider:
  id: redis-memory      # registered per deployment via the memory registry
  family: redis-memory
  version: 1.0.0
```

Backend: `RedisMemoryBackend` (`chorais/memory/backends/redis_memory.py`),
deterministic JSON memory backend backed by Redis (`MemoryBackend` protocol).
Capabilities: `supports_write`, `supports_filters`, `supports_embedding`,
`supports_vector_search: false`, `storage: redis`, `network: true`,
`persistence: configurable`.

## Purpose

Hot, shared, network-backed memory storage and retrieval across processes
and nodes. Primary runtime role: memory provider backend. Dependencies: a
reachable Redis server (reference validation target `localhost:6379`).

## Configuration Surface

| Key | Required | Consumed | Default | Behavioural Effect |
|---|---|---|---|---|
| host | Yes (construction channel) | Yes (engine/deployment channel) | — | Redis server host; bound at first connection |
| port | No | Yes | 6379 | Redis server port; bound at first connection |
| prefix | No | Yes | `chorais-memory` | Key namespace (`{prefix}:entry:{id}`, `{prefix}:index`); isolates datasets on a shared server |
| socket_timeout | No | Yes | 5.0 | Client socket timeout in seconds |
| top_k | No | Yes | 10 | Retrieval cardinality — number of entries returned |
| source (filter) | No | Yes | — | Restricts retrieval to entries with a matching `source` |
| trust_level | Yes (security contract) | Yes (engine) | — | Memory-registry security contract (`security_contract.trust_level`) |

Construction-channel keys (`host`, `port`, `prefix`, `socket_timeout`) are
deployment-owned and bound when the backend is built. Declaration-channel
configuration reaches backend **operation** (retrieval), not construction —
the same recorded boundary as the SQLite reference provider (FC-003B
Validation Review).

## Required Keys

```
configuration_requirements:
  required: [host]
```

(Underscore-private attribute satisfaction is supported: the backend exposes
`_host` for admission inspection.)

## Optional Keys

`port`, `prefix`, `socket_timeout` (construction channel); `top_k`, `source`
(declaration channel).

## Consumed Keys

- `host`, `port`, `prefix`, `socket_timeout` — bound at construction/first
  connection; alter where and how the provider stores and reads memory.
- `top_k` — alters retrieval cardinality.
- `source` — alters retrieval filtering.

## Ignored Keys

None declared. Any key beyond the consumed set supplied in declaration
config is carried (merged and passed through) without behavioural effect —
disclosed here per the consumed-or-disclosed principle; no silent inertness.

## Admission Behaviour

- Missing Required: REJECT (`MemoryMetadataError`, e.g. missing `host`)
- Malformed: REJECT (malformed requirement shapes fail loudly)
- Unknown: WARN (`X7A02`, status `admitted_with_warnings`)
- Ignored: DISCLOSED (this page)

Memory registrations additionally require a `security_contract` exposing
`trust_level`. The admission outcome is committed as a redacted
`configuration_admission` metadata domain (key names and status only; the
host value is never recorded).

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
| top_k | Alters retrieval cardinality (live: 1 entry vs 3 entries from the same dataset) |
| source | Alters retrieval filtering |
| prefix | Partitions datasets on a shared Redis server |

## Persistence Semantics

- Connection-restart: durable — a fresh backend instance (new connection)
  reads the same dataset (demonstrated in the E:8A suite).
- Server-restart: **Configurable** — depends on the Redis server's
  persistence configuration (RDB/AOF). Not assessed here; lifecycle and
  persistence semantics belong to ECOS-E:8D.

## Validation Evidence

- ECOS-E-8A Reference Memory Provider Foundation suite
  (`tests/unit/test_ecose8a_reference_memory_providers.py`): registration
  and admission (including `missing required values: host` rejection),
  live declaration consumption (`top_k` 1 vs 3) against real
  `localhost:6379`, write/read/mutate/persist-across-connections,
  `filters.source` retrieval, provenance visibility, secret redaction.
- Last validation date: 2026-11-05.

## Known disclosures

- `memory_retrieve` against `MemoryBackend`-protocol backends without
  declarations fails with `MemoryRetrievalError` (pre-existing positional
  convention gap, FC-003B honest finding F-1 — recorded baseline evidence,
  not repaired here).
- Declaration config beyond the consumed set is carried, not filtered
  (Filtered posture is Reserved — Not Implemented).
- Retrieval is recency-ordered (timestamp DESC, id ASC), not
  similarity-ranked; `RedisMemoryBackend` does not consume the query text.
  Fidelity-bearing retrieval pressures remain recorded (AE-7 — Remain Open).
