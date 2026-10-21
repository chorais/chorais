# WU-1 — Stage & Action Semantic-Model Survey (ECOS-A)

**Work unit:** WU-1 (first ECOS-A work unit)
**Tranche:** ECOS-A — Stage & Action Semantics Unification (DECOR anchor DECOR-ECOS.1)
**Programme:** ECOS-ecosystem-expansion · **Date:** 2026-10-15
**Tech Lead:** figurativelycthulhu · **Mode:** ECOS Governance + Semantics Unification
**Method:** three parallel read-only surface surveys (scena / chord / runtime), consolidated by the tranche executor. No files modified outside this record; no tests executed (read-only work unit — the suite-green clause is not exercised by WU-1 and no failures were observed).
**Mandate basis:** authority Q8 (session-log §5): unify stage, action, tool-invocation, and orchestration semantics across scena, chord, and runtime execution; closure = single semantic contract ratified by ADR, consumed by lowering and runtime without per-surface semantic forks.

---

## 1. Purpose

Establish the evidence base for the single authoritative Stage & Action semantic contract (DECOR exit expectation 1): map how each concept is modelled per surface, register every fork the contract must close, and identify the anchor points and the authority decisions that gate contract design.

**Evidence discipline:** every finding cites `path + locator`. Survey agents were read-only; generated parser code (`chord/parser/generated/`) and archive/ were excluded; `spec/chord.ebnf` treated as grammar-authoritative (spec↔g4 hash sync verified during survey, sha `c7645798…67029a`).

---

## 2. Per-surface semantic models (summary)

### 2.1 Scena surface (`chorais/scena/`)

- **Pipeline:** ast → validated → expanded → canonical → compiled (`scena/types.py::ScenaSemanticPipeline` L8–27), order enforced by constructor methods.
- **Stage:** authored `StageAST` (name, type, order, rank, config — `ast.py` L37–66) → `ValidatedStage` carries `index` only, order/rank dropped (`validated.py` L308–413) → `CanonicalStage` `id="stage_{name}"`, type, config, typed IO ports, deterministic index (`canonical.py` L304–347). Category vocabulary {provider, memory, persona, cluster, custom, tool} (`validation/passes/stage_validation.py` L32); kind never inferred, explicit only (`ast.py` L285–288).
- **Action:** no `Action` type — the action unit is the **invocation** {kind, target, arguments, source_order} (`ast.py` L229–243) plus the **transition** edge {goto, when, on_error, default} (`TransitionAST` L70–89).
- **Tool invocation:** stage-level tool_ids, `provider_id` defaults to literal `"default"`, tool stages `sequential_only` (`ast.py` L305–314); capability binding intended at scena level via `ScenaCapabilityContract` → `build_scena_execution_envelope` (`registry.py` L92; `execution_envelope.py` L298–308).
- **Orchestration:** canonical index + transition graph; run-level lifecycle PENDING→ACTIVE→{FAILED|GREEN_END}→ARCHIVED→PURGED, HOT/WARM/COLD tiers (`registry.py` L29–62); determinism hashes (`canonical.py` L425–440).

### 2.2 Chord surface (`chord/` + `spec/`)

