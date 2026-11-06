# ECOS-E-FC-005 — Provider Memory Report

**Work Unit:** ECOS-E-FC-005 — Execution Memory Boundary Assessment
**Assessment Area:** F-2 Provider Memory
**Tranche:** ECOS-E
**Classification:** Assessment — evidence only
**Authority:** figurativelycthulhu (closure reserved)

---

## What Provider Memory Is

Provider memory is the **storage-oriented, provider-backed memory layer**:
validated providers behind a uniform protocol, resolved through the
registry and configured through the FC-003B declaration pathway.

| Component | Role | File |
|---|---|---|
| `MemoryBackend` protocol | Uniform context-free surface: `retrieve(query, *, top_k, filters)` / `write(entry)` | `chorais/memory/backend.py` |
| `MemoryEntry` | The storage record: `id, text, source, timestamp, embedding, metadata` | `chorais/memory/models.py` |
| `SQLiteMemoryBackend` | Local/durable/file-backed; KV store (`memory_kv`) with `namespace`+`key` | `chorais/memory/backends/sqlite_memory.py` |
| `RedisMemoryBackend` | Remote/hot/shared; prefix-partitioned | `chorais/memory/backends/redis_memory.py` |
| `QdrantMemoryBackend` | Vector/similarity; collection-partitioned | `chorais/memory/backends/qdrant_memory.py` |
| Registry hub | Registration (`register_durable_backend` / `register_vector_backend`), capabilities, `configuration_requirements` + `configuration_admission` metadata | `chorais/memory/registry.py`, hub |
| Declaration pathway | `memory_declarations` → provider + config → admission → hydration → runtime consumption (FC-003B G-2, E:8A-validated) | `chorais/memory/runtime.py` |

## What Provider Memory Owns

- **The persisted record.** Once `backend.write` commits, the provider owns
  the stored state — durable across executions, connections, processes
  (within substrate semantics; Redis server-restart durability is
  configuration-dependent — E:8D consumer).
- **The namespace.** De-facto namespace = declaration configuration
  (Redis `prefix`, Qdrant `collection`, SQLite db file / in-file KV
  namespace) — E:8B finding, unchanged.
- **Not** the lifecycle of any execution's view of the data (see Boundary
  Report).

## What Provider Memory Stores

- `MemoryEntry` records: semantic text + deterministic-id + source +
  timestamp + embedding + metadata. **No execution identity field** — the
  record is execution-blind by construction.
- SQLite additionally stores structured KV pairs under explicit
  `namespace`/`key` (a second storage mode within one provider).

## How Provider Memory Is Identified

| Identity | Nature |
|---|---|
| Entry `id` | Caller-supplied, deterministic or arbitrary — the collision surface within a namespace (E:8B P-B2) |
| Entry `source` | Provenance label (e.g. writer persona name), advisory |
| Declaration namespace | Substrate partition (prefix/collection/db) — identifies the *space*, not the writer |
| Registry name + `configuration_admission` | Identifies the provider, not the memory |

## Identity Carriage Status (MEM-4 provider side)

The provider layer is structurally **ready to carry** execution identity —
`MemoryEntry.metadata` is an open dict round-tripped by every validated
provider — but **nothing in the platform populates it** with execution
identity today:

- `memory_writeback` builds plain dicts (`persona/timestamp/value/mode`)
  that are not `MemoryEntry` records and carry no execution identity.
- The stage-executor family never touches providers at all (see Bridge
  Report).

## Relationship to the Registry (MEM-2)

Provider memory is the **only memory layer visible to the programme's
governance machinery** (FC-003/004 admission, governance postures,
blueprints, validation matrices — all E:8A-validated against this layer).
Execution memory, by contrast, sits below governance except on the
stage-executor surface (which has its own internal governance enforcer).

## Acceptance Matrix Coverage

| ID | Requirement | Status |
|---|---|---|
| MEM-2 | Provider memory mapped | ✅ Protocol, entries, three providers, registry, declaration pathway |
| MEM-4 | Identity carriers identified | ✅ Table above; carrier-ready (`metadata`), carrier-empty (nothing populates it) |

**Contract state unchanged:** no implementation authority exercised; closure
and disposition remain authority acts awaiting the Authority.
