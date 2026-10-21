# E6/G6 — x27 Retirement Triage

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification |
| DECOR Anchor | DECOR-ECOS.1 |
| Activity | E6/G6 x27 Retirement Triage |
| Classification | Classification · Dependency Mapping · Retirement Impact Analysis ONLY |
| Status | COMPLETE — Wave-3 clearance RECOMMENDED |
| Authority Basis | E6/G6 Retirement Disposition rulings Q1–Q8 + §9 matrix |
| Standing Constraints | SC1–SC8 · E3 (XM8) · E9/SC5 (substrate) · x140/x141 export gates · no retirement execution |

---

## 1. Executive Summary

The x27 retirement triage is complete. Findings:

1. **Production is v2-clean.** No live production code path depends on the Wave-3 runtime-spine family. Production coupling is exactly two sites: (a) the 8 v2 export statements in `chorais/runtime/__init__.py` (lines 257–270 — **not** in `__all__` (:291), therefore unpinned and freeze-neutral), and (b) `chorais/runtime/runtime_loop_v2.py` itself, the retired module.
2. **The coupling estate is 24 test files + 2 production files = 26 files** (fresh census, this session — supersedes the briefing's 24 and the prior recount's 25; deltas explained in §3). 9 files are pure-v2 (retire whole); 15 are mixed (v2 test functions retire, live tests stay).
3. **Both live-through-v2 candidates from the census were verified disposable this session.** `test_governance_determinism_gate_integration_pass` asserts vacuously (`is False or is True`) around a live call; `test_large_provenance_chain_stress` was reclassified pure-v2 (body verified: constructs `DistributedRuntimeHooksV2`, calls the v2-only `simulate_provenance_corruption`, asserts only on simulator output). **No live test requires rewiring to survive Wave 3.**
4. **CLI verification was executed through the real CLI per ruling Q1**, using a valid chord subject: the two v2-coupled CLI paths (`debug` source-input, `registry dependencies`) are **fail-closed-broken today** (raw `AttributeError: 'CanonicalScena' object has no attribute 'providers'` raised inside `chord/pipeline_v2/lowering.py:104`), `validate-chord` works with no v2 dependency, and `validate` fails gracefully through its catch. Retirement cannot degrade any production command — it removes existing breakage.
5. **Wave-3 clearance: RECOMMENDED CLEAR**, subject to the implementation-phase conditions in §8 (mixed-file function-level splitting, x140/x141 export-gate respect, freeze-neutral verification).
6. **No distributed-substrate coupling exists** (no sutarti/mesh imports in the estate) → Q2 discharged without ECOS-D escalation.
7. **XM8 impact: zero.** Nothing in the estate is manifest-pinned; retirement adds no drift; E3 trajectory unaffected.
8. A **secondary census** (§5) maps the wider v2 reference surface: guard tests with negative assertions (retirement-safe), string-mention-only files (unrelated), the NATOS `NatosEnvelopeV2` family (different family, out of scope), and the 16 pipeline-family (`chord.pipeline_v2`) test couplings that belong to items D/G (Wave 2).

---

## 2. Mandate & Method

### Commissioned scope (per E6/G6 rulings)

- **Q1**: Wave 3 is atomic or not executed; x27 triage is mandatory before any Wave-3 execution. Methodology constraint: CLI/distributed-coupled candidates must be verified **through the CLI**, not through test structures alone; no retirement may hamper an existing production artifact or command.
- **Q2**: ECOS-A owns triage (classification · dependency mapping · retirement impact analysis); escalate to ECOS-D only if genuine substrate coupling is discovered. Purpose is explicitly **not** distributed-substrate redesign.
- This activity performs **no** code changes, no test changes, no manifest changes, no retirement execution, no ADR edits.

### Method

1. **Import-direction analysis** — for every v2-family module, determine whether imports point v2→live (retirement deletes consumers only) or live→v2 (retirement breaks production).
2. **Detector sweep** — capital-`V2` class references (`RuntimeLoopV2`, `DistributedRuntimeHooksV2`, `SealingEngineV2`) + v2 module-path imports (`hooks_v2`, `sealing_v2`, `runtime_loop_v2`, `errors_v2`, `invocation_executor_v2`, `recovery_v2`, `routing_v2`) across `tests/`.
3. **Per-test classification** — for every estate file, classify each test as v2-lane or live; boundary cases verified by body read.
4. **Live CLI execution** — real `chorais` invocations against a real chord subject with verbatim output capture (§6).
5. **XM8 cross-check** — estate files against the 408-entry freeze manifest.
6. **Secondary census** — the wider `_v2|V2` reference surface outside the Wave-3 estate, classified by family.

