# AD5-PRODUCTION-ARCHITECTURE-SYNTHESIS-REPORT-01

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-7, Governance, Provenance and Execution Evidence
Assessment: AD-5 Production Execution Architecture Decision Synthesis
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS7-AD5-PRODUCTION-EXECUTION-ARCHITECTURE-DECISION-SYNTHESIS-COMMISSION-01
Classification: Evidence-only architectural investigation. No implementation, refactoring, migration or retirement performed.
Status: COMPLETE — RETURNED FOR AUTHORITY ADJUDICATION. STOPPED before architectural ratification and W7-M5.

---

## 0. Baseline Verification and Evidence Discipline

Verified before assessment:

| Item | Value | Status |
|---|---|---|
| HEAD at commission recording | `8f32504c` (commission recorded verbatim, 1 file +631) | VERIFIED |
| Prior HEAD | `9f113c8a` (AD-5 investigation report delivery) | VERIFIED |
| Working tree | clean | VERIFIED |
| XM8 manifest SHA-256 | `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` (`tests/fixtures/mvp/lockdown_manifest.json`) | VERIFIED byte-identical |
| XM8 membership / version | 405 members / X.M.8 / LOCKED | VERIFIED |
| Prior pin digests | transition_router `ec4b9d8e…`, stage_executor `aaed255b…`, run_chord `1280925b…`, error_router `d1be351e…`, sync_engine `83a74c98…`, factory `7597522e…` | VERIFIED byte-identical |
| New synthesis-relevant digests (recorded) | `chorais/runtime/execution_engine.py` `7cf47aa2…`, `chorais/runtime/assembly_executor.py` `d5edb57b…` | RECORDED |
| Attributed XM8 discrepancies | 14 (6 M1 + 4 M2 + 4 M3), unchanged | PRESERVED |
| Stop conditions §16 | none triggered | ATTESTED |
| Source modification | ZERO — read-only inspection, existing-test execution, additive records only | ATTESTED |

Authorised test execution (existing tests only): `test_assembly_executor.py test_execution_engine.py test_error_router.py test_event_router.py test_execution_engine_factory.py test_sync_execution_engine.py test_execution_assembly.py` → **99 passed** (TEST-ONLY DOMAIN evidence; per commission §11 this is NOT counted as production assembly-routing acceptance).

Evidence classification used throughout, per commission §11: **PRODUCTION-PATH INTEGRATION**, **PRODUCTION-COMPONENT**, **TEST-ONLY DOMAIN**, **STATIC CONTRACT**, **ARCHITECTURAL INFERENCE**.

---

## 1. Central Discovery (SYN02, SYN04 — evidence that reframes the commission)

The commission's §3.2 framing ("production assembly execution") is factually revised by direct call-path verification. **`AssemblyExecutor` / `ExecutionEngine.execute_assembly` is TEST-ONLY.** The production DAG executor is `ScenaExecutor`. Chorais therefore has **four** graph/DAG execution surfaces, of which **two** are production:

| Surface | What it executes | Reachability | Governance | Evidence/journal | Error identity |
|---|---|---|---|---|---|
| **E-S Stage domain** — `DefaultRuntimeLoop` + `DefaultStageExecutor` + `_GovernedBootstrapTransitionRouter` | Scena stage machine | **PRODUCTION** — `run_chord_source`/`run_chord_file` (`chord/bootstrap/run_chord.py:650-918`, loop constructed `:845-852`); callers `chord/cli.py:550`, `chorais/cli/main.py:1303`, `chorais/cli/chord_runner.py:219`, `ensemble/cli/onboard.py:95-96`, `sutarti/runtime/core.py:516` | Full: bootstrap governor gate, X.9 admission, refusal evidence, tool preflight, ceilings | Full EMR journal + `ErrorTerminationRecord` + replay harness | Canonical `runtime.*` at creation |
| **E-N ScenaExecutor DAG** | Scena step DAG (persona/cluster/provider/tool/memory nodes) | **PRODUCTION** — CLI `chorais/cli/main.py:1444-1454` → `exec_scena.py:135-158` → `scena_executor.py:2590-2601`; LSP `lsp/scena_handlers.py:51-54`; sutarti delegation `sutarti/engine/runtime/engine.py:1557` | Partial: execution-envelope evaluation (`scena_executor.py:473`, `GovernanceBlockedError` → `runtime.governance.blocked` typed, aliased `error_registry.py:858-861`) + shared persona admission gate | None (no journal writes; zero journal matches) | Mixed: typed-with-code for governance; others class-name vocabulary |
| **E-A AssemblyExecutor + runtime `ExecutionEngine.execute_assembly`** | Chord assembly `NormalizedGraph` (persona/cluster nodes) | **TEST-ONLY** — all call sites are tests (`tests/unit/test_assembly_executor.py:486-496` et al.); `execute_assembly` definition `runtime/execution_engine.py:169-203` has zero production callers; the sole production import (`exec_scena.py:18`) is **DEAD** (never constructed); the sole production reach into the runtime engine is sutarti `execute_persona`/`execute_scena` (`sutarti/engine/runtime/engine.py:1555,1557`) — **not** assembly | Persona admission gate only, transitively; no governor, no envelope, no ceilings, no refusal evidence | None — no journal, no trace, `replay_equivalence` phase is an admitted placeholder (`execution_engine.py:422-433`) | Untyped: `RuntimeErrorBase` has **no `error_code`** (`errors.py:133-146`); engine wraps as class-name string (`execution_engine.py:186-195`); no taxonomy family; no conversion point |
| **E-G Dormant graph engine** — `SyncExecutionEngine` + `ErrorRouter` + `EventRouter` + `ExecutionEngineFactory` + `MockExecutionEngine` | Chord assembly `NormalizedGraph` **with** error/event routes, hooks, signals, memory ops | **TEST-ONLY** — zero production importers of engine family (verified repo-wide); factory reachable only from tests | None | Event/log structures only; no EMR journal | No `runtime.*` codes; `type(error).__name__` strings |

