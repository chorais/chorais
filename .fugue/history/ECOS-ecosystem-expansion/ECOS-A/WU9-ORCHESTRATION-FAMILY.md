# WU-9 — Orchestration Family (ECOS-A)

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification |
| DECOR anchor | DECOR-ECOS.1 |
| Work unit | WU-9 — Orchestration Family (commissioned under Option 1: contract consumption + ownership clarification) |
| Type | Implementation work unit — bounded contract consumption, naming ownership, determinism evidence |
| Authority basis | WU-9 commission (session-log sixteenth checkpoint, 2026-10-16): Q1 R11→WU-10 candidate · Q2 OrchestratorPhase enactment MANDATORY, four-class rename only on evidenced overlap · Q3 L9 rename + ownership record ONLY · Q4 E8 naming disposition into W9 · Q5 ExecutionPlanBuilder rename into W9 · Q6 DependencyGraphBuilder → programme-close · Q7 CapabilityRouting record-only · Q8 X.4.8 record-only (no activation, no retirement) |
| Obligation sources | ADR-0094 §1/§2/§6/§8 + Conformance · WU-2 contract §3.3/§6.1/§6.2 · WU-9 commissioning review (obligations 1–13) · E6G6 checkpoint F-19/L6/L9 · RET-1 findings |
| Status | **IMPLEMENTATION COMPLETE** — all commissioned phases executed; full suite green against the known-failure baseline |

---

## 1. Executive Summary

WU-9 executed the commissioned orchestration-family phases in incremental, independently gated order:

- **W9-A** — four governance records filed (O3 router-generation collapse, O4 route-outcome collapse, CapabilityRouting artefact re-binding, ADR-0094 §1 execution-spine nuance). No code.
- **W9-B** — O5 determinism evidence pass across the three surviving stacks (runtime, orchestrator, governor). **No wall-clock leak into any hash payload found.** One truthful-docstring remediation (`SystemClock`), recorded as XM8 expected freeze event.
- **W9-C** — S4 `OrchestratorPhase` vocabulary enactment per ADR-0094 §2 (mandated): 427 mechanical replacements across 6 pinned production files + 23 test files; carrying field `stage_type` → `phase` including serialized surfaces; Q2 four-class responsibility analysis recorded — **no rename of the four orchestrator classes** (distinct domains, no evidenced overlap).
- **W9-D** — L9 bounded ownership act: monolith renamed `orchestration_surface_compatibility.py` → `orchestration_surface.py` with ownership docstring and all 15 reference sites updated; E8 naming disposition `drift_detection_framework.py` → `drift_detection.py`; Q5 `ExecutionPlanBuilder` → `RouteExecutionPlanBuilder` (completes the L2 rename).
- **W9-E** — A6 boundary documentation (admission ≠ dispatch) on both evaluator surfaces per WU-2 §3.3.

No new execution path, no compatibility architecture, no authority-chain divergence, no distributed-substrate touch. The v2 estate remains untouched (retired in RET-1). Full-suite validation: **18,278 passed / 2 failed (both pre-existing known) / 2 timeouts (both pre-existing known) / 0 errors**.

---

## 2. Scope Executed

| Phase | Commissioned scope | Executed | Notes |
|---|---|---|---|
| W9-A | O3 record; O4 record; CapabilityRouting re-binding record; ADR-0094 §1 spine note | ✅ | §3 below — tranche-record material only |
| W9-B | O5 determinism evidence pass (clock audit, CDC evidence, `SystemClock` docstring) | ✅ | §4 below — no leak, docstring fixed |
| W9-C | S4 `OrchestratorPhase` enactment + Q2 four-class analysis | ✅ | §5 below |
| W9-D | L9 rename + ownership record; E8 `drift_detection_framework` naming disposition; Q5 `ExecutionPlanBuilder` rename | ✅ | §6 below |
| W9-E | A6 boundary naming/docs | ✅ | §7 below |
| Exclusions | R11/planner/scheduler/RoutePlan convergence · monolith migration · DependencyGraphBuilder retirement · X.4.8 activation/retirement · distributed substrate/mesh/sutarti · XM8 reconciliation · ADR/contract text edits | ✅ honoured | none executed, none absorbed |