### Explicitly out of scope

Retirement execution · persona rebind implementation · substrate redesign · XM8 reconciliation · envelope-evidence work · any authority act.

---

## 3. Census Refresh

### Wave-3 runtime-spine coupling estate — 26 files (fresh, reproducible census)

| Category | Count | Files |
|---|---|---|
| Production | 2 | `chorais/runtime/__init__.py` (export block :257–270, 8 import statements, not in `__all__` :291) · `chorais/runtime/runtime_loop_v2.py` (the spine module itself) |
| Tests — pure-v2 | 9 | See §4 |
| Tests — mixed | 15 | See §4 |

Supersedes the briefing's 24 and the prior recount's 25. Deltas:

- `tests/unit/test_tool_invocation_convergence_x7t.py` **excluded** — its v2 references are negative assertions (`assert "RuntimeLoopV2" not in source`, `assert "pipeline_v2" not in source` against the bootstrap). It is a convergence guard, not a v2 consumer; retirement keeps it permanently green.
- `tests/unit/test_end_to_end_pipeline_x27.py` **added** — missed by the prior census; classified this session (§4).

### Import directions (v2 spine → live modules; retirement deletes consumers, never providers)

| v2 module | Imports (live) |
|---|---|
| `runtime_loop_v2.py` | `chorais.runtime.canonical` · `replay_validation` |
| `invocation_executor_v2.py` | `admissibility` |
| `recovery_v2.py` | `admissibility` |
| `routing_v2.py` | `admissibility` |
| `errors_v2.py` | `chorais.runtime.error_registry` |
| `sealing_v2.py` | 3 spine modules (internal) |
| `distributed_hooks_v2.py` | stdlib only (leaf) |

No estate file imports sutarti, mesh, or any distributed-substrate module. **No ECOS-D escalation is required (Q2 discharged).**

---

## 4. Per-File Classification

Counts are per test function. "(census)" = carried from the triage census; "✓ verified" = re-verified by body read this session.

### Pure-v2 files — retire whole (9)

| File | Suite | v2 tests | Live tests | Verification |
|---|---|---|---|---|
| `tests/unit/test_runtime_loop_v2_b12.py` | b12 | 22 | 0 | census |
| `tests/unit/test_runtime_errors_v2_b13.py` | b13 | 11 | 0 | census — imports only v2 modules (:5–8) |
| `tests/unit/test_distributed_governance_drift_x27.py` | x27 | 27 | 0 | census |
| `tests/unit/test_distributed_determinism_scoring_x27.py` | x27 | 25 (2 direct + 23 module-level) | 0 | census |
| `tests/unit/test_distributed_envelope_sealing_x27.py` | x27 | 20 (4 + 16 module-level) | 0 | census |
| `tests/integration/test_distributed_determinism_flow_x27.py` | x27 | 17 (2 + 15 module-level) | 0 | census |
| `tests/dark/test_distributed_envelope_dark_x27.py` | x27 | 14 | 0 | ✓ verified — single class, `setUp` imports `SealingEngineV2`, all tests exercise the v2 engine exclusively |
| `tests/dark/test_distributed_determinism_dark_x27.py` | x27 | 13 | 0 | census — setUp-only import |
| `tests/dark/test_distributed_determinism_golden_x27.py` | x27 | all | 0 | census |

### Mixed files — split: v2 test functions retire, live tests stay (15)