STATIC-ONLY supporting records: `docs/design/cognition/m3-hybrid-lineage-feasibility.md:183` records open uncertainty **U-3** — *"Liveness of SyncExecutionEngine/execution/ engine family relative to runtime/ executors (which assembly path is production)"* — this synthesis resolves U-3 with evidence: **neither `SyncExecutionEngine` nor `AssemblyExecutor` is production; `ScenaExecutor` and the stage loop are.**

---

## 2. AD5-SYN01..SYN24 Gate Evidence

| Gate | Verdict | Primary evidence (see deliverable sections) |
|---|---|---|
| SYN01 Production stage execution inventoried | PASS | §D01/D02 (E-S row; run_chord.py:650-918, 845-852; stage_executor governance layers §D03) |
| SYN02 Production assembly execution inventoried | PASS — **with factual revision**: E-A is test-only; E-N is the production DAG executor | §1 table; §D01 |
| SYN03 Dormant graph execution inventoried | PASS | §D01 (E-G); §D08 |
| SYN04 Production call paths verified | PASS | §D02 — every claimed path carries entry point, file, call chain, PRODUCTION/TEST-ONLY classification |
| SYN05 Stage/assembly invocation relationship established | PASS | §D02 — zero cross-invocation either direction; only cross-domain import is a data-only type-token constant (`persona_executor.py:1506` ← `stage_executor.py:140`) |
| SYN06 Governance contracts compared | PASS | §D03 — four-layer stage governance vs envelope vs transitive persona gate vs none |
| SYN07 Error taxonomy and propagation compared | PASS | §D03 — canonical-at-creation vs typed-with-code vs untyped; no assembly taxonomy family; no conversion point |
| SYN08 Execution identity contracts compared | PASS | §D04 — `trace:{scena_id}` vs ephemeral uuid4 `request_id` with `trace_id=None` |
| SYN09 Journal and replay contracts compared | PASS | §D04 — journal is stage-exclusive; assembly produces nothing replay-consumable |
| SYN10 Stage routing semantics preserved | PASS | §D01/D03 — authored-order precedence + fail-closed guards intact (M4-accepted contracts; digests byte-identical) |
| SYN11 Assembly failure semantics established | PASS | §D03 — abort-on-first-failure; no routes, no retry, silent propagation; `AssemblyDataPropagationError` defined but **never raised** (`errors.py:618-636`) |
| SYN12 Dormant graph unique capabilities identified | PASS | §D08 — ErrorRouter, EventRouter, MockExecutionEngine, full-NormalizedGraph execution: each without production equivalent |
| SYN13 Shared routing-policy feasibility assessed | PASS | §D06 — feasible as evaluation-level contract; preferred shape evidenced |
| SYN14 S-1..S-10 surgical seams evidenced | PASS | §D05 — all ten seams with exact file/function/contract evidence |
| SYN15 Single-engine feasibility assessed | PASS | §D07 — verdict: UNNECESSARY; harmful if forced under current contracts |
| SYN16 Multiple-engine feasibility assessed | PASS | §D07 — current state; drift risk bounded by shared bottom layer |
| SYN17 Dormant-engine retention options compared | PASS | §D08 — E1..E4 all evaluated |
| SYN18 ExecutionEngine naming collision assessed | PASS | §D09 |
| SYN19 Parallel adapter conclusion revalidated | PASS | §D10 — INV16 conclusion confirmed and strengthened (assembly is fully sequential) |
| SYN20 Mesh/Fabric implications assessed | PASS | §D10 — deferred to Runtime Resilience; sutarti bridge wired-but-inert |
| SYN21 Certified-surface and XM8 impact assessed | PASS | §D11 |
| SYN22 Standing-pause and FCQR implications assessed | PASS | §D11 — all thirteen pauses compatible; FCQR unchanged |
| SYN23 Architectural hypotheses H-A..H-F adjudicated | PASS | §D12 — each with supporting AND contradicting evidence |
| SYN24 Preferred architecture and exact Authority decisions returned | PASS | §D13/D14 — verdict **B. MODIFY OPTION A**; decision register SYN-DR-1..12 |

---

## D01: Three-Domain (observed four-surface) Execution Inventory

**(a) Production stage execution (E-S).** Entry `run_chord_source` (`run_chord.py:650-918`): `chord_to_scena` (`:672`) → `_build_persona_executor` (`:555-574`, bare `ProviderRegistry` seeded with `MockProviderAdapter`) → `DefaultStageExecutor` (`:835-843`) → `DefaultRuntimeLoop` (`:845-852`) with `_GovernedBootstrapStageExecutor` (`:225-287`), `_GovernedBootstrapTransitionRouter(precedence_engine=…)` (`:290-449`), loop `run()` (`runtime_loop.py:213`; router `route()` `:597`; termination `NextStep.kind == "terminate_error"` `:650-651`). Identity: `trace_id=f"trace:{runtime_context.scena_id}"` (`run_chord.py:541`); `execution_id = str(context.trace_id)` (`stage_executor.py:1463-1464`). Journal writers: `_ws7_record_error_termination` (`stage_executor.py:10827-10924`), accepted outputs (`:1467-1504`), governance evidence (`:2137`, `:10749`), collective outcomes (`:1656`). Parallel joins at `:3614`, `:7160`. [PRODUCTION-PATH INTEGRATION]

