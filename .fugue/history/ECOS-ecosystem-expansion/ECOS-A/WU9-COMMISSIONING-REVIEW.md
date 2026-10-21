# WU-9 Commissioning Review — Orchestration Family (ECOS-A)

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification |
| DECOR anchor | DECOR-ECOS.1 |
| Work unit | WU-9 Commissioning Review (Orchestration Family) — **planning checkpoint, not implementation** |
| Type | Bounded estate recon + obligation inventory + scope options for authority; **no code changes, no commissioning, no retirement** |
| Authority basis | AD-24 (planning-checkpoint requirement) · AD-33 (WU-9 reserved pending retirement outcome) · L6/L9 rulings (live-half and monolith transferred to WU-9) · AR-9 · RET-1 closure directive (session-log fourteenth checkpoint, 2026-10-16: "WU-9 ELIGIBLE FOR COMMISSIONING REVIEW") |
| Obligation sources | ADR-0094 Decision §2 (OrchestratorPhase), §6 (three named concerns; one RoutePlan vocabulary; R11 merge), §8 (determinism posture) · WU-2 contract §6.1–§6.2 (normative annex) · WU-2 §3.3 (A6) · WU-4 spec §3 register · E6G6 checkpoint F-19/L6/L8/L9 · RET-1 findings |
| Status | **COMPLETE** — WU-9 is **NOT commissioned**; scope options and open questions presented for authority |

---

## 1. Executive Summary

The orchestration family is the final remaining ECOS-A implementation family. This review re-connoitred the estate post-RET-1 and establishes:

1. **Retirement already collapsed part of the ratified O-cluster**: the v2 micro-batch DAG stack (O1), the third router generation (O3), and the v2 route-outcome vocabulary (O4) no longer exist. The remaining obligations are smaller than the WU-8 planning checkpoint assumed.
2. **The X.4.8 orchestrator pipeline is production-dormant**: zero production consumers outside its own packages and one lazy-export map; test-executed by 15 suites. This materially reframes O1's boundary-emission duty and must be surfaced to authority (Q8).
3. **The R11 split-brain is larger than the planners**: two `DistributedPlanner` classes (731 diff lines apart), two `distributed_scheduler.py` modules (618 diff lines apart), **and two `RoutePlan` vocabularies** across the `runtime/` ↔ `routing/` boundary. All live, all distributed-adjacent (SC5 caution).
4. **The L9 monolith is load-bearing, not vestigial**: 27,253 lines, not XM8-pinned, reached through four resolution paths including a catch-all fallback on `chorais.runtime` itself. The surface migration it represents is **partially complete** — identity-profile surfaces have a sole migrated home; principal/security-class and chorus* machinery remain monolith-resident.
5. **S4 is a ratified ADR-0094 obligation** ("pipeline phases are `OrchestratorPhase`, not stage kinds") that has never been enacted, and the word "orchestrator" now names four unrelated classes across the tree.

Three scope options are offered (§7). The recommendation is **Option 1 (O-cluster contract consumption + bounded naming ownership)** with the R11 planner/scheduler merge either explicitly phase-gated inside WU-9 or sequenced as a separate WU-10 (authority choice, Q1).

---

## 2. Estate Recon — Facts Established This Session

All facts verified by fresh census (grep/import-graph sweeps, `wc`/`diff` sizing, XM8 manifest cross-check) on 2026-10-16, post-RET-1.

### F1 — L9 monolith (`chorais/runtime/orchestration_surface_compatibility.py`)