| File | Suite | v2 tests | Live tests | Verification |
|---|---|---|---|---|
| `tests/dark/test_distributed_governance_dark_x27.py` | x27 | 4 | 6 | census |
| `tests/golden/test_distributed_governance_golden_x27.py` | x27 | 3 | 7 | census |
| `tests/integration/test_distributed_governance_flow_x27.py` | x27 | 6 | 4 live-only | census |
| `tests/dark/test_end_to_end_dark_x27.py` | x27 | 17 | 6 | census |
| `tests/golden/test_end_to_end_golden_x27.py` | x27 | 11 | 1 | census |
| `tests/integration/test_end_to_end_flow_x27.py` | x27 | 10 | 4 | census |
| `tests/golden/test_distributed_envelope_golden_x27.py` | x27 | v2 refs | 2 live remain | census |
| `tests/integration/test_distributed_envelope_flow_x27.py` | x27 | v2 refs | 1 live remains | census |
| `tests/unit/test_distributed_governance_boundary_x27.py` | x27 | 5 | 5 | census |
| `tests/unit/test_distributed_governance_chain_x27.py` | x27 | 6 | 27 | census |
| `tests/unit/test_distributed_governance_comprehensive_x27.py` | x27 | 9 | 17 | census |
| `tests/unit/test_distributed_governance_security_x27.py` | x27 | 9 | 13 | census |
| `tests/unit/test_distributed_provenance_merge_security_x27.py` | x27 | 8 | 10 | census |
| `tests/unit/test_end_to_end_pipeline_x27.py` | x27 | 3 | ~22 | ✓ verified this session — `TestRuntimeLoopOperatorConfigIntegration` (:422–454) imports `RuntimeLoopV2` (3 tests; `apply_operator_config`/`get_operator_config` are RuntimeLoopV2-only APIs, no live rewire target); `TestEndToEndPipeline` exercises the live `ExecutionEngine` incl. sealing phases — stays |
| `tests/unit/test_failure_modes_x27.py` | x27 | **32** | **0** | ✓ verified this session — **census correction**: the previously-tentative live candidate `test_large_provenance_chain_stress` (:475–488) constructs `DistributedRuntimeHooksV2()` and calls `simulate_provenance_corruption` (v2-only API), asserting only `result["simulated"] is True`. It is pure v2-lane. Whole file uniformly constructs `hooks = DistributedRuntimeHooksV2()`. Retire whole. |

---

## 5. Dependency Map

### 5.1 Live-API equivalence review (nothing to rewire)

No live equivalent exists for the v2-only APIs exercised by the estate:

- `DistributedRuntimeHooksV2`: `determinism_scoring`, `governance_drift_detection`, `determinism_gate`, `governance_confidence_scoring`, `simulate_*` chaos methods — v2-only.
- `SealingEngineV2`: `seal_*` methods — v2-only.
- `RuntimeLoopV2`: `apply_operator_config` / `get_operator_config` (:347, :399) — RuntimeLoopV2-only.

**Live sealing is real and lives elsewhere**: `chorais/runtime/execution_engine.py:295–478` (`enable_governance_sealing` / `enable_provenance_sealing` + trace keys), `chorais/routing/route_execution_plan.py:199–298`, `chorais/routing/distributed_router.py:182–183`. The x27 end-to-end sealing tests exercise this live engine and **stay**.

**Live operator-config coverage exists elsewhere**: pipeline construction paths + `test_operator_config_x27.py` (0 v2 references). The 3 v2 operator-config lanes in `test_end_to_end_pipeline_x27.py` have no rewire target and no coverage gap results from their retirement.

### 5.2 Persona rebind scope (Q3 — RE-BIND, not retire)

- Coupling: `chorais/persona/capability_resolution.py:8` and `chorais/persona/semantic_enforcement.py:9` both import exactly `from chord.pipeline_v2.types import EffectiveScenaIRv2, ScenaIRv2`.
- Usage: type annotations at 8 parameter sites + attribute access on `.capability.{capability_id, provider_candidates}`, `.stages`, `.metadata.extra["distributed"]`, `.distributed.{partition, lease, commit, reconcile, replay_collector}`.
- **Production callers pass `ir_v2=None` always** — all `ir_v2=` call sites are intra-module forwarding (:479–493, :919–937) or test fixtures.
- `ScenaIRv2` / `EffectiveScenaIRv2` do **not** exist in `chord/ir/types.py` (the authoritative model: L1 classes `ValueIR…AssemblyIR…PersonaEffectiveIR…`).
- Rebind target: lossless authoritative equivalents (CanonicalScena-based annotations or small adapter dataclasses). Both modules are otherwise live persona machinery — not retirement candidates.
- Production consumers of `chorais.persona.registry` (`runtime_cli.py:34`, `provider_registry_shim.py:50,231,284`, `discovery.py:48`, `hub.py:241,1819`, `mock_engine.py:15`) consume via `registry`, not via the two coupled modules; the coupling rides on `persona/__init__.py:1,19` module imports.
- Test fixture scope (6 files construct v2-type fixtures): `test_persona_capability_resolution_engine.py`, `test_persona_matrix_golden.py`, `test_persona_semantic_enforcement.py`, `test_persona_verification_golden.py`, `test_semantic_enforcement_csafety.py`, `tests/fastlane/test_fastlane_persona_verification.py`.