- **Stage:** grammar production `ScenaStageDecl` (`spec/chord.ebnf:448`) — name + optional type anchor {tool|persona|cluster|memory|custom} (`:450`) + governance + qualifiers (parallel/wait/aggregate/barrier/deterministic, `:455–486`) + timeout (`Duration` fused token ms/s/m/h, `Chord.g4:1204–1208`, per ADR-0089). IR `StageIR` ~30 fields incl. invocations, transitions, parallel mode, wait_for, barriers, timeout_ms/mode, seq, canonical_order, logical_tick (`chord/ir/types.py:758–794`); `stage_type` never inferred (`ir/builder.py:1067–1075`); stage_id = `slug__order` (`:1458`); Kahn topological `canonical_order` (`:1181–1217`). EffectiveIR = lossless deep copy (`effective_builder.py:3251–3349`).
- **Action:** `InvocationIR` kind ∈ {tool, persona, cluster, memory, custom} (`ir/types.py:696–708`); kind resolved prefix → block type → stage type → hard error (`builder.py:1327–1390`); `dsl_name` dual-naming per J.3 (`:92–112`).
- **Tool invocation:** no dedicated tool-call node — tool calls are `InvocationIR(kind="tool")`; provider binding lives in expansion surfaces, not in the invocation node (`expansion/engine.py:385–466`).
- **Orchestration:** authorial transitions (goto/when/on_error) + compiler-derived ordering (Kahn over wait/barrier `DependencyEdgeIR`/`ConcurrencyDeterminismIR`, `ir/types.py:734–754`); v2 pipeline chain legacy ScenaIR → lowering → projection → semantic scena (`pipeline_v2/pipeline.py:9–20`), demoting 8 scena surfaces to metadata (`lowering.py:145–326`).

### 2.3 Runtime execution surface (`chorais/runtime/` + `chorais/execution/`)

- **Stage:** 6 distinct state machines — v1 `ExecutablePlan` loop (`runtime_classes.py:403–486`, `stage_executor.py:149–549`, `transition_router.py:36–290`); v2 `RuntimeLoopV2` 8-phase machine (PREPARED→PERSONA_GATED→ROUTED→PLANNED→EXECUTING→ACCUMULATING→SEALED|FAILED, `runtime_loop_v2.py:20–28`) where stages are **not first-class** (execution unit = invocation); X.4.8 orchestrator pipeline (`execution/orchestrator/models.py:17–27`); ScenaExecutor node dispatch (`scena_executor.py:128–139`); chord assembly stack (`execution/engine.py` + `node_executor.py`); `assembly_executor.py` DAG. Plus hydration layer `RuntimeStage`/`RuntimeTransition`/`RuntimeScena` (`hydration.py:388–407,410–473`) and immutable `ExecutionEnvelope` with 7 determinism hashes (`envelope.py:80–201`).
- **Action:** v2 planner/executor pair — `InvocationPlanEntryV2` micro-batches from `after` deps, cycle-guarded (`invocation_planner_v2.py:21–34,118–135`); `StateTransitionEngineV2` pure digest-chain fold, SHA-256 per transition (`state_transition_v2.py:37–68`); routing fail-closed with PRIMARY/DEGRADED outcomes + persona gate (`routing_v2.py:20–27,134–165`; `persona_gate_v2.py:39–99`); recovery precedence persona-disallow→FAIL_STOP, fallback→retry→compensation→FAIL_STOP (`recovery_v2.py:40–81`); `CanonicalErrorEnvelopeV2` recoverability classes (`errors_v2.py:8–43`).
- **Tool invocation:** `DefaultToolInvoker` exported as the runtime entrypoint (`entrypoint.py:5–21`) with `tool_governance` enforcement layer; `ToolInvocationRequest` closed `call_kind {model, tool, workspace}` (`runtime_classes.py:490–515`); intrinsic (12) vs provider-backed (15) tool tables; MCP wrapper (`rt/mcp/`).
- **Orchestration:** Chorus lowering `OrchestrationGraph`/`ChorusCanonical` topo runtime (`rt/orchestration/`); distributed route primitives `RouteNode/RouteEdge/RouteGraph/RoutePlan` (`distributed_routing.py:5–58`) + scheduler `ExecutionPhase` machine (`distributed_scheduler.py:29–38`); chord-side routing in `chorais/routing/` (separate planner/scheduler).

---

## 3. Unified fork register (40 consolidated forks)

Consolidated from the three surface surveys (scena 14, chord 13, runtime 21 raw findings; overlaps merged). **S/A/T/O/X prefixes:** stage / action / tool-invocation / orchestration / cross-cutting.

### Stage forks