Phase gates (incremental-delivery discipline — each phase compiled, passed targeted suites, remained reviewable and reversible before progressing):

| Gate | Suites | Result |
|---|---|---|
| Census (pre-implementation) | full reference sweeps for all rename targets + pin-status map + x140/x141 manifest cross-check | 22 monolith refs; 17 pinned-file edit set identified; **zero** x140/x141 manifest hits for any renamed path/symbol |
| W9-C | 17 orchestrator/fixtures suites (x480–x48f, x839, x882, x884, x4112, x4102, x4106, x4109) | **117 passed** + 20 subtests |
| W9-C | 14 full-pipeline suites (x490–x499, x4910–x4913, x492) | **66 passed** |
| W9-D | 25+ orchestration-family suites (x55xx/x56xx) + x28 drift + runtime-CLI + x27 route + x141 freeze | **2,567 passed** |
| W9-E | evaluator-family suites + x141 + x710 golden | **344 passed** |
| Final | full suite (`--only-failures`) | §11 below |

---

## 3. W9-A — Records (tranche-record material only)

### R-1 · O3 router-generation concern separation — COLLAPSED TO RECORD

The third router generation (`chord/pipeline_v2` / `routing_v2`) no longer exists — retired in RET-1 Wave 3 (v2 estate). Surviving router generations:

| Generation | Surface | Posture |
|---|---|---|
| v1 transition router | `chorais/runtime/transition_router.py` | **Executed StageNavigation authority** (AO-3 chain) |
| X.6 `DistributedRouter` | `chorais/routing/distributed_router.py` | Live, distributed-adjacent (SC5 boundary) |

Concern separation stands as ratified: StageNavigation on the executed path; DistributedPlacement in the routing substrate. Any residual unification folds into R11 (WU-10 candidate). **Record-only; no further convergence work authorized at this checkpoint.**

### R-2 · O4 route-outcome vocabulary — COLLAPSED TO RECORD

The v2 route-outcome vocabulary (`PRIMARY`/`DEGRADED_ROUTE`) no longer exists (retired with `routing_v2`). `EdgeType` (`runtime/distributed_routing.py` primitives: `{primary, fallback, delegation, cache_hit, governance_check}`) is the **surviving route-outcome vocabulary**. The remaining RoutePlan-vocabulary question (two `RoutePlan` classes across `runtime/` ↔ `routing/`) is the R11 live half — **reserved to WU-10 per Q1**, not absorbed here.

### R-3 · CapabilityRouting artefact re-binding (Q7 — record only)

WU-2 contract §6.1's CapabilityRouting row still names the retired `routing_v2`. Post-RET-1, the concern's executed-path responsibility resides at:

| Concern role | Post-retirement surface |
|---|---|
| Capability resolution | `chorais/persona/capability_resolution.py` (re-bound off `pipeline_v2.types` in RET-1 Wave 2; binds `persona/ir_surface.py::PersonaScenaIRSurface`) — per ADR-0094 §3 "capability resolution via RegistryHub" |
| Provider-selection evidence | `chorais/runtime/admissibility.py::ProviderSelectionRecord` + `RuntimeContext.selected_*` fields (XM8-pinned; WU-6 contract-wired) |
| Route planning inputs | `chorais/routing/` RoutePlan family (RoutePlan/RoutePlanBuilder/route_planner) — **R11-reserved, WU-10 candidate** |

Governance ownership is unchanged; this is a mapping record, **not** an ADR/contract amendment (Q7 explicit rejection of normative edits honoured). The contract text remains owned by the governance path (FC).

### R-4 · ADR-0094 §1 execution-spine nuance (FB)

ADR-0094 Decision §1 textually names the execution spine as `RuntimeLoopV2` (per ADR-0074 and G1). Post-RET-1 the executed spine is `run_chord_source → DefaultRuntimeLoop` (AO-3), and ADR-0074 is retained as **historical design authority, not execution authority** (E5 ruling). This is recorded as an ADR-text housekeeping nuance for the governance path; **no ADR text was edited in WU-9** (AD-4/AD-16 discipline).

