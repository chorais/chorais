# ECOS-E:8EA — Boundary Ownership Matrix

Work Unit: ECOS-E:8EA (Boundary Ownership Audit)
Authority: figurativelycthulhu
Status: Executed — awaiting authority disposition
Evidence basis: two read-only code passes (Execution family; Provider family), 2026-11-06

## Purpose

Answer the audit's primary question — for every responsibility assigned by
ADR-0110, where does it live? — with file:line evidence.

## Ownership Matrix

Legend: **Owner (design)** = the owner ratified by ADR-0110/ADR-0113.
**Owner (code)** = where the responsibility actually lives today.

| # | Responsibility | Owner (design) | Owner (code) | Verdict |
|---|---|---|---|---|
| 1 | Promotion | Memory Boundary | **Absent.** No code moves entries between scopes/stores (`runtime/memory_adapter.py:69-79` flat scopes; `memory_writeback` appends to `memory_state["entries"]` or the never-drained `persistent_queue` stub, `memory/runtime.py:141-150`) | ✗ Not realised — no improper owner |
| 2 | Persistence orchestration | Memory Boundary | **Execution-resident, uncoordinated.** Seven distinct crossing paths (see Responsibility Mapping Report §2); none is a boundary | ✗ Improperly owned by execution (incidental, enumerated) |
| 3 | Restoration | Memory Boundary | **Absent.** `memory_retrieve` rebinds a local list and never writes back into `ExecutionContext.memory_state` (`memory/runtime.py:111,113`) | ✗ Absent |
| 4 | Translation (shape conversion) | Memory Boundary | **Fragmented across 4 sites, 3 incompatible shapes** (`runtime/memory_adapter.py:90,97`; `memory/runtime.py:133-139`; `runtime/scena_invocation.py:699-705`; `execution/memory/runtime.py:493-512`) | ✗ Fragmented — payload divergence live |
| 5 | Replay selection (memory) | Memory Boundary | **Absent.** `RuntimeReplayEngine` (`execution/replay_engine.py:456+`) is execution-determinism only; never selects persisted memory | ✗ Absent |
| 6 | Identity carriage | Memory Boundary | **Absent.** `request_id` (`runtime/context.py:463`) and `correlation_id` (`runtime/runtime_classes.py:200-215` — note: on `PersonaRuntimeContext`, not `ExecutionContext`) never reach any `MemoryEntry` | ✗ Absent |
| 7 | Attribution | Memory Boundary | **Ad hoc.** Scena-path provenance dict only (`scena_invocation.py:903-923`, persisted L704); `memory_writeback` carries `persona_id` + wall-clock timestamp only (`memory/runtime.py:133-139`) | ✗ Ad hoc, unowned |
| 8 | Lifecycle semantics (retention / expiration / deletion meaning / replay meaning) | Memory Boundary (ADR-0113) | **Absent.** `retention_hint`/`write_visibility` validated then persisted as inert provenance metadata (`scena_invocation.py:754-764, 655-656, 704`) — never enforced; zero TTL/retention machinery in `chorais/memory/`; `delete_json` silent no-op (`memory/memory_runtime.py:378-388`) | ✗ Absent / inert |
| 9 | Storage mechanics (TTL execution, physical delete, archival storage) | Provider | Backends implement storage; mechanics per-backend | ✓ Conformant (capability gaps recorded under PF-MEM-004) |
| 10 | Context-freedom | Provider | Verified: zero `ExecutionContext`/`PersonaRuntimeContext`/`request_id`/`correlation_id` references across all of `chorais/memory/` and all five backends | ✓ PASS |

## Matrix Outcome

- **Conformant (code):** rows 9–10 — Provider family storage mechanics and context-freedom.
- **Not realised (code):** rows 1–8 — every Boundary-assigned responsibility is either
  absent, fragmented, execution-resident, or inert.
- **Design conformance:** rows 1–8 each have a ratified design owner (Memory Boundary)
  and a mapped realisation path in `ECOS-E-8E-MEMORY-IMPLEMENTATION-ROADMAP.md` P0–P5.

## Determination embedded in this matrix

The ratified Execution → Boundary → Provider separation is **architecturally
adopted but not implementation-realised**. No responsibility assigned to the
Boundary is claimed by a coherent alternative owner: execution-side ownership
is incidental and uncoordinated (seven crossing paths, no shared component),
and the Provider family claims nothing beyond storage mechanics. This is the
expected posture for a planning-complete, implementation-pending tranche and
matches the E:8E findings inventory — with one new defect and one corrected
disposition recorded in the Findings Report.