| Property | Value |
|---|---|
| Size | **27,253 lines** — single largest module in the tree |
| XM8 pin | **NOT pinned** (absent from `lockdown_manifest.json`) |
| Content | All Chorus*/Persona*/Cluster* canonical + validation + semantics machinery; `OrchestrationMetadata`/`OrchestrationContext`/runtime classes (L687–993); principal/security-class authority surfaces: `PrincipalResolution` (L14157), `CapabilityAuthorityCanonical` (L14767), `_check_authority_required` (L14910), `SecurityClassSemantics` (L24098) |
| Resolution paths (4) | ① `runtime/__init__.py` L27–33 — **catch-all `__getattr__`**: any unknown `chorais.runtime` attribute resolves through the monolith ("Lazy compatibility fallback for legacy orchestration runtime symbols"); ② `runtime/orchestration/__init__.py` L460–470 legacy fallback ("Transitional fallback while symbols are migrated out of orchestration.legacy_surface"); ③ three thin shims — `chorus_metadata.py` (38 ln), `chorus_observability.py` (26 ln), `chorus_policy.py` (35 ln) — pure `__getattr__` re-exports of monolith symbols; ④ direct test imports (x55c23: `_check_authority_required`/`_check_capabilities_required`; x55c25: `SecurityClass*` family) |
| Migration state | **Partially complete.** Identity-* profile surfaces (enums + profiles + validators: `AuditabilityLevel`, `EthicalPosture`, `IdentityKind`, etc.) have a **sole migrated home** in `orchestration/identity_governance.py` (4,297 ln, pinned; monolith holds no duplicates — verified). Chorus* surfaces and the principal/security-class family remain **monolith-resident**; the security-class family is not even in the package's `__all__`/`_EXPORTS` map |
| Package real content (all 10 pinned) | `chorus_core.py` 593 (imports monolith models at build time — L103–106, L284–294), `identity_governance.py` 4,297, `persona.py` 253, `cluster.py` 217, `common.py` 103, `graph_runtime.py` 111 (clean deterministic topo-sort + graph validation + execution-trace builder; carries "Backward-compatible aliases for monolith naming style" at L96–100), 3 shims |

**Hazard shape (L9/F-19):** the name says "compatibility" for live, load-bearing infrastructure; ownership is split across a monolith, a façade package, hidden fallbacks, and a catch-all on `chorais.runtime` itself. This is an E8-class naming hazard and an ownership hazard — **not** a v2 remnant and **not** a retirement candidate (E6G6 F-19).

### F2 — X.4.8 orchestrator pipeline (O1 stack 2 / S4 surface)

| Property | Value |
|---|---|
| Estate | `chorais/orchestrator/` — `models.py` 579 + `__init__.py` 35 (both pinned, manifest L112–113); `chorais/execution/orchestrator/` — `runtime.py` 1,471, `stage_coordinator.py` 502, `finalization_runtime.py` 271, `error_handler.py` 203, `clock.py` 35, `__init__.py` 17 (all six pinned, manifest L48–53). Total ≈ 3,113 lines |
| Production consumers | **Zero** outside `chorais/execution/__init__.py` lazy-export map (L29–32: `ScenaOrchestratorRuntime`, `OrchestratorStageCoordinator`, `OrchestratorErrorHandler`, `OrchestratorFinalizationRuntime`). The executed path (`chord_executor`, `scena_executor`, `execution_engine`, `runtime_loop`) contains **zero** orchestrator references (verified by direct grep) |
| Test execution | **15 suites**: x480/x481/x482/x483/x484/x485/x486/x48a/x48b/x48f + x839 + x882/x884 + `tests/full_pipeline/harness.py` + `test_multi_turn_memory_persona_x492.py` (harness/suite import `OrchestratorSignal`) |
| S4 vocabulary | `CanonicalOrchestratorStageType` = `{ingress, safety, governor, provider, memory, persona, cluster, finalize}` (`models.py` L17–26); `OrchestratorStageType = str` alias validated by `_ALLOWED_STAGE_TYPES` (L42–53); `OrchestratorErrorType` = same 8 + `unknown`. WU-1 S4: "8 fixed lifecycle stage types with own result/error types, unrelated to either loop" |
| Naming collisions | `ScenaOrchestratorRuntime` (X.4.8) vs `ReplayOrchestrator` (`runtime/replay_harness.py:161`) vs `NightlyJobOrchestrator` (`governance/nightly_jobs.py:76`) vs `GovernanceSubstrateOrchestrator` (`governance/integration_bridges.py:535`) — four unrelated classes share the word |

### F3 — R11 split-brain, live half (O2) — three duplicated pairs

| Pair | `runtime/` side | `routing/` side | Divergence |
|---|---|---|---|
| Planner | `runtime/distributed_planner.py` (382 ln) — imports `rt/distributed_routing` primitives (`RouteNode/RouteEdge/RouteGraph/RoutePlan/RoutePlanStep`), `time`/`timedelta` | `routing/distributed_planner.py` (393 ln) — schema-validation integration | **731 diff lines** — same ticket origin (CEIT-2.7.1), fully diverged implementations |
| Scheduler | `runtime/distributed_scheduler.py` (11,343 B) | `routing/distributed_scheduler.py` (11,190 B) | **618 diff lines** |
| RoutePlan vocabulary | `runtime/distributed_routing.py` primitives + `EdgeType {primary, fallback, delegation, cache_hit, governance_check}` (L36–42) + `RouteDecisionReason` + `RoutingStatus` | `routing/route_planner.py` `RoutePlan`/`RoutePlanBuilder`/`build_route_plan` — consumed by **9 routing modules** (`distributed_router`, `persona_routing`, `cluster_routing`, `route_scorer`, `route_governance`, `route_execution_plan`, `route_provenance`, `scena_routing`, `route_registry_bridge`) + `routing/__init__` + `cli/profiling` | two distinct `RoutePlan` classes |

