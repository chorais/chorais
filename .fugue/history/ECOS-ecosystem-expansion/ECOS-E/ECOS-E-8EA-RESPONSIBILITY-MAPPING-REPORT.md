# ECOS-E:8EA — Responsibility Mapping Report

Work Unit: ECOS-E:8EA
Status: Executed — awaiting authority disposition

## 1. Method

Two read-only evidence passes against the live codebase (2026-11-06):
Execution family (runtime wiring, adapters, executors, memory_state, writeback/
retrieve paths) and Provider family (protocol, five backends, registry,
pipelines, JSON surfaces). Every claim below carries file:line evidence.
No code was modified.

## 2. Crossing-path inventory (refined)

E:8E recorded four uncoordinated Family A→B crossing paths. This audit refines
the inventory to **seven distinct paths**:

| # | Path | Evidence | Pipeline-mediated? | Defect |
|---|---|---|---|---|
| 1 | Bootstrap wiring → `DefaultMemoryAdapter` → `InMemoryBackend` (Family A runtime store) | `run_chord.py:666-667` | No — direct | None (Family A internal) |
| 2 | `DefaultStageExecutor._invoke_memory_adapter` → adapter → backend | `runtime/stage_executor.py:871-950` (write branch L898-907) | No — direct | None |
| 3 | Persona legacy hooks → `memory_retrieve`/`memory_writeback` → backend | `runtime/persona_executor.py:294,326` → `memory/runtime.py:76-119,122-161` | No — direct | **F-8A-1** (`backend.write(entry, context)` L146,L153) **+ INV-8EA-1** (`backend.retrieve(query, context)` L109) |
| 4 | `ScenaExecutor._execute_node` → `MemoryInvocationEngine` legacy-hook branches | `runtime/scena_executor.py:865-875,911-921` → `runtime/scena_invocation.py:577,666` | No — direct | Same F-8A-1 family |
| 5 | `MemoryInvocationEngine` primary branches → `MemoryRuntime` → pipelines → backend | `scena_invocation.py:607,707` → `memory/memory_runtime.py:181-208` → `memory/write_pipeline.py:178-199` | Yes | None (but pipeline lives provider-side and is invoked directly by execution code) |
| 6 | Execution-side `MemoryRuntime` → `MemoryRuntime` pipelines; `backend.score` direct | `execution/memory/runtime.py:196-246, 594-616, 632-634` | Mixed | `score` called directly, bypassing pipelines |
| 7 | JSON surfaces → duck-typed `delete_json` probing | `memory/memory_runtime.py:378-388` | No | Silent no-op when backend lacks `delete_json` |

Key structural fact: `MemoryWritePipeline`/`MemoryRetrievalPipeline` are reached
**only** via paths 5–6. Paths 1–4 and 7 bypass them entirely, so the pipeline
docstring claim that all writes pass through the pipeline
(`write_pipeline.py:144-146`) is aspirational, not enforced.

## 3. Responsibility → location mapping

| Responsibility | Current location(s) | State |
|---|---|---|
| Promotion | Nowhere | Absent |
| Persistence orchestration | Seven crossing paths above | Execution-resident, uncoordinated |
| Restoration | Nowhere (`memory_retrieve` rebinds a local list; `memory_state` untouched — `memory/runtime.py:111,113`) | Absent |
| Translation | 4 sites, 3 shapes: `runtime/memory_adapter.py:90,97` (canonical dicts); `memory/runtime.py:133-139` (plain dict `{persona,timestamp,value,mode}`); `scena_invocation.py:699-705` (`MemoryEntry`); `execution/memory/runtime.py:493-512` (`MemoryWriteEntry`→`MemoryEntry`) | Fragmented; the `memory/runtime.py` dict would fail on a correctly-arity'd `write(entry)` because `MemoryEntry` backends access `.id`/`.metadata` |
| Replay selection | Nowhere (memory-scoped) | Absent |
| Identity carriage | Nowhere — `request_id` on `ExecutionContext` (`runtime/context.py:463`), `correlation_id` on `PersonaRuntimeContext` (`runtime/runtime_classes.py:200-215`); neither persisted into any `MemoryEntry` | Absent |
| Attribution | Scena provenance dict (`scena_invocation.py:903-923`, persisted L704); runtime-local `context.metadata["memory_operations"]` (`execution/memory/runtime.py:569-588`) | Ad hoc, dual, unowned |
| Lifecycle semantics | Validation only (`scena_invocation.py:754-764`); policy persisted as inert provenance metadata (`scena_invocation.py:655-656,704`) — see INV-8EA-3 | Inert |

## 4. Snapshot / restore / replay / hibernation

- **Hibernation:** zero matches across the codebase — confirmed absent.
- **Memory restore:** absent (§3).
- **Execution-scoped machinery exists but is memory-blind:**
  `RuntimeReplayEngine` (`execution/replay_engine.py:456+`, X.8.13.3) and
  `StateCaptureEngine`/`SnapshotRecord` (`runtime/runtime_debugger_v1.py:354-373`)
  capture/replay execution events, never persisted memory.

## 5. Mapping to the ratified roadmap

All residual improper ownership maps onto the existing E:8E roadmap without
restructuring:

- Paths 3–4 defects (F-8A-1 + INV-8EA-1) → **Phase 1** (boundary + F-8A-1/payload repair)
- Translation fragmentation → **Phase 1** (boundary translation, `MemoryEntry` canonical)
- Promotion/restoration/identity/replay absence → **Phase 1** (boundary contract) and **Phase 5** (persistence/replay)
- JSON-surface no-op deletion → **Phase 2** (deletion capability)
- Namespace-unsafe fallbacks (INV-8EA-2) → **Phase 3** (namespace enforcement)
- Lifecycle inertness → **Phase 4** (retention enforcement)