### 5.3 CLI v2 map (item G — `compile_scena_ir_v2`)

| Site | Location | Status |
|---|---|---|
| Import + call | `chorais/cli/debug_cli.py:12`, `:258` (`_from_chord_source`) | Fail-closed broken (§6) |
| Import + call | `chorais/cli/chord_runner.py:16`, `:201` (`_parse_ir`) | Fail-closed broken; `validate()` catches, `debug_plan()` does not |

`debug_cli.py:253–256` carries the R-A(c) M.2.1 **D-6 unmask** comment: `compile_scena_ir_v2` always raises on `CanonicalScena`; the `_fallback_*` helpers are "retained but now uncalled" (ties to item F). The JSON-input debug path (`_from_assembly_payload`, :240–242) bypasses v2 entirely.

### 5.4 Pipeline-family production census (verified this session)

Exactly **4 non-test files** import `chord.pipeline_v2`:

1. `chorais/cli/debug_cli.py` — item G
2. `chorais/cli/chord_runner.py` — item G
3. `chorais/persona/capability_resolution.py` — Q3 rebind
4. `chorais/persona/semantic_enforcement.py` — Q3 rebind

**`chord/pipeline_v2/assembly_lowering.py` has NO production consumer** (dormant; consumed only by `tests/test_assembly_h1_lowering.py`). Package retirement (item D) therefore requires **no production lowering migration** — only persona rebind + CLI call-site disposition.

`chord/pipeline_v2/` inventory (11 modules): `__init__`, `assembly_lowering`, `errors`, `handoff`, `lowering`, `pipeline`, `projection`, `semantic_enforcement`, `semantic_projection`, `types`.

### 5.5 Secondary census — v2 references outside the Wave-3 estate

| Class | Files | Disposition relevance |
|---|---|---|
| **Guard tests (negative assertions)** | `tests/unit/test_tool_invocation_convergence_x7t.py`; `tests/unit/test_hitl_3_batch_m_s7_cli_mode_b_unit.py` (`test_no_v2_delegation_wrapping`); `tests/golden/test_hitl_3_batch_m_s7_cli_mode_b_golden.py` (docstring) | Retirement-safe; assertions become permanently true |
| **String-mention only (unrelated)** | `tests/cognition/invariants/test_safety_invariants.py` (`"V2"` violation code) · `tests/unit/test_drift_detection_framework_x28.py` (`"hash_v2"`) · `tests/full_pipeline/test_canonical_replay_assertions_x4111.py` + `test_canonical_replay_independence_x4114.py` (`"provider_output_v2"`) · `tests/unit/test_phase8b_versioning.py` (envelope v2 negotiation) · `tests/unit/web/plugins/test_plugin_live_channels_x27.py` (`'analytics_v2'`) · `tests/golden/x69_asset_generators.py` (mermaid node) · `tests/runtime_validation/test_runtime_governance_execution_x5882.py` (fixture filename) | No coupling |
| **NATOS family (different family)** | `tests/unit/test_hitl_3_batch_m_s2_natos_unit.py`; `tests/integration/test_hitl_3_batch_m_s2_natos_integration.py` (`NatosEnvelopeV2`, `chorais/natos/natos_envelope_v2.py`) | Out of scope; note only — do not conflate with the runtime v2 estate |
| **Pipeline-family test couplings — `compile_scena_ir_v2` consumers (7)** | `test_runtime_debugger_v1_b32.py`, `test_runtime_debugger_v1_b321_dark.py`, `test_runtime_debugger_v1_b321_golden.py`, `test_runtime_debugger_cli_b341_dark.py`, `test_runtime_debugger_cli_b341_golden.py`, `tests/fastlane/test_fastlane_runtime_debugger_stability.py`, `test_compiler_pipeline_v2_b24.py` | Wave 2 (items D/G): retire with the v2 compile path or retarget to the authoritative compiler |
| **Pipeline-family test couplings — `pipeline_v2.types` / `assembly_lowering` consumers (9)** | 6 persona fixture files (§5.2) + `tests/test_assembly_h1_lowering.py`, `tests/test_assembly_h2_persona_semantics.py`, `tests/test_defaults_registry_h2_integration.py`, (b24 counted above) | Wave 2 (item D): rebind fixtures or retire with package |
| **Recorded artefact (not a test)** | `tests/results/HITL-3/Batch-M/m5s4e-roundtrip-certification.py` | Excluded from test census; historical record |