**Consumer census (all live):** `routing/distributed_planner` ← `distributed/endpoints/execution.py` (L48,153), `distributed/endpoints/routing.py` (L41,104,185), `web/api/routing_endpoints.py` (L16–17,208); `runtime/distributed_planner` ← `runtime/distributed_routing_endpoints.py` (L25–26,166). Schedulers similarly split; x27 suites on both sides (`test_routing_schema_integration_x27` routing side; `test_routing_planner_x27`, `test_routing_scheduler_x27` runtime side).

**Ratified disposition (ADR-0094 Decision §6 / WU-2 §6.1 R11):** one planner + one scheduler; `routing/` owns chord-side planning *inputs*, `rt/` owns execution; duplicate modules converge.

### F4 — O5 clock surfaces (surviving stacks)

| Surface | Posture | Pin |
|---|---|---|
| `runtime_classes.RuntimeClock` (L179–190) | logical tick (`logical_time: int`, `tick()`) | pinned |
| `execution/orchestrator/clock.py` `SystemClock`/`FixedClock` | wall-clock ("used in production runtime flows" per docstring — **stale claim**: the pipeline itself is production-dormant) / fixed (tests, replay) | pinned |
| `orchestrator/models.py` `OrchestratorSignal.timestamp` / `OrchestratorError.timestamp` | default `datetime.now(timezone.utc)` (L135, L214) — wall-clock defaults inside pinned models | pinned |
| `execution/governor/orchestration_runtime.py` (L50) | wall timestamps written to **metadata only** (not hashes/ordering/identity) | pinned |

**Ratified rule (ADR-0094 Decision §8):** logical tick is the only hashed time (CDC CI-2); wall-clock only in `timestamp_started`-class serialization.

### F5 — A6 surfaces

`execution/evaluators/` (X.8.2 registry-admission pipeline, incl. `contract.py`) vs `execution/runtime_evaluator_invocation.py` (~1,530+ ln — consumes evaluators *inside* stage execution; `RuntimeEvaluatorInvocation*` + `RuntimePosture` exported via `execution/__init__` L153–156). Both live. WU-2 §3.3 records the boundary (admission ≠ dispatch); disposition is naming/docs.

### F6 — XM8 pin census (family)

**19 pinned files**: 10 × `runtime/orchestration/*` · `execution/governor/orchestration_runtime.py` · 6 × `execution/orchestrator/*` · 2 × `chorais/orchestrator/*`. The monolith is **not** pinned. Drift ledger frozen at 61 (expected-freeze-event; programme-close owns reconciliation; §C5 discipline unchanged). Any WU-9 edit inside the pinned estate → E3 drift entries, recorded never refrozen.

### F7 — Retirement already collapsed (E6G6 §8 anticipated "essentially unchanged scope"; obligations in fact shrank)

| Fork | Pre-RET-1 shape | Post-RET-1 shape |
|---|---|---|
| O1 (four orchestration stacks) | Chorus topo + X.4.8 orchestrator + **v2 micro-batch DAG** + distributed route plans | **3 stacks** (v2 DAG retired with Wave 3); survivors remain disjoint types |
| O3 (three router generations) | `DistributedRouter` vs v1 `transition_router` vs v2 `routing_v2` | **2 generations**; v1 `transition_router` = executed StageNavigation authority (AO-3); concerns named in ADR-0094 §6 |
| O4 (route-outcome vocabularies) | v2 `PRIMARY/DEGRADED_ROUTE` vs `EdgeType` | **v2 vocabulary no longer exists** (`routing_v2` retired); `EdgeType` is the surviving vocabulary; remaining work folds into R11 RoutePlan unification + a record |

---

## 3. Obligation Inventory (post-RET-1)