**(b) Production assembly execution (§3.2 surfaces — revised).** `runtime/execution_engine.py::ExecutionEngine` (dataclass dispatcher, `:49-83`) composes `PersonaExecutor`/`ClusterExecutor`/`AssemblyExecutor`/`ScenaExecutor`. `AssemblyExecutor.execute` (`assembly_executor.py:92-176`): six phases; scheduling `_topological_sort` (`:328-363`, Kahn with sorted ready-queue); node dispatch `_execute_node` (`:382-402`; unknown kinds incl. tool fall back to persona `:399-402`); propagation `_propagate` (`:501-523`); result `AssemblyResult` (`:44-50`). **Fully sequential** (`:117-157`). `ExecutionEngine._build_context` → `ExecutionContextBuilder.from_ir` (`context.py:693-740`): `request_id = uuid4` ephemeral, `assembly_id = name@version`, **`trace_id`/`execution_id` left `None`**. Failure: abort-on-first-failure (`:123-140`). [PRODUCTION-CODE, **TEST-REACHABLE ONLY**]
Production DAG executor found: **`ScenaExecutor`** (`scena_executor.py`): local `NormalizedGraph` (`:127-133`), `_normalize_scena` (`:543-666`), topological `order` (`:648-650`), node dispatch `_execute_node` (`:741+`: persona `:780-786`, cluster `:787-796`, provider/tool via `ProviderInvocationEngine` `:807`, memory engines), variable-binding/pipes dataflow (`:1097`). [PRODUCTION-PATH INTEGRATION]

**(c) Dormant graph execution (E-G).** `engine.py` ABC (`:28-64`), `sync_engine.py` (`:31-500`: topological walk with event-triggered augmentation `:126-168`, lifecycle hooks/signals `:135-146,204-300`, memory ops `:218-224`, event routing `:147,255,302`, error routing `:309-318`), `error_router.py` (`:34-177`), `event_router.py` (`:24-256`), `factory.py` (`:15-68`, async/distributed fenced `:46-64`), `mock_engine.py` (`:22-195`, `MockExecutionEngine` subclasses `SyncExecutionEngine` `:171-181`). [TEST-ONLY DOMAIN]

---

## D02: Production Entry-Point and Call-Path Map

Production paths (observed, each with entry point → call chain):

1. **Chord/stage**: `chord/cli.py:550` / `chorais/cli/main.py:1303` (`run` command) / `chorais/cli/chord_runner.py:219` (from `main.py:1597,1756`) / `ensemble/cli/onboard.py:95-96` / `sutarti/runtime/core.py:516` → `run_chord_source`/`run_chord_file` → `chord_to_scena` → `DefaultRuntimeLoop` → `DefaultStageExecutor`. [PRODUCTION-PATH INTEGRATION]
2. **Scena**: `chorais/cli/main.py:1444-1454` (`exec-scena`) → `execute_scena_transport` (`exec_scena.py:135-158`) → free function `execute_scena` (`scena_executor.py:2590-2601`) → `ScenaExecutor(hub)`. Also `chorais/lsp/scena_handlers.py:51-54`. [PRODUCTION-PATH INTEGRATION]
3. **Sutarti delegation**: `sutarti/engine/runtime/engine.py:1498-1557` → constructs runtime `ExecutionEngine` (`:1002-1009`) → calls `engine.execute_persona` (`:1555`) / `engine.execute_scena` (`:1557`) → `PersonaExecutor` / `ScenaExecutor`. **Does not reach `execute_assembly`.** [PRODUCTION-PATH INTEGRATION]

Test-only paths (never to be represented as production): `ExecutionEngine.execute_assembly` (all callers in `tests/`), `execute_cluster`, `execute_end_to_end_pipeline`, `execute_sutarti_*` (zero callers anywhere), `ExecutionEngineFactory.create(mode="sync"|"mock")` (all construction sites tests), `SyncExecutionEngine.run`, `ErrorRouter`, `EventRouter`. `exec_scena.py:18` imports runtime `ExecutionEngine` and **never uses it** — dead import. `chorais/runtime/chord_executor.py:201` — test-only. [TEST-ONLY DOMAIN]

Cross-invocation: stage↔assembly = **zero** (grep-verified both directions; no `AssemblyExecutor` references in stage machinery, no `StageExecutor`/`RuntimeLoop` references in assembly machinery). Same-capability duplication: `ScenaExecutor` and `AssemblyExecutor` are **independent implementations** of acyclic-DAG orchestration on **different graph schemas** (`scena_executor.py:127-133` local NormalizedGraph vs `chord/ir/types.py:654-661`), different node vocabularies, different propagation models, sharing no code.

---

## D03: Governance and Error-Identity Comparison

**Governance layers (enforcement order on stage path):** (1) bootstrap governor gate `_GovernedBootstrapStageExecutor` → `GovernorRuntime.check_and_gate` (`run_chord.py:271`; `execution/governor/runtime.py:27`); (2) X.9 provider admission `run_admission_gate_with_decision_log` (`persona_executor.py:383-390`; `execution/admission_runtime.py:160-213` → `admission_contract.py:36`); (3) stage-side refusal evidence (`stage_executor.py:1255-1285`: `status="refused"`, `refused_before_provider_execution`, `_ws7_record_governance_evidence(decision="refused", enforcement_point="dispatch_validation")`); (4) tool-dispatch preflight (`tool_invoker.py:168-174`) + cluster ceilings (`stage_executor.py:3962-3981`, all `runtime_ceilings.*` governance-fatal). Refusal precedence precedes transition routing; router handles error results with error-result guard → precedence arbitration → shim lifecycle (`run_chord.py:315-449`). [PRODUCTION-PATH INTEGRATION]