| # | Fork | Evidence (path + locator) | What differs |
|---|---|---|---|
| S1 | **Stage-kind vocabulary proliferation — 5+ closed sets** | `chorais/scena/validation/passes/stage_validation.py:32`; `chorais/runtime/runtime_classes.py:100–107`; `chorais/runtime/scena_executor.py:128–139`; `chorais/execution/orchestrator/models.py:17–27`; `spec/chord.ebnf:450` + `chord/ir/builder.py:1067–1075`; overlap register: 9 stage representations lifecycle-wide (`docs/design/ir/semantic-ownership-map.md` §5, `canonicality-matrix.md` §2.9) | Authored categories {provider,memory,persona,cluster,custom,tool} ≠ runtime ExecutableStageType {prompt,tool,decision,composite,terminal,error} ≠ executor node kinds (persona/cluster/provider/provider-direct/tool/memory-*) ≠ orchestrator pipeline types (ingress→…→finalize) ≠ chord anchors; no single stage-kind authority |
| S2 | **v1 plan loop vs v2 phase machine — documented authority conflict (headline)** | ADR-0074 names v2 stack canonical (`docs/adr/0074-runtime-loop-v2.md:139–166`) vs X.11 wiring blueprint names v1 hot path (`docs/architecture/x11-runtime-wiring-blueprint.md:14–21`); `rt/runtime_loop.py`+`stage_executor.py` vs `rt/runtime_loop_v2.py:20–28` | v1: stages are graph nodes with kind dispatch + edge predicates; v2: stages absent, invocation-centric; no shared type; two authoritative docs disagree |
| S3 | Hydration `RuntimeStage` vs `ExecutableStage` | `rt/hydration.py:388–407` vs `rt/runtime_classes.py:403–421` | RuntimeStage carries invocations+transitions inline; ExecutableStage opaque frozen payload+kind; flattening lossy, no type expresses both |
| S4 | Orchestrator pipeline = third stage vocabulary | `exe/orchestrator/models.py:17–27` + `exe/orchestrator/runtime.py` | 8 fixed lifecycle stage types with own result/error types, unrelated to either loop |
| S5 | Two ExpandedScena models | `scena/expanded.py` (X.5.0.3) vs `scena/expansion/model.py` (X.5.2.0); `canonicalisation/engine.py:25` vs `canonical.py::from_expanded:447–518` | Canonicalisation engine and canonical builder consume different input shapes (transitions with/without kind; different origin models) |
| S6 | `compiled.ExecutionPlan` dead but claims runtime authority | `scena/compiled.py:249` docstring vs grep (imports only in `scena/__init__.py:20–29` + tests); unresolved placeholders `:307–310`; real bridge `rt/executable_plan.py:7,158–196` | Docstring claims "only scena structure consumed by the runtime"; actually unused; the real executable model is `runtime_classes.ExecutablePlan` built from `CanonicalScena` |
| S7 | Live executor consumes raw dict, bypasses pipeline | `rt/scena_executor.py::_normalize_scena:503–626` (`steps`→nodes; empty steps fabricate default node); `rt/scena_persona_builder.py::ScenaBuilder` from `chord.ir.types.ScenaIR` directly | Pipeline artifacts (CanonicalScena/ExecutablePlan) not what the live executor consumes; two bypass paths around ast→validated→expanded→canonical |
| S8 | Authored ordering destroyed at validation | `scena/validation/utils.py:94–101` (sort by name); `validated.py:308–413` (order/rank dropped); `canonicalisation/ordering.py` (X.5.3.9) claims positional precedence | Canonical index derives from alphabet position, not authored intent — deterministic but semantically lossy vs ADR-0076 stable-ordering intent (`docs/adr/0076:95`) |
| S9 | Six stage state machines + 1 out-of-scope | runtime survey §A.1; `cognition/runtime_orchestration/rol_execution_graph.py` (uuid4 ids) | Seven execution graphs where the contract expects one; out-of-scope graph violates determinism-id posture |
| S10 | Authoritative doc drift vs code | `docs/design/scena-execution/SCENA-EXECUTION-PIPELINE-ANALYSIS.md:668,94–99,637–654` vs `scena/canonical.py` (no entry_stage) and `rt/runtime_classes.py:403–450` | Doc's CanonicalScena/ExecutableStage/ExecutablePlan sketches don't match code |