---

## 4. W9-B — O5 Determinism Evidence Pass

**Ratified rule (ADR-0094 §8 / CDC CI-2):** logical tick is the only hashed time; wall-clock only in serialization-class surfaces.

### 4.1 Clock inventory (three surviving stacks)

| Surface | Time semantics | Pin | Verdict |
|---|---|---|---|
| `runtime_classes.RuntimeClock` (L180) | logical tick (`logical_time: int`, `tick()`); consumed by `PersonaRuntimeContext.runtime_clock` | pinned | **Live runtime time authority.** No wall-clock coupling. Fastlane x13 + x142 + runtime-validation suites construct `RuntimeClock(logical_time=0)` deterministically |
| `execution/orchestrator/clock.py` `Clock`/`SystemClock`/`FixedClock` | wall-clock protocol + fixed injection for tests/replay | pinned | Dormant X.4.8 pipeline clocks. `SystemClock` docstring was stale ("used in production runtime flows") — **fixed** (§4.4) |
| `execution/governor/orchestration_runtime.py` | wall timestamps at L50 (`datetime.now(timezone.utc).isoformat()`) and L62 (`decision.timestamp`) | pinned | Written to **context metadata only** (`metadata["orchestration"]["timestamp"]`, `runtime_gates[]`) — never hashed, never used for ordering/identity |

### 4.2 Wall-clock defaults in orchestrator models (audited, retained)

`OrchestratorSignal.timestamp` (L135), `OrchestratorError.timestamp` (L214), `OrchestratorStageResult.timestamp` (L259), `OrchestratorDecision.timestamp` (L306) default to `datetime.now(timezone.utc)`. Audit verdict: these surface **only in serialized evidence** (`to_dict().timestamp` isoformat strings). Determinism suites override them (x48f constructs signals with explicit `datetime(2026,1,1)`; x48b/full-pipeline harness inject `FixedClock`). Changing the defaults would alter dormant-pipeline behaviour — out of W9-B's evidence-pass mandate; **status quo retained and recorded**.

### 4.3 Hash-input audit (CDC evidence — no leak)

| Hash | Inputs (verified at call site) | Time material |
|---|---|---|
| Orchestrator `scena_hash` (`runtime.py` L344) | `{run_id, graph.to_dict(), signal.source, scena_name}` | **None** |
| Orchestrator `registry_hash` (L352) | `{workspace_id, posture, security_level, hub type}` | **None** |
| Orchestrator `_graph_id` (L1425–1429) | `sha256(json.dumps(graph.to_dict()))` | **None** |
| Chorus canonical hash (`orchestration_surface.py` `_build_chorus_canonical_hash_payload` L6460–6611) | identity, membership hashes, graph, metadata surfaces, registry integration, annotation effects, context rules, scena-lowering preparation | **None** — all fields are authored/derived data |
| `MetadataCanonical.metadata_hash` (L739–750) | annotations/context/expansions/governance/meta/owner_id/owner_kind/schedule | **None** |
| `NightlyJobOrchestrator` (`governance/nightly_jobs.py` L103/L110) | frozen placeholder timestamps `"2026-09-09T00:00:00Z"` | deterministic constants, **not wall-clock** |
| Monolith `_IMPURE_GATING_TOKENS` (L9588–9597) | contains `"time"`, `"datetime"` | the monolith's only `datetime` token is a **purity gate that rejects** time-dependent transitions — affirmative evidence of the no-wall-clock-in-hashes posture |

**Conclusion: CDC CI-2 upheld across all three stacks. No wall-clock material enters any hash payload. No remediation required beyond §4.4.**

### 4.4 Remediation executed

`SystemClock` docstring corrected to state the truth: wall-clock provider for the production-dormant X.4.8 orchestrator pipeline; values surface only in serialized evidence; deterministic tests inject `FixedClock`. Pinned-file edit → recorded XM8 expected freeze event (§10).

### 4.5 Conformance mapping (ADR-0094 Conformance-1)

