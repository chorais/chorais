# SQLite Memory Provider — Configuration Surface

Reference memory provider configuration surface, documented using the
[Provider Configuration Blueprint](provider_configuration_blueprint.md).
Evidence basis: FC-003B implementation and live validation review
(2026-11-05).

## Provider Identity

```
provider:
  id: sqlite-memory     # registered per deployment via the memory registry
  family: sqlite-memory
  version: 1.0.0
```

Backend: `SQLiteMemoryBackend` (`chorais/memory/backends/sqlite_memory.py`),
deterministic durable JSON memory backend using SQLite (`MemoryBackend`
protocol). Capabilities: `supports_write`, `supports_filters`,
`supports_embedding`, `supports_json_crud`, `supports_vector_search: false`,
`storage: sqlite`.

## Purpose

Durable memory storage and retrieval (entries, scored retrieval, JSON
key/value records). Primary runtime role: memory provider backend.
Dependencies: a writable SQLite database path supplied by the deployment.

## Configuration Surface

| Key | Required | Consumed | Default | Behavioural Effect |
|---|---|---|---|---|
| db_path | Yes (construction channel) | Yes (engine/deployment channel) | — | Storage location; bound at backend construction |
| top_k | No | Yes | 10 | Retrieval cardinality — number of entries returned |
| source (filter) | No | Yes | — | Restricts retrieval to entries with a matching `source` |
| trust_level | Yes (security contract) | Yes (engine) | — | Memory-registry security contract (`security_contract.trust_level`) |

`db_path` is a **construction-channel** key: it is deployment-owned and
bound when the backend is built. Declaration-channel configuration reaches
backend **operation** (retrieval), not construction — a recorded boundary
from the FC-003B Validation Review.

## Required Keys

```
configuration_requirements:
  required: [db_path]
```

(The FC-003B reference registration declared exactly this; underscore-
private attribute satisfaction is supported.)

## Optional Keys

`top_k`, `source` — plus any deployment-declared optional keys.

## Consumed Keys

- `top_k` — alters retrieval cardinality (`LIMIT` on the retrieval query).
- `source` — alters retrieval filtering (`WHERE source = ?`).

## Ignored Keys

None declared. Any key beyond the consumed set supplied in declaration
config is carried (merged and passed through) without behavioural effect —
disclosed here per the consumed-or-disclosed principle; no silent
inertness.

## Admission Behaviour

- Missing Required: REJECT (`MemoryMetadataError`, e.g. missing `db_path`)
- Malformed: REJECT (malformed requirement shapes fail loudly)
- Unknown: WARN (`X7A02`, status `admitted_with_warnings`)
- Ignored: DISCLOSED (this page)

Memory registrations additionally require a `security_contract` exposing
`trust_level`. The admission outcome is committed as a redacted
`configuration_admission` metadata domain (key names and status only).

## Provenance Surfaces

- Requirements: `configuration_requirements` on the registry entry.
- Admission Result: redacted `configuration_admission` (`redacted: True`).
- Hydration Result: declaration config enters via scenario execution and
  the canonical `MemoryContext.memory_declarations` field.
- Consumption Result: memory retrieval consumes declaration config for the
  resolved backend; provenance log line
  `config_source=declaration:<alias> keys=[...]` (key names only).

## Runtime Effects

| Key | Runtime Effect |
|---|---|
| top_k | Alters retrieval cardinality (live: 1 entry vs 3 entries from the same store) |
| source | Alters retrieval filtering |

## Validation Evidence

- ECOS-E-8A Reference Memory Provider Foundation suite
  (`tests/unit/test_ecose8a_reference_memory_providers.py`, 2026-11-05):
  registration/admission revalidated; declaration consumption (`top_k` 1
  vs 3); write/read/mutate; persistence-across-instances;
  `filters.source` retrieval; provenance visibility; secret redaction.
- FC-003B Validation Review (2026-11-05): declared `top_k` altered durable
  SQLite retrieval behaviour (1 vs 3 entries) with durability proven by
  reopening the store from disk (V-2, consumed); negative admission
  live-demonstrated. Suite:
  `tests/unit/test_ecose_fc003b_configuration_consumption.py` (16/16),
  including the durable end-to-end consumption test.
- Last validation date: 2026-11-05.

## Known disclosures

- `memory_retrieve` against `MemoryBackend`-protocol backends without
  declarations fails with `MemoryRetrievalError` (pre-existing positional
  convention gap, FC-003B honest finding F-1 — recorded baseline evidence,
  not repaired in FC-003B and not repaired here).
- Declaration config beyond the consumed set is carried, not filtered
  (Filtered posture is Reserved — Not Implemented).
