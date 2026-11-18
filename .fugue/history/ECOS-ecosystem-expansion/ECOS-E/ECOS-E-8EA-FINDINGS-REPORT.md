# ECOS-E:8EA — Boundary Audit Findings Report

Work Unit: ECOS-E:8EA
Status: Executed — awaiting authority disposition

## Acceptance matrix

### Ownership
| ID | Requirement | Outcome |
|---|---|---|
| OWN-1 | Promotion ownership verified | ✓ Verified — **absent in code**; design owner: Boundary (roadmap P1) |
| OWN-2 | Persistence ownership verified | ✓ Verified — **execution-resident via 7 crossing paths**; design owner: Boundary (roadmap P1) |
| OWN-3 | Restoration ownership verified | ✓ Verified — **absent in code** (`memory_retrieve` never writes back to `memory_state`); design owner: Boundary (roadmap P1/P5) |
| OWN-4 | Translation ownership verified | ✓ Verified — **fragmented across 4 sites / 3 shapes**; design owner: Boundary (roadmap P1) |
| OWN-5 | Identity ownership verified | ✓ Verified — **carriage absent**; `correlation_id` sourced from `PersonaRuntimeContext`, not `ExecutionContext` (INV-8EA-4); design owner: Boundary (roadmap P5) |

### Boundary
| ID | Requirement | Outcome |
|---|---|---|
| BND-1 | Replay ownership verified | ✓ Verified — **memory-scoped replay selection absent** (`RuntimeReplayEngine` is execution-determinism only); design owner: Boundary (roadmap P5) |
| BND-2 | Lifecycle ownership verified | ✓ Verified — **semantics absent/inert** (hints validated + persisted as inert metadata, never enforced; zero TTL machinery); design owner: Boundary (roadmap P2/P4) |
| BND-3 | Attribution ownership verified | ✓ Verified — **ad hoc** (scena provenance dict; runtime-local operations log); design owner: Boundary (roadmap P1/P5) |
| BND-4 | Execution/provider separation verified | ✓ Verified — families structurally separate (FC-005 disposition holds); boundary between them not yet realised (partial) |
| BND-5 | Boundary conformance determined | ✓ Determined — architecturally adopted, membrane-clean, implementation-pending (Conformance Report) |

### Provider
| ID | Requirement | Outcome |
|---|---|---|
| PRV-1 | Provider context-freedom verified | ✓ **PASS** — zero context references, all five backends |
| PRV-2 | Execution-awareness absence verified | ✓ **PASS** — no backend requires any runtime concern; registry negotiation context-free |
| PRV-3 | Contract conformance determined | ✓ Determined — protocol methods conformant; JSON CRUD duck-typed; three behavioural defect classes of record, all roadmap-routed |

## New findings of record

**INV-8EA-1 — Second protocol violation, legacy-hook family (NEW).**
`memory/runtime.py:109` calls `backend.retrieve(_memory_query(context), context)`
against the keyword-only protocol `retrieve(query, *, top_k, filters)`
(`memory/backend.py:96-102`) → `TypeError` → `MemoryRetrievalError`. The
declaration-config branch (L98-107) has a `TypeError` fallback; this branch
does not. Same defect family as F-8A-1. **Routes to roadmap Phase 1.**

**INV-8EA-2 — Namespace-unsafe JSON fallback (AUGMENTS E:8E namespace finding).**
Redis `retrieve` discards the query entirely (`del query`, `redis_memory.py:88`),
returning recency-ordered entries; Redis/Qdrant also ignore `namespace`/`key`
filters and lack native `read_json`/`search_json`, making the
namespace-ignoring `retrieve` fallback (`memory_runtime.py:269-277, 331-339`)
their only JSON path — wrong-key reads and cross-persona leakage are possible.
**Routes to roadmap Phase 3.**

**INV-8EA-3 — Correction to E:8E evidence note.** `retention_hint`/
`write_visibility` are not simply "validated then dropped": in the non-legacy
path the whole resolved policy — including both fields — is attached to
`provenance["memory_write_policy"]` (`scena_invocation.py:655-656`) and
persisted inside `MemoryEntry.metadata` (L704) as **inert metadata**. They are
dropped only in the legacy-hook path, and are **never enforced** anywhere.
The E:8E disposition (hint consume-as-carrier, Phase 4) is unaffected; the
evidence description is corrected.

**INV-8EA-4 — Identity carrier correction.** `ExecutionContext` carries
`request_id/timestamp/persona_id/cluster_id/assembly_id`
(`runtime/context.py:463-477`) and **no `correlation_id`**; `correlation_id`
lives on `PersonaRuntimeContext` (`runtime/runtime_classes.py:200-215`).
ADR-0111 carriage implementation must source the two identities from their
actual carriers.

**INV-8EA-5 — Provider inventory correction.** Five provider backends exist,
not four: `FaissVectorMemoryBackend` (`backends/faiss_vector_memory.py`) was
absent from prior inventories; it conforms and is context-free. Redis and
Qdrant duck-conform without subclassing the protocol.

**INV-8EA-6 — Crossing-path inventory refined.** E:8E recorded four
Family A→B crossing paths; the audit enumerates **seven** distinct paths
(Responsibility Mapping Report §2), including the direct `backend.score`
call (`execution/memory/runtime.py:632-634`) and the duck-typed `delete_json`
probing path.

## Roadmap impact

None structural. Phases P0–P5 remain valid; INV-8EA-1 folds into Phase 1,
INV-8EA-2 augments Phase 3. No resequencing, no new phases.

## ADR impact

None (audit is non-ADR by scope).