### Action forks

| # | Fork | Evidence | What differs |
|---|---|---|---|
| A1 | Invocation-kind vocabulary triple fork | `chord/ir/types.py:696–708` (legacy 5 kinds) vs `chord/pipeline_v2/semantic_enforcement.py:200` ({tool,memory}) vs `semantic_projection.py:43` ({tool,memory,provider}) | Same concept, three closed sets; `provider` membership undecided |
| A2 | Transition-kind drift — three renames of one concept | authored {goto,when,on_error,default} (`scena/ast.py:70–89`; `spec/chord.ebnf:513–516`) → canonical mapping exists but unapplied (`scena/canonicalisation/passes/transition_normalisation.py:34–39` vs `canonical.py:447–518`) → runtime PredicateIR {always,conditional,error,never}, goto→always (`rt/executable_plan.py:21–34,130–143`); v2 field rename target_stage vs target_stage_id (`chord/ir/types.py:712–717` vs `pipeline_v2/types.py`) | Vocabularies "always"/"never" exist only runtime-side; "when"→"conditional"; canonical mapping dead code; "never" unreachable |
| A3 | Transition legality checks the wrong axis | `scena/validation/passes/transition_validation.py:21` — `_ALLOWED_TRANSITION_KINDS` = stage categories, omits `provider` | provider→X transitions flagged `SCENA_TRANSITION_ILLEGAL` despite provider being a valid stage category — live validation defect |
| A4 | Planner/executor split is v2-only; recovery forked | `rt/invocation_planner_v2.py:40–116` vs v1 inline stage execution; `StageResult.handled_error` (`runtime_classes.py:567–576`) vs `RecoveryPlanV2`/`CanonicalErrorEnvelopeV2` (`recovery_v2.py:8–13`; `errors_v2.py:46–71`) | v1 actions execute inline with ternary results; v2 precomputes batches/attestations with typed recovery classes |
| A5 | State-advance duality | mutable `RuntimeState` (`rt/runtime_classes.py:465–486`) vs pure digest-chain `StateTransitionEngineV2` (`rt/state_transition_v2.py:37–68`) | Two invariants of the same concept: mutable accumulator vs canonical hash-chained replay-first |
| A6 | "Evaluator" name collision | `exe/evaluators/contract.py:22–54,256–268` (X.8.2 registry-admission) vs `exe/runtime_evaluator_invocation.py:1–61` (runs them mid-scena) | Action dispatch must not consume `execution/evaluators/` — admission pipeline, not action path |
| A7 | Raising loses anchor provenance | `chord/ir/raising.py:442–465` always emits explicit kind prefix | implicit-vs-explicit kind distinction irrecoverable — raise ≠ source fidelity |
| A8 | `AsBlock` grammar-only | `spec/chord.ebnf:490–493` defines AsBlock stage item; no IR type (absence verified in `chord/ir/types.py`, X-6) | Parse succeeds, lowering semantics undefined |
| A9 | Parallel qualifier dual-parse workaround | `chord/ir/builder.py:1519–1524` (workaround comment) | Two locations could disagree on parallel semantics |

### Tool-invocation forks

