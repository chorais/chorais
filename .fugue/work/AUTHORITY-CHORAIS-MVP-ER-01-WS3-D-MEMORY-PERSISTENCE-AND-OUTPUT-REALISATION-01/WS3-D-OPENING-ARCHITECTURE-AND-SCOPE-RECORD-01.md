# WS3-D Opening Architecture and Scope Record — D1

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
**Workstream:** WS3-D, Memory, Persistence and Composition Output
**Gate:** WS3-D0 (opening architecture and authority verification)
**Authority:** figurativelycthulhu
**Executor:** Zed
**Date:** 2026-12-14
**Status:** OPENING DETERMINATION — PASS WITH CONDITIONS
**Baseline verification:** Chord sanity 124/124 on current tree (pre-implementation, verified this session); unit regression baseline 10,398 passed / 12 skipped / 0 failures (accepted WS3-C end-state); interim XM8 ledger Rows 1–14, manifest unchanged.

---

## 1. Opening determination

**WS3-D0: PASS WITH CONDITIONS.**

- **WS3-D1 (memory architecture and governance), WS3-D2 (`memory.` reference resolution), WS3-D3 (persistence and cross-execution retrieval), WS3-D4 (`default`/`exists` absence semantics)** are implementable **within existing authority**: all required contracts exist and are already partially consumed. Behavioural work on D1–D4 may proceed, subject to the XM8 ledger discipline in §8.
- **WS3-D5 (canonical composition output)** requires a **narrow Authority decision before implementation**. All three candidate architectures identified in commission §9.3 touch a reserved or frozen surface. The decision input is recorded as `WS3-D-D6-OUTPUT-AUTHORITY-DECISION-INPUT-01.md` alongside this record. Per commission §3.3/§9.4, no output-authority code is written under assumed authority.
- Two corrections to the commission's stated assumptions are recorded in §6 (the `error.` root is already operational; a stale comment exists in `run_chord.py`).

---

## 2. Memory inventory (commission §3.1)

### 2.1 Two coexisting memory estates

The repository contains two memory stacks that share vocabulary but are **not currently connected**:

| | Canonical runtime memory | Hub/provider memory estate |
|---|---|---|
| Location | `chorais/runtime/memory_adapter.py`, `chorais/runtime/memory_governance.py` | `chorais/memory/` |
| Core contract | `DefaultMemoryAdapter` over `InMemoryBackend` | `MemoryBackend` protocol (`backend.py:57–206`), legacy `MemoryAdapter` ABC, `MemoryRegistry` (ephemeral/durable/vector kinds) |
| Wiring | `chord/bootstrap/run_chord.py:752–765` — constructed per-execution | Not wired into the canonical execution path; no `chorais.memory` entry points in `pyproject` |
| Governance | `memory_governance.py` — scope allowlist/denylist, sensitive-pattern checks, redaction, rate limits, retention flag | Write/retrieval pipelines, Memory Boundary ADR-0110, capability runtime |
| Consumption | Binding sources `memory_read` / `memory_search` / `memory_write` / `memory_delete` are **LIVE** via `stage_executor.py:1462–1471` and `_invoke_memory_adapter:1804–1841` | Dormant relative to the canonical runtime |
| Persistence | `InMemoryBackend` only — per-execution, process-lifetime | Backends exist but dormant: `SQLiteMemoryBackend` (`backends/sqlite_memory.py:15`, tables `memory_entries` + `memory_kv`), Faiss, Qdrant, Redis |

**Opening decision (within authority, recorded for review):** WS3-D binds the `memory.` root to the **canonical runtime stack** (the already-governed, already-live path). The hub/provider estate remains authoritative for its own consumers; no bridge, replacement or second memory architecture is introduced.

### 2.2 Existing Chord memory declarations (already accepted)

Memory declarations already exist end-to-end at the language layer — no grammar/parser/AST/IR change is needed:

- Grammar: `memoryField`, `scenaMemoryBlock`, `nodeMemoryField` (`chord/grammar/Chord.g4:190, 389, 584–588, 901`).
- AST: `MemoryConfigAST` (`chord/parser/ast.py:365`).
- IR: `MemoryConfigIR` (`chord/ir/builder.py:673`).
- Lowering: `_declared_memory_slots` (`chord/bootstrap/assembly_lowering.py:322–333`; scope defaults `"session"`, `writable` flag) and output-side lowering that synthesises `memory_write` bindings (`assembly_lowering.py:301–315`).
- `chord/defaults.py:54–57` carries a `DEFAULT_SCENA["output"]` stub with **no consumer** (dead scaffolding; inventoried, not activated).

