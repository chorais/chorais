# ECOS-E-FC-005 — Execution Memory Report

**Work Unit:** ECOS-E-FC-005 — Execution Memory Boundary Assessment
**Assessment Area:** F-1 Execution Memory
**Tranche:** ECOS-E
**Classification:** Assessment — evidence only
**Authority:** figurativelycthulhu (closure reserved)

---

## What Execution Memory Is

Execution memory is the **runtime-resident, governance-bound memory layer**
that lives inside the execution machinery. It exists in two production
surfaces:

### Surface 1 — The in-execution buffer (persona/scena path)

`ExecutionContext.memory_state` (`chorais/runtime/context.py` L475) — a
mutable dict owned by the executing context, holding:

| Key | Content | Owner of lifecycle |
|---|---|---|
| `entries` | Rolling writeback buffer (plain dicts: `persona`, `timestamp`, `value`, `mode`) | The execution — appended by `memory_writeback`, trimmed by `max_entries`, read by `memory_retrieve` |
| `persistent_queue` | Stubbed persistent-mode queue (`memory_writeback` persistent path — "intentionally stubbed", log `memory.writeback.persistent.stubbed`) | Nobody — never drained |

Characteristics: per-execution lifetime, deep-copied on context snapshot
(L547), dies with the execution unless written through to a provider.

### Surface 2 — The stage-executor scope model

`chorais/runtime/memory_adapter.py` + `chord/bootstrap/run_chord.py`
L666–674 — the governed scope store:

| Component | Role |
|---|---|
| `InMemoryBackend` | Scope-keyed store with fixed vocabulary `short_term / long_term / persona / session` |
| `DefaultMemoryAdapter` | Governance-enforcing adapter (scope/operation validation, sensitive-data blocking, retention flags, rate limits) |
| `DefaultStageExecutor` | Consumes the adapter via stage bindings declaring `scope` per operation |
| `DefaultPredicateEvaluator` | Reads memory scopes for predicate evaluation |
| `PersonaRuntimeContext` | Carries `memory_bindings` (scope→registry binding via `capability_profile.memory_scopes` → `_bind_memory_scopes`) and `governanceMetadata` (per-scope policy) |

Characteristics: context-aware, scope-aware, governed, declared at the
capability/governance level — **but runtime-resident only** (`InMemoryBackend`
is the only backend implementation in the family; nothing provider-backed
exists).

## What Execution Memory Owns

- The **in-execution buffer**: owned absolutely by the executing context —
  it is execution-private state (`memory_state` deep-copies with the
  context).
- The **scope store**: owned by the bootstrap wiring (`run_chord.py`
  constructs one `InMemoryBackend` for the process); operations are
  governed per-scope but the *data* is process-global (one backend
  instance), i.e. execution-adjacent storage with execution-blind
  internals.

## What Execution Memory Stores

- Family A buffer: writeback dicts keyed by persona id and timestamp —
  **no entry id, no execution identity, no namespace**.
- Family A scopes: arbitrary `key → value` payloads under a fixed scope
  vocabulary — **no execution identity in the stored payload** (context is
  consumed for governance validation, not stored).

## How Execution Memory Is Identified

| Identity | Where | Nature |
|---|---|---|
| `request_id` | `ExecutionContext` (uuid4) | Execution-unique, immutable, dies with execution |
| `correlation_id` | `PersonaRuntimeContext` (uuid5 of persona+governance+payload+handles) | **Deterministic** — identical runs collide by design |
| `trace_id` | uuid5(correlation + build counter) | Deterministic per build order |
| `persona_id` | Both contexts | Stable persona identity |
| `assembly_id` | `ExecutionContext` (`name@version`) | Deterministic per assembly |
| scope key | Stage-executor surface | Purpose label (`short_term`…), not an identity of the writer |

**Key finding:** execution memory identifies *what kind* of memory
(scope, persona, mode) but never identifies *which execution* wrote it.

## Production Wiring Status (material finding)

- The stage-executor family **is production-wired** — the Chord bootstrap
  (`run_chord.py`) constructs `InMemoryBackend → DefaultMemoryAdapter →
  DefaultStageExecutor` as the live execution path (verified by the
  dispatch-route convergence test `test_tool_invocation_convergence_x7t.py`).
- `PersonaRuntimeContextBuilder` (which would bind provider-capable
  loaders) is currently constructed **only in tests** — the governed
  binding machinery exists but is not yet in the production bootstrap.
- Family A therefore runs in production **exclusively on runtime-resident
  storage**; it has no persistence and no bridge to Family B (see Bridge
  Assessment Report).

## Acceptance Matrix Coverage

| ID | Requirement | Status |
|---|---|---|
| MEM-1 | Execution memory mapped | ✅ Two surfaces mapped (buffer + scope store), both with production wiring status |

**Contract state unchanged:** no implementation authority exercised; closure
and disposition remain authority acts awaiting the Authority.
