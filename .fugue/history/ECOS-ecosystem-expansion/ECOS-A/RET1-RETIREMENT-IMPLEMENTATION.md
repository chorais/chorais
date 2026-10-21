# RET-1 — ECOS-A Retirement Implementation

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification |
| Work Unit | RET-1 — Retirement Implementation (per AR-7 commissioning) |
| Status | COMPLETE — validation executed, awaiting authority acceptance |
| Method | Controlled demolition by **archive-move** (AR-1: copy to `archive/retired/` preserving directory structure; never blind delete) in phases R1 → R2 → R3 (atomic) → post-Wave-3 acts → validation |
| Stop conditions | SC1–SC8 in force throughout; none triggered |
| Date | 2026-10-16 |

---

## 1. Scope Executed

### Phase R1 — Wave 1 (F, I, L1, L2; L4 folded later)

| Item | Ruling | Act executed |
|---|---|---|
| **F** — `_fallback_*` family | RETIRE | Removed `_fallback_scena_envelope` + `_fallback_runtime_envelope` from `chorais/cli/debug_cli.py` (verified uncalled — D-6 unmask evidence); D-6 comment updated to record their retirement |
| **I** — `_build_execution_graph` shim | RETIRE | Removed single definition `chorais/runtime/scena_executor.py` (was :537–545); zero-references census re-verified before removal; `ScenaExecutor` frozen export and `S7(a)` transport surface untouched (H = RETAIN CLOSED) |
| **L1** — `scena/compiled.ExecutionPlan` family | RETIRE | Whole-file retirement: the family census showed the auxiliary types (`ExecutionStage`, `ExecutionTransition`, `ExecutionMetadata`, `ExecutionMetadataContract`, `ExecutionOrigin`, `ExecutionVersion`, `HaltingRule`) had **zero production consumers** beyond the `scena/__init__` re-export and the dedicated x5005 suite — retiring the head class alone would have left seven orphan types. `chorais/scena/compiled.py` deleted (archived); `scena/__init__.py` import block + `__all__` entries removed; stale `scena/types.py` comment updated to reference the authoritative executable-plan surface; x5005 retired whole; x5000 retargeted (see §4) |
| **L2** — `ExecutionPlan` → `RouteExecutionPlan` | ENACT | Class renamed at `chorais/routing/route_execution_plan.py`; consumers updated (`routing/__init__.py` import + `__all__`, `distributed_router.py` import + `RoutingDecision.execution_plan` default_factory); `ExecutionPlanBuilder` and `build_execution_plan` intentionally unchanged (ruling names the class only — builder naming recorded as follow-on, §11) |
| **L4** — R7/R8 residue | FOLD INTO RETIREMENT WORK | `ProviderInvokerV2` retired with the spine (R3); D1-ruled transport surface (`ProviderInvocationEngine`/`MemoryInvocationEngine`) remains under H = RETAIN CLOSED; no standalone act remained |

### Phase R2 — Wave 2 (persona rebind → D package → E/G CLI → suite disposition)