### 2.3 `${memory.*}` today

`memory.` is the **only remaining vocabulary-only root**:

- `WS3A_VOCABULARY_ONLY_ROOTS = frozenset({"memory"})` (`chorais/runtime/stage_executor.py:65–72`).
- A `${memory.x}` marker passes the WS3-A root governance check, then fails at `stage_executor.py:2555–2560` with the canonical `binding.reference.unresolved_path` diagnostic carrying the "becomes operational under WS3-D" message.

### 2.4 Existing memory test corpus

Substantial memory-contract tests already exist: `tests/memory/` (boundary, capability, governance), `tests/mvp/memory/` (golden X1322 suites), and numerous `tests/unit/test_memory_*` modules. These provide the compatibility baseline for WS3-D1–D3.

---

## 3. Output inventory (commission §3.2)

### 3.1 What exists today

- **Composition result object:** `RuntimeResult` (`chorais/runtime/runtime_loop.py:129–143`, assembled at `:1482–1512`). It is a full-state dump: `accumulated_outputs` includes reserved keys (`__last_error__`, `_policy_state`, `__ws3b_join_results__`). It already reaches the CLI.
- **Runtime-side output resolution:** terminal-stage `output_bindings` are already resolved through `_resolve_bindings` (`stage_executor.py:1344–1364`, `1417–1470`), with binding sources including `literal`, `initial_payload`, `accumulated_outputs`, and the `memory_*` sources. **The runtime half of a declarative output mechanism already exists.**
- **Assembly-scoped Chord output syntax:** `assemblyOutputsField` (`Chord.g4:814`), `OUTPUT`/`OUTPUTS` tokens (`Chord.g4:987–989`), lowered by `_lower_outputs` (`assembly_lowering.py:265–316`, v1 hard-restricted to `<node>.output.response`). This is assembly-scoped only — there is **no composition-level (non-assembly) output declaration**.
- **CLI:** `chorais/cli/main.py:1040–1075` — the `run` handler prints the **entire canonical RuntimeResult** as NatosEnvelope JSON. `--output-format` defaults to json; `text`/`yaml` **degrade to the same JSON dump** (`main.py:1067–1075`). Curated-output integration point: filter the canonical result at `main.py:1054–1062` before envelope assembly. No human/structured split currently exists.
- **Programmatic access:** the same `RuntimeResult`/`to_canonical_dict` path serves programmatic consumers.

### 3.2 What does not exist

- A canonical, deliberately selected **composition-level output value** distinct from the full state dump.
- A composition-level (non-assembly) Chord output declaration.
- An intrinsic output tool.
- Curated CLI presentation of a declared output (human-readable and structured modes as distinct contracts).

### 3.3 Known blemishes found during inventory (recorded, not fixed under this gate)

- **Stale comment:** `chord/bootstrap/run_chord.py:597` claims "Empty output bindings returns accumulated_outputs", but `_resolve_bindings` with an empty mapping returns `{}`. The comment is misleading; correcting it is a one-line comment edit on a pinned surface (ledger row would be required; recommended to fold into D5 implementation).
- **Two-dialect stage publication:** stage results publish as `stage_<id>` normally but `stage:<id>` for Level-S join participants (`runtime_loop.py:1069, 1124–1125`). Any composition-output resolution over `stages.`/`joins.` must handle both forms (relates to RC-WS3A-1 stage-identity ergonomics; runtime identity mapping itself is resolved).

---

## 4. Authority review (commission §3.3)

### 4.1 Existing contracts sufficient for implementation (D1–D4)