"Layer-boundary vocabulary checks … assert single-vocabulary conformance" — satisfied by the existing conformance corpus, all green post-W9-C: x480 (data models), x482 (graph construction), x48f (deterministic replay), x4102/x4106/x4109 (canonical fixtures/transitions/long pipeline), x13 fastlane (`RuntimeClock` logical-tick suites), x499 (full-pipeline replay determinism). No new test added — the enforcing suites already exist and pass (§8).

---

## 5. W9-C — S4 OrchestratorPhase Enactment (ADR-0094 §2, mandated)

### 5.1 Vocabulary renamed

| Before | After |
|---|---|
| `CanonicalOrchestratorStageType` | `CanonicalOrchestratorPhase` (Literal, same 8 members) |
| `OrchestratorStageType` (= `str`) | `OrchestratorPhase` |
| `_ALLOWED_STAGE_TYPES` | `_ALLOWED_PHASES` — census note: this frozenset is **declarative-only** (defined, zero consumers); renamed in place, flagged for the follow-on register |
| `OrchestratorStage.stage_type` field | `OrchestratorStage.phase` |
| `to_dict()` key `"stage_type"` | `"phase"` |
| metadata/dict keys `"stage_type"` (runtime, error_handler, stage_coordinator) | `"phase"` |
| scena-fixture input key `"stage_type"` (`canonical_scenarios.py`, `scena_loader.py`, stage-coordinator spec dicts) | `"phase"` |
| `_SINGLETON_STAGE_TYPES` / `_STAGE_RANK` (stage_coordinator) | `_SINGLETON_PHASES` / `_PHASE_RANK` |
| `should_halt(stage_type, …)` parameter | `should_halt(phase, …)` |
| locals (`stage_type`, `stage_types`, `ordered_types`, `actual_stage_types`, `_expected_stage_types`, test method names) | `phase`/`phases`/`ordered_phases`/`actual_phases`/`_expected_phases`/`…_valid_phases`/`custom_phase` |

**427 mechanical replacements** (word-boundary, case-sensitive, longest-first) across 6 production files + 23 test files; 4 hand fixes for lookbehind-protected compounds; compile-verified.

### 5.2 Deliberately retained (boundary decisions)

| Surface | Decision | Rationale |
|---|---|---|
| `OrchestratorStage` / `OrchestratorStageResult` / `OrchestratorStageError` / `OrchestratorStageCoordinator` class names | **Kept** | Role nouns (a stage *has* a phase); Q2 ruling keeps the carrying class name |
| `OrchestratorErrorType` members | Kept | Error kinds keyed by phase — unchanged vocabulary |
| Finalization payload key `"type"` (`build_response_payload`) | Kept | Key name already generic; only the value's source field renamed |
| Scena-config option `allow_multiple_stage_types` | **Kept** | Authoring-surface option governing declared-stage multiplicity; reader and all fixture/test occurrences left consistent (regex lookbehind preserved the compound) |
| `scena/ast.py` `stage_type` (L295) | **Untouched** | Grammar domain (G4 exclusion) |
| `distributed/schema/scena.py` `ScenaStageDef.stage_type` | **Untouched** | Distributed substrate (SC5 exclusion) |
| `runtime/stage_executor.py` stage kinds `{prompt, tool, decision, …}` | **Untouched** | Live executed-path execution-shape axis (ADR-0094 §2 mechanics axis) — a different concept from the orchestrator phase vocabulary |
| Cognition ROL/MES scheduler `StageType` enums | **Untouched** | Distinct scheduler families, out of the orchestration family |
| x55c3 `stage["type"]` reads | **Untouched** | Live canonical-scena lowering format |

### 5.3 Q2 — four-class responsibility analysis (no rename)

| Class | Location / pin | Domain | Overlap? |
|---|---|---|---|
| `ScenaOrchestratorRuntime` | `execution/orchestrator/runtime.py` (pinned; **production-dormant**, zero consumers outside `execution/__init__` lazy map) | Deterministic scena stage-by-stage execution (ingress→…→finalize) with governance gates | None |
| `ReplayOrchestrator` | `runtime/replay_harness.py` L161 (pinned, live) | Replay-equivalence verification: admissibility re-evaluation, identity reconstruction, provider simulation → `ReplayResult` + provenance + equivalence report | None |
| `NightlyJobOrchestrator` | `governance/nightly_jobs.py` L76 (unpinned) | Scheduled nightly governance jobs (determinism audit, drift detection, abyss scan, SLO checks, dashboards) with frozen placeholder timestamps | None |
| `GovernanceSubstrateOrchestrator` | `governance/integration_bridges.py` L535 (unpinned) | Governance-substrate integration: pre/post-execution checks around an envelope via runtime hooks, mesh/CLI governance, observability, abyss | None |