---

## 6. CLI Operational Verification (Q1)

Ruling Q1 requires CLI/distributed-coupled candidates to be verified **through the CLI**, not through test structures alone, and that no retirement may hamper an existing production artifact or command.

### Method and subject provenance

- Entry point: `chorais` → `chorais.cli.main:main` (`pyproject.toml` `[project.scripts]`).
- Blueprint subjects (`ecosystem/blueprints/...`) **fail at Chord grammar parse** before any v2 involvement (e.g. `entry_stage: "Start"` → `mismatched input near '"Start"'` at 2:15) — upstream of the v2 call sites, hence unusable as v2-path subjects.
- Valid subject: extracted from `tests/unit/test_cli_run_chord_x5410e.py::_valid_source()` → `/tmp/ecos-a-triage-subject.chord` (outside the repository; no repo writes).

### Verbatim results

**`chorais registry dependencies /tmp/ecos-a-triage-subject.chord` — exit 1, RAW TRACEBACK (uncaught):**

```
File "chorais/cli/main.py", line 1369, in main
    debug_info = runner.debug_plan(str(args.path))
File "chorais/cli/chord_runner.py", line 173, in debug_plan
    scena_ir, persona_ir = self._parse_ir(chord_source)
File "chorais/cli/chord_runner.py", line 201, in _parse_ir
    scena_ir = compile_scena_ir_v2(chord_to_scena(chord_source))
File "chord/pipeline_v2/pipeline.py", line 12, in compile_scena_ir_v2
    ir_v2 = lower_scena_ir_to_ir_v2(scena_ir)
File "chord/pipeline_v2/lowering.py", line 104, in _scena_surfaces
    providers = {k: value_ir_to_primitive(scena_ir.providers.values[k]) ...}
AttributeError: 'CanonicalScena' object has no attribute 'providers'
```

**`chorais validate-chord /tmp/ecos-a-triage-subject.chord` — WORKS (exit 0):**

```json
{"runtime_validation": {"diagnostics": [{"code": "SCENA_VERSION_DEPRECATED", "message": "Version '1.0.0' is deprecated (recommended >= 1.1.0)", "severity": "warning", "stage": "validation"}], "status": "ok"}, "surface": "file", "surface_inventory": {"assembly": 1, "chorus": 1, "cluster": 0, "persona": 0, "scena": 1}}
```

No v2 dependency — this command is unaffected by items D/G.

**`chorais debug /tmp/ecos-a-triage-subject.chord --cmd help --format json` — exit 1, RAW TRACEBACK (uncaught):**

```
File "chorais/cli/main.py", line 1190, in main
    return run_debug_cli(...)
File "chorais/cli/debug_cli.py", line 185, in run_debug_cli
    cli = build_debug_session(assembly_or_chorus, fmt)
File "chorais/cli/debug_cli.py", line 132, in build_debug_session
    timeline, scena_envelope, runtime_envelope = _load_debug_artifacts(assembly_or_chorus)
File "chorais/cli/debug_cli.py", line 245, in _load_debug_artifacts
    return _from_chord_source(source)
File "chorais/cli/debug_cli.py", line 258, in _from_chord_source
    compiled = compile_scena_ir_v2(scena_ir)
File "chord/pipeline_v2/pipeline.py", line 12 → lowering.py:104
AttributeError: 'CanonicalScena' object has no attribute 'providers'
```

**`chorais validate /tmp/ecos-a-triage-subject.chord` — exit 1, GRACEFUL structured error (caught):**

```
[error] [chorais.validation_error] AttributeError: 'CanonicalScena' object has no attribute 'providers'
```

### Interpretation (Q4 evidence)