| # | Obligation | Authority source | State | Candidate vehicle |
|---|---|---|---|---|
| 1 | **O1 boundary-emission duty** — X.4.8 orchestrator + Chorus lowering emit/consume the unified stage contract at their boundaries | ADR-0094 §6 / WU-2 §6.1 | Unverified; reframed by X.4.8 **production dormancy** (F2) — wiring a dormant pipeline to the contract would *activate* it; authority must decide wire-vs-record (Q8) | Record-only, or scoped wiring act |
| 2 | **O1 CapabilityRouting artefact re-binding** — contract's canonical-artefact row names `routing_v2`, retired in Wave 3; provider-route selection now lives in the executed path's provider-selection/route-plan surfaces | ADR-0094 §6; post-RET-1 reality | Stale artefact row; re-binding is a **record**, not an ADR edit (AD-4/AD-16 discipline) | Record-only |
| 3 | **O2/R11** — one planner, one scheduler, one RoutePlan vocabulary; routing/ owns inputs, rt/ owns execution | ADR-0094 §6 (R11) | **Fully open, live half**: 2 planners + 2 schedulers + 2 RoutePlan vocabularies; SC5-adjacent | W9-F phase or WU-10 |
| 4 | **O3** — router-generation concern separation | ADR-0094 §6 | Collapses to record (F7) | Record-only |
| 5 | **O4** — one route-outcome vocabulary | ADR-0094 §6 | Collapses into R11 + record (F7) | Record-only (+ R11) |
| 6 | **O5** — logical tick only hashed time; `SystemClock` confinement to serialization | ADR-0094 §8 / WU-2 §6.2 | Open as **evidence/enforcement pass** across the three surviving stacks; includes stale `SystemClock` docstring claim and wall-clock model defaults (F4) | W9-B |
| 7 | **S4** — orchestrator stage vocabulary → `OrchestratorPhase`, separate ownership | **ADR-0094 §2 (ratified)** / WU-4 §2.1 | Never enacted; touches pinned estate + 15 suites; plus a four-class "orchestrator" naming-collision family (F2) | W9-C |
| 8 | **A6** — action-vs-evaluator boundary naming/docs | WU-2 §3.3 | Open as naming/docs act | W9-E |
| 9 | **L9** — monolith naming/ownership hazard | L9 ruling → WU-9 | Open; bounded act possible (rename + ownership record); full 27k migration is its own future item | W9-D (bounded) |
| 10 | **E8 residue** — `runtime/drift_detection_framework.py` (v2-named-but-wired; consumers `runtime/__init__`, `runtime_cli`) | Debt register §E E8 | Open; E6/G6 checkpoint satisfied so the E6 vehicle no longer exists — routing needed | Q4 |
| 11 | **RET-1 follow-on: `cli/dependency_graph.py`** (`DependencyGraphBuilder`) | RET-1 findings | Zero production importers (CLI subcommand retired in RET-1); 14 test refs (registry-dependency 6, dark 3, golden 3, end-to-end 2) → **retirement candidate**, retirement-stream vehicle post-checkpoint | Q6 |
| 12 | **RET-1 follow-on: `ExecutionPlanBuilder` naming** | RET-1 findings | Retains pre-rename name (`routing/route_execution_plan.py`, 12 refs + `routing/__init__` re-export + 5 test refs) — completes the L2 rename; E8-class | Q5 |
| 13 | **L8** — helper dupes (`distributed_determinism_scoring:17`, `distributed_envelope_propagation:26`, `mcp/unified_error_mapping:27`) | L8 ruling | **Retain Pending** stands (SC5/E9); inherits into W9-F only if R11 opens those surfaces | L8 ruling |

---

## 4. Findings Requiring Authority Attention

| # | Finding | Why it matters |
|---|---|---|
| **FA** | X.4.8 orchestrator pipeline is **production-dormant** (zero consumers; 15 test suites; ~3,113 pinned lines) | O1's boundary-emission duty presumes a live pipeline. Wiring it = activation (the programme has consistently refused dormant-pipeline activation — v2 precedent); recording it = dormancy acknowledged. Same epistemic posture as pre-triage v2: "we cannot be sure of dormancy through tests alone" — any disposition act should carry the Q1 CLI-verification discipline (no CLI command references the pipeline; census is import-based and airtight) |
| **FB** | ADR-0094 Decision §1 still textually names the execution spine as `RuntimeLoopV2` (per ADR-0074) | Post-RET-1 the executed spine is `run_chord_source → DefaultRuntimeLoop` (AO-3); ADR-0074 is retained as historical design authority, not execution authority (E5 ruling). This is an ADR-text housekeeping nuance — **recorded here, not actionable in WU-9** (governance path owns ADR text; AD-4/AD-16 discipline) |
| **FC** | Contract artefact rows name retired surfaces (`routing_v2` for CapabilityRouting) | WU-2 §6.1 is the ADR's normative annex; the ratified text cannot be casually edited (E4/E5 governance path). WU-9's re-binding must be a **record** mapping the concern to its post-retirement executed-path surfaces |
| **FD** | The `runtime/__init__` catch-all fallback resolves **any** unknown `chorais.runtime` attribute through the monolith | Any L9 rename/migration must preserve attribute-resolution behaviour or retarget consumers; tests import monolith paths directly (x55c23/x55c25) and would silently change meaning if the fallback is disturbed without census |
| **FE** | Four unrelated classes share the name "orchestrator" (Scena, Replay, NightlyJob, GovernanceSubstrate) | Strengthens S4's "separate ownership" obligation; a naming-hygiene act should cover the family, not just the X.4.8 vocabulary |