**Shared governance boundary (the S-2 seam, already existing):** `run_admission_gate_with_decision_log` is consumed by **both** production paths through the shared `PersonaExecutor._invoke_provider` — stage (`stage_executor.py:1257` → persona) and scena/assembly (`scena_executor.py:783`, `assembly_executor.py:393`). Everything above that gate is domain-owned: governor gate (stage-only), execution envelope (scena-only, `scena_executor.py:473`, `GovernanceBlockedError`), nothing (assembly), nothing (dormant). [PRODUCTION-COMPONENT + STATIC CONTRACT]

**Error identity:** stage errors carry canonical `runtime.*` codes **at creation** (`tool_invoker.py:157-564`; `stage_executor.py:772,3449,8300,8427`); taxonomy `error_registry.py` (`WS7_FAMILY_PREFIX_RULES :194-226`, `taxonomy_entry_for_code :917-950` — "no fabricated entry"); recording skips non-`runtime.*` codes with no invention (`stage_executor.py:10864-10875`). Assembly errors: `AssemblyExecutionError`/`AssemblyGraphError`/`AssemblyNodeError`/`AssemblyDataPropagationError` extend `RuntimeErrorBase` — **no `error_code` field** (`errors.py:133-146`); engine wraps with `metadata={"error_type": type(exc).__name__}` (`execution_engine.py:186-195`) via legacy-compat `capture_error`/`format_error` (`diagnostics.py:1000-1066`). The taxonomy has **no assembly family**; `WS7_TYPED_ERROR_CLASS_ALIASES` contains exactly one class (`GovernanceBlockedError`, `error_registry.py:858-861`). **Conversion point: none exists.** The two production vocabularies are disjoint: canonical codes + WS-7 journal (stage) vs untyped class names + legacy diagnostics blob (assembly/scena non-governance errors). [STATIC CONTRACT]

---

## D04: Execution Identity, Journal and Replay Comparison

| Dimension | Stage (E-S) | Scena (E-N) | Assembly (E-A) | Dormant (E-G) |
|---|---|---|---|---|
| Execution identity | `trace_id = trace:{scena_id}` (`run_chord.py:541`); `execution_id = trace_id` (`stage_executor.py:1463`) | uuid4 `request_id` ephemeral (`context.py:693`); `trace_id` `None` | same builder (`context.py:693-740`); `trace_id` `None` | `ExecutionContext` (execution-local type) |
| Journal | EMR `AcceptedOutputJournal` — accepted outputs, `ErrorTerminationRecord`, governance evidence, collective outcomes | **none** | **none** | none |
| Replay | `ReplayOrchestrator` journal-backed (`replay_harness.py:549+`), re-adjudication `RuntimeAdmissibilityEngine` (`:145`) | none | none — `execute_end_to_end_pipeline` `replay_equivalence` is an admitted **placeholder** (`execution_engine.py:422-433`) | none |
| Provider registry | runtime hub via `PersonaExecutor` + `coerce_runtime_registry_hub` | `RuntimeRegistryHub` from `build_integration_hub` (`exec_scena.py:66-82`) | same hub mechanism; sutarti builds own hub (`sutarti/engine/runtime/engine.py:984-993`) | deprecated `execution/registry.py::ProviderRegistry` ABC (`:125-135`, docstring: "superseded by the hub-backed provider registry") |

Journal is **stage-exclusive**: writers only `stage_executor.py`; read-side `transition_router.py:6-9` and `replay_harness.py` via carriage. Zero journal matches in `scena_executor.py`, `persona_executor.py`, `cluster_executor.py`, `assembly_executor.py`, `execution_engine.py`, `chorais/execution/*.py`. [PRODUCTION-PATH INTEGRATION + STATIC CONTRACT]

---

## D05: Surgical Convergence Seam Register (S-1..S-10)

For each seam: exact file/function, current contracts, minimum change, implications, risk, recommendation.

**S-1 Error classification boundary** — Files: `chorais/runtime/errors.py` (`RuntimeErrorBase :133-146` vs `TypedRuntimeError :156-186`), `chorais/runtime/error_registry.py` (`taxonomy_entry_for_code :917-950`, `WS7_TYPED_ERROR_CLASS_ALIASES :858-861`). Current: assembly/scena non-governance errors untyped, no code, no alias, no family. Minimum change: extend `WS7_TYPED_ERROR_CLASS_ALIASES` to typed assembly/scena error classes **or** promote them to `TypedRuntimeError` with codes in a **new taxonomy family** — either is a separately-authorised taxonomy reconciliation (M2/R-5 boundary: no invented codes). Governance: none bypassed (classification is evidence-side). Replay: none until S-6/S-7. XM8/M7: `error_registry.py` and `errors.py` are XM8 members — per-surface authority required. Regression: taxonomy + M2 suites. Risk: **MEDIUM**. Recommendation: feasible additive classification boundary; gate on Authority taxonomy act.

**S-2 Governance admission boundary** — File: `chorais/execution/admission_runtime.py:160-213` → `admission_contract.py:36`, consumed at `persona_executor.py:383-390`. Current: **already shared** by all paths via `PersonaExecutor`. Minimum change: **none required** to share; domain-specific pre-gates (governor gate, envelope, ceilings) remain domain-owned. Governance: strengthening only if domain pre-gates are added; refusal precedence invariant applies above the shared gate. Replay: unaffected. XM8/M7: no change. Regression: admission suites. Risk: **LOW**. Recommendation: adopt as the canonical shared admission boundary; no edit needed now.

