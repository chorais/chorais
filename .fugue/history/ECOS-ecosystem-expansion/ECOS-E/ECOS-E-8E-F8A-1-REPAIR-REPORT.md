# ECOS-E:8E — F-8A-1 Repair Report

Tranche: ECOS-E:8E — Area E8E-2 (F-8A-1 Repair) — REP-1, REP-4
Status: Advisory — awaiting authority closure
Normative authority: APS-MEM-001; ADR-0107/0109/0110/0111; PF-MEM-003/004

## 1. The defect (restated with exact code evidence)

F-8A-1 records a protocol mismatch on the writeback path:

```
memory_writeback(output_data, persona_ir, context)          # chorais/memory/runtime.py L122
    entry = {"persona", "timestamp", "value", "mode"}       # L133–137 (plain dict)
    backend.write(entry, context)                           # L146, L153
```

while the ratified protocol is `MemoryBackend.write(entry: MemoryEntry) ->
None` (`chorais/memory/backend.py` L158 — **no `context` parameter**).

Consequences observed: every persistent-mode writeback raises `TypeError`
against protocol-conformant backends; every non-persistent writeback that
reaches a backend does so with a shape-divergent dict, not a `MemoryEntry`;
in persistent mode the entry is additionally parked in the
`persistent_queue` stub (`memory_state.setdefault("persistent_queue", [])`,
L143) which is never drained.

## 2. Repair determination (REP-1)

**REPAIR DETERMINED — route the writeback path through the Memory Boundary;
do not widen the protocol.**

The repair is *not* to change `MemoryBackend.write` to accept `context`
(that would violate C-4/C-8 and ADR-0109) and *not* to make the legacy
function build `MemoryEntry` itself (translation is boundary-owned per the
commission constraint and ADR-0110). The repair is:

1. `memory_writeback` becomes a thin delegate:
   `MemoryBoundary.promote(payload, context=…, space=…)` (see Memory
   Boundary Implementation Report §4).
2. `MemoryBoundary.translate_in()` converts the payload dict to a canonical
   `MemoryEntry` (see Payload Shape Alignment Report).
3. `MemoryBoundary` stamps identity metadata (see Identity Carriage
   Implementation Report) and calls `MemoryRuntime.write()`, which already
   routes through `MemoryWritePipeline` (`memory_runtime.py` L175–207) —
   policy, capability and size gates apply (write_pipeline.py L178–199).
4. Providers receive a canonical, attributed `MemoryEntry` with **no
   context parameter** — C-4/C-8 honoured by construction.

**Call-site inventory (all crossing points collapse onto the boundary):**
- `chorais/memory/runtime.py` L146 and L153 (`backend.write(entry, context)`)
  — the defect sites; deleted under the repair.
- `chorais/runtime/scena_invocation.py` L665–667 (`write_from_node` →
  `memory_writeback`) and L576–578 (`read_for_node` → `memory_retrieve`) —
  re-routed to `MemoryBoundary` (or `MemoryRuntime`) directly.
- `chorais/runtime/persona_executor.py` L279–296 / L315–328 — unchanged
  call signature; the functions they call change behaviour behind the same
  facade.

## 3. Persistent queue disposition (REP-4)

**DISPOSITION: SUPERSEDED AND RETIRED.**

- Evidence: the stub is created at `chorais/memory/runtime.py` L143
  (`memory_state.setdefault("persistent_queue", []).append(entry)`), logged
  as `memory.writeback.persistent.stubbed` (L150), and has **no consumer
  anywhere in the repo** (repo-wide grep: only the producing line and tests).
  It never drains; entries parked there are execution-buffer-only.
- Disposition: persistent-mode writeback is no longer "stubbed" — under the
  repair, persistent mode routes through the boundary and reaches real
  provider persistence. The `persistent_queue` key and its append are
  removed in the same change; the E:8D execution persistence facility
  (Execution Persistence Implementation Report) supersedes any legitimate
  residual need (execution-private deferred writes) via
  `PersistentExecutionMemory`.
- This disposes of the E:8D-era finding that "`persistent_queue` stub never
  drained, `memory/runtime.py` L141–148" — the finding is closed by
  supersession, not by implementation of the stub.

## 4. How identity enters persisted records

Summarised here (full detail in the Identity Carriage report): the boundary
stamps `request_id` and `correlation_id` from the execution context into
`MemoryEntry.metadata` under reserved, platform-prefixed keys at promotion
time. The legacy functions already receive `context` — the identity source
exists at every repair site (`ExecutionContext.request_id`,
`context.py` L464–469/L692; `correlation_id` uuid5-derived, L1112–1127) —
so no signature change is required anywhere.

## 5. Compliance and residual risk

- Repair occurs through the boundary (constraint honoured).
- Providers remain context-free and are not modified (C-4/C-8; the protocol
  is unchanged — `write(entry)` stands).
- Residual risk: `memory_retrieve`'s `TypeError` fallback branches
  (runtime.py L105–107) mask signature drift and are deleted under the
  repair, tightening the surface to the ratified protocol.