1. The v2 compile step contributes **zero operational value** on source-input paths: it cannot consume `CanonicalScena` and fails identically with v2 absent from the call chain.
2. Fail-closed is **deliberate** (D-6 unmask comment): silent fallback masking was removed; `_fallback_*` helpers are retained but uncalled (item F).
3. `debug` source-input and `registry dependencies` surface a **raw traceback** (uncaught); `validate` catches and reports gracefully. The inconsistency is a Wave-2 design input for the item-G call-site disposition.
4. **No retirement under items D/G can degrade any working command.** The only v2-coupled commands are already broken-by-design for source input; the JSON debug path and `validate-chord` are v2-free.
5. **Wave 3 CLI impact is zero**: the spine estate does not touch the CLI call sites (those are item G / Wave 2).

---

## 7. Retirement Impact Analysis

### Wave 1 — F (`_fallback_*` family) + I (`_build_execution_graph` shim) + L1/L2 (`scena/compiled.ExecutionPlan` retire → `RouteExecutionPlan` enact)

- Independent of the Wave-3 estate. `_fallback_*` is already uncalled (D-6 evidence, §6.3).
- Consumer census for `_build_execution_graph` and `scena/compiled.ExecutionPlan` was **not** performed this session — to be executed inside the retirement work unit before each removal (Q8 evidence-package field).

### Wave 2 — D (`chord.pipeline_v2` package) + G (`compile_scena_ir_v2`) — gated

- **Gates**: Q3 persona rebind (design + 6 fixture files, §5.2) and the CLI call-site disposition (item E / Q4 — evidence now complete, §6).
- Production impact: exactly 4 files (2 CLI call sites removed or re-pointed to the authoritative compile path; 2 persona modules rebound to lossless authoritative types).
- Test impact: 16 pipeline-family test files (§5.5): 7 `compile_scena_ir_v2` consumers retire or retarget; 6 persona fixture files update; `test_assembly_h1_lowering.py`, `test_assembly_h2_persona_semantics.py`, `test_defaults_registry_h2_integration.py`, `test_compiler_pipeline_v2_b24.py` retire or retarget with the package.
- No production lowering migration required (assembly_lowering dormant, §5.4).

### Wave 3 — A (runtime v2 spine ×8) + B (`sealing_v2`) + C (`distributed_hooks_v2`) + J (b12/b13 + x27 v2 lanes) + K (`runtime __init__` exports) — ATOMIC per Q1

- Production: remove the 8 export statements from `chorais/runtime/__init__.py` (unpinned → **freeze-neutral**, no XM8 impact) + delete `runtime_loop_v2.py` and spine modules. All spine imports point v2→live — retirement deletes consumers only.
- Tests: 24 files — 9 retire whole, 15 split (v2 test functions removed, live tests retained; §4). No live test requires rewiring (§5.1); the 2 live-through-v2 candidates are verified disposable.
- Substrate: zero coupling (§3). CLI: zero impact (§6.5). XM8: zero drift.
- Implementation gates: function-level splitting discipline for the 15 mixed files; x140/x141 export protections respected during the `__init__` edit; post-edit freeze-neutral verification.

### Production-artifact protection statement

Per Q1: the executed pipeline (`run_chord_source → DefaultRuntimeLoop`), the `chord` CLI, `chorais run`, `validate-chord`, the JSON debug path, and the live sealing/execution engine have **no dependency on any Wave-3 module**. The only CLI paths touching v2 (`debug` source-input, `registry dependencies`) are already fail-closed-broken by design, and their coupling is to item G (Wave 2), not the Wave-3 estate. No production artifact or command is degraded by any wave; Wave 2 *removes* existing breakage.

---

## 8. Wave-3 Clearance Determination

**RECOMMENDED: CLEAR.** Evidence:

1. **Executed-path dependency review** — production coupling is only `__init__` exports (unpinned) + the retired module itself; all spine imports point v2→live.
2. **Consumer census** — 24 test files, per-test classified (§4); fresh reproducible sweep.
3. **Live-through-v2 review** — 2 candidates, both verified disposable this session (vacuous assertions; simulator-only body).
4. **No rewire targets required** — v2-only APIs have no live equivalents; live sealing and operator-config coverage exist elsewhere and stay green.
5. **CLI verification per Q1** — executed through the real CLI with verbatim capture; no command degraded (§6).
6. **Substrate check** — no sutarti/mesh coupling; Q2 discharged without ECOS-D escalation.

Residual conditions for the implementation work unit (not blockers): mixed-file function-level splitting; x140/x141 export-gate respect; freeze-neutral verification post-edit.

---

## 9. Proposed Retirement Work Unit Scope