**Verdict: four distinct orchestration domains; no overlapping or duplicated responsibilities; the shared suffix "Orchestrator" is descriptive of each class's role in its own domain. No maintainer ambiguity evidenced beyond the now-resolved S4 vocabulary itself. Per Q2, no class is renamed.** Recorded as the separate-ownership deliverable.

### 5.4 X.4.8 dormancy (Q8 — record only)

Recorded: the X.4.8 orchestrator pipeline remains **production-dormant** (zero production consumers outside `execution/__init__.py` lazy map; 15 test suites). No activation, no new consumers, no runtime wiring, no retirement. The S4 rename was executed against this dormant estate exactly as commissioned — blast radius confirmed tests-only.

### 5.5 Declared consequence: deterministic hash-value shift on serialized evidence

`scena_hash` and `_graph_id` are deterministic functions of `graph.to_dict()`. The serialized key `"stage_type"` → `"phase"` therefore changes these **values** for identical graphs. Classification: deterministic output of a renamed surface — reproducible, contained to the dormant pipeline's runtime-integration evidence and its suites; **no authoritative-path golden or digest is affected** (all `canonical_hash` call sites in scope are orchestrator-internal). Suites updated accordingly (§8). SC2 not breached: executed-path behaviour and goldens untouched.

---

## 6. W9-D — L9 Ownership Act + E8 + Q5

### 6.1 Monolith rename (L9 — rename + ownership record ONLY)

`chorais/runtime/orchestration_surface_compatibility.py` (27,253 lines, **not XM8-pinned**) → **`chorais/runtime/orchestration_surface.py`**. This is a rename, **not** a retirement (no archive-move); no symbol relocation, no decomposition, no migration — Q3 prohibitions honoured.

Ownership docstring added at the module head recording:

- **Identity-profile surfaces** (`AuditabilityLevel`, `EthicalPosture`, `IdentityKind`, validators): sole migrated home is `orchestration/identity_governance.py`; this module holds no duplicates.
- **Chorus*/Persona*/Cluster* canonical+semantics machinery and principal/security-class surfaces** (`PrincipalResolution`, `CapabilityAuthorityCanonical`, `SecurityClassSemantics`): remain monolith-resident; full migration is a separately governed future item (commissioning-review Option 3, deferred).
- **Four resolution paths preserved:** direct import; `chorais.runtime` catch-all `__getattr__` (`runtime/__init__.py`); `runtime/orchestration/__init__.py` legacy fallback; the `chorus_metadata`/`chorus_observability`/`chorus_policy` shims. **Fallbacks retained — removal prohibited here** (FD hazard honoured: attribute-resolution behaviour unchanged).
- The historical name `orchestration_surface_compatibility` retired because the module is live load-bearing infrastructure, not a compatibility layer.

All **15 reference sites** updated (8 production + 2 direct-test-importer files + 5 within the same files for drift/builder renames): `runtime/__init__.py`, `orchestration/__init__.py`, `chorus_policy.py`, `chorus_core.py` (×2), `persona.py`, `cluster.py`, `chorus_observability.py`, `chorus_metadata.py`, `x55c23`, `x55c25`. Post-rename residue sweep: zero references to the old module path anywhere in `chorais/` or `tests/` outside the intentional historical mention in the ownership docstring.

### 6.2 E8 naming disposition (Q4): `drift_detection_framework.py` → `drift_detection.py`