---

## 5. Scope Options

### Option 1 — O-cluster contract consumption + bounded naming ownership *(recommended)*

| Phase | Scope | Blast radius |
|---|---|---|
| **W9-A Records** | O3 record; O4 collapse record; CapabilityRouting artefact re-binding record (FC); ADR-0094 §1 spine-naming nuance recorded (FB) | None — tranche-record material only |
| **W9-B O5 determinism evidence pass** | Verify logical-tick-only-hashed across the three surviving stacks (runtime, orchestrator, governor metadata); audit wall-clock defaults (`OrchestratorSignal/Error.timestamp`); reconcile stale `SystemClock` docstring; targeted conformance tests per ADR-0094 §Conformance-1 | Pinned edits only if a leak is found (E3 drift recorded); new tests |
| **W9-C S4 rename act** | Orchestrator stage-type vocabulary → `OrchestratorPhase` per ADR-0094 §2 (rename `CanonicalOrchestratorStageType`/`OrchestratorStageType` vocabulary and carrying field; class-name decision per Q2); separate-ownership record covering the four-class collision family (FE) | Pinned orchestrator estate (8 files) + 15 test suites; golden-impact pass for x48f deterministic replay |
| **W9-D L9 bounded ownership act** | Rename the monolith to a truthful non-"compatibility" name; update the four reference sites (runtime/__init__ fallback, orchestration/__init__ fallback, 3 shims — two of which are pinned); record the ownership split (identity_governance = sole home of migrated identity surfaces; principal/security-class + chorus* machinery = monolith-resident; migration incomplete). **Full 27k-line migration explicitly out of scope** — its own future item | Monolith + 5 reference sites; pinned edits → E3 recorded; test-import census before any path change (FD) |
| **W9-E A6 naming/docs act** | Boundary documentation (admission ≠ dispatch) per WU-2 §3.3 on both surfaces | Docs/docstrings only |

**Explicit non-scope:** R11 merge (SC5 — separately gated, Q1); monolith full migration; `DependencyGraphBuilder` retirement (Q6 vehicle); XM8; distributed substrate; mesh/sutarti; HITL-4; grammar; ADR text edits.

**Estimated shape:** 2 production-relevant code acts (W9-C, W9-D) + evidence pass + records; reviewable phases, each compile/test/reversible per the incremental-delivery discipline.

### Option 2 — Option 1 + R11 planner/scheduler convergence (adds phase W9-F)

Everything in Option 1, plus:

| Phase | Scope | Blast radius |
|---|---|---|
| **W9-F R11 merge** | One planner + one scheduler per the ratified disposition (routing/ owns chord-side planning inputs; rt/ owns execution); converge duplicate modules; unify the two `RoutePlan` vocabularies; opportunistic L8 consolidation where surfaces are already open | `distributed/endpoints/execution.py`, `distributed/endpoints/routing.py`, `runtime/distributed_routing_endpoints.py`, `web/api/routing_endpoints.py`, both x27 planner/scheduler suites + schema suite; SC5 caution: routing substrate is distributed-adjacent (mesh/sutarti/distributed-execution substrate untouched); CLI verification of endpoint surfaces per Q1 precedent; RET-1-style phase gates |

**Trade-off:** completes the full ratified O-cluster in one work unit, but concentrates the programme's only SC5-adjacent implementation inside a WU that also carries pinned-estate renames — larger review surface, longer gates.

### Option 3 — Ownership consolidation first (monolith migration as core) — *not recommended now*

Complete the surface migration: move principal/security-class + chorus* machinery into package modules, retire the monolith and all four fallback paths, retarget test imports.