**S-3 Routing-policy evaluation** — Files: `run_chord.py:301-449` (`_GovernedBootstrapTransitionRouter`), `runtime_loop.py:597,650`; future assembly-side evaluator. Current: policy (matching, precedence, refusal precedence, fail-closed guards) is fused into the stage router class. Minimum change: additive internal policy-evaluation interface (pure evaluation over error identity + eligibility + candidate routes + precedence contract → eligible actions), consumed by the stage router; **must not own dispatch**. Governance: refusal precedence becomes a mandatory policy invariant (cannot be bypassed by any consumer). Replay: policy inputs/outputs journalled through existing evidence path. XM8/M7: new additive surface (not XM8 member initially); router digests change only if the router is edited — editable only under per-surface authority. Regression: M4 stage-router suites + AD5 compatibility suites. Risk: **MEDIUM**. Recommendation: the core convergence seam; sequence after S-8/S-1.

**S-4 Domain-specific dispatch** — Files: `runtime_loop.py:597-651` (stage `NextStep`), `assembly_executor.py:117-157` (ordered-node iteration), `scena_executor.py:741+` (node dispatch). Current: three dispatch mechanisms, disjoint. Minimum change: **none**. Risk: **NONE**. Recommendation: satisfied by construction; policy never becomes scheduling.

**S-5 Termination mapping** — Files: `runtime_loop.py:650-651` (termination kinds), `assembly_executor.py:44-50` (`AssemblyResult`), `scena_executor.py` result contracts. Current: stage termination kinds canonical; assembly aborts on first failure with no termination-cause attribution; scena has its own result vocabulary. Minimum change (if assembly evidence authorised): additive termination-cause metadata on `AssemblyResult`/scena results — **no public contract change required**. Risk: **LOW-MEDIUM**. Recommendation: defer until an evidence extension for E-N/E-A is separately authorised.

**S-6 Evidence and journalling** — File: `chorais/runtime/accepted_output_journal.py` (`AcceptedOutputJournal :697`, `record_error_termination :1231`, `journal_for_execution :1498`). Current: stage-exclusive; assembly path has no stable execution identity to key records. Minimum change: additive journal namespace + identity prerequisite (S-8). Journal namespace extensions are separately-authorised territory (M3 granted the error/termination namespace narrowly). Risk: **MEDIUM**. Recommendation: feasible; gate on separate authority; never a second journal.

**S-7 Replay** — Files: `replay_harness.py:549+` (`_run_journal_backed_replay`), `replay_contract.py` record classes. Current: stage-journal-specific; assembly produces nothing replay-consumable. Minimum change: **none available now** — replay-harness integration is W7-M6-reserved. Risk: **HIGH if attempted now**. Recommendation: prerequisite chain S-8 → S-1 → S-6 → S-7; do not attempt within WS-7 milestones.

**S-8 Identity** — Files: `context.py:693-740` (`from_ir`: uuid4 `request_id`, `trace_id=None`) vs `context.py:1128-1132` (`PersonaRuntimeContextBuilder._generate_trace_id`, deterministic uuid5) and `run_chord.py:541`. Minimum change: populate stable, deterministic execution identity on assembly/scena contexts (uuid5-style), additive field population, no contract change. Governance: enables evidence keying; no behavioural change. Replay: prerequisite for S-6/S-7. XM8/M7: `context.py` is an XM8 member — per-surface authority. Risk: **LOW**. Recommendation: first implementation step of any future convergence.

**S-9 Event routing** — File: `chorais/execution/event_router.py:24-256` (bounded FIFO with persistence cursor `:140-176`, backlog overflow `:150-170`, per-cycle cap `:84-87`, bubbling, feedback suppression `:178-182`). Current: consumed only by dormant `SyncExecutionEngine`; production dataflow is variable-binding/pipes (`scena_executor.py:1097`), not event-driven. Evidence that production assembly "needs" it: **none observed**. Risk: retention-only. Recommendation: preserve as dormant reference; no productionisation evidence exists.

**S-10 Mock execution** — Files: `mock_engine.py:171-181` (`MockExecutionEngine` subclasses `SyncExecutionEngine` — extraction requires severing inheritance), `run_chord.py:555-574` (stage bootstrap already uses hub-based `MockProviderAdapter`). Minimum change for extraction: XM8-locked edits to `mock_engine.py`/`factory.py` + test-halo rework. Risk: **MEDIUM** for low benefit. Recommendation: retain unchanged (E1); extraction only under a separate XM8 re-freeze cycle if ever justified.

---

## D06: Shared Routing-Policy Feasibility

One policy contract **can** govern: stage error transitions, assembly-node failures, wildcard matching, fan-out (as an adapter-declared cardinality parameter, with fan-out permitted only to adapters whose execution semantics preserve it), governance refusals (mandatory precedence invariant), handler eligibility, ambiguity (fail-closed), termination classes, evidence attribution, replay reconstruction inputs. **Mandatory distinction holds by design**: the policy evaluator returns *eligible routing actions*; dispatch remains domain-owned (S-3/S-4).

**Preferred implementation shape (selected on evidence, not assumed): additive internal interface — a pure evaluation function plus an immutable, versioned policy configuration.** Evidence: (a) routers are constructed per-loop/per-engine (`run_chord.py:850`) with no shared lifecycle — a runtime service would add lifecycle coupling no current call site supports; (b) the existing precedent for declarative policy carriage is immutable configuration (`executable_plan.py` transition contracts; `precedence_engine` arbitration contract); (c) versioning is required for provenance (policy inputs must be attributable in evidence records, consistent with `ErrorTerminationRecord` selection-reason carriage accepted at M4); (d) a bare pure function without versioned configuration cannot satisfy the provenance requirement. Rejected shapes: existing runtime service (no candidate — the hub is registry-oriented, not policy-oriented); pure function alone (insufficient for provenance); replacing the router (frozen-contract change, prohibited).