| # | Fork | Evidence | What differs |
|---|---|---|---|
| T1 | Four provider-invocation paths | `rt/provider_adapter.py` (MCP branch `:145–168`) vs `exe/provider/runtime.py` (X.4.6.5) vs `ProviderInvokerV2` (`rt/invocation_executor_v2.py:54–208`) vs `ProviderInvocationEngine` (`rt/scena_invocation.py:59–310`) | Different result models (ToolInvocationResult vs ProviderResponse vs report records) |
| T2 | Three fallback policies | `RecoveryEngineV2` (`recovery_v2.py:19–82`) vs `ProviderInvocationEngine` fallback (`scena_invocation.py:400–427`) vs `ProviderContext.fallback_to_next_provider` (`rt/context.py:275–287`) | One recovery concept, three policy homes |
| T3 | MCP branching duplicated | `rt/mcp/` `MCPToolProviderV1:13–97` vs adapter branch (`provider_adapter.py:145–168`) | MCP wrapping exists twice |
| T4 | Tool-policy split across three layers | `ScenaCapabilityContract` (`scena/registry.py:92`, scena-level) vs `StagePolicy`/`ToolPolicy` (`rt/executable_plan.py:69–105`, plan-level) vs node-descriptor retry/fallback dicts (`rt/scena_executor.py:780–786`; `scena_invocation.py`) | Three enforcement homes for one concern |
| T5 | Capability binding unwired | `scena/execution_envelope.build_scena_execution_envelope` zero non-test callers (`execution_envelope.py:298–308`) vs executor calls `RuntimeRegistryHub.evaluate_scena_execution_envelope` (`exe/hub.py:727–784`) | The scena-side capability envelope is dormant; a generic evaluator pipeline runs instead |
| T6 | Tool tables separate despite declared single registry authority | `rt/intrinsic_tools.py:20–33` vs `rt/provider_backed_tools.py:13–43`; authority re-export `:46–51` (`ProviderRegistryEntry = ProviderRegistryRecordV1`, R-E merge M-R3) | Two tool surfaces, one declared authority |
| T7 | Tool payload vs provider binding in different subsystems | expansion covers providers/memory/safety but not stages/invocations (`chord/expansion/engine.py:385–466`, `_applicable_categories:101–107`); `dsl_name` dual-naming J.3 (`chord/ir/builder.py:92–112`) | Provider binding material never meets stage/invocation semantics in the compiler |
| T8 | `call_kind` enum vs v2 route keys | `runtime_classes.py:496` {model,tool,workspace} vs `routing_v2.py:20–27` (PRIMARY/DEGRADED_ROUTE + capability/provider route keys) | Tool-addressing vocabularies don't align across v1/v2 |

### Orchestration forks

| # | Fork | Evidence | What differs |
|---|---|---|---|
| O1 | Four orchestration stacks | Chorus lowering topo runtime (`rt/orchestration/chorus_core.py:20–76`; `graph_runtime.py:9–32`) vs X.4.8 orchestrator pipeline (`exe/orchestrator/`) vs v2 implicit micro-batch DAG vs distributed route plans (`rt/distributed_routing.py:5–58` + `distributed_scheduler.py:29–38`) | Disjoint types, four orchestration semantics |
| O2 | CEIT-2.7.1 split-brain | two `DistributedPlanner` classes (`rt/distributed_planner.py:55–175` vs `chorais/routing/distributed_planner.py:28–55`) + two `distributed_scheduler.py` modules | Same name, same ticket origin, different inputs/outputs across the rt/ ↔ routing/ package boundary |
| O3 | Three router generations coexist | chord executor routes via `chorais/routing` `DistributedRouter` (`rt/chord_executor.py:29–33,104–108`) vs v1 `transition_router.py:36–290` vs v2 `routing_v2.py:41–190` | Three routing semantics for one runtime |
| O4 | Route-outcome vocabularies disjoint | `routing_v2.py:22` (PRIMARY/DEGRADED_ROUTE) vs `EdgeType` primary/fallback/delegation/cache_hit/governance_check (`rt/distributed_routing.py:36–43`) | Degraded-route semantics exist only in v2; fallback only in distributed |
| O5 | Clock postures per-stack | `SystemClock` wall-clock (`exe/orchestrator/clock.py:17–22`) vs `RuntimeClock` logical tick (`rt/runtime_classes.py:180–190`) vs CDC CI-2 normative (`governance/concurrency/concurrency-determinism-contract.md:41–50` — wall-clock only in `timestamp_started`, never hashed) | Logical/wall split is per-stack, not centralized |
| O6 | sutarti forks scena semantics entirely | `sutarti/scena/` parallel framework (node family `nodes.py`, `ScenaTransitionEngine`, `ScenaFlowController`, `ScenaGraphBuilder`, own `ScenaRegistry`) + `sutarti/scena_ir/` duplicate invocation/envelope rules; wired via `exe/sutarti_bridge.py` (`rt/execution_engine.py:40–83`) | Complete parallel stage/transition/orchestration semantics inside the live runtime |
| O7 | Ensemble is a consumer, not a fork (note) | `ensemble/scena_library/` loader/schema (X.10.3) | Parameterises scena artefacts; does not redefine semantics |

