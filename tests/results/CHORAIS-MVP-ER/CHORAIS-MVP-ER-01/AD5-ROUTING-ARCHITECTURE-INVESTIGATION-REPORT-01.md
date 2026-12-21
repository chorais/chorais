# WS-7 AD-5 Error-Routing Architecture and Adapter Feasibility Investigation Report — Stage, Graph, Parallel and Distributed Error-Routing Architecture

**Report:** AD5-ROUTING-ARCHITECTURE-INVESTIGATION-REPORT-01
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** WS-7, Governance, Provenance and Execution Evidence
**Investigation:** AUTHORITY-CHORAIS-MVP-ER-01-WS7-AD5-ERROR-ROUTING-ARCHITECTURE-AND-ADAPTER-FEASIBILITY-INVESTIGATION-01 (recorded verbatim at commit `08f552b6`)
**Executor:** Zed
**Authority:** figurativelycthulhu
**Execution model:** FM-M7 Fugue-Fast
**Classification:** Binding, evidence-only architectural investigation — NO implementation, NO migration, NO adapter code
**Status:** COMPLETE — AWAITING AUTHORITY CHECKPOINT

## Verdict summary

| Item | Result |
|---|---|
| AD5-INV01..INV20 | 20/20 PASS (individually evidenced; a gate may PASS by demonstrating non-viability — INV05, INV06, INV08 and INV12 pass on incompatibility findings) |
| AD5-D01..D12 | 12/12 delivered in this report |
| Source modification | **ZERO** — evidence-only; every inspected surface digest verified byte-identical to its M4-recorded value (D01) |
| Targeted evidence runs | 89 tests passed (41 graph-domain + 48 stage-domain/factory) with zero source edits |
| XM8 manifest | UNTOUCHED — `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, 405 members, X.M.8, LOCKED, 8 version pins |
| Drift ledger | 14 attributed discrepancies carried forward unchanged (6 M1 + 4 M2 + 4 M3); zero new discrepancies; zero unexplained |
| Architectural verdict | **Option A (one canonical routing-policy contract with stage and graph execution adapters) recommended — VIABLE WITH CONDITIONS. Options B and C NOT VIABLE; Option D NOT VIABLE as a merged IR, its viable core absorbed into A.** |
| Parallel adapter | **NOT REQUIRED** — parallel execution reuses the stage-domain routing policy (INV16) |
| Mesh/Fabric adapters | **DEFERRED DECISION pending Runtime Resilience** — no distributed routing-policy requirement demonstrated (INV17/INV18) |
| Verdict | **GREEN** (investigation complete, baseline preserved) |
| Request | Authority adjudication of the recommended architecture and the D12 decision register; **W7-M5 remains HELD** pending that adjudication (commission D-10) |
| Stop honoured | STOPPED before implementation and before W7-M5 progression |

All commits are LOCAL. No remote push was performed (commission D-13).

## W7-M3/M4 predecessor acceptance and baseline (opening compliance)

| Item | Evidence |
|---|---|
| Commission recorded verbatim | `08f552b6` — `AUTHORITY-CHORAIS-MVP-ER-01-WS7-AD5-ERROR-ROUTING-ARCHITECTURE-AND-ADAPTER-FEASIBILITY-INVESTIGATION-01.md` in `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` |
| Predecessor state | HEAD at investigation start = `27de19ee` (W7-M4 records commit; implementation `3a7cf8ec`); working tree clean; M4 report `WS7-M4-IMPLEMENTATION-REPORT-01.md` accepted predecessor evidence including the AD5-C01..C20 verdict C. NOT LOSSLESS |
| XM8 baseline independently verified | `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`; 405 members; `version: X.M.8`; `status: locked`; 8 `locked_surfaces` pins (re-verified with direct SHA-256 and JSON parse during this investigation) |
| Interim ledger reconciled | M4 report ledger: 14 distinct drifted members (6 M1: stage_executor, accepted_output_journal, admissibility, trace_governance, runtime_classes, policy_violation_handler; 4 M2: scena/errors, scena/canonical, error_normalisation, serialisation; 4 M3: runtime/errors, provider_adapter, tool_invoker, transition_router), with M4 supersedences (transition_router `7699323f…`→`ec4b9d8e…`, accepted_output_journal `06ee50cf…`→`4fe24f5f…`) adding ZERO new distinct members; carried forward unchanged |
| Byte-unchanged verification | During the investigation the following digests were recomputed and matched their M4-recorded values exactly: `transition_router.py` `ec4b9d8e2967…`, `error_router.py` `d1be351e1872…`, `run_chord.py` `1280925bce7d…`, `stage_executor.py` `aaed255bf089…` — plus `sync_engine.py` `83a74c986250…`, `factory.py` `7597522efb57…`, `chord/ir/normalizer.py` `6f8eb4f78207…`, `chord/ir/builder.py` `64f965e074d4…`, `runtime_loop.py` `703f13071175…`, `parallel_coordinator.py` `59cb23b7ad34…` |
| Prohibited actions | None performed: no routing-engine modification, no migration, no adapter implementation, no grammar/IR modification, no governance modification, no retry/recovery work, no Registry modification, no XM8 re-freeze, no pause exception, no FCQR mutation, no `.fugue/work/` population, no remote push, no historical rewriting |

## W7-M3/M4 evidence-tests re-run (authorised existing test execution)

| Population | Result |
|---|---|
| `tests/unit/test_ws7_m4_ad5_compatibility.py` + `tests/unit/test_error_router.py` | 41 passed — graph-domain behaviour baseline confirmed (wildcard, fan-out, fail_fast, silent dedup, wall-clock events) |
| `tests/unit/test_ws7_m4_stage_router.py` + `tests/unit/test_execution_engine_factory.py` | 48 passed — stage-domain authored-order/guard behaviour and the factory's mode-selection surface confirmed |

These runs demonstrate the engines' current observable behaviour and the factory's selection surface without any source modification. They are evidence runs, not the W7-M7 mandatory full suite (which remains reserved).

## AD5-D01: Current Stage and Graph Routing Inventory

### Stage-routing architecture (INV01)

| Element | Evidence (observed paths, file:line) |
|---|---|
| Protocol | `chorais/runtime/transition_router.py:27` `class TransitionRouter(Protocol)` |
| Canonical implementation | `chorais/runtime/transition_router.py:157` `class DefaultTransitionRouter` |
| Selection entry | `route()` at `transition_router.py:160` |
| Governance refusal precedence | `transition_router.py:181-196` — policy-violation branch evaluates FIRST and returns `terminate_error` / `policy_violation` before any selection or unhandled termination; refusals never reach handlers (M4 F09/F10/NEG06) |
| M4 fail-closed guards | `transition_router.py:215-232` unsupported priority (`validation_kind: unsupported_error_transition_priority`); `:258-273` duplicate transition IDs (`duplicate_error_transition_ids`); `:299` same-lowest-priority tie collection for explicit ambiguity rejection (`ambiguous_error_transition_priority`) — all reusing the accepted `runtime.router.termination_error` classification with `validation_kind` metadata, no new canonical code |
| Authored-order precedence | `transition_router.py:359` and `:380` — `selection_reason="authored_order_precedence"`; ordered `(priority, transition_id)` ascending; priority = canonical authored index (the `executable_plan.py:273` precedent); no incidental lexicographic selection (M4 F08) |
| Error-transition predicate | `transition_router.py:~713` post-M4 `_is_error_transition` — `transition.predicate_ir.kind == "error"` only; the dormant `on_error` attribute branch was removed after reachability proof (M4 F15/F16); stage `error_handling["on_error"]` and Scena `continue_on_error` are different namespaces (`transition_router.py:708-712` comment) |
| Runtime-loop wire-in | `chorais/runtime/runtime_loop.py:209` `transition_router: TransitionRouter` constructor field; `:597` `next_step = self.transition_router.route(...)` after each stage execution; `:1538` router trace events; `:1544` termination-error carriage |
| Canonical executor pairing | `chorais/runtime/runtime_classes.py` (canonicalisation helpers) documents the `DefaultRuntimeLoop` + `DefaultStageExecutor` + `DefaultTransitionRouter` wiring |
| Production bootstrap wiring | `chord/bootstrap/run_chord.py:845-850` constructs `DefaultRuntimeLoop` with `_GovernedBootstrapStageExecutor` and `_GovernedBootstrapTransitionRouter` (defined at `run_chord.py:290`, wrapping `PrecedenceArbitrationEngine`); its error-result guard at `run_chord.py:316-335` mirrors the pinned router's refusal (`terminate_error` / `unhandled_error`) and still contains the M4-DEFERRED dormant `getattr(transition, "on_error", False)` branch at `run_chord.py:324` |
| Termination contract | Single-target `NextStep` with `kind` (`terminate_success` / `terminate_error` / progress) and `termination_reason` vocabulary |
| Evidence contract | M3 `ErrorTerminationRecord` (schema `ws7-error-termination:1.0`, canonical-JSON SHA-256, EMR journal, optional M4 `effective_priority`/`selection_reason` carriage) |

### Graph-routing architecture (INV02)

| Element | Evidence (observed paths, file:line) |
|---|---|
| Router | `chorais/execution/error_router.py:34` `class ErrorRouter`; `NodeExecutionError` at `:19` |
| Selection entry | `route_error(...)` at `error_router.py:59-152` |
| Matching | `error_router.py:85` — `route_source == "any" or route_source == node_id`; the `any` wildcard covers EVERY failing node from one authored route (M4 C05); no predicate evaluation on either side (C03) |
| Cardinality | `error_router.py:85-89` — EVERY matching route's target is appended; fan-out returns a LIST of fallback node ids (C04/C07); single-target NextStep cannot represent it |
| Ordering | Iteration over `effective_ir` error routes as normalised — `chord/ir/normalizer.py:213-216` `GraphNormalizer.normalize_error_routes` DEDUPLICATES and SORTS `(source, target)` keys alphabetically (`sorted(normalized_keys)`); authored source order is destroyed before execution; no priority dimension exists (C14 NOT APPLICABLE) |
| Duplicate handling | Silent dedup via `_deduplicate_nodes` (`error_router.py:152,159` and normalizer `:213-216`) vs the stage engine's explicit rejection (C16 INCOMPATIBLE) |
| fail_fast | `error_router.py:135-150` — unmatched route: log (`action="unrouted"`) and raise `NodeExecutionError` ONLY when `fail_fast=True`; with `fail_fast=False` the engine silently continues (C02/C09 INCOMPATIBLE with stage unhandled-error termination) |
| Events | `error_router.py:114-131` — wall-clock `datetime.now()` `Event(type="error_route_taken", ...)`; no journal, no digest, no replay contract (C17 content maps, identity schemes require an adapter; C18/C19 NOT APPLICABLE/INCOMPATIBLE) |
| Governance | NO governance branch anywhere in `route_error` — governance refusal precedence exists ONLY in the stage domain (C13 INCOMPATIBLE) |
| Engine wire-in | `chorais/execution/sync_engine.py:65-69` `SyncExecutionEngine.__init__` constructs `ErrorRouter()`; invoked at `sync_engine.py:309` inside node-failure handling; returned fallback ids are added to the work set (`:311-314`); `NodeExecutionError` from fail-fast is caught at `:322-325` setting `context.metadata["fail_fast_triggered"]` and breaking the loop |
| IR construction | `chord/ir/builder.py:2762` — `on_error` / `on_error*` directives → `build_error_route_ir` (`:2891`) → `ErrorRouteIR`; `chord/ir/normalizer.py:213-216` normalises; unknown source/target rejected at normalisation (test evidence `test_ir_normalizer.py:116-135`) |
| IR type | `chord/ir/types.py` `ErrorRouteIR(source, target)` — no priority, no predicate, no governance field |

## AD5-D02: Execution-Domain Selection and Call-Path Map (INV03, INV04)

### Where the domain is actually selected

The routing domain is **not** selected by authored syntax, parser, IR, feature flag or runtime condition. It is selected by **which entry point is invoked** — a static, code-level, entry-point-level decision:

1. **Stage domain (production).** `chord/bootstrap/run_chord.py` `run_chord_source` / `run_chord_file` (documented pipeline at `run_chord.py:8`: `source -> canonical scena -> runtime context -> executable plan -> runtime loop`). Chord source is lowered via `chord_to_scena` (`run_chord.py` import at `:25`, `chord/bootstrap/chord_to_scena.py`); the executable plan is built with authored-index priorities; `DefaultRuntimeLoop` is hard-wired at `run_chord.py:845-850`. The graph ErrorRouter is NEVER constructed on this path. Graph-level `on_error` directives authored in assembly syntax do not reach this path as error routes — `chord_to_scena.py` contains no `on_error` handling (grep: only an unrelated `validation_errors` line), so graph error-route syntax is not translated into the canonical Scena lowering.
2. **Graph domain (factory/test).** `chorais/execution/factory.py:24-41` `ExecutionEngineFactory.create(mode)`: `"sync"` → `SyncExecutionEngine` (the only engine that wires `ErrorRouter`); `"mock"` → `MockExecutionEngine` which contains NO error routing at all (grep of `mock_engine.py` for `route_error|ErrorRouter`: zero hits); `"async"` and `"distributed"` are fenced by `UnsupportedRuntimeSurfaceError` with canonical code `runtime.execution.unsupported_mode` (`factory.py:45-62`).
3. **Selection is static.** There is no dynamic switch between engines per execution; the mode string is fixed at factory call time and the stage loop is constructed directly elsewhere. Routing-domain selection could be made explicit in IR only by introducing a new lowering decision — an IR change, out of scope here (assessment: it WOULD be possible without changing authored syntax, but it is an IR/validator modification requiring separate authority).

### Mandatory questions answered

| Question | Answer | Evidence |
|---|---|---|
| Static or dynamic selection? | Static — entry-point/mode selection, fixed before execution | `factory.py:24-41`; `run_chord.py:845-850` |
| Can one authored execution invoke both domains? | No observed path. No code path executes both engines for one authored execution | Engine call-path map below; no shared context types (`ExecutionContext` vs runtime `Context`) |
| Can a graph node contain a Scena stage? | No evidence. `NodeExecutor` executes providers/tools; no `ScenaExecutor` reference exists in `chorais/execution/` | grep of `chorais/execution/` for `ScenaExecutor`: only `sutarti_bridge.py` and no node-executor wiring |
| Can a stage invoke a graph? | No. `scena_executor.py:127` defines its OWN local `NormalizedGraph` class (distinct from `chord.ir.types.NormalizedGraph`) used only for provider-pipe/topological ordering — not the graph execution domain | `scena_executor.py:127,543,661` |
| Are the engines mutually exclusive? | Yes per execution; no shared routing state | `sync_engine.py` contains zero `scena|stage` references; the runtime loop contains no `GraphIR|ErrorRouteIR` execution references |
| Is graph routing production-reachable? | **NO — test/factory-only.** Every `SyncExecutionEngine` / `ExecutionEngineFactory` construction site is a test | INV04 table below |
| Does selection depend on a flag/construct/executor class? | Mode string at factory; entry-point choice otherwise | `factory.py:33-39` |
| Could selection be made explicit in IR? | Yes in principle (a lowering decision recorded in EffectiveIR), without changing authored syntax — but that is an IR/validator modification, separately authorisable, not assessed as viable now | Assessment entry, flagged as requiring separate authority |

### Production-vs-test reachability map (INV04)

All paths below are OBSERVED (grep-verified construction/import sites); no inferred call path is presented.

| Call path | Domain | Reachability class | Evidence |
|---|---|---|---|
| `run_chord_source` / `run_chord_file` → `chord_to_scena` → `DefaultRuntimeLoop` (+ `_GovernedBootstrapTransitionRouter`) | Stage | **PRODUCTION** | `ensemble/cli/onboard.py:8,95-96`; `sutarti/runtime/core.py:502,516`; `chorais/runtime/chord_executor.py:20,201`; `tests/fastlane/_fastlane_helpers.py:9,74` |
| `chorais/cli/exec_scena.py` → `execute_scena` → `ScenaExecutor` (persona/assembly execution) | Stage-family (scena execution; no transition router of its own; provider retry/fallback carriage only) | PRODUCTION CLI | `chorais/cli/exec_scena.py:20`; `chorais/runtime/execution_engine.py:39,67,80` |
| `ExecutionEngineFactory.create(mode="sync")` → `SyncExecutionEngine` → `ErrorRouter` | Graph | **TEST-ONLY** | `tests/unit/test_execution_engine_factory.py:30`; `tests/mvp/test_xm7_full_system_validation.py:341`; direct construction in `tests/unit/test_end_to_end_execution.py` |
| `ExecutionEngineFactory.create(mode="mock")` → `MockExecutionEngine` | None (no error routing) | TEST-ONLY | `tests/unit/test_execution_engine_factory.py:34-39`; `tests/mvp/test_xm7_full_system_validation.py:342` |
| `ExecutionEngineFactory.create(mode="async"/"distributed")` | Fenced | Unreachable by design | `factory.py:45-62` (`UnsupportedRuntimeSurfaceError`, `runtime.execution.unsupported_mode`) |
| `ErrorRouter()` direct construction | Graph | TEST-ONLY | `tests/unit/test_error_router.py:98-103`; `tests/unit/test_ws7_m4_ad5_compatibility.py:205-226` (M4 evidence helpers); `tests/unit/test_ws7_m4_stage_router.py:561-601` (F18..F20 legacy-compat evidence) |

**INV04 finding:** graph routing (`ErrorRouter`) is an executable, tested, but **production-unreachable** surface in the current topology. Its only consumers are the factory (used exclusively by tests) and direct test constructions. This materially changes the AD-5 adjudication context: no accepted production execution currently depends on graph-routing semantics.

## AD5-D03: Graph-to-Stage Lowering Feasibility (INV05)

The accepted M4-GATE-A assessment stands, unchanged (no M4/M5 edits occurred since). Overall verdict: **C. NOT LOSSLESS**.

| Verdict class | Fixtures |
|---|---|
| EQUIVALENT | C01 (one matching route → same target) |
| EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT | C08 (fail_fast=true ↔ exception termination), C10 (unknown-target typed classifications), C12 (error-identity via accepted M3 carriage), C17 (trace-event content mapping), C20 (legacy envelopes) |
| NOT APPLICABLE | C14 (graph has no priority), C18 (graph has no journal), C19 (graph replay inexpressible) |
| **INCOMPATIBLE** | C02 (fail_fast=false silent continuation), C03 (no predicate evaluation in either engine), C04/C07 (NextStep single-target vs graph fan-out), C05 (all-sources `any` wildcard vs per-stage binding), C06 (no specific+wildcard layering), C09 (silent continuation not representable), C11 (disjoint stage-id/node-id namespaces, no bijection), C13 (governance refusal precedence exists ONLY in the stage domain), C15 (authored-order reversal outcome-relevant only in stage), C16 (graph silent dedup vs stage explicit rejection) |

**INV05 finding:** graph→stage lowering is **NOT VIABLE** without semantic loss in at least eleven dimensions. Per the M4 binding rule, any graph integration requires a separate Authority release; nothing in this investigation authorises it.

## AD5-D04: Stage-to-Graph Feasibility Assessment (INV06 — mandatory reverse direction)

Each §4 required preservation property is assessed against the observed graph-engine contract:

| §4 requirement | Graph-engine reality | Feasible without loss? |
|---|---|---|
| Exactly one selected stage transition | `route_error` returns a LIST of ALL matches (`error_router.py:85-89,152`); fan-out IS the graph continuation semantics (C04/C07) | **No** — constraining to one target means discarding fan-out, i.e. not using graph semantics |
| Authored-order precedence | `normalize_error_routes` sorts `(source, target)` keys alphabetically (`chord/ir/normalizer.py:213-216`) — authored order is destroyed at normalisation, before any routing | **No** — restoring authored order requires re-parsing authored order into the graph domain or changing the normaliser (frozen IR contract) |
| Explicit priority | `ErrorRouteIR` has no priority field (C14) | **No** — adding one is a grammar/IR modification |
| Duplicate-route rejection | Graph normaliser and router silently dedup (C16) | **No** — fail-closed duplicate rejection must replace accepted silent-dedup semantics |
| Same-priority ambiguity rejection | No priority dimension exists; fan-out-to-all is the implicit "resolution" | **No** |
| Governance refusal precedence | `route_error` has no governance branch (C13) | **No** — routing cannot be prohibited without adding a governance dimension to the graph engine (governance modification) |
| Typed stage identity | Stage ids vs node ids are disjoint namespaces with no accepted bijection (C11) | **No** — routing stage transitions through node-id routes requires inventing an identity mapping (prohibited by §4) |
| Existing `NextStep` termination | Graph result is a node-id list + optional `NodeExecutionError`; no kind/reason vocabulary | **No** — requires a result-conversion adapter layer |
| Existing `ErrorTerminationRecord` evidence | Graph domain has no journal; events carry wall-clock timestamps (`error_router.py:114`) | **No** — digest-protected evidence does not exist in this domain |
| Deterministic replay | Wall-clock events, no journal identity/digest (C18/C19) | **No** |

**Critical-question answers:** fan-out cannot be constrained to one target without abandoning graph semantics; wildcard matching cannot be restricted without changing graph semantics; `fail_fast=false` continuation cannot be prohibited without changing graph semantics; route ordering is already deterministic (alphabetical) but is NOT authored order and cannot be made so without normaliser change; the graph router cannot return a stage-compatible result without inventing identity mappings and a conversion layer.

**INV06 finding:** representing stage routing THROUGH graph routing requires either (a) extending the graph engine with priority fields, governance admission, fail-closed validation, stage identity and journal evidence — a grammar/IR/governance modification bundle — or (b) an adapter that re-implements selection, governance precedence, identity mapping and evidence over graph IR. Option (b) **recreates `DefaultTransitionRouter` inside the graph engine**: it is **architectural duplication, not unification**. **Stage-to-graph lowering is NOT VIABLE.**

## AD5-D05: Shared Policy and Shared IR Comparison (INV07, INV08)

### What is actually shared (common invariants)

Across both engines, the genuinely common invariants are narrow:

1. A route declares a source scope, a target, and (in the stage domain) an error-class condition.
2. A routing failure has an explicit disposition (stage: `terminate_error/unhandled_error`; graph: log + optional raise).
3. Routing decisions should be attributable to evidence (stage: fully; graph: only wall-clock events today).

### What diverges (adapter-specific behaviour)

| Dimension | Stage (`DefaultTransitionRouter`) | Graph (`ErrorRouter`) |
|---|---|---|
| Matching | `predicate_ir.kind == "error"` per transition; per-stage binding | `source == node_id` or `"any"`; no predicate evaluation |
| Ordering | `(priority, transition_id)` ascending = authored order; lexicographic exclusion proven | Alphabetically sorted route list; authored order destroyed |
| Priority | Authored-index priority + fail-closed guards | None |
| Cardinality | Exactly one `NextStep` target | Fan-out to all matches |
| Governance | Policy-violation branch precedes selection; refusal terminal | None |
| Identity | Stage ids | Node ids (disjoint) |
| Termination | `NextStep(kind, termination_reason)` | node-id list + optional `NodeExecutionError` |
| Evidence | `ErrorTerminationRecord` (digest-protected, EMR journal) | Wall-clock `Event` only |
| Replay | Deterministic journal-backed reconstruction | None |

### Shared-policy contract (Option A/D-policy form) — feasible

A **declarative routing-policy contract** — what may match, in what precedence, under what governance gate, with what evidence obligation and what cardinality the domain supports — is feasible: each engine interprets the policy within its own execution semantics. One policy contract does not require one physical execution engine (commission §2). The policy contract would carry as **mandatory invariants**: governance-refusal precedence (no domain may route past a refusal), explicit ambiguity/disposition failure, and evidence obligation; as **domain parameters**: cardinality (1 vs N), matching vocabulary, identity namespace, termination mapping, evidence mechanism.

### Shared routing IR (Option D as stated) — not feasible

A single routing IR consumed by both engines forces one of two lossy directions: per-stage lowering of graph semantics into stage transitions (lossy — D03/INV05) or graph consumption of stage transitions (lossy — D04/INV06). **INV08 finding:** a shared routing IR is **NOT VIABLE**; its viable core (a shared declarative policy schema consumed by separate engines) collapses into Option A.

## AD5-D06: Parallel Execution Adapter Assessment (INV16)

**Determination: NO third adapter is required. Parallel execution reuses the stage-domain routing policy; only the dispatch mechanism differs — and that mechanism already exists.**

Observed evidence:

| §5 dimension | Where it lives | Evidence |
|---|---|---|
| WS-4 parallel coordination | INSIDE the stage domain — `ParallelCoordinator().join(...)` is invoked from `stage_executor.py` | `stage_executor.py:74-78,3614,7160` |
| No second scheduler | One `ThreadPoolExecutor` per join scope, created/shut down inside the join | `parallel_coordinator.py:11-14` |
| Barrier semantics | All scheduling decisions at the join point | `parallel_coordinator.py:23` |
| Per-branch errors | `ParticipantOutcome.errors` per participant; closed outcome vocabulary | `parallel_coordinator.py:236-248` |
| Partial success / cancellation / timeout | `TIMEOUT_MODE_PARTIAL`, deferred cancellation with bounded drain, participant/scope deadlines | `parallel_coordinator.py:56,75,23-26,170-227` |
| Deterministic error ordering | Canonical `runtime.join.*` codes: `participant_timeout`, `timeout_partial`, `timeout_freeze`, `quorum_unattainable`, `all_participants_failed`, `required_participant_failed`, `participant_exception`, `invalid_timeout_mode`, `determinism_violation` | `parallel_coordinator.py:82-90` |
| Governance / evidence bridge | Join outcomes adapt to `StageResult` via fan-out loci; coordinator errors are `canonical_error(...)` mappings that "loci convert to stage errors" | `parallel_coordinator.py:242,299,187,708-984` |
| Collective non-convergence | `DEADLOCK` / `MODEL_CONFLICT` are collective outcomes, NOT execution errors (M3 F11/F12) | `stage_executor.py`, `accepted_output_journal.py` |

Every §5 concern (per-branch errors, partial success, cancellation, timeout, join barriers, deterministic ordering, non-convergence, replay attribution) is expressed through the EXISTING stage canonical-error vocabulary and stage dispositions. Parallelism is a **dispatch/aggregation** mechanism feeding the same routing policy — not a third routing-policy semantics. Per the commission's preferred hypothesis and the "no third adapter merely because execution is parallel" rule, **no parallel routing adapter is recommended**. If future parallel semantics genuinely require branch-local routing or aggregated failure disposition beyond the stage contract, that is a bounded extension of the canonical policy contract (Option A), not a new router.

## AD5-D07: Mesh and Fabric Adapter Assessment (INV17, INV18)

**Classification: DEFERRED DECISION pending Runtime Resilience.**

| Observation | Evidence | Classification |
|---|---|---|
| No distributed execution runtime exists in the chorais runtime — the factory fences `"distributed"` outright | `factory.py:53-62` (`UnsupportedRuntimeSurfaceError`) | No adapter possible today; nothing to extend |
| `sutarti/cluster/execution_runtime.py` `ClusterExecutionRuntime` performs envelope-level **failover selection** (`failover_rules.select_fallback`, `:101-119`) and **retry planning** (`retry_rules.plan`, `:120-131`) — failure detection, rebind and retry planning, NOT routing of an accepted canonical error | `sutarti/cluster/execution_runtime.py`; constructed in `sutarti/engine/runtime/engine.py:1100` | Different responsibility class (§6 conflation warning applies); not a Chorais routing adapter and not in the chorais runtime loop |
| `chorais/web/mesh/adapter.py` is a **metadata-format bridge** between backend subsystems (CEIT-2.8.5.1) — routing/schema/certification/fastlane/provenance format conversion, not distributed execution | `web/mesh/adapter.py:1-15` | "Mesh" here is a data/integration concept, not distributed error routing |
| `chorais/execution/distributed_registry_sync_engine.py` addresses **registry consistency**, not execution routing | file present in `chorais/execution/` | Registry subsystem, out of routing scope |
| `ClusterExecutor` (chorais runtime) executes personas in sorted-key order, aggregates `persona_errors` and reports `failed_personas` — error AGGREGATION with partial success, no error-route selection | `chorais/runtime/cluster_executor.py:44-95` | Dispatch/aggregation reusing stage-family errors, consistent with INV16 |

None of the §6 distributed dimensions (remote identity, node/worker failure, partition, transport timeout, duplication, idempotency, cross-boundary governance, distributed causal ordering, evidence reconciliation, replay-vs-recovery, rebinding) has demonstrated a distinct **routing-policy** requirement; they map to failure-detection, retry, recovery and evidence-reconciliation subsystems. When Runtime Resilience is opened, the assessment should be revisited with a **transport/evidence wrapper** as the most likely minimal shape; a distinct distributed routing adapter is reserved and NOT recommended now.

## AD5-D08: Governance, Identity and Replay Compatibility (INV09..INV15)

| INV | Dimension | Finding |
|---|---|---|
| INV09 | Governance equivalence | NOT equivalent and not achievable without modification: refusal precedence exists only in the stage domain (`transition_router.py:181-196`; bootstrap mirror `run_chord.py:316-335`); the graph engine has no governance branch (C13) |
| INV10 | Error-matching equivalence | NOT equivalent: stage matches error-kind predicates per stage; graph matches source-node equality or the `any` wildcard; neither evaluates error predicates (C03) |
| INV11 | Priority/ambiguity equivalence | Stage-only: authored-index priority with three fail-closed guards (M4); graph has no priority and silently dedups (C14, C16) |
| INV12 | Fan-out/cardinality | NOT equivalent: single-target `NextStep` vs list-of-all-matches (C04/C07); neither direction can absorb the other's cardinality without semantic loss or duplication |
| INV13 | fail_fast/continuation | NOT equivalent: stage terminates `terminate_error/unhandled_error` on unmatched; graph silently continues when `fail_fast=false` (C02/C09); `fail_fast=true` raise is adapter-mappable (C08) |
| INV14 | Stage/node identity mapping | Disjoint namespaces, no accepted bijection (C11); no lossless translation exists; identity mapping is the single hardest precondition for ANY convergence work |
| INV15 | Trace/journal/replay | Stage: deterministic trace events + digest-protected EMR journal + recorded reconstruction (M3/M4). Graph: wall-clock events, no journal, no replay (C17/C18/C19). Equivalence requires an evidence adapter contract for the graph domain that does not exist |

## AD5-D09: Certified-Surface and Standing-Pause Schedule (INV19)

Certified-surface impact **if** a future convergence act were separately authorised (assessment only; nothing is scheduled):

| Surface | Status today | Future-convergence relevance |
|---|---|---|
| `chorais/runtime/transition_router.py` | XM8 member, M4-modified digest `ec4b9d8e…` | Policy-contract host candidate; any change = new XM8 member-digest supersession |
| `chorais/execution/error_router.py` | XM8 member, digest `d1be351e…`; conditional assessment-only in M4 | Would need governance admission + evidence adapter before ANY production use; currently production-unreachable |
| `chorais/execution/sync_engine.py`, `factory.py` | Test-only reachability; digests `83a74c98…`, `7597522e…` | Factory is the natural policy-injection point for the graph adapter |
| `chord/ir/builder.py`, `chord/ir/normalizer.py` | Digests `64f965e0…`, `6f8eb4f7…` | Priority/authored-order carriage would be an IR/normaliser change — frozen-contract risk |
| `chord/ir/effective_builder.py` | Unmodified | Explicit routing-domain selection in IR would land here (separate authority) |
| `chorais/runtime/runtime_loop.py`, `stage_executor.py` | Excluded-surface precedent (M3/M4); stage_executor M7-pinned | Loop/stage wiring untouched by this investigation; convergence would not require behavioural loop changes under Option A |
| `chorais/runtime/accepted_output_journal.py` | M7-pinned, M4-modified `4fe24f5f…` | Evidence adapter for any graph-domain production use would extend here (additive-only precedent exists) |

Standing pauses and sequencing: all thirteen standing pauses remain binding; retry INV-1/3/5/6 remediation remains separately Authority-gated; XM8 re-freeze and M7 re-pin remain separately authorised; RQ-5 compatibility assessment before W7-M6; Pause #6 provider-path authority before affected W7-M5 implementation; WS-LE remains unified, post-WS-7 and unopened; the next mandatory full unit suite remains W7-M7. **Any convergence implementation is a separate post-WS-7 authority act — it is not a W7-M5..M7 milestone obligation.**

## AD5-D10: Architectural Options and Migration Risk Matrix (INV20 part 1)

Each option classified per commission §10 criteria and §11 vocabulary.

| Criterion | A: one policy contract, stage+graph adapters | B: stage canonical, graph lowered | C: graph canonical, stage via graphs | D: shared routing IR |
|---|---|---|---|---|
| Semantic completeness | High — each domain keeps its semantics; policy expresses shared invariants | Low — 11 INCOMPATIBLE dimensions (INV05) | Low — 10 §4 properties unachievable (INV06) | Low — lossy in both directions (INV05+INV06) |
| Governance integrity | Preserved — refusal precedence becomes a mandatory policy invariant all adapters honour | Risky — lowering must not weaken refusal precedence | Fails — graph engine has no governance dimension | Risky — IR merge must encode governance, else weakened |
| Determinism | Preserved (stage) / achievable with evidence adapter (graph) | Preserved | Lost — authored order destroyed by normaliser | Lost in one direction |
| Error-identity preservation | Preserved via M3 carriage contract | Preserved | Requires invented identity bijection — prohibited | Ambiguous |
| Execution cardinality | Honest — domain parameter (1 vs N), no silent collapse | Collapses fan-out | Forces fan-out onto single-target domain | Ambiguous |
| Replay compatibility | Preserved (stage); graph gains evidence adapter before production use | Preserved | Lost (no journal) | Mixed |
| Legacy compatibility | Best — zero behavioural change required now | Breaks graph fixtures/semantics | Breaks stage fixtures/semantics | Breaks both |
| Implementation complexity | Moderate — policy schema + two thin adapters | High — lossy reconciliation | Very high — stage router recreated inside graph engine (duplication) | Very high — merged IR + two engines |
| Certified-surface impact | Bounded (policy schema additive; adapters internal) | Broad (both engines + IR) | Broadest (IR + normaliser + governance) | Broadest |
| Future extensibility | Strong — parallel joins as dispatch adapters; distributed decision deferred cleanly | Weak | Weak | Moderate |
| Migration risk | Low (no migration required) | High | High | High |
| Maintainability | Two engines, one policy, explicit convergence contract | Two engines, drift risk, one hidden lowering | One engine with embedded duplicate stage logic | One IR, two engines, sync burden |
| **Classification** | **VIABLE WITH CONDITIONS** | **NOT VIABLE** | **NOT VIABLE** | **NOT VIABLE** (as a merged IR; viable core absorbed into A) |

## AD5-D11: Preferred Architecture Recommendation (INV20 part 2)

**Recommended architecture: Option A — one canonical routing-policy contract, with the stage and graph engines as execution adapters of that policy. Specifically: multiple routers sharing one policy contract under an explicit convergence instrument.**

| Required A-element | Content |
|---|---|
| Policy invariants (all adapters) | Governance refusal precedence (no domain routes past a refusal); explicit ambiguity/disposition failure (fail-closed); error-identity carriage per the accepted M3 contract; evidence obligation (digest-protected, journal-backed where the domain supports a journal) |
| Policy parameters (per domain) | Cardinality (stage: exactly 1; graph: N with fan-out semantics preserved); matching vocabulary (stage: error-kind predicates; graph: source-equality + `any` wildcard); identity namespace (stage ids vs node ids — no bijection, declared explicitly); termination mapping (stage `NextStep` ↔ graph list/`NodeExecutionError` via a named adapter contract); ordering (stage authored-order; graph normalised order) |
| Parallel execution | No third adapter — joins are a dispatch mechanism inside the stage domain (`ParallelCoordinator` → `StageResult` → existing routing policy) (INV16) |
| Mesh/Fabric | Deferred decision pending Runtime Resilience; likely minimal shape is a transport/evidence wrapper, decided later (INV17/INV18) |
| Smallest viable convergence strategy | **No migration now.** Record the policy contract as the convergence instrument; keep both engines unchanged; declare the graph domain production-unreachable until it satisfies the policy invariants (governance admission + evidence adapter); any future lowering or unification requires a separate authority act with its own certified-surface schedule and XM8/M7 handling |

Conditions attached to the VIABLE WITH CONDITIONS classification: (1) adapters interpret policy internally; no frozen public contract changes; (2) governance precedence is policy-level, so a domain lacking a governance dimension (graph today) cannot be production-authorised until it implements the invariant; (3) the graph domain's evidence adapter must exist before any production routing use; (4) identity namespaces remain disjoint — convergence must never invent a bijection.

## AD5-D12: Authority Decision Register and Implementation Preconditions

| # | Decision required from Authority | Recommendation | Preconditions before any implementation |
|---|---|---|---|
| DR-1 | Accept Option A as the target error-routing architecture; record B, C, D as not viable | Accept | None — recording only |
| DR-2 | Ratify the policy-invariant set (governance precedence, fail-closed disposition, identity carriage, evidence obligation) as the convergence contract | Accept as drafted in D11 | None |
| DR-3 | Confirm graph routing remains non-production (factory/test-only) until it implements the policy invariants | Confirm | None |
| DR-4 | Confirm NO lowering in either direction without a separate authority act | Confirm | INV05/INV06 matrices are the standing evidence base |
| DR-5 | Confirm no parallel routing adapter; parallel joins remain stage-domain dispatch | Confirm | INV16 evidence stands |
| DR-6 | Confirm Mesh/Fabric adapter decision DEFERRED pending Runtime Resilience | Confirm | Revisit when Runtime Resilience opens |
| DR-7 | Decide whether the policy contract is authored as a design artefact now or at WS-LE/unified-language time | Zed recommends: record as a design note at next WS-7 closure; full authoring at WS-LE when `on error` language unification is designed | WS-LE remains unopened |
| DR-8 | Decide sequencing: convergence work post-WS-7 (not a W7-M5..M7 obligation) | Recommend post-WS-7, separate commission | W7-M5 (provider/observability, Pause #6), W7-M6 (RQ-5 + replay-harness), W7-M7 (full suite) first |
| DR-9 | Dormant `run_chord.py:324` `on_error` branch: still M4-deferred, separate narrow grant outstanding | Re-issue or retire the grant at the next checkpoint | Reachability proof exists (M4 F15/F16); digest `1280925b…` verified unchanged |

**Implementation preconditions register (for any future convergence act):** verified XM8 baseline + ledger reconciliation; certified-surface schedule incl. `transition_router.py`, `error_router.py`, `factory.py`, `accepted_output_journal.py`; graph-domain evidence adapter design; governance-admission design for the graph domain; identity-namespace declaration; AD-5 policy invariants ratified (DR-2); replay-harness integration (W7-M6 scope) completed first; retry INV-1/3/5/6 remediation status resolved (separate authority).

## Investigation gates AD5-INV01..INV20

| Gate | Requirement | Result | Evidence |
|---|---|---|---|
| INV01 | Stage-routing architecture inventoried | PASS | D01 stage table (`transition_router.py:27,157,160,181-232,258-273,299,359,380,~713`; `runtime_loop.py:209,597,1538,1544`; `run_chord.py:290,316-335,845-850`) |
| INV02 | Graph-routing architecture inventoried | PASS | D01 graph table (`error_router.py:34,59-152,85,114-152`; `sync_engine.py:65-69,309-325`; `chord/ir/builder.py:2762,2891`; `chord/ir/normalizer.py:213-216`) |
| INV03 | Actual execution-domain selection point identified | PASS | D02 — entry-point/mode-string selection, static; selection map with observed paths |
| INV04 | Production vs factory/test reachability distinguished | PASS | D02 reachability map — graph routing production-UNREACHABLE, all construction sites test-only; stage domain is the sole production path |
| INV05 | Graph-to-stage lowering feasibility assessed | PASS (NOT VIABLE) | D03 — M4 Gate-A verdict C. NOT LOSSLESS carried forward, 11 INCOMPATIBLE dimensions |
| INV06 | Stage-to-graph lowering feasibility assessed | PASS (NOT VIABLE) | D04 — all ten §4 properties unachievable; reverse lowering = architectural duplication |
| INV07 | Shared routing-policy feasibility assessed | PASS (VIABLE WITH CONDITIONS) | D05 — common invariants identified; policy-level convergence feasible |
| INV08 | Shared routing-IR feasibility assessed | PASS (NOT VIABLE) | D05 — merged IR lossy in both directions; viable core absorbed into Option A |
| INV09 | Governance equivalence assessed | PASS | D08 — refusal precedence stage-only (C13) |
| INV10 | Error-matching equivalence assessed | PASS | D08 — predicate vs source/wildcard; no predicate evaluation anywhere (C03) |
| INV11 | Priority and ambiguity equivalence assessed | PASS | D08 — stage-only priority + fail-closed guards; graph silent dedup (C14, C16) |
| INV12 | Fan-out and cardinality assessed | PASS | D08 — single-target vs fan-out, no lossless absorption (C04/C07) |
| INV13 | fail_fast and continuation assessed | PASS | D08 — silent continuation not representable in stage; raise mappable (C02/C08/C09) |
| INV14 | Stage/node identity mapping assessed | PASS | D08 — disjoint namespaces, no bijection (C11); declared a hard precondition |
| INV15 | Trace, journal and replay compatibility assessed | PASS | D08 — digest-protected EMR journal vs wall-clock events, no journal (C17/C18/C19) |
| INV16 | Parallel-execution adapter necessity determined | PASS — **NOT REQUIRED** | D06 — parallel joins are stage-domain dispatch (`stage_executor.py:3614,7160`; `parallel_coordinator.py:82-90,187,242,299`) |
| INV17 | Mesh adapter necessity assessed | PASS — **DEFERRED pending Runtime Resilience** | D07 — `web/mesh/adapter.py` is a metadata bridge, not execution routing |
| INV18 | Fabric/distributed adapter necessity assessed | PASS — **DEFERRED pending Runtime Resilience** | D07 — factory fences `"distributed"` (`factory.py:53-62`); sutarti cluster runtime is failover/retry planning, a different responsibility class |
| INV19 | Certified surfaces, pauses and migration risks assessed | PASS | D09 — future-convergence surface table; all thirteen pauses; sequencing constraints |
| INV20 | Preferred architecture and Authority decision returned | PASS | D10/D11/D12 — Option A VIABLE WITH CONDITIONS recommended; B/C/D not viable; decision register DR-1..DR-9 |

## Commission stop conditions check (§12)

| Stop condition | Status |
|---|---|
| Accepted baseline cannot be verified | NOT TRIGGERED — XM8 manifest + ledger independently verified (D01) |
| Unexplained XM8 discrepancy appears | NOT TRIGGERED — zero new discrepancies; 14 attributed drifts unchanged |
| Production routing path cannot be distinguished from test-only path | NOT TRIGGERED — distinguished with observed-path evidence (D02) |
| Investigation would require behavioural modification | NOT TRIGGERED — zero source edits; digests verified |
| Governance equivalence requires an excluded change | NOTED, NOT A STOP — the finding that governance equivalence does not exist is recorded and assessed (D08), which the commission explicitly permits |
| Frozen contract would require modification during assessment | NOT TRIGGERED — assessment only |
| Historical evidence would require rewriting | NOT TRIGGERED — additive recording only |

## Preservation and restrictions attestation

- No routing-engine modification; no graph-to-stage or stage-to-graph migration; no new adapter implementation; no Chord grammar/IR modification; no governance modification; no retry or recovery implementation; no Registry modification; no XM8 re-freeze; no standing-pause exception; no FCQR mutation; no remote push; no historical rewriting; no new `.fugue/work/` population. All verified by the digest table in the opening section (all inspected surfaces byte-identical to their M4-recorded values).
- XM8 manifest untouched: `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, 405 members, X.M.8, LOCKED.
- All thirteen standing pauses preserved. FCQR statuses unchanged (R-17/R-27/R-29/R-30 OPEN; R-28 CLOSED). WS-LE unified, post-WS-7, unopened.

## Recording appendix

- Commission recorded verbatim at commit `08f552b6` (LOCAL).
- This report: `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AD5-ROUTING-ARCHITECTURE-INVESTIGATION-REPORT-01.md` (this file).
- Session-log append: `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md` — additive `## WS-7 AD-5 ...` section.
- Working State / active-tranche append: `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` — additive section + ADDENDUM line.
- All commits LOCAL. **NO remote push.**

## Milestone-end status

- **W7-M5 remains HELD** pending Authority adjudication of this return (commission D-10); W7-M5 behavioural commencement also requires a separate implementation commission, and Pause #6 provider-path authority applies before affected W7-M5 implementation.
- Zed requests the Authority checkpoint disposition on the AD5-D10/D11/D12 register.
- **STOPPED before implementation and before W7-M5 progression.**

*End of AD5-ROUTING-ARCHITECTURE-INVESTIGATION-REPORT-01.*