Falsifiable test class (for any future commission): feed identical (error identity, candidates, precedence contract) tuples to a policy evaluator and assert identical eligible-action sets across stage and hypothetical assembly consumers; assert governance-refusal inputs always yield zero handler eligibility; assert ambiguity inputs yield explicit rejection, never a silent selection.

---

## D07: Single-Engine Versus Multiple-Engine Assessment

**Verdict: physical engine consolidation is UNNECESSARY — and harmful under current contracts if forced.**

- Only two of four surfaces are production (E-S, E-N); consolidation would change frozen-contract surfaces (`runtime_loop.py`, `stage_executor.py`, `scena_executor.py`, plus `chord/bootstrap/run_chord.py`) with replay incompatibility risk and a large regression blast radius (stage suites 178+, WS6 664+, XM7 fingerprints).
- The duplication cost is bounded: all paths converge on the shared bottom layer (`PersonaExecutor` + admission gate + runtime hub), which is where governance is already uniform.
- Stage-specific semantics (governor gate, precedence arbitration, EMR evidence, parallel joins) and DAG-execution semantics (topological walk, envelope governance) are genuinely different execution models; merging them increases scheduling complexity without removing a real defect.
- The genuine defect is not the number of engines but **policy drift**: four surfaces, two production, with disjoint error vocabularies above the shared gate and zero evidence outside the stage path. A shared policy contract (D06) addresses the defect without consolidation.

---

## D08: Dormant ExecutionEngine Disposition (E1..E4)

Evidence base: engine family (`engine`, `sync_engine`, `error_router`, `event_router`, `factory`, `mock_engine`, `types`, `memory_store`, `hook_manager`, `signal_manager`, `node_executor`) is **XM8-locked with currently-matching digests** (80 of 109 `chorais/execution/*.py` files are manifest members; all 13 audited scope files verified matching). **Zero production importers** of the engine family (repo-wide grep verified). Test halo: ≈300 test functions across 19 files, incl. the M4 AD5 compatibility suite (`test_ws7_m4_ad5_compatibility.py`, 21 tests) and stage-router suite (`test_ws7_m4_stage_router.py`, 40 tests) that exercise the engine path as the graph-semantics reference. Governance records citing the family: `docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md:72,414` ("Workflow Execution Authority" evidence); XM4 fence records (`docs/spec/runtime/runtime-overview-xm4.md:83-84`) enforced by `test_runtime_surface_fencing_xm4.py`. Authored-but-dormant language: `on event.*` / `on_error` Chord directives are authored (`chord/ir/builder.py:2755-2764`), validated (`validator.py:2760-2819`), normalized (`normalizer.py:159-206`) and round-trip emitted (`emitter/common.py:617-661`) — **executable by nothing in production**.

| Option | Assessment |
|---|---|
| **E1 Retain unchanged as non-production reference** | **RECOMMENDED.** Cheapest; XM8 digests already match; ADR-0092 evidence intact; ≈300 tests keep passing; preserves the only executable reference for graph error/event-route semantics (needed by any future Option-A graph adapter and by the standing AD5 compatibility suites). |
| E2 Retain only mock and routing assets | Viable but **not** cheap: `MockExecutionEngine` subclasses `SyncExecutionEngine` and `factory.py` imports both — extraction requires XM8-locked edits, severing inheritance, and re-pointing test suites. Gains little: the family has zero production importers, so it imposes no runtime cost. Defer unless a future XM8 re-freeze cycle is separately authorised. |
| E3 Archive the dormant engine | **NOT RECOMMENDED now.** Contradicts ADR-0092 evidence, invalidates XM4 fence records and the AD5 compatibility suites' reference implementation, orphans the authored route language with no executor at all, and requires an XM8 rebaseline. |
| E4 Rehabilitate as production engine | **NOT VIABLE.** Lacks governance/evidence/identity parity entirely (D03/D04); would need the full Option-A conditions implemented first; its identity space and deprecated registry ABC conflict with production wiring; and E-A (the runtime assembly path) is itself test-only — rehabilitating would add a third production executor before the second is even governed. |

Mandatory question answered: the dormant engine **can** be removed without losing production capability (zero production importers) but **cannot** be removed without losing unique, accepted capabilities (error/event route reference semantics), historical evidence (ADR-0092, XM4 fences), and ≈300 tests' validity — so removal requires a preservation plan this synthesis does not recommend funding now.

Note (recorded qualification): `chorais/execution/` **cannot be retired as a package** — it hosts load-bearing production infrastructure (`hub.py` `RuntimeRegistryHub` consumed by 11+ production files, `registry_errors.py` by 19, `admission_runtime.py` by 6, evaluators, bridges). Any disposition must separate the engine family island from the shared infrastructure.

---

## D09: ExecutionEngine Naming Collision

- `chorais/runtime/execution_engine.py::ExecutionEngine` — publicly imported: `exec_scena.py:18` (**dead import**), `sutarti/engine/runtime/engine.py:1005` (**live, production**); XM8 member (digest verified current).
- `chorais/execution/engine.py::ExecutionEngine` (ABC) — publicly exported via the lazy export map (`chorais/execution/__init__.py:51`); XM8 member; docstring evidence in ADR-0092.
- Renaming either: **frozen-contract change** — prohibited without authority; no rename assessed as safe.
- Alias: technically possible but adds a third name to a two-name collision — not recommended.
- Determination: **documentation clarification + module-qualified imports** is the correct treatment; no source change is made or recommended for immediate execution. The dead import at `exec_scena.py:18` is flagged to the Authority as a candidate future narrow hygiene grant (one-line deletion; XM8 member; requires per-surface authority). Until then the ambiguity is real but bounded: the two classes live in disjoint domains with disjoint import bases.