### Cross-cutting forks

| # | Fork | Evidence | What differs |
|---|---|---|---|
| X1 | v2 shadow types are lossy | `StageIRv2` drops ~20 fields, `InvocationIRv2` drops dsl_name/seq/logical_tick (`chord/pipeline_v2/types.py:57–79` vs `chord/ir/types.py:696–794`); ADR-0078 status Proposed | pipeline_v2 non-authoritative (AF-7) and lossy; must not be treated as a contract |
| X2 | Emitter never emits stages | `chord/emitter/common.py:186–215` | Stage round-trip via emitter impossible; `raising.py` is the real raise path |
| X3 | Phantom expander surface | `chord/expander.py` `defaults.py:27–48` — `DEFAULT_SCENA.input` not in grammar | Expander models a surface the EBNF doesn't define |
| X4 | Merge capabilities split/shallow | `chord/pipeline_v2/scena_merge.py` empty (0 lines) vs legacy `chord/lowering/scena_merge.py` sole path, shallow extends `:201` (`copy.copy`), re-key `:207` | v2 has no merge; legacy merge is semantically shallow (S3 seam) |
| X5 | `ExecutionPlan` name collision | `scena/compiled.ExecutionPlan` vs `chorais/routing/route_execution_plan.py` + `distributed_router.py` `ExecutionPlan` | Unrelated semantics share a name across packages |
| X6 | Ordering-authority claim vs behavior | `scena/canonicalisation/ordering.py` (X.5.3.9) claims index preserves positional precedence; its input was already name-sorted (pairs with S8) | Documented invariant not actually delivered |

---

## 4. Unification synthesis — candidate contract architecture

Candidate single-contract layering (each layer consumes the one above; no per-surface forks):

