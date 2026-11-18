# ECOS-E:8E — Deletion Capability Strategy Report

Tranche: ECOS-E:8E — Area E8E-6 (Deletion Capability Strategy) — LIF-1, LIF-4 (provenance strategy)
Status: Advisory — awaiting authority closure
Normative authority: PF-MEM-004; ADR-0109; ADR-0113 Principles 6/7/8; Ratification Act Additional Clarification

## 1. Current state (evidence — PF-MEM-004 confirmed exact)

- **Protocol has no delete.** `MemoryBackend` is exactly
  `embed/retrieve/score/write/capabilities` (`chorais/memory/backend.py`
  L92–169); no delete member, no `supports_delete` capability key.
- **`MemoryRuntime.delete_json` silently no-ops** for backends lacking
  `delete_json` (`memory_runtime.py` L366–404: `getattr(backend,
  "delete_json", None)`; not callable → `deleted = False`, raised only if
  `required=True`).
- **Backend alignment:**
  - `InMemoryMemoryBackend.delete_json` — full (kv + entries twins),
    returns `existed` (`backends/in_memory.py` L121–127).
  - `SQLiteMemoryBackend.delete_json` — **divergent**: deletes only the
    `memory_kv` twin (`DELETE FROM memory_kv WHERE namespace = ? AND
    key = ?`, `backends/sqlite_memory.py` L152–158); the provenance-rich
    `memory_entries` twin survives orphaned.
  - `FaissVectorMemoryBackend.delete_json` — full
    (`backends/faiss_vector_memory.py` L132–139).
  - `RedisMemoryBackend` — **no delete at all** (keys `{prefix}:entry:{id}`
    + index zset, `backends/redis_memory.py` L116–140).
  - `QdrantMemoryBackend` — **no delete at all** (points upserted, no
    deletion path, `backends/qdrant_memory.py` L120–149).

## 2. Determinations

**Should delete become a first-class provider capability? YES.** The
Ratification Act's Additional Clarification explicitly authorises Delete as
a provider capability, and PF-MEM-004 records its absence as the deepest
present gap. Deletion is a first-class lifecycle operation (ADR-0113
Principle 6) and cannot remain operationally partial.

**Is protocol evolution required? YES — bounded, capability-flagged.**

1. Extend `MemoryBackend` with an optional-but-conventional delete surface:
   - `delete(entry_id: str) -> bool` for canonical records;
   - formalise the existing duck-typed `delete_json(namespace, key) -> bool`
     as a declared protocol member (it is already the de-facto JSON-CRUD
     convention across four backends);
   - `capabilities()` gains `supports_delete: bool` (mirrors the existing
     `supports_write` gating in `MemoryWritePipeline._check_capability`,
     write_pipeline.py L218–225).
2. **Silent no-op removed:** `MemoryRuntime.delete_json` raises
   `MemoryCapabilityError` (or records a diagnostic) when the backend
   advertises no delete capability — deletion failure must be observable
   (repair of the L379–383 silent path).

**Backend alignment plan:**

| Backend | Change |
|---|---|
| SQLite | Fix the divergence: `delete_json` deletes **both** twins (`memory_kv` AND the `memory_entries` row(s) whose metadata carries the namespace/key); `delete(entry_id)` deletes the `memory_entries` row. |
| Redis | Add `delete(entry_id)` (`DEL {prefix}:entry:{id}` + `ZREM {prefix}:index`) and `delete_json(namespace, key)` (scan/delete by metadata match). TTL mechanics (separate report) ride the same change. |
| Qdrant | Add `delete(entry_id)` (`client.delete` by point selector — point ids are deterministic uuid5 of `entry.id`, `qdrant_memory.py` L131) and `delete_json` via payload-filtered selector. |
| InMemory / FAISS | Already conformant; add `delete(entry_id)` alias where missing; register `supports_delete: True`. |
| Registry | `MemoryCapabilities` gains `supports_delete`; registration validates the declared flag against the advertised capability (FC-003B G-1 pattern, `registry.py` L316–369). |

**Deletion semantics remain Boundary-owned (constraint honoured):** the
boundary evaluates *whether* a delete may proceed (owner/authority gate,
lineage scope per ADR-0113 Principle 10 — point deletion by execution-unique
identity, lineage-scoped deletion by deterministic identity,
owner/governance-gated); providers execute the physical removal and nothing
else.

**How deletion-fact provenance is recorded (LIF-4):**

- The boundary records a **deletion fact** before/upon executing deletion:
  a tombstone record written through `MemoryRuntime.write_json` into the
  reserved provenance namespace `chorais:deletion-ledger`, carrying exactly
  the four facts ratified by ADR-0113 Principle 7: `record_existed` (id +
  namespace reference), `deletion_occurred` (timestamp), `initiated_by`
  (principal), `occurred_at` — **no deleted content**.
- Ledger records are Permanent-class (continuity lattice) and are not
  deletable except by governance-authorized provenance maintenance.
- Tombstones preserve post-hoc attribution where lineage deletion has
  removed the originals (E:8C determination: attribution may survive
  deletion as fact-of-deletion).

## 3. Strategy summary (LIF-1)

Deletion becomes coherent by: protocol extension (capability-flagged) +
backend alignment (five backends, one divergence fix) + boundary-owned
semantic gating + a permanent deletion-fact ledger. No provider becomes
execution-aware; every removed record's deletion remains attributable.