- Module renamed (unpinned); import sites updated: `runtime/__init__.py` (pinned — `from .drift_detection import …`, V1 aliases preserved), `cli/runtime_cli.py`, `tests/unit/test_drift_detection_framework_x28.py` (import updated; **filename kept** — the x28 suite identifier is stable).
- Concept name "Drift Detection Framework" remains the spec-level name (`docs/spec/runtime/drift-detection-framework.md`); the module is its implementation home. The historical file paths in `docs/design/drift-detection/*` and `docs/references/trees/*` are **historical design records** — deliberately not rewritten.
- **Duplicate-family note (recorded, not executed):** `runtime/stability_envelope_drift_detection.py` defines a parallel `DriftSeverity`/`DriftDetectionCoordinator` family; `runtime/__init__.py` imports both under unaliased/V1-aliased names. Consolidation is an E6/G6-class follow-on candidate — **out of WU-9 naming scope**.

### 6.3 Q5: `ExecutionPlanBuilder` → `RouteExecutionPlanBuilder`

Completes the L2 rename (`ExecutionPlan` → `RouteExecutionPlan`, RET-1). Updated: class + fluent-method return annotations + `build_execution_plan()` factory in `routing/route_execution_plan.py`; import + `__all__` in `routing/__init__.py`; x27 suite (import, instantiations, test class `TestRouteExecutionPlanBuilder`). Zero other importers existed (census). x140/x141 freeze surfaces unaffected (verified — no manifest entries for any renamed path or symbol; CLI schema snapshot untouched).

---

## 7. W9-E — A6 Boundary Documentation (WU-2 §3.3)

| File | Edit |
|---|---|
| `chorais/execution/evaluators/__init__.py` (pinned) | Docstring: package is the X.8.2 **registry-admission** pipeline; never dispatches actions; `runtime_evaluator_invocation` consumes these evaluators inside stage execution |
| `chorais/execution/runtime_evaluator_invocation.py` (pinned) | Docstring: dispatch-side consumer of evaluators inside stage execution; defines no action semantics; performs no registry admission — admission is `execution/evaluators/` (X.8.2) |

Both are docstring-only edits on pinned files → 2 recorded XM8 expected freeze events.

---

## 8. Tests Updated / Added

**Updated (23 files — retargeted to authoritative vocabulary; zero compatibility/preservation tests added):**

- Production-mirroring unit suites: `test_orchestrator_data_models_x480` (12), `test_orchestrator_stage_coordinator_x482` (54+2 method names), `test_orchestrator_subsystem_integration_x483` (1), `test_orchestrator_finalization_runtime_x485` (5), `test_orchestrator_cross_subsystem_progression_x486` (11), `test_orchestrator_deterministic_replay_x48f` (19), `test_orchestrator_governance_x882` (2), `test_transition_governance_x884` (2)
- Fixtures: `canonical_scenarios.py` (64), `test_canonical_long_pipeline_x4109` (1 + method name)
- Full-pipeline estate: `harness.py` (9), `fixtures/mocks.py` (29), `fixtures/scena_loader.py` (5), `assertions.py` (23 + helper names), x490 (3), x491 (1), x497 (11), x498 (2), x499 (1), x4910 (8 + helper names), x4911 (3), x4913 (1), x4914 (1)
- Monolith importers: x55c23, x55c25
- Drift: x28 import line; Route: x27 builder references

**Added: none.** Justification: the O5 rule is already enforced by existing suites (x48b clock injection, x48f replay, x499, x13 fastlane `RuntimeClock`, x499 full-pipeline determinism); the hash-payload audit is recorded in §4.3; per blast-radius discipline no test was created solely to restate the audit.

---

## 9. Files Modified

**Production (12):**

| File | Pin | Change |
|---|---|---|
| `chorais/orchestrator/models.py` | pinned | W9-C vocabulary + field + to_dict |
| `chorais/orchestrator/__init__.py` | pinned | W9-C export rename |
| `chorais/execution/orchestrator/runtime.py` | pinned | W9-C (65 replacements) |
| `chorais/execution/orchestrator/stage_coordinator.py` | pinned | W9-C (58) + rank/singleton constants + locals |
| `chorais/execution/orchestrator/error_handler.py` | pinned | W9-C (17) |
| `chorais/execution/orchestrator/finalization_runtime.py` | pinned | W9-C (4) |
| `chorais/execution/orchestrator/clock.py` | pinned | W9-B docstring |
| `chorais/runtime/__init__.py` | pinned | W9-D monolith + drift import paths |
| `chorais/runtime/orchestration/__init__.py` | pinned | W9-D fallback import path |
| `chorais/runtime/orchestration/{chorus_core,chorus_metadata,chorus_observability,chorus_policy,cluster,persona}.py` | pinned (6) | W9-D import paths |
| `chorais/execution/evaluators/__init__.py` | pinned | W9-E docstring |
| `chorais/execution/runtime_evaluator_invocation.py` | pinned | W9-E docstring |