Structure follows §9 matrix rulings and Q7 (dedicated work unit, waves separated internally). Every candidate retires under the Q8 evidence-package format (authority basis · executed-path dependency review · consumer census · test census · replacement authority · discharge statement · resulting ADR-0078 status).

- **Phase R1 (Wave 1, independent):** F `_fallback_*` family · I `_build_execution_graph` shim · L1 `scena/compiled.ExecutionPlan` retire + L2 `ExecutionPlan → RouteExecutionPlan` enact · L4 fold-ins (R7/R8) where they surface.
- **Phase R2 (Wave 2, gated):** D `chord.pipeline_v2` package — gated on Q3 persona rebind (rebind design + 6 fixture files) — and G `compile_scena_ir_v2` with the 2 CLI call-site disposition (remove or re-point to authoritative compile; resolves the raw-traceback/graceful inconsistency). Consumes the Q4 evidence in §6 for the item-E CLI debug-surface disposition.
- **Phase R3 (Wave 3, atomic):** A runtime v2 spine ×8 · B `sealing_v2` · C `distributed_hooks_v2` · J b12/b13 + x27 v2 lanes (9 whole + 15 splits) · K `runtime __init__` export block. Pre-conditions: x27 triage (this document — complete), x140/x141 gate respect, mixed-file splitting discipline.
- **Validation phase:** full-suite run (`--only-failures` per authority's output-bloat guidance) · CLI re-verification of the four commands (§6) · XM8 drift check (expect zero) · single-path verification (no v2 entry points remain) · L7 `_canonical_error` residue consolidation (post-Wave-3 per L7 ruling) · L3/R6 cleanup (post-Wave-3 per Q6).

---

## 10. Findings

1. Production is v2-clean for the Wave-3 estate; coupling is exactly `runtime/__init__.py` exports (unpinned, freeze-neutral) + `runtime_loop_v2.py` itself.
2. Estate census: 26 files (2 production + 24 test: 22 x27 + b12 + b13); supersedes earlier 24/25 counts; x7t guard excluded, `test_end_to_end_pipeline_x27.py` added.
3. All spine imports point v2→live; retirement deletes consumers, never providers.
4. 9 test files retire whole; 15 split; failure_modes corrected to 32 v2 + 0 live (whole-file retire).
5. Both live-through-v2 candidates verified disposable; no live test requires rewiring.
6. v2-only APIs (hooks chaos/determinism methods, SealingEngineV2, RuntimeLoopV2 operator-config) have no live rewire targets; live equivalents exist elsewhere and stay.
7. CLI v2 verification (Q1): `debug` source-input and `registry dependencies` fail-closed-broken with raw tracebacks inside `pipeline_v2/lowering.py:104`; `validate-chord` works v2-free; `validate` fails gracefully. v2 compile contributes zero operational value.
8. `chord.pipeline_v2` production census: 4 non-test files only (2 CLI item-G, 2 persona Q3-rebind); `assembly_lowering` has no production consumer (dormant).
9. Persona rebind (Q3) scope is bounded: 2 modules, 8 annotation sites, 6 test fixture files; production callers pass `ir_v2=None` always.
10. No distributed-substrate coupling → Q2 discharged without ECOS-D escalation.
11. XM8: estate unpinned; retirement adds zero manifest drift; E3 trajectory unaffected.
12. Guard tests (x7t, S7 CLI mode B) assert v2 absence — retirement keeps them permanently green.

---

## 11. Open Items

1. **Item E disposition (CLI debug surfaces)** — Q4 ruling was RETAIN PENDING pending operational-value analysis; §6 provides that evidence. Disposition is an authority act, not a triage act.
2. **Persona rebind annotation design** — lossless equivalent selection (CanonicalScena-based vs adapter dataclasses) is a design task inside the retirement work unit.
3. **Wave-1 consumer censuses** — `_build_execution_graph` and `scena/compiled.ExecutionPlan` consumer/test censuses not performed this session; required as Q8 evidence fields before their removal.
4. **L1/L2 and L4 scheduling** — which wave carries the ExecutionPlan rename and R7/R8 fold-ins is a commissioning decision.
5. **Golden/dark re-baselining** — splitting 15 mixed files may shift golden counts in the validation phase; expected and non-material if behavioural suites stay green.
6. **CLI call-site replacement authority** — remove vs re-point to the authoritative compile path is a Wave-2 design decision requiring authority sign-off within the retirement work unit.