| Requirement | Existing contract |
|---|---|
| Memory admission / governance | `chorais/runtime/memory_governance.py` (already consumed by live `memory_*` binding sources) |
| Memory read/write execution | `DefaultMemoryAdapter` + `InMemoryBackend`, wired at `run_chord.py:752–765` |
| `memory.` reference resolution | The WS3-A resolver itself (`_ws3a_resolve_reference`); only the vocabulary-only gate must be lifted and routed to the governed `memory_read` path |
| Absence semantics (`default`/`exists`) | WS3-C transformation chain (`_WS3C_FILTER_REGISTRY`, `chord/ir/filter_registry.py`, 13 builtins) + a typed-absence model in the resolver; compile-time precedents for `exists`/`default` already exist in `effective_builder.py` (short-circuit at `1714–1715`, no-op filter at `1719`) |
| Durable persistence | `SQLiteMemoryBackend` (`chorais/memory/backends/sqlite_memory.py`) — **wiring an existing backend is permitted** ("existing memory-consumer wiring"); no new backend authored. Opt-in only (parameter/env), preserving `InMemoryBackend` as default to avoid regressing existing executions |
| Provenance / replay | Existing `binding_*` evidence event pathway (WS3-A/B/C contract, unchanged shape discipline) |

### 4.2 Required implementation changes (all within permitted scope)

1. Lift `memory.` from `WS3A_VOCABULARY_ONLY_ROOTS` and route resolution through the existing governed `memory_read` binding path (D2).
2. Introduce a **typed-absence outcome** from the resolver (Present / Missing / Null / Empty / Refused / Failed per commission §8.1) so that absence flows into the WS3-C chain as a distinguishable value: `default` applies to Missing (per preferred rule; Null/Empty treatment explicitly determined in the semantic contract deliverable D5), `exists` returns false on Missing. **Governance refusal remains an error and never becomes a default value** (commission §8.4 safety rule; ABS-05). This is a runtime design decision within the existing resolver + FilterRegistry; the full semantic contract is recorded in deliverable D5 before INT/ABS evidence runs.
3. Wire the existing `SQLiteMemoryBackend` as an opt-in durable backend in `run_chord.py` (D3).
4. Additive tests, fixtures, and documentation-matrix updates.

### 4.3 WS3-D5 output: reserved-surface analysis (summary)

All three commission §9.3 options touch a reserved or frozen surface; detail and recommendation are in `WS3-D-D6-OUTPUT-AUTHORITY-DECISION-INPUT-01.md`:

| Option | Surface touched | Consequence |
|---|---|---|
| A — standard output tool (intrinsic tool publishes result) | `IntrinsicToolExecutor` — **frozen** (`api_freeze_manifest.json:26`) | Freeze-governance path; result remains indistinguishable from state inside `accumulated_outputs` — weakest conformance with D-7 |
| B — declarative output (generalise assembly lowering beyond assemblies) | **New Chord grammar/AST/IR** — reserved (§20 "New Chord output syntax") | Reuses the existing tokens, terminal `output_bindings` runtime path; no result-shape change; freeze untouched; smallest runtime delta, but requires the reserved language decision |
| C — extend frozen `RuntimeResult` with a canonical output field | `RuntimeResult` — **frozen** (`api_freeze_manifest.json:56`), canonical forms golden-pinned, evidence digests pin `runtime_result` shape | Heaviest; trips freeze + golden + digest governance |

**Executor analysis favours Option B** as the smallest architecture-conformant approach consistent with D-7, but this is an Authority determination, not an assumed-authority implementation.

### 4.4 Protected and frozen surfaces implicated

- Freeze manifest (`chorais/runtime/api_freeze_manifest.json`): `IntrinsicToolExecutor` (L26), `RuntimeResult` (L56), `to_canonical_dict`, `DefaultRuntimeLoop`; frozen error-code families `runtime.tool.*`, `runtime.binding.*`.
- XM8 lockdown manifest surfaces relevant to WS3-D (confirmed present): `chorais/runtime/memory_adapter.py`, `memory_governance.py`, `runtime_classes.py`, `runtime_loop.py`, `runtime_loop_debug.py`, `stage_executor.py`, `chorais/scena/ast.py`, `chord/bootstrap/run_chord.py`, `chord/ir/builder.py`, `chord/ir/effective_builder.py`, `chord/parser/ast.py`, `chorais/execution/canonical_registry_contract.py`, `chord/emitter/canonical.py`, plus golden files.
- **Not touched under this commission:** `tests/fixtures/mvp/lockdown_manifest.json` (no manifest modification authorised); `chord/ir/filter_evaluator.py` and `chord/ir/interpolation_validator.py` (RC-WS3C-3 triage population — assessment only).

### 4.5 System Probe sufficiency

Sufficient for all six SP-D scenarios (SP-D1..SP-D6) using the **existing four operations** (`system_name`, `greet`, `read_fixture`, `delayed_echo`), the existing plugin invocation bridge (`chorais/runtime/plugin_invocation_bridge.py:85–239`, wired `run_chord.py:703–729`, gated by `CHORAIS_LOCAL_DEVELOPMENT_PLUGINS`), and unchanged `distributions/chorais-probe/`. No probe modification authorised or required.