**Production (unpinned, 5):** `chorais/runtime/orchestration_surface.py` (renamed + ownership docstring) · `chorais/runtime/drift_detection.py` (renamed) · `chorais/cli/runtime_cli.py` (drift import) · `chorais/routing/route_execution_plan.py` + `chorais/routing/__init__.py` (builder rename).

**Renamed (2):** `orchestration_surface_compatibility.py` → `orchestration_surface.py`; `drift_detection_framework.py` → `drift_detection.py`.

**Untouched by design:** XM8 manifest, x140/x141 freeze surfaces, ADR text, WU-2 contract text, distributed substrate, `runtime/stage_executor.py`, `scena/ast.py`, `distributed/schema/scena.py`, all E-series-owned surfaces.

---

## 10. XM8 Drift Attribution (expected freeze events — never refrozen)

Ledger trajectory: 55 (WU-7 close) → 61 (WU-8 close, frozen ledger) → **77 subfailures** post-WU-9 (+16 net; 17 WU-9-edited pinned paths present in the drift set, one of which — `runtime/__init__.py` — was already drifted pre-WU-9). All 17 are WU-9 edit-attributed:

```
chorais/orchestrator/models.py · chorais/orchestrator/__init__.py
chorais/execution/orchestrator/{runtime,stage_coordinator,error_handler,finalization_runtime,clock}.py
chorais/runtime/__init__.py
chorais/runtime/orchestration/{__init__,chorus_core,chorus_metadata,chorus_observability,chorus_policy,cluster,persona}.py
chorais/execution/evaluators/__init__.py · chorais/execution/runtime_evaluator_invocation.py
```

Classification: **Expected Freeze Events** within authorised WU-9 scope. No refreeze, no hash updates, no manifest modifications. Programme-close owns reconciliation (E3); the growth continues the recorded 6→33→44→54→55→61→77 active-convergence trajectory.

---

## 11. Validation

**Full suite** (`chord_test_runner --only-failures` → `tests/results/ECOS/ECOS-A/WU-9-full-testrun.json`, 258.4s):

| Metric | Value | Baseline (WU-3D era) |
|---|---|---|
| Discovered files | 1,239 | 1,253 (pre-retirement) |
| Executed | 18,282 | 18,701 |
| Passed | **18,278** | 18,696 |
| Failed | **2** (both pre-existing) | 2 |
| Timeouts | **2** (both pre-existing) | 3 |
| Errors / skipped | 0 / 17 | 0 / 17 |
| Pass rate | 100.0% | 100.0% |

Known-failure reconciliation (exact-match against the ratified pre-existing set — **no new failures**):

| Finding | Status | Owner |
|---|---|---|
| XM8 lockdown (77 subfailures) | Expected freeze events (§10) | Programme-close (E3) |
| `test_hitl_3_batch_m_s7_cli_mode_b_unit.py::TestFabricatedSurfacesRemoved` (`handle_cognition_trace`) | E1 known-red test debt | ECOS-D |
| HITL-3 M5S4A prompt + q6_q10 materialisation timeouts | Pre-existing, non-material to convergence | Verification-suite owner (FC-E2 class) |
| `test_full_pipeline_regression_suite_x4914` timeout | **Did not reproduce this run** (passed) — environment-sensitive flake, consistent with the FC-E2 classification | Verification-suite owner |

Phase-gate evidence: §2 table (117+20, 66, 2,567, 344 — all green at their gates).

---

## 12. Behaviour & Determinism Preservation Evidence

