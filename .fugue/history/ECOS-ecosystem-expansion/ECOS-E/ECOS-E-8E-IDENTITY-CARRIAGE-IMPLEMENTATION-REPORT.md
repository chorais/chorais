# ECOS-E:8E — Identity Carriage Implementation Report

Tranche: ECOS-E:8E — Area E8E-4 (Identity Carriage Population) — PER-4, REP-3
Status: Advisory — awaiting authority closure
Normative authority: ADR-0111 (Dual Identity Carriage); ADR-0113 Principles 9/10

## 1. Current state (evidence)

- **Identity exists and is deterministic where required.**
  `ExecutionContext.request_id = str(uuid.uuid4())` (context.py L692,
  execution-unique); `correlation_id` = uuid5 over canonical JSON of
  `{persona_id, governance_profile_id, initial_payload,
  initial_memory_handles}` (context.py L1112–1127, replay-deterministic);
  `trace_id` = uuid5 over `correlation_id:build_counter` (L1129–1132).
  Bootstrap (`chord/bootstrap/run_chord.py` L478–492) derives deterministic
  stubs from `scena_id` for its `PersonaRuntimeContext`.
- **Carriage is absent everywhere.** Nothing writes identity into Family A
  scope entries (`InMemoryBackend.write` stores only `{"key","value"}`,
  `runtime/memory_adapter.py` L92–99) or into provider records (the
  writeback dict carries `persona/timestamp/value/mode` only,
  `memory/runtime.py` L133–137). This reproduces the FC-006 finding: the
  carriage mechanism is missing, not the identity.

## 2. Determinations

**Where carriage is added (single write site):** the Memory Boundary, at
promotion time (`promote()` → after `translate_in()`, before
`MemoryRuntime.write()`). Per ADR-0111 the boundary — not callers, not
providers — is the carriage writer. This gives one implementation point, one
validation point, and no provider change.

**Reserved metadata keys (ADR-0111 follow-on: namespaced under a platform
prefix):**

- `chorais.request_id` — execution-unique identity (restore/attribution/
  isolation key; ADR-0113 Principle 10).
- `chorais.correlation_id` — replay-deterministic identity (replay/
  equivalent-run selection key).
- `chorais.scena_id`, `chorais.persona` — scoping labels where declared
  (labels, not ownership — ADR-0111).

The `chorais.` prefix prevents collisions with application metadata
(ADR-0111 risk mitigation) and must be honoured untouched by providers and
tooling through round-trips — a documentation duty on the FC-004B surface.

**Who validates it:** the boundary validates before write — both keys
present, string-typed, `request_id` non-deterministic-shaped (no format
lock-in beyond non-empty string), `correlation_id` stable per identical
inputs. Read-side (`restore`) treats absence as "pre-carriage record" and
does not fail (backward compatibility).

**How backward compatibility is handled:**
1. No migration of existing records; absent keys tolerated everywhere.
2. Providers require no change — `metadata` already round-trips through all
   validated backends (SQLite `metadata_json` column, Redis entry JSON,
   Qdrant payload, `MemoryEntry.metadata`).
3. The legacy dict payload gains the same identity keys on
   `translate_out`, so Family A consumers can observe identity without
   requiring it.

## 3. Replay-Survivable gap (REP-3)

**Assessed: the gap closes by composition of two implemented repairs.**
Per ADR-0113 Principle 9, no surface is currently Replay-Survivable because
(a) identity never reaches persisted records and (b) replay does not
reconstruct memory (envelope-metadata replay only, `runtime/envelope.py`
`hydrate_replay`). After this work unit:

1. Identity carriage (this report) puts `chorais.correlation_id` on every
   promoted record — the deterministic selection key exists in persisted
   state.
2. Replay enablement: `MemoryBoundary.restore(..., replay=True)` selects
   records by `chorais.correlation_id` (equivalent-run visibility) rather
   than by execution-unique identity, reconstructing deterministic memory
   visibility per ADR-0113 Principle 3 (deterministic reconstruction by
   selection — never private-state resume).
3. Execution persistence (Execution Persistence report) provides the
   restore surface on which replay selection operates.

**Success criterion state:** Replay-Survivable *becomes possible* — the
carriage prerequisite is satisfied; attaining it for a given surface also
requires the surface's continuity class ≥ Deployment-Survivable and
retention ≥ replay horizon (ADR-0113 Principle 9 derivation). This tranche
delivers the mechanism, not yet the classified surfaces.

## 4. Compliance

- Providers context-free / not execution-aware: identity travels as record
  data inside `metadata`; no provider call signature changes (C-4/C-8).
- ADR-0113 Principle 10 allocation implemented: execution-unique key drives
  restore/attribution/isolation; deterministic key drives replay selection.
