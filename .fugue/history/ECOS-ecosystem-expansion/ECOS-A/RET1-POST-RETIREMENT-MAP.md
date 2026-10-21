# RET-1 — Post-Retirement Pipeline Map

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A |
| Record | `RET1-POST-RETIREMENT-MAP.md` (required architecture review deliverable) |
| Date | 2026-10-16 |

## 1. Executive Shape

**There is exactly one entry point, one lowering path, one execution path, and one authority chain.**
Multiple entry points: **NONE** (verified by census and grep — §5).

```
Chord source (.chord / file://)
  │
  ▼
chord.parser (grammar — untouched domain)
  │
  ▼
chord/ir/types.py                    ← AO-1  Semantic authority (single)
  │
  ▼
chord/lowering/  +  chord/bootstrap/chord_to_scena.py   ← AO-2  Lowering authority (single)
  │
  ▼
CanonicalScena  ──▶  chorais/runtime/executable_plan.py (ExecutablePlanBuilder)
  │                       predicates: always | conditional | error        (never kind removed, L3)
  ▼
run_chord_source (chord/bootstrap/run_chord.py)         ← sole bootstrap entry
  │
  ▼
chorais/runtime/runtime_loop.py :: DefaultRuntimeLoop   ← AO-3  Execution authority (single)
  ├── stage_executor.py      (stage execution)
  ├── transition_router.py   (transition arbitration)
  ├── predicate_evaluator.py (predicate evaluation; canonical_error constructor)
  ├── tool_invoker.py        (tool invocation; canonical_error + _decorate_error)
  ├── provider_adapter.py    (provider binding; canonical_error)
  ├── execution_engine.py    (live governance/provenance sealing)
  ├── runtime_debugger_v1.py (retained debugger — JSON payload input only)
  └── scena_executor.py      (S7(a) transport surface — RETAIN CLOSED)
  │
  ▼
RuntimeResult / trace / goldens
```

Cross-cutting authorities (single instances):

| Authority | Module | Note |
|---|---|---|
| Canonical error record | `chorais/runtime/runtime_classes.py::canonical_error` (+ `canonical_payload`) | All emitters route here (L7 complete; WU-3D D1 set) |
| Persona IR structural surface | `chorais/persona/ir_surface.py::PersonaScenaIRSurface` | Rebind product (AR-4); v2 types gone |
| Route execution plan | `chorais/routing/route_execution_plan.py::RouteExecutionPlan` | Renamed (L2); single plan type |
| Debugger payload contract | `tests/fixtures/debugger_payloads.py` | Test-authoritative fixtures (retained-surface coverage) |

## 2. Authoritative Pipeline / Lowering / Runtime Paths

- **Semantic authority**: `chord/ir/types.py` (AO-1) — unchanged, no competing model remains.
- **Lowering authority**: `chord/lowering/` + `chord/bootstrap/chord_to_scena.py` (AO-2) — `pipeline_v2` lowering/projection/enforcement **removed**.
- **Runtime authority**: `run_chord_source → DefaultRuntimeLoop` (AO-3) — `runtime_loop_v2` and the full spine **removed**; `chorais/runtime/__init__.py` carries no v2 re-exports and `__all__` is unchanged (76 frozen symbols).
- **Contract authority**: ADR-0094 + ADR-0078 (C1–C5) — executed-path obligations evidenced (WU-8); v2-side obligations discharged by this retirement (§8 of RET1-RETIREMENT-IMPLEMENTATION.md).

## 3. Assimilated Concepts (now authoritative-native)

| Concept | Home |
|---|---|
| Digest-chain state transitions | `chorais/runtime/state_transition.py` (WU-3D) |
| Canonical error-family registry + constructor | `chorais/runtime/error_registry.py`, `runtime_classes.canonical_error` (WU-3D + L7) |
| Recovery vocabulary | authoritative recovery surfaces (WU-3D) |
| Persona IR surface (lossless structural rebind) | `chorais/persona/ir_surface.py` (RET-1) |
| RouteExecutionPlan identity | `chorais/routing/route_execution_plan.py` (RET-1 L2) |
| Debugger envelope payload contract (fixtures) | `tests/fixtures/debugger_payloads.py` (RET-1) |

## 4. Remaining Dormant / Retained Surfaces (post-RET-1 inventory)

| Surface | Status | Owner / route |
|---|---|---|
| S7(a) executor transport surface (`ScenaExecutor`, scena transport-spec lowering) | RETAIN **CLOSED** (D1/Q5/AR-6) | retirement-stream candidate (E6/G6) — no action commissioned |
| `_build_execution_graph` shim | **RETIRED** (item I) | — |
| `chorais/cli/dependency_graph.py::DependencyGraphBuilder` | **Orphaned** by `registry dependencies` retirement (analyzer classes remain test-covered) | follow-on retirement candidate |
| `ExecutionPlanBuilder` naming | live, pre-rename name | E8-class naming candidate |
| L8 distributed/MCP helper dupes | RETAIN PENDING | E9/SC5 boundary → post-WU-9 hygiene or ECOS-D |
| L9 `orchestration_surface_compatibility.py` | live orchestration infra | WU-9 (S4 naming/ownership) |
| NATOS `natos_envelope_v2.py` family | out of scope (different family) | NATOS domain |
| `chord/parser/generated/ast_model_v2.py` | generated grammar artefact | grammar domain (excluded) |
| XM8 drift (59 files) + deleted entries (`expanded.py`, `compiled.py`) | Expected Freeze Event | **programme-close** (E3) |
| `runtime_loop_observability.py`, `provider_adapter.py`, `run_chord.py`, `executable_plan.py`, `admissibility.py`, `runtime_classes.py`, `runtime_loop.py`, `stage_executor.py`, `transition_router.py` drift | pre-RET-1 drift (WU-5..WU-8 + L3/L7 edits) | programme-close reconciliation |

## 5. Entry-Point / Single-Path Verification

1. `grep` for v2 module imports in live tree: **0 hits**.
2. Live `*_v2.py` files: only NATOS envelope + generated parser AST (out-of-scope families).
3. Shim/adapter/bridge/alias pattern scan: **0 hits**.
4. `chord.pipeline_v2` references: docstring provenance only.
5. `runtime.__all__`: unchanged frozen symbol list; x141 green.
6. CLI: one `chorais` entry; `validate`/`validate-chord`/`debug` (JSON)/`governance analyze` all v2-free and working; `registry dependencies` removed.
7. pytest collection excludes `archive/` (`norecursedirs` guard); `chord-test-all` scans `tests/` only.

## 6. What a Future Reader Sees

- `chord/` contains the parser, IR, lowering, bootstrap — **no pipeline_v2**.
- `chorais/runtime/` contains **no `*_v2` module** (checkpoint §7.3 end-state reached).
- The only execution story is the one diagrammed in §1; the v2 story exists only in `archive/retired/` and in Fugue history.
- WU-3E AC9 ("a future reader can identify the single authoritative execution path without needing governance history") is now literally true of the tree.