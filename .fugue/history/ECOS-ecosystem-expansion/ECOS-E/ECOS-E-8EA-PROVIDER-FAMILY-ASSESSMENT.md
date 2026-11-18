# ECOS-E:8EA — Provider Family Assessment

Work Unit: ECOS-E:8EA
Status: Executed — awaiting authority disposition

## Question

Is Provider Memory context-free (ADR-0109 / AP-6), and does it conform to the
canonical contract without requiring execution awareness?

## Findings

### P1 — Context-freedom: VERIFIED (PRV-1, PRV-2 PASS)

Grep across all of `chorais/memory/` for
`ExecutionContext|PersonaRuntimeContext|request_id|correlation_id|runtime_handle|execution_context`
→ **zero matches**. Per-backend verdicts:

| Backend | File | Context-free | Notes |
|---|---|---|---|
| `SQLiteMemoryBackend` | `backends/sqlite_memory.py:15` | ✓ | Subclasses protocol |
| `RedisMemoryBackend` | `backends/redis_memory.py:40` | ✓ | Duck conformance only (does not subclass; docstring claims conformance) |
| `QdrantMemoryBackend` | `backends/qdrant_memory.py:38` | ✓ | Duck conformance only |
| `InMemoryMemoryBackend` | `backends/in_memory.py:15` | ✓ | Subclasses; unused in production wiring but registered (`memory/__init__.py:9-13`, `scripts/regenerate_core_hashes.py:216,222`) and test-exercised |
| `FaissVectorMemoryBackend` | `backends/faiss_vector_memory.py:15` | ✓ | **Fifth backend — absent from prior inventories** (INV-8EA-5) |

The protocol docstring itself codifies caller-resolved context
(`backend.py:5-8`); `memory/pipeline.py:25-35` explicitly assigns context
construction to the caller. **The provider membrane is clean.**

### P2 — Contract shape (PRV-3)

Canonical protocol (`memory/backend.py:57-183`) is **five methods**:
`embed`, `retrieve` (keyword-only `top_k`/`filters`), `score`, `write(entry)`,
`capabilities`. There is **no** `read`, `search`, or `delete` in the contract;
the JSON CRUD surface (`write_json/read_json/search_json/delete_json`) is
duck-typed outside the protocol (`memory_runtime.py:225,265,327,379`).
`assert_backend_conformance` (`backend.py:189-206`) checks protocol methods only.

### P3 — Recorded behavioural defects (conformant-but-defective)

1. **Namespace-unsafe fallback (INV-8EA-2, augmented):** SQLite/Redis/Qdrant
   `retrieve` honour `source` but silently ignore `namespace`/`key` filters
   (`sqlite_memory.py:44-53`; `redis_memory.py:91-101`; `qdrant_memory.py:77-84`).
   Redis additionally **discards the query** (`del query`, `redis_memory.py:88`),
   returning recency-ordered entries. Since Redis/Qdrant lack native
   `read_json`/`search_json`, the `retrieve` fallback (`memory_runtime.py:269-277,
   331-339`) is their **only** JSON path — wrong-key reads and cross-persona
   candidate leakage are possible. Routes to roadmap Phase 3.
2. **Deletion divergence (PF-MEM-004, sharpened):** SQLite `delete_json`
   (`sqlite_memory.py:152-158`) removes only the `memory_kv` row while `write`
   mirrors namespace/key entries into **both** `memory_entries` and `memory_kv`
   (`sqlite_memory.py:66-97`) — the mirrored `MemoryEntry` survives deletion
   (InMemory correctly pops both, `in_memory.py:126`). Redis/Qdrant/Faiss-less
   surfaces: Redis and Qdrant have no `delete_json` at all; `MemoryRuntime.delete_json`
   silently no-ops (`deleted = False`, `memory_runtime.py:379-383`) unless
   `required=True`. Routes to roadmap Phase 2.
3. **No TTL/retention machinery:** zero matches for `ttl|retention|expire|purge|archive|evict`
   across `chorais/memory/` — only `updated_at` bookkeeping
   (`sqlite_memory.py:112`), never used for expiry. Consistent with PF-MEM-004
   and E:8E retention findings.

### P4 — Registry: context-free (CONFIRMED)

Admission validates declarations against the adapter's configuration snapshot
(`memory/registry.py:316-369`); selection is name+kind keyed (`registry.py:204-214`);
hub hydration is pure name-keyed delegation (`execution/hub.py:1796-1804`).
No execution-aware concern participates in negotiation. FC-003B posture holds.

### P5 — MemoryEntry shape (CONFIRMED)

Frozen dataclass: `id/text/source/timestamp/embedding/metadata` with
free-form immutable-view metadata (`memory/models.py:158-190`). No structured
identity field exists; persona identity reaches records only as the namespace
string inside `metadata["namespace"]` (`memory/adapter.py:121-127`) — carriage
absence confirmed from the provider side as well.

## Verdict

Provider family: **context-free and execution-blind — PASS (PRV-1, PRV-2).
Contract conformance holds for protocol methods; JSON CRUD is duck-typed
outside the contract; three behavioural defect classes of record, all already
routed to ratified roadmap phases. Providers claim no Boundary responsibility.**