### 4.6 Governance implications

- MVP-GOV1-01 binding-governance remains binding for every `memory.` consumption; the WS3-A root-governance check already precedes resolution and will precede the chain (WS3-C ordering unchanged).
- Governance refusals are errors upstream of absence semantics; the refusal→default conversion is structurally impossible in the planned design because refusal raises before the absent-value outcome is produced.
- Reserved-key protection (`__ws3b_join_results__`, `__last_error__`, etc.) unchanged; memory operations do not expose runtime-state keys.

---

## 5. Surface classification (commission §20)

| Action | Classification |
|---|---|
| Lift `memory.` vocabulary-only gate; route through governed `memory_read` | Permitted — "existing binding-root integration", "existing memory-consumer wiring" |
| Typed-absence outcome + `default`/`exists` via existing FilterRegistry | Permitted — "existing FilterRegistry consumption" |
| Opt-in wiring of existing `SQLiteMemoryBackend` | Permitted — "existing memory-consumer wiring"; NOT a new persistence backend (none authored) |
| Memory governance reuse | Permitted — MVP-GOV1-01 preserved |
| Additive tests/fixtures, documentation-matrix updates | Permitted |
| Interim XM8 ledger rows | Permitted |
| **New Chord output syntax (composition-level output declaration)** | **Reserved** — required for Option B; Authority decision input issued |
| New intrinsic output tool | Reserved — and trips frozen surface (Option A) |
| Frozen result-contract modification | Reserved — and trips freeze governance (Option C) |
| New CLI output contract | Reserved — bounded presentation integration only where already authorised; the CLI question is folded into the D6 decision input |
| Lattice, persona/cluster, MCP, scheduler, new resolver, new governance engine, parser redesign, XM8 re-freeze, remote push | Excluded |

---

## 6. Corrections to commission assumptions

1. **`error.` root is already operational.** Commission §6 describes the `error.` root as "subject to its accepted execution context", and the inventory framing implied it might be vocabulary-only like `memory.`. In fact `error.` already resolves at runtime (`stage_executor.py:2540–2547`, from `state.accumulated_outputs["__last_error__"]`). **Only `memory.` is vocabulary-only.** WS3-D2's scope is correspondingly narrower: lift and route `memory.` only.
2. **Stale `run_chord.py:597` comment** ("Empty output bindings returns accumulated_outputs") contradicts actual `_resolve_bindings` behaviour (empty mapping → `{}`). Recorded; correction proposed to fold into the D5 implementation commit (ledger row required for the pinned file).

---

## 7. Opening deliverable status against commission §22

| Deliverable | Status |
|---|---|
| D1 Opening Architecture and Scope Assessment | **This record** |
| D6 (output architecture decision input) | `WS3-D-D6-OUTPUT-AUTHORITY-DECISION-INPUT-01.md` — issued to Authority; **D5 implementation blocked pending decision** |
| D5 default/exists semantic contract | To be produced before INT/ABS evidence (design within permitted scope; authority already confirmed by RC-WS3C-1 routing to WS3-D) |
| D2–D4, D7–D18 | To follow per gate sequence WS3-D1..D11 |

---

## 8. XM8 obligations carried into implementation

- Ledger: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` — **append a row BEFORE each modification** of any pinned surface, with pre-edit digest, origin, planned change, evidence, and status AUTHORISED-PENDING-CONSOLIDATED-RE-FREEZE.
- Run the XM8 lockdown check at each implementation gate; reconcile every discrepancy by exact path and digest; **stop on unexplained drift**; preserve attribution chains.
- No manifest modification; consolidated re-freeze deferred until WS-3 completion (per acceptance disposition §8).

---

## 9. Conclusion

The opening gate establishes that WS3-D's memory, persistence and absence-semantics areas rest on contracts that already exist and are partially consumed; only wiring, gate-lifting and absence-model work is required — all within the commission's permitted boundaries. The composition-output area cannot proceed without the Authority's Option A/B/C determination.

**Determination: WS3-D0 — PASS WITH CONDITIONS.**
**Condition: no WS3-D5 (canonical composition output) implementation until the Authority determines the D6 decision input. WS3-D1–D4 may proceed.**