1. **Executed path untouched:** no file on the `run_chord_source → DefaultRuntimeLoop` spine was modified. `runtime/stage_executor.py`, `runtime_loop.py`, digest-chain, admissibility, provider/invoker surfaces: unchanged in WU-9 (their `M` status in git predates this work unit).
2. **Behavioural equivalence within the dormant pipeline:** all 31 orchestrator/full-pipeline suites green post-rename (117+66) — the rename is vocabulary-only; control flow, validation, ordering, and governance gates byte-identical apart from renamed identifiers/keys.
3. **Determinism:** x48f (deterministic replay) and x499 (three-run stability) green; hash-input audit (§4.3) confirms no time material enters hashes; the declared scena_hash/graph_id value shift (§5.5) is a deterministic function of the renamed serialized surface, contained to dormant-pipeline evidence.
4. **Import integrity:** post-rename import smoke (`chorais.runtime`, `orchestration` package, monolith symbols, drift symbols, routing builder) green; x141 runtime-API freeze suite green (3× across gates).
5. **Attribute-resolution behaviour preserved (FD):** the `chorais.runtime` catch-all and both legacy fallbacks resolve identically — only the target module path string changed.

---

## 13. Risks

| Risk | Posture |
|---|---|
| scena_hash/graph_id value shift may surprise future consumers of dormant-pipeline evidence hashes | Documented (§5.5); values remain deterministic; no authoritative-path consumer exists |
| XM8 drift growth (+16) | Expected freeze events; programme-close reconciliation scope expanded accordingly |
| `_ALLOWED_PHASES` remains declarative-only (dead validation table) | Recorded; candidate for the follow-on register — removal would be a micro-retirement act, not commissioned here |
| `allow_multiple_stage_types` retains stage-vocabulary in the authoring config key | Deliberate boundary (§5.2); consistent reader/fixtures; recorded for future naming pass if the DSL is ever revised |
| Drift-detection duplicate family (`stability_envelope_drift_detection.py`) | Consolidation candidate recorded (E6/G6-class), not executed |

---

## 14. Follow-On Work

1. **WU-10 candidate (R11 live half):** one planner + one scheduler + one RoutePlan vocabulary across `runtime/` ↔ `routing/`; absorbs the O4 residual (R-2) — per Q1, reserved.
2. **Monolith full migration (Option 3, deferred):** move principal/security-class + chorus* machinery into package modules; retire the four fallback paths; multi-WU scale — separately governed future item.
3. **Drift-detection consolidation:** unify `drift_detection.py` / `stability_envelope_drift_detection.py` duplicate detector families (E6/G6-class).
4. **`DependencyGraphBuilder`** (`cli/dependency_graph.py`): programme-close stream per Q6 (untouched here).
5. **E5/E7 forward concerns:** ADR-0074 status housekeeping; X.11 blueprint correction — unchanged, governance path.
6. **Doc-path staleness:** `docs/design/drift-detection/*`, `docs/references/trees/*`, cognition maps retain pre-rename paths (historical records; note only).

---

## 15. Commissioned-Phase Acceptance Posture

| Commissioned obligation | Status |
|---|---|
| W9-A records (O3/O4/CapabilityRouting/ADR-0094 §1 note) | ✅ §3 |
| W9-B O5 determinism evidence pass | ✅ §4 — no leak; docstring remediated |
| W9-C S4 OrchestratorPhase enactment (mandatory) | ✅ §5 — vocabulary + field + serialized surfaces |
| W9-C Q2 four-class analysis | ✅ §5.3 — distinct domains, no rename |
| W9-D L9 rename + ownership record (only) | ✅ §6.1 |
| W9-D E8 naming disposition | ✅ §6.2 |
| W9-D Q5 ExecutionPlanBuilder rename | ✅ §6.3 |
| W9-E A6 boundary docs | ✅ §7 |
| Q6 DependencyGraphBuilder → programme-close | ✅ honoured (untouched) |
| Q7 CapabilityRouting record-only | ✅ R-3 |
| Q8 X.4.8 record-only | ✅ §5.4 |
| Exclusions (R11, migration, XM8, substrate, ADR text) | ✅ honoured |
| Full suite green vs known baseline | ✅ §11 |