- **Scale:** ~27k lines, hundreds of symbols, pinned consumers, catch-all fallback semantics (FD) — multi-WU by itself.
- **No obligation pressure:** the monolith is stable, not pinned, and blocks no ADR-0094 obligation that Option 1 needs.
- **Risk:** highest XM8-drift and behavioural-regression surface of any option; would delay every ratified O-cluster obligation behind it.
- **Disposition:** record as a follow-on candidate (post-WU-9/10 or programme-tail); the L9 name/ownership hazard is bounded-handled by W9-D in the interim.

---

## 6. Recommendation

**Option 1**, with R11 (obligation 3) placed by authority:

- **Preferred:** commission R11 as a separate, explicitly phase-gated work unit (WU-10) after WU-9 validation — cleanest SC5 boundary, keeps WU-9 demonstrably "orchestration-family contract consumption", and matches AD-3's per-item enactment discipline.
- **Acceptable:** include W9-F inside WU-9 as a separately gated final phase (RET-1 wave precedent) if authority prefers one commissioning act.

Rationale: AD-8 sets the emphasis on contract consumption, canonical surface alignment, and implementation delivery — Option 1 is exactly that, against a ratified obligation set that retirement has already shrunk (F7). The monolith migration (Option 3) is the largest-risk item with no obligation behind it; the R11 merge is the only substrate-adjacent item and deserves isolated gates.

---

## 7. Open Questions for Authority

| # | Question |
|---|---|
| **Q1** | Option selection (1 / 2 / 3); if Option 1 — does R11 ride as W9-F or wait for WU-10? |
| **Q2** | S4 rename shape: vocabulary + field rename to `OrchestratorPhase` is ratified; does the carrying class `OrchestratorStage` also rename, and do the four same-named orchestrator classes get disambiguated in the same act or later? |
| **Q3** | L9 act shape: rename + ownership record only (recommended), with full migration explicitly deferred to a named future item? |
| **Q4** | E8 residue routing: `drift_detection_framework` naming act into W9 (naming scope) or forward concern? |
| **Q5** | `ExecutionPlanBuilder` rename: fold into W9 naming acts or keep on the E8 route? |
| **Q6** | `DependencyGraphBuilder` (`cli/dependency_graph.py`): confirm retirement-candidate routing — the E6/G6 checkpoint is SATISFIED, so the vehicle is either a per-item authority micro-act or the programme-close stream |
| **Q7** | CapabilityRouting artefact re-binding: record-only (recommended) vs contract-material amendment (governance path) |
| **Q8** | X.4.8 pipeline dormancy: record-only inside W9 (recommended), or does authority want a separate wire/retain/retire dormancy disposition review? |

---

## 8. Risks & Constraints

| Risk | Mitigation |
|---|---|
| XM8 drift growth on the 19-file pinned orchestration family (W9-B/C/D all touch pinned files) | Expected-freeze-event posture; drift ledger frozen at 61; recorded, never refrozen; programme-close owns reconciliation |
| Catch-all fallback semantics (FD) | Import/consumer census before any monolith path change; attribute-resolution behaviour preserved or retargeted explicitly |
| Golden/suite impact on 15 orchestrator suites (incl. x48f deterministic replay) | Golden-impact assessment before W9-C; suite green at every phase gate |
| SC5 (distributed substrate) for R11 | Isolated phase gates; mesh/sutarti/distributed-execution substrate untouched; CLI verification of endpoint surfaces |
| SC1–SC8 generally | All stop conditions remain in force; default response to uncertainty: stop, record evidence, escalate |
| Retirement discipline | Any future retirement (e.g. Q6) uses AR-1 archive-move, never blind delete |

**Constraints honoured by this review:** no code/test/manifest/ADR changes; no commissioning; no retirement executed; no substrate/HITL-4/grammar touch; no refreeze; E-series non-absorption maintained.

---

## 9. Evidence Basis (method)

Fresh censuses run 2026-10-16, all reproducible: module sizing (`wc -l`) across the orchestration/orchestrator/planner estates; pairwise `diff` for the R11 duplicates; import-graph sweeps for every candidate surface (monolith consumers, orchestrator consumers incl. capital-O disambiguation sweep, planner/scheduler consumer lines, `DependencyGraphBuilder`/`ExecutionPlanBuilder`/`drift_detection_framework`/`route_planner` consumers); XM8 manifest cross-check (19 pinned family files; monolith absent); ADR-0094 / WU-2 contract / WU-4 spec / E6G6 checkpoint / WU-8 planning checkpoint text reconciliation.