---

## D10: Parallel, Mesh and Fabric

**Parallel (revalidated):** Previous INV16 conclusion **confirmed and strengthened**. Parallel joins are stage-domain (`stage_executor.py:3614`, `:7160` via `ParallelCoordinator().join`); `AssemblyExecutor` is fully sequential (`assembly_executor.py:117-157`, no concurrency primitive in the file); `ScenaExecutor` iterates topological order sequentially. No concurrent-failure semantics exist outside the stage domain; deterministic aggregation is already stage-owned. A shared routing policy loses nothing by excluding parallel-specific semantics. **No parallel routing adapter.**

**Mesh/Fabric:** unchanged from the previous investigation — deferred pending Runtime Resilience. Sutarti state: bridge auto-wired on the runtime engine (`execution_engine.py:68,81-83`) but `execute_sutarti_*` methods have **zero callers** anywhere (doubly inert, since the engine's assembly path is itself test-only); the live sutarti delegation (`sutarti/engine/runtime/engine.py:1498-1557`) is **local** dispatch of persona/scena, not distributed routing. Failure detection, rebinding and recovery remain distinct responsibility classes owned by the successor programme. No adapter assessment changes.

---

## D11: Certified-Surface, Pause and Regression Impact

Any future convergence implementation touches XM8-locked members: stage-side (`stage_executor.py aaed255b…`, `transition_router.py ec4b9d8e…`, `run_chord.py 1280925b…`), E-N (`scena_executor.py`, `context.py`), E-A (`runtime/execution_engine.py 7cf47aa2…`, `assembly_executor.py d5edb57b…`), E-G (80 `chorais/execution/*` members), plus `errors.py`/`error_registry.py` for S-1. Each requires per-surface authority with pre-edit inventory (path, SHA-256, XM8 membership, M7 pin status, frozen-contract status, intended edit, basis, tests, expected drift). Standing pauses: **all thirteen compatible** — no assessment required a pause exception; Pause #6 provider-path authority remains required before any affected W7-M5 implementation; AD-5 gate satisfied by this return; AD-7 dormant-branch item unchanged (`run_chord.py:324` still M4-deferred). FCQR statuses unchanged. Retry: INV-1/3/5/6 untouched; nothing in this synthesis authorises retry/recovery work. Regression populations for any future convergence: stage router + runtime loop + stage executor + EMR + trace, WS-3 binding, WS5-A/B/C, WS6-C/D, M2 taxonomy, M3 error-termination, M4 routing suites, XM8 lockdown + M7 pins, dormant-engine suites (99-test set evidenced above).

---

## D12: Architectural Hypothesis Comparison (H-A..H-F)

| Hypothesis | Supporting evidence | Contradicting evidence | Verdict |
|---|---|---|---|
| **H-A** One canonical routing-policy contract with production stage and assembly adapters | Shared admission boundary already exists (S-2); policy evaluability with provenance shape (D06); drift risk of 4 divergent surfaces with disjoint vocabularies (D03/D04); preserves frozen dispatch contracts (S-4) | Original adapter framing must be revised: the dormant engine and `AssemblyExecutor` are test-only — the adapter set is the **production pair** (E-S, E-N) plus a separately-authorised future assembly adapter; identity/evidence prerequisites (S-8, S-1, S-6) precede any assembly adoption | **VIABLE WITH MODIFICATION** — the preferred architecture |
| **H-B** Stage sole canonical substrate; assembly routing through stage contracts | Stage uniquely has governance, evidence, replay, canonical taxonomy (D03/D04) | `ScenaExecutor` is a production DAG executor with its own envelope governance and typed governance errors — forcing stage contracts onto it is frozen-contract-scale lowering with replay risk; M4 Gate-A C. NOT LOSSLESS still governs | **NOT VIABLE** as sole substrate |
| **H-C** Graph canonical; stage as projection | (none new) | The "graph side" is three non-unified implementations, none with governance/evidence parity; projection requires rebuilding stage policy inside a graph engine = architectural duplication (prior INV06 finding, unchanged) | **NOT VIABLE** |
| **H-D** Independent systems with explicit compatibility boundaries | This is the **current reality** — zero cross-invocation, disjoint vocabularies | No compatibility boundary exists today (disjoint error identities, no shared evidence); with four surfaces, independence multiplies policy drift unboundedly | **VIABLE WITH CONDITIONS** but insufficient as a target — drift-prone |
| **H-E** Shared policy library viable; adapter unification insufficient benefit | Matches D06 preferred shape (pure evaluator + versioned config) consumed additively; avoids frozen-contract changes | Without at least one production adoption point the library itself can drift; needs the stage router (or a successor evidence path) as first consumer | **VIABLE** — materially the same architecture as modified H-A; retained as its minimal form |
| **H-F** Dormant graph machinery retained only as test/reference infrastructure | Zero production importers (verified); ≈300-test halo; unique ErrorRouter/EventRouter/mock capabilities; XM8-locked | None — retention costs nothing at runtime; the only contradiction found (naming ambiguity) is a documentation matter (D09) | **CONFIRMED** |

---

## D13: Authority Decision Register (SYN-DR-1..12)

1. **SYN-DR-1** Accept verdict **B. MODIFY OPTION A**: the shared canonical routing-policy contract is viable and preferable, but its adapter set is the production pair — stage loop (E-S) and ScenaExecutor (E-N) — **not** the dormant engine (E-G) and **not** the test-only `AssemblyExecutor` (E-A). Any future Chord-assembly productionisation is a separate authority act with its own gates.
2. **SYN-DR-2** Ratify as mandatory policy invariants for any adoption: governance refusal precedence; fail-closed unmatched-error handling; deterministic authored-order precedence; explicit ambiguity rejection; evidence attribution of every accepted action. No surface may consume the policy without these invariants.
3. **SYN-DR-3** Ratify the policy implementation shape: **additive internal interface — pure evaluation function + immutable versioned policy configuration**; not a runtime service; dispatch remains domain-owned.
4. **SYN-DR-4** Confirm dormant-engine disposition **E1** (retain unchanged, non-production reference). No retirement, no extraction, no rehabilitation. E2/E3 available only under a separately authorised XM8 re-freeze cycle with the preservation plan of D08.
5. **SYN-DR-5** Confirm the standing rule (prior DR-8 carried forward): graph-domain production integration remains prohibited until policy invariants and a digest-protected evidence adapter are implemented and separately authorised.
6. **SYN-DR-6** Confirm **no physical engine consolidation**; multiple production execution surfaces with a shared policy layer is the target architecture.
7. **SYN-DR-7** Confirm naming-collision treatment: documentation + module-qualified imports; no rename; dead import `exec_scena.py:18` flagged for a possible future narrow hygiene grant (one-line edit, XM8 member).
8. **SYN-DR-8** Confirm the authored Chord route directives (`on event.*` / `on_error`, `chord/ir/builder.py:2755-2764`) remain dormant language surfaces; any future productionisation requires a taxonomy family for graph/assembly error codes (S-1) under separately authorised taxonomy reconciliation.
9. **SYN-DR-9** Confirm convergence sequencing: policy-contract authoring is **not** a W7-M5..M7 obligation; recommended **after WS-7 closure** (carries prior DR-7/DR-8 forward). Answer to the commission's sequencing question: AFTER.
10. **SYN-DR-10** Confirm the parallel no-adapter conclusion (revalidated) and the Mesh/Fabric deferral to Runtime Resilience.
11. **SYN-DR-11** Record as qualification: the assembly path's evidence gap (no governance above the persona gate, no journal, ephemeral identity, silent propagation, `AssemblyDataPropagationError` defined but never raised, `replay_equivalence` placeholder at `execution_engine.py:422-433`) — material for any future assembly productionisation decision.
12. **SYN-DR-12** Record the resolved status of design-record uncertainty U-3 (`docs/design/cognition/m3-hybrid-lineage-feasibility.md:183`): the production paths are the stage loop and `ScenaExecutor`; neither `SyncExecutionEngine` nor `AssemblyExecutor` is production. Recognition of `ScenaExecutor` as the production DAG executor; any WS-7 evidence extension to it is a separate scope decision for the Authority.

---

## D14: Final Decision-Synthesis Recommendation

**Verdict: B. MODIFY OPTION A.**

- **Preferred architecture:** one canonical routing-policy contract (additive internal interface: pure evaluator + immutable versioned policy configuration) consumed by bounded adapters owned by each production execution surface; dormant engine retained unchanged as the non-production reference (E1); no physical consolidation.
- **Evidence supporting:** shared admission boundary already load-bearing (S-2); policy evaluability with a provenance-capable shape (D06); four-surface vocabulary drift is the actual defect (D03/D04); all ten seams identified with source-level evidence (D05); hypotheses H-B/H-C non-viable, H-D drift-prone (D12).
- **Evidence against / modifications required:** the original Option-A adapter framing targeted surfaces that are test-only; the true convergence boundary is the production pair E-S + E-N, with Chord-assembly adoption deferred and gated (SYN-DR-1, SYN-DR-5, SYN-DR-8); identity and classification prerequisites (S-8, S-1) precede any evidence work (S-6, S-7).
- **Exact convergence seams:** S-1..S-10 as specified in D05, with S-2 already existing and S-4 satisfied by construction.
- **Minimal implementation sequence (if and only if separately authorised, post-WS-7):** S-8 identity → S-1 classification (Authority taxonomy act) → S-3 policy evaluator with stage router as first consumer → S-6 journal namespace (separate authority) → S-7 replay (W7-M6-reserved machinery) → assembly adoption only under its own commission.
- **Certified-surface changes:** as inventoried in D11; every edit requires per-surface authority and pre-edit inventory.
- **Regression and replay obligations:** populations listed in D11; replay-harness integration remains W7-M6-reserved; no full-suite run justified by this synthesis.
- **Dormant-engine disposition:** E1 (retain unchanged); E2/E3/E4 assessments recorded in D08.
- **Decisions reserved for Authority:** SYN-DR-1..12 (D13).
- **Convergence timing:** after WS-7 closure (SYN-DR-9).
- **Falsifiability:** the recommendation is falsified if the executable test class of D06 (identical policy inputs → identical eligible actions across consumers; refusal inputs → zero handler eligibility; ambiguity → explicit rejection) cannot be constructed without modifying frozen dispatch contracts, or if any S-seam's stated minimum change is shown to require a frozen public-contract change.

**Stop conditions §16: none triggered.** All findings derive from observed code; no test-only path is represented as production; no behavioural modification was made or required; no frozen contract change was needed to complete the assessment.

---

End of AD5-PRODUCTION-ARCHITECTURE-SYNTHESIS-REPORT-01.
