# ECOS-E-FC-005 — Memory Boundary Report

**Work Unit:** ECOS-E-FC-005 — Execution Memory Boundary Assessment
**Assessment Areas:** F-3 Boundary Behaviour
**Addendum:** A1 — Location-Disposition & Import-Topology Verification
(`ECOS-E-FC-005-MEMORY-BOUNDARY-REPORT-ADDENDUM-A1-LOCATION-DISPOSITION.md`)
strengthens MEM-5 with package-level evidence and records the relationship
diagram; recorded post-restoration of the memory package (session log §48).
**Tranche:** ECOS-E
**Classification:** Assessment — evidence only
**Authority:** figurativelycthulhu (closure reserved)

---

## The Boundary, Precisely

The boundary between execution memory and provider memory is the line
between **state owned by a running execution** and **state owned by a
storage substrate**:

| Side of boundary | Instances | Lifetime |
|---|---|---|
| Execution memory | `ExecutionContext.memory_state` buffer; bootstrap `InMemoryBackend` scopes | Execution / process |
| Provider memory | SQLite / Redis / Qdrant behind `MemoryBackend` | Substrate-persistent |

Two additional boundary facts sharpen the picture:

1. The stage-executor scope store is **runtime-resident but execution-
   blind** — one process-global `InMemoryBackend` serves all executions,
   partitioned by purpose scope, not by execution.
2. The persona/scena buffer is **execution-private** — deep-copied with
   the context (context.py L547), invisible to other executions.

So the boundary is not one line but a **two-step gradient**:
execution-private (buffer) → process-resident (scopes) → substrate-
persistent (providers).

## Boundary Behaviour — How Information Moves

### Write direction (execution → provider)

| Question | Answer |
|---|---|
| What is written? | A plain dict `{persona, timestamp, value, mode}` — *not* a `MemoryEntry` |
| Who writes it? | `memory_writeback` (persona/scena path), driven by `PersonaExecutor._write_memory` and `MemoryInvocationEngine.write_from_node` |
| Why is it written? | Persona/scena memory rules (`MemoryRuleSet`: enabled, writeback_enabled, mode, max_entries) — rolling or persistent modes |
| Written to execution memory too? | **Yes — always.** The same call appends to `memory_state.entries` before/alongside the backend write. Duplication by construction (see Duplication Report) |
| Reached providers successfully? | **No — blocked.** The `backend.write(entry, context)` call fails against MemoryBackend backends (F-8A-1 positional context); the persistent-mode queue is stubbed |

### Retrieval direction (provider → execution)

| Question | Answer |
|---|---|
| What is retrieved? | `backend.retrieve(...)` results **merged with** the in-execution `memory_state.entries` buffer, trimmed to `max_entries` |
| Who retrieves it? | `memory_retrieve` (persona/scena), driven by `PersonaExecutor._retrieve_memory` and `MemoryInvocationEngine.read_for_node` |
| Does retrieved provider state enter execution memory? | **Yes — transiently.** Provider results are concatenated into the returned list and logged, but are **not committed back** into `memory_state.entries` (the merged list is returned; the buffer keeps only what writeback put there) |
| Declaration config consumed? | Yes — FC-003B G-2: hydrated declaration config is consumed at retrieval with provenance logging (`memory.retrieve config_source=… keys=…`) |

### Stage-executor family movement

Stage-scoped reads/writes stay **entirely inside Family A** — the
`DefaultMemoryAdapter → InMemoryBackend` pair has no path to any provider.
Predicate evaluation likewise reads only Family A. No cross-family
movement exists on this surface.

## Who Owns the Lifecycle (F-3 final question)

**Nobody owns it end-to-end.** Decomposed:

- The buffer lifecycle is owned by the execution (append/trim/deep-copy).
- The provider record lifecycle is owned by the substrate (upsert semantics
  per provider; retention/reclamation unassessed — E:8D consumer).
- The **connection between the two** — the promotion of execution-local
  memory into persisted memory, and the re-absorption of persisted memory
  into execution views — is owned by *no component*. The persona/scena
  bridge attempts it and is broken (F-8A-1, shape mismatch, stubbed
  persistent queue); the stage-executor family does not attempt it.

This is the boundary finding in one sentence: **the platform has a
partially-attempted bridge on one family and no bridge on the other, and
no owner for the boundary itself.**

## Acceptance Matrix Coverage

| ID | Requirement | Status |
|---|---|---|
| MEM-5 | Boundary documented | ✅ Two-step gradient (execution-private → process-resident → substrate-persistent); movement mapped both directions |

**Contract state unchanged:** no implementation authority exercised; closure
and disposition remain authority acts awaiting the Authority.