1. **Q3 persona rebind (AR-4)** — new structural surface module `chorais/persona/ir_surface.py` (`PersonaScenaIRSurface` + component surfaces) carrying **exactly the attribute surface the persona engines consume** (`capability`, `stages`, `metadata.extra`, `distributed`). `capability_resolution.py` and `semantic_enforcement.py` re-imported from the surface; the rebind also de-v2'd the modules' own vocabulary (params `ir_v2`/`effective_ir_v2` → `ir`/`effective_ir`; `CapabilityBindings.ir_v2_binding` → `ir_binding`; diagnostic source/evidence/path strings de-v2'd) — production callers pass `None` for the IR parameters (verified census), so zero production behaviour change. `persona/__init__.py` exports the surface types for fixture construction.
2. **D — `chord.pipeline_v2` package** | RETIRE | Archived to `archive/retired/chord/pipeline_v2/` (10 modules, structure preserved; `ordering.py`/`scena_merge.py` were already deleted by WU-5) and removed from the live tree. Final import census before deletion: **zero live importers**.
3. **E — CLI debug surfaces (AR-5: RETIRE with schema-snapshot act)** — `_from_chord_source` removed; `_load_debug_artifacts` now accepts **only the assembly JSON payload** and raises a clean, structured error for source/non-JSON input (JSON payload path retained — v1 debugger lives); `main.py` debug handler catches and emits `{"error": ...}` JSON to stderr (graceful, matching `validate`'s posture — resolves the raw-traceback inconsistency recorded in triage §6.3); `registry dependencies` subparser + handler removed; `ChordRunner._parse_ir` re-pointed to the authoritative lowering (`to_canonical_dict(chord_to_scena(source))`); `ChordRunner.debug_plan` deleted (its only consumer was the retired subcommand). **Schema snapshot act**: verified vacuously satisfied — `_parse_cli_schema` enumerates only top-level command options/positionals; the `registry` command's recorded shape is unchanged by sub-subparser removal; `tests/unit/test_runtime_api_freeze_x141.py` green (11 passed), snapshot file untouched.
4. **G — `compile_scena_ir_v2`** | RETIRE | Discharged entirely by D + E (both call sites removed/re-pointed).
5. **Suite disposition (16 pipeline-family files)** —
   - **Retired whole (5)**: `test_compiler_pipeline_v2_b24.py`, `test_assembly_h1_lowering.py`, `test_assembly_h2_persona_semantics.py`, `test_defaults_registry_h2_integration.py`, `test_semantic_enforcement_csafety.py` — each tests v2-pipeline behaviour itself (`assembly_lowering` has no production consumer).
   - **Rebound (7)**: 5 fixture suites (`test_persona_capability_resolution_engine`, `test_persona_matrix_golden`, `test_persona_semantic_enforcement`, `test_persona_verification_golden`, `tests/fastlane/test_fastlane_persona_verification`) + 2 dark suites (`test_persona_matrix_dark`, `test_persona_verification_dark`) — fixture builders now construct `PersonaScenaIRSurface`; assertions de-v2'd.
   - **Retargeted (6)**: b32, b321 dark/golden, b341 dark/golden, `tests/fastlane/test_fastlane_runtime_debugger_stability.py` — debugger-v1 suites now source envelope payloads from the hand-authored `tests/fixtures/debugger_payloads.py` (`debugger_envelope_payloads()`), which mirrors the payload contract the debugger engines consume. Rationale: the debugger v1 is a **retained surface**; its suites tested debugger logic against envelopes that happened to be produced by the dormant compiler. Hand-authored payloads keep the retained-surface coverage without preserving dormant machinery (no artificial preservation tests — the fixtures are the debugger's own input contract). All 68 debugger tests green on the new fixtures.
   - **chord_runner unit suite**: `test_debug_plan` removed with its method.

### Phase R3 — Wave 3 (ATOMIC per Q1/AR-2)

Executed as one act; no partial state existed at any point:

- **A — Runtime v2 spine** | RETIRE | 9 modules archived to `archive/retired/chorais/runtime/` and deleted: `runtime_loop_v2`, `errors_v2`, `persona_gate_v2`, `routing_v2`, `invocation_planner_v2`, `invocation_executor_v2`, `state_transition_v2`, `sealing_v2`, `distributed_hooks_v2`, **plus `recovery_v2`** (in the A×8 inventory; missed by the triage's grep pattern but verified zero-reference and retired in the same atomic act).
- **B — `sealing_v2`** | RETIRE (cleared by x27 triage) | retired with A.
- **C — `distributed_hooks_v2`** | RETIRE (cleared by x27 triage) | retired with A.
- **J — b12/b13 + x27 v2 lanes** | RETIRE | 10 whole-file suites archived+deleted (b12, b13, `test_failure_modes_x27`, drift/scoring/sealing/determinism/envelope pure-v2 lanes); **14 mixed files split** — original archived, v2 test functions removed from live files (AST-driven function-level removal; `test_failure_modes_x27` census correction honoured as whole-file retire). Live x27 estate: **138 tests, green**.
- **K — `runtime/__init__.py` export block** | RETIRE | v2 import block (:257–270) removed; `runtime.__all__` verified **already v2-free** (v2 symbols were never in `__all__` — x141 `frozen_symbols` unaffected; test green).

### Post-Wave-3 acts (per L3/L7 rulings, triage §9 validation phase)

- **L3 / R6 — `never` predicate kind** | ENACT | Removed from `PredicateKind` Literal, `PredicateIR.__post_init__` validation, `_normalise_predicate` branch (`executable_plan.py`), and the evaluator branch (`predicate_evaluator.py`). F-16 census held: nothing emits `never`; the 3 never-posture test cases (x546a `test_never_predicate_edge_is_never_scheduled`, x541b reserved-kind mapping ×2) retired with the posture they asserted.
- **L7 — `_canonical_error` consolidation** | CONSOLIDATE | The four residual per-class dict-construction helpers were retired; call sites now use the authoritative `chorais/runtime/runtime_classes.py::canonical_error` (WU-3D D1 constructor), exactly matching the WU-3D precedent in `runtime_loop.py`/`transition_router.py`/`stage_executor.py`:
  - `tool_invoker.py` — 15 call sites rewritten to `self._decorate_error(canonical_error(...), error_type=...)` (output shape proven identical: `_decorate_error` already produces the typed `error_code`/`error_message`/`error_type` projection); private method deleted.
  - `provider_adapter.py` — 1 call site + method deleted (one local `canonical_error` dict renamed `error_record` to avoid shadowing).
  - `predicate_evaluator.py` — 1 call site inlined + method deleted.
  - `chord/bootstrap/run_chord.py` — 2 call sites + staticmethod deleted.
  - Note: the checkpoint listed `runtime_loop_observability.py` as a fifth residue — verified already clean (no `_canonical_error`; consolidated during WU-7).

**Not executed (out of scope)**: retirement of item H (S7(a) transport surface — RETAIN CLOSED), L8 distributed/MCP helper dupes (RETAIN PENDING, E9/SC5), L9 `orchestration_surface_compatibility` (→ WU-9), XM8 reconciliation (programme-close), NATOS family, generated parser `ast_model_v2` (grammar domain).

---

## 2. Files Modified / Retired

### Retired to `archive/retired/` (structure preserved)

| Class | Files |
|---|---|
| Production modules (11) | `chord/pipeline_v2/` package (10 modules) · `chorais/scena/compiled.py` · `chorais/runtime/{runtime_loop_v2, errors_v2, persona_gate_v2, routing_v2, invocation_planner_v2, invocation_executor_v2, state_transition_v2, sealing_v2, distributed_hooks_v2, recovery_v2}.py` |
| Test suites retired whole (16) | `test_runtime_loop_v2_b12`, `test_runtime_errors_v2_b13`, `test_failure_modes_x27`, `test_distributed_governance_drift_x27`, `test_distributed_determinism_scoring_x27`, `test_distributed_envelope_sealing_x27`, `test_distributed_determinism_flow_x27`, `test_distributed_envelope_dark_x27`, `test_distributed_determinism_dark_x27`, `test_distributed_determinism_golden_x27`, `test_compiler_pipeline_v2_b24`, `test_assembly_h1_lowering`, `test_assembly_h2_persona_semantics`, `test_defaults_registry_h2_integration`, `test_semantic_enforcement_csafety`, `test_execution_plan_x5005` |
| Mixed-file originals (14) | `test_distributed_governance_{dark,golden,flow}_x27`, `test_end_to_end_{dark,golden,flow}_x27`, `test_distributed_envelope_{golden,flow}_x27`, `test_distributed_governance_{boundary,chain,comprehensive,security}_x27`, `test_distributed_provenance_merge_security_x27`, `test_end_to_end_pipeline_x27` (pre-split copies) |

### Modified (production, 14)

`chorais/cli/debug_cli.py` · `chorais/cli/chord_runner.py` · `chorais/cli/main.py` · `chorais/persona/capability_resolution.py` · `chorais/persona/semantic_enforcement.py` · `chorais/persona/__init__.py` · **new** `chorais/persona/ir_surface.py` · `chorais/scena/__init__.py` · `chorais/scena/types.py` · `chorais/routing/route_execution_plan.py` · `chorais/routing/__init__.py` · `chorais/routing/distributed_router.py` · `chorais/runtime/__init__.py` · `chorais/runtime/scena_executor.py` · `chorais/runtime/executable_plan.py` · `chorais/runtime/predicate_evaluator.py` · `chorais/runtime/provider_adapter.py` · `chorais/runtime/tool_invoker.py` · `chord/bootstrap/run_chord.py` · `pyproject.toml` (pytest `norecursedirs` guard including `archive` — added **before** any archiving)

### Modified (tests, 24)

Persona rebound (7) · debugger retargeted (6) + new `tests/fixtures/debugger_payloads.py` · mixed splits (14, live files) · `test_scena_data_model_x5000` (retarget) · `test_cli_chord_runner_x27` (debug_plan removal) · `test_runtime_loop_x546a` + `test_executable_plan_builder_x541b` (never-posture cases) · `tests/fastlane/test_fastlane_persona_matrix` (kwarg rename)

---

## 3. Concepts Assimilated / Retained

| Concept | Disposition |
|---|---|
| Persona IR structural surface | **Assimilated** — `PersonaScenaIRSurface` in `chorais/persona/ir_surface.py` replaces the v2 type dependency with a lossless structural view of the consumed attribute surface |
| Digest-chain state transitions | Already authoritative (`state_transition.py`, WU-3D) — untouched |
| Debugger v1 envelope payload contract | **Assimilated as test fixture authority** — `tests/fixtures/debugger_payloads.py` |
| Sealing (live) | Untouched — `execution_engine.py` / `route_execution_plan.py` / `distributed_router.py` remain the live sealing path (triage §5.1) |
| `ScenaExecutor` + S7(a) transport surface | RETAIN CLOSED — untouched |
| `ExecutionPlan` (routing) | **Renamed** `RouteExecutionPlan` — unambiguous route-plan identity |

## 4. Tests Updated / Added / Removed

- **Removed with retired surfaces**: 16 whole suites + v2 functions of 14 mixed files + `test_debug_plan` + 3 never-posture cases (≈ −245 executed tests vs WU-8).
- **Retargeted**: x5000 compiled-leg stand-in; 6 debugger suites onto `debugger_envelope_payloads()`; persona fixtures onto `PersonaScenaIRSurface` (assertion sources `ir_v2.capability` → `ir.capability`, bindings field `ir_binding`).
- **Added**: `tests/fixtures/debugger_payloads.py`; `chorais/persona/ir_surface.py` (production, fixture-facing).
- **Consolidated**: debugger fixtures ×6 → 1 shared helper; `_canonical_error` ×4 → `runtime_classes.canonical_error`.
- No test was added or retained solely to preserve dormant v2 behaviour (WU-3D test-transition rules honoured).

## 5. Behaviour Preservation Evidence

1. **Executed path untouched**: `run_chord_source → DefaultRuntimeLoop` and `chord/ir` lowering were not modified by RET-1 (only `run_chord.py`'s error *construction* moved to the authoritative constructor — same payload shape).
2. **Live x27 estate**: 138 tests green post-split (governance chain/comprehensive/security/boundary/provenance-merge, end-to-end pipeline incl. live `ExecutionEngine` sealing, envelope provenance flows).
3. **Persona engines**: 31 persona tests green post-rebind; engine algorithms untouched — only type source + vocabulary.
4. **Debugger v1**: 68 tests green on hand-authored payloads; engines untouched.
5. **CLI behaviour matrix** (post-RET-1, live CLI): `validate-chord` ✓ unchanged · `validate` ✓ **restored** (previously always-fail through v2) · `debug` JSON payload ✓ · `debug` source-input → clean structured error (previously raw traceback through v2) · `registry dependencies` → removed · `governance analyze` ✓ **restored** (status: success; previously always failure through v2). The two restorations are removals of v2-induced breakage, recorded in the E discharge statement — not behavioural regressions.
6. **x140/x141 export protections**: `ScenaExecutor` frozen export intact; `runtime.__all__` unchanged (76 symbols; v2 symbols were never in `__all__`); x141 suite 11/11 green; CLI/LSP schema snapshot untouched.

## 6. Determinism Preservation Evidence

- Digest machinery untouched (`canonical.py`, `state_transition.py` digest chain, `runtime_classes.canonical_error`/`canonical_payload`).
- `canonical_error` consolidation is output-identical: `canonical_payload(mapping)` ≡ `to_canonical_dict({"value": mapping})["value"]` (verified in source); `_decorate_error` reproduces the typed tool-invoker projection exactly.
- Golden suites green (`tests/golden` 885-test slice pass); executable_plan goldens contain no `never` kinds (verified) and were unaffected.
- Debugger snapshot/replay digest-stability tests pass on fixed-authored payloads.
- `debug` envelope JSON rendering unchanged (table/json/ndjson renderer untouched).

## 7. XM8 / E3 Record

| Metric | Value |
|---|---|
| Pre-RET-1 drift | 54 drifted + 1 missing (`expanded.py`, WU-5) = 55 failures |
| New drift entries (+5) | `chorais/runtime/__init__.py` (K) · `chorais/runtime/tool_invoker.py` (L7) · `chorais/runtime/predicate_evaluator.py` (L3+L7) · `chorais/scena/types.py` (L1 comment) · `chorais/persona/__init__.py` (rebind exports — **not forecast**: the triage/handoff mis-scoped the pinned set; recorded here as a census correction) |
| New missing entries (+1) | `chorais/scena/compiled.py` (L1 deletion; manifest drop is programme-close's) |
| Post-RET-1 | 59 drifted + 2 missing = **61 failures** — full-suite run shows `test_xm8_lockdown.py` 61 failed, consistent |
| Disposition | **Expected Freeze Event** (E3 posture reaffirmed); trajectory 55 → 61 consistent with authorised retirement; **no refreeze, no hash updates, no manifest modification** — programme-close owns reconciliation and the deleted-entry manifest drop |

## 8. ADR-0078 Discharge Packages (Q8 format)

| Candidate | Authority basis | Executed-path dependency review | Consumer census | Test census | Replacement authority | Discharge statement | Resulting ADR-0078 status |
|---|---|---|---|---|---|---|---|
| **A** runtime v2 spine ×9 | Matrix A RETIRE (Wave-3 cleared, AR-1/AR-2) | All spine imports point v2→live; live modules import none of them | Intra-spine + `runtime/__init__` exports only | 10 whole suites + 14 mixed splits | None required — spine had no executed-path duty | Obligation **discharged through removal**: dormant execution machinery gone; executed path unaffected (18,454 green) | Executed-path obligations complete; dormant-side C1/C2 questions **moot** — the surfaces no longer exist |
| **B** `sealing_v2` | Matrix B (cleared by x27 triage) | Zero live importers | Intra-spine + envelope suites | envelope golden/flow engine tests retired; live provenance tests kept | Live sealing in `execution_engine.py`/`route_execution_plan.py` (pre-existing) | Discharged through removal | — |
| **C** `distributed_hooks_v2` | Matrix C (cleared by x27 triage) | Zero live importers outside spine | Intra-spine | x27 hooks lanes retired; no live equivalent needed (v2-only APIs) | None (v2-only APIs had no rewire target; triage §5.1) | Discharged through removal | — |
| **D** `chord.pipeline_v2` package | Matrix D RETIRE (after persona rebind) | Final census: 0 live importers post-rebind + CLI disposition | 4 production files (all dispositioned) + 16 test files | 5 retired, 7 rebound, 6 retargeted | `chord/ir/types.py` + `chord/lowering/` (AO-1/AO-2) + `PersonaScenaIRSurface` | Discharged through removal; **C1/C2 v2-side obligations moot** (projection/type surfaces no longer exist) | C1 (executed path): evidenced (WU-8) · v2-side: discharged by retirement |
| **E** CLI debug source path + `registry dependencies` | AR-5 RETIRE (Q4 operational-value evidence) | JSON debug path v2-free and retained | 2 CLI sites + `debug_plan` | chord_runner unit test updated | JSON payload path (retained); authoritative `_parse_ir` | Discharged through removal; **two commands restored to working order** (validate, governance analyze) | — |
| **F** `_fallback_*` | Matrix F RETIRE | Uncalled (D-6 evidence) | 0 | 0 | None — failures surface unmasked (pre-existing posture) | Discharged through removal | — |
| **G** `compile_scena_ir_v2` | Matrix G RETIRE | Both call sites dispositioned in E | debug_cli + chord_runner | fixture suites retargeted/retired | Authoritative lowering (`chord_to_scena` → canonical) | Discharged through removal | — |
| **I** `_build_execution_graph` | Matrix I RETIRE | Single def, zero refs | 0 | 0 | `ScenaExecutor` normalization surfaces (S7(a), retained) | Discharged through removal | — |
| **J** b12/b13 + x27 v2 lanes | Matrix J RETIRE | n/a (tests) | 24 files classified | 10 whole + 14 splits | Live suites (138 green) | Discharged through removal | — |
| **K** `runtime/__init__` exports | Matrix K RETIRE | `__all__` v2-free | x141 (green) | — | n/a | Discharged through removal (recorded drift) | — |
| **L1** `scena/compiled` family | Matrix L1 RETIRE | 0 production consumers | `scena/__init__` re-export only | x5005 whole; x5000 retargeted | Authoritative executable plan (`runtime/executable_plan.py`) | Discharged through removal | — |
| **L3/R6** `never` kind | L3 ENACT LATER → executed post-Wave-3 | Nothing emits `never` (F-16) | 2 files | 3 posture cases retired | `always`/`conditional`/`error` kinds (WU-6 semantics) | Enacted: reserved-but-unused kind removed | — |
| **L7** `_canonical_error` ×4 | L7 CONSOLIDATE post-Wave-3 | Constructor authority pre-existing (WU-3D D1) | 19 call sites | behavioural suites green | `runtime_classes.canonical_error` | Consolidated; duplicate dict-construction removed | C-family posture unchanged (WU-8 evidence stands) |

## 9. Single-Path Verification

- `grep` live tree for v2 module imports / `*_v2` runtime modules: **zero** (remaining `*_v2.py` files are the NATOS envelope family and the generated parser AST model — both explicitly out of scope).
- Shim-pattern scan (`v2_wrapper|v2_adapter|v2_bridge|legacy_forwarder|temporary_alias|compat`): **zero** real hits (only unrelated schema-versioning parameter names).
- Entry points: one authoritative execution path (`run_chord_source → DefaultRuntimeLoop`), one lowering authority (`chord/lowering/`), one semantic authority (`chord/ir/types.py`), one CLI.
- `pipeline_v2`, `compile_scena_ir_v2`, `SealingEngineV2`, `DistributedRuntimeHooksV2`, `RuntimeLoopV2`: no live references (docstring provenance mentions only).
- Residual docstring provenance statements (assimilation history) retained intentionally in `state_transition.py`, `canonical.py`, `error_registry.py`, `chord/ir/types.py` — they describe origin, not dependency.
- x7t / S7-CLI-Mode-B guard tests assert v2 absence — permanently true.

## 10. Validation Results

| Check | Result |
|---|---|
| Full suite (`chord-test-all --json --only-failures`) | **18,456 executed · 18,454 passed · 2 failed · 0 timeouts · 17 skipped · 0 errors** — `tests/results/ECOS/ECOS-A/RET-1-full-testrun.json` (241 s) |
| The 2 failures | `test_xm8_lockdown.py` (61 = expected-freeze-event drift, §7) · `test_hitl_3_batch_m_s7_cli_mode_b_unit.py::TestFabricatedSurfacesRemoved` (pre-existing WU-3E CLI-Mode-B finding — E-series forward concern, unchanged) |
| Timeouts | The 3 WU-3E-classified timeouts (x4914, HITL m5s4a ×2) **did not recur** — consistent with their suspected environment/load sensitivity; non-material to convergence |
| Phase gates | R1 slice 1,195 green · persona 31 green · CLI suites 78/79 (1 pre-existing) · debugger 68 green · x27 estate 138 green · unit/scena/fastlane 11,031 green · dark/golden/integration 885 green |
| CLI verification (Q1 discipline) | All six commands exercised live — §5 |
| XM8 | 55 → 61 fully attributed (§7); no refreeze |
| Archive collection | pytest `norecursedirs` guard verified: 0 archived files collected |

## 11. Risks

1. **XM8 ledger growth (55 → 61)** — recorded, expected-freeze-event class; reconciliation cost grows at programme close (manifest drop now covers `expanded.py` + `compiled.py` deletions).
2. **`DependencyGraphBuilder` orphaned** — its only consumer (`registry dependencies`) was retired; the module stays (DependencyGraph/DependencyAnalyzer are directly test-covered). Recorded as a follow-on retirement candidate.
3. **`ExecutionPlanBuilder` naming** — retains the pre-rename name while producing `RouteExecutionPlan` (ruling named the class only). E8-class naming candidate for follow-on.
4. **`registry dependencies` capability loss** — dependency-graph inspection for chord files is no longer reachable via CLI; the underlying analyzer remains library-accessible. If operational demand emerges, a v2-free re-commissioning can be raised as a forward concern.
5. **Debugger payload provenance** — the JSON debug path now has no in-repo producer of payloads (historically the dormant compiler, which was already fail-closed). Payloads are test/hand-authored; if a live producer is later needed it must come from the authoritative runtime (candidate future enhancement, cf. D3 envelope-evidence posture).
6. **Authored `type: never` transitions** — after L3, a hand-authored never transition would fall through to conditional/always. Unreachable via the grammar/lowering (F-16), but a future grammar change would need to re-address it.

## 12. Follow-On Work

1. **WU-9 (Orchestration Family)** — now unblocked per AR-9; L6 (R11/O2 live-half), L8, L9 route here per rulings.
2. **Programme-close XM8 reconciliation** — manifest drop for `expanded.py` + `compiled.py` + hash re-baseline of the 59 drifted files (owner: programme-close; E3).
3. **Follow-on retirement candidates (E6/G6)**: `DependencyGraphBuilder` (orphaned), `ExecutionPlanBuilder` naming, `chorais/cli/dependency_graph.py` module-level review, remaining `runtime_loop_observability` consolidation already done (record only).
4. **Envelope-evidence surfacing** (D3 posture) and **T2 classifier expansion** (AD-21) — unchanged, future enhancement candidates.
5. **ADR-0074 housekeeping (E5)** and **X.11 blueprint correction (E7)** — unchanged forward concerns; X.11 references to `_build_execution_graph`/x27 v2 lanes are now historical.

## 13. Findings

1. The retirement estate was exactly as triaged — plus `recovery_v2.py` (in the spine inventory but absent from the triage's import-census regex) and one pinned-file mis-scope (`persona/__init__.py`, `runtime/__init__.py` were pinned despite triage text calling the export block freeze-neutral). Both corrections are recorded in §2/§7; neither changed the retirement outcome.
2. Whole-file retirement of `scena/compiled.py` (rather than class-only) was justified by census: zero production consumers of the auxiliary types beyond re-export.
3. The x141 schema-snapshot act for item E was **vacuously satisfied** — sub-subparser removal is invisible to the snapshot schema.
4. `validate` and `governance analyze` were v2-broken-by-coupling and are restored by the E/G disposition — the strongest evidence that the dormant estate held no executed-path duty.
5. The 3 legacy timeouts did not recur under the post-retirement suite — consistent with WU-3E's non-material classification.
6. Zero compatibility architecture was created at any point (AC2/AC3 hold by construction and by grep).

## 14. Questions Remaining

1. Authority acceptance of RET-1 (this record) → unlocks WU-9 commissioning review (AR-9 sequence).
2. Does authority wish `DependencyGraphBuilder` retired in a follow-on E6/G6 micro-act, or retained pending WU-9?
3. Should the restored `validate`/`governance analyze` behaviour change be noted in any user-facing release documentation at programme close?

---

## 15. Success Condition Check (AR-7 mandate)

| Condition | Status |
|---|---|
| Executed path protected (full suite green bar pre-existing findings) | ✅ 18,454 passed |
| No partial Wave-3 execution | ✅ atomic act, verified end-state |
| Mixed-file discipline (live tests stay) | ✅ 138 x27 live tests green |
| x140/x141 respected | ✅ both freeze suites green |
| CLI verified through real commands | ✅ six-command matrix |
| XM8 drift recorded, never refrozen | ✅ §7 |
| ADR-0078 discharge packages | ✅ §8 |
| Repository simpler: 21 production modules + 26 test files removed; zero shims added | ✅ |