1. **Language/IR anchor — `chord/ir/types.py`**: `StageIR` (:758), `InvocationIR` (:696), `TransitionIR` (:712), `DependencyEdgeIR` (:734), `ConcurrencyDeterminismIR` (:748) as the canonical semantic model (per AF-1 `docs/design/ir/state-of-the-union.md`; pipeline_v2 already consumes legacy ScenaIR as input — `pipeline_v2/pipeline.py:9`). One closed invocation-kind vocabulary (resolve A1); one transition vocabulary with an explicit authored-kind mapping applied once (resolve A2); raise/emit fidelity via a shared round-trip contract (`docs/design/ir/round-trip-seams.md` S1–S8; `round-trip-contract-draft.md` field-survival matrix) instead of per-path rules (resolve A7/X2).
2. **Scena canonical anchor — `CanonicalScena`/`CanonicalStage`/`CanonicalTransition` (`scena/canonical.py:304–360`)**: the declared convergence point (`SCENA-EXECUTION-PIPELINE-ANALYSIS.md:657–683`) and the only pipeline artifact the runtime bridge consumes (`rt/executable_plan.py:7`). Fold in: the transition-type mapping (from `transition_normalisation.py:34–39`), an entry_stage field (S10 doc expectation), one ExpandedScena model (S5), authored-order re-threading (S8).
3. **Executable contract — hydration types as the shared stage contract**: `RuntimeStage`/`RuntimeTransition`/`RuntimeScena` (`rt/hydration.py:388–473`) consumed by both loops; `InvocationPlanEntryV2` + digest-chained state snapshots as the action records (ADR-0074 authority); v1 `StageResult`/`RuntimeState` become adapters. Implement or retire `scena/compiled.ExecutionPlan` (S6); rename routing `ExecutionPlan` (X5). Fork cost concentrates in the three dispatchers (`stage_executor`, `scena_executor`, `node_executor`) and four provider paths (T1).
4. **Tool-invocation contract — `DefaultToolInvoker` + `tool_governance` as the authoritative hot path** (`rt/entrypoint.py:5–21`): route `ProviderInvokerV2` and `ProviderInvocationEngine` through it; one fallback policy (`RecoveryEngineV2`, resolve T2); MCP in `rt/mcp/` only (T3); wire the capability envelope (`T5`); align `call_kind` with route keys (T8).
5. **Orchestration contract — single `RoutePlan` vocabulary** (`rt/distributed_routing.py` primitives) with v2 outcomes mapped onto `EdgeType` (O4); merge the CEIT-2.7.1 split (O2); Chorus lowering and the X.4.8 pipeline retained as distinct layers but both emitting the unified stage contract.
6. **sutarti boundary** (O6): converge node/transition vocabularies onto the canonical set at the `sutarti_bridge` boundary — or declare a separate distributed dialect by recorded authority.

## 5. Authority-gating decisions surfaced (for tech lead; nothing silently assumed)

| # | Decision | Why it gates the contract | Survey recommendation (non-binding) |
|---|---|---|---|
| G1 | **Runtime authority: ADR-0074 (v2 canonical) vs X.11 wiring blueprint (v1 hot path)** | S2 — the two authoritative documents disagree; the contract cannot name an execution spine while they conflict | Follow ADR-0074 (v2 spine) + hydration types as the shared stage contract; update the blueprint via its own approval-gated process |
| G2 | ADR-0078 ratification posture | X1 — pipeline_v2 is lossy and non-authoritative until ratified; contract work must not bless field-dropping | Prepare ratification material only; keep `chord/ir/types.py` canonical |
| G3 | `provider` invocation-kind membership | A1 — closed-set boundary decides whether provider binding is in-band or out-of-band | Decide explicitly; either add to the closed set or record binding as expansion-surface material |
| G4 | Grammar-pin implications (AsBlock A8, phantom input X3, raising fidelity A7) | Any fix touches reserved words/grammar pins → separate authority events + HITL-3 sentinel re-baseline; xm8 freeze in force | WU-1 takes **no grammar action**; record as future authority events |
| G5 | sutarti convergence or dialect declaration | O6 — the bridge boundary is the fork point | Decide at contract-design time; convergence at the bridge recommended |
| G6 | Dead-surface dispositions (S5/S6/X5, T5 wiring) | Retire/repair choices shape the contract's artifact set | Record dispositions in the contract ADR material rather than ad-hoc deletion |

## 6. Constraints honored & observability

- Read-only work unit: no source, grammar, spec, docs/, ADR, or protected-area writes; generated parser excluded; suite untouched (suite-green clause: nothing exercised, nothing broken; failures: none observed).
- Grammar pins verified in sync (spec↔g4 sha `c7645798…67029a`); G2/G3 persona pins untouched; HITL-3 five-fixture sentinel untouched.
- ADR-0058/0074/0075/0076/0077/0078 + governance contracts consumed as authoritative context (§2, §5 locators).

## 7. Status & next

**WU-1: COMPLETE** (2026-10-15). Output: this record. Follow-on: **WU-2 — semantic-contract design draft + ADR material preparation** (approval-gated ADR writes; never silently ratified), gated on authority answers to G1–G6.