# WU-10 — Planner & Scheduler Authority Assessment (ECOS-A)

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification |
| DECOR anchor | DECOR-ECOS.1 |
| Work unit | WU-10 — Planner & Scheduler Authority Assessment (R11 live-half classification) |
| Type | **Classification and decision-support work unit only** — no implementation, no convergence, no renames, no retirement, no code changes |
| Authority basis | AD-57 (WU-10 = remaining substantive implementation candidate, reserved) · WU-9 closure directive (ECOS-A READY FOR FINAL SCOPE REVIEW; WU-10 REMAINS A RESERVED CANDIDATE) · WU-10 commissioning directive (evidence first, classification second, disposition third; convergence must not be assumed as the outcome) |
| Obligation sources | ADR-0094 Decision §6 item 6 (one RoutePlan vocabulary; CEIT-2.7.1 planner/scheduler duplication merge, proposal R11) · ADR-0094 Dispositions (R11 Merge the split-brain planner/scheduler) · WU-2-SEMANTIC-CONTRACT-DRAFT.md §6.1 (normative annex: one planner implementation and one scheduler; routing owns chord-side planning inputs; rt owns execution; duplicate modules converge) |
| Deliverable mapping | D1 → §3 · D2 → §4 · D3 → §5 · D4 → §6 · D5 → §7 · D6 → §8 · AC7 → §9 · D7 → §10 · D8 → §11 · Success criterion → §12 |
| Status | **COMPLETE** — disposition-ready for authority; no implementation authorised or performed |

---

## 1. Executive Summary

The WU-10 commissioning directive required ECOS-A to determine, **without assuming the answer**, whether the remaining R11 estate represents duplicate authorities, overlapping authorities, complementary authorities, or independent architectural layers.

The evidence-first census establishes:

1. **The four similarly-named modules are not one split brain.** `runtime/distributed_planner.py` (P1) and `routing/distributed_planner.py` (P2) own **complementary, non-overlapping responsibilities** (concrete plan construction vs integration shell). `runtime/distributed_scheduler.py` (S1) and `routing/distributed_scheduler.py` (S2) share a concept (plan execution) but differ in mechanism, input shape, and consumer set. Neither scheduler's `schedule()` path is reachable in production.
2. **There are four `RoutePlan`-family artefacts, but only two participate in the executed path** — V1 `routing/route_planner.py::RoutePlan` (chord-side canonical planning artefact) and V4 `routing/route_execution_plan.py::RouteExecutionPlan` (RET-1 L2 rename product). Together they **are** the ratified "one RoutePlan vocabulary" in its executed form: planning artefact → execution plan → spine.
3. **P1/P2/S1/S2 sit entirely inside the dormant distributed endpoint estate**: zero shared consumers with the executed path, zero spine references, and zero production mounting (the sole production FastAPI factory mounts runtime/health/auth/stress/chaos routers only).
4. **No authority conflict is confirmed.** The only overlap risk is naming-driven (two classes named `DistributedPlanner`, two modules named `distributed_scheduler.py`), which is estate-scoped residue, not authority ambiguity.

**Headline dispositions (D7):** Planner family — **Retain with clarification**. Scheduler family — **Retain with clarification**. RoutePlan family — **Retain** (V1+V4 live; V2/V3 estate-scoped with any future act routed through E6/G6 under SC5/E9 gating). No converge, no rename, no retirement is recommended.

**Tranche-level answer (D8):** ECOS-A does **not** require a WU-10 implementation act before closure. R11 is discharged: the v2 half (`invocation_planner_v2`) was retired through RET-1 Wave 3; the live half is dispositioned by this classification. The ADR-0094 intent — routing owns chord-side planning inputs, the spine owns execution — is **already materially true** in the executed architecture.

**Success-criterion answer (§12):** *"We merely have multiple components that happen to be called planners and schedulers."*

---

## 2. Method & Evidence Basis

Method, per the commissioning directive (evidence first, classification second, disposition third):

1. **Full-file census** of the four R11 modules — responsibilities, inputs, outputs, consumers, authority ownership, execution-path position.
2. **Consumer census** — grep-based importer/consumer sweeps across production and test trees.
3. **Call-graph and mounting analysis** — traced the sole production FastAPI factory (`web/app.py::create_app`) and its mounted routers; verified zero spine references (`runtime_loop.py`, `stage_executor.py`, `scena_executor.py` clean).
4. **Live-chain trace** — CLI entry points through `ChordRunner` to `DistributedRouter` → `build_route_plan` → `RouteExecutionPlan` → spine.
5. **Vocabulary census** — all `RoutePlan`-named artefacts in the tree, with semantic ownership and consumer boundaries.
6. **XM8 cross-check** — none of the four modules is pinned in `lockdown_manifest.json`; the ledger remains at 77 with zero WU-10 impact.
7. **Contract reading** — ADR-0094 Decision §6 item 6, Dispositions (R11), and the normative annex WU-2 §6.1.

**Not done (by commission):** no code changes, no refactors, no renames, no merges, no retirement, no distributed-substrate or mesh/sutarti changes, no XM8 work, no programme-close activity.

**Evidence limit:** this is a static-analysis assessment. Conclusions about production dormancy rest on mounting analysis of the sole production FastAPI factory plus zero production mount calls for the endpoint routers (§13 records this limit explicitly).

---

## 3. D1 — Planner Authority Census (AC1)

### P1 — `chorais/runtime/distributed_planner.py` (382 lines)

| Property | Value |
|---|---|
| Responsibility owned (AC1) | **Concrete multi-hop plan construction** against the runtime routing vocabulary (`chorais.runtime.distributed_routing`): scores `RouteNode` lists, applies RBAC role hierarchy (admin2 · operator1 · viewer0), builds primary/fallback `RoutePlanStep` chains (`EdgeType.PRIMARY` / `EdgeType.FALLBACK`), assembles runtime `RoutePlan` (wall-clock `created_at` / `expires_at`) |
| Stub behaviour | Stub operations return `(None, events)` |
| Sole production consumer | `runtime/distributed_routing_endpoints.py::create_plan` |
| Consumer behaviour | `create_plan` **hard-codes `available_nodes=[]`** → governance always returns GOVERNANCE_DENIED → plan is `(None)` → HTTP 400. Even the sole consumer path cannot produce a plan |
| Mounting | `register_routing_endpoints` has **zero callers** — never mounted in production |
| Execution-path position | None — endpoint estate only; not referenced by `runtime_loop.py`, `stage_executor.py`, or `scena_executor.py` |
| Tests | `tests/unit/runtime/test_routing_planner_x27.py` |
| XM8 pin | Not pinned |

### P2 — `chorais/routing/distributed_planner.py` (393 lines)

| Property | Value |
|---|---|
| Responsibility owned (AC1) | **Integration shell** for the distributed schema: `PlanningRequest` / `PlanningResult` envelope; delegates to injected graph / scorer / governance / provenance; schema-validates via `chorais.distributed.schema.validator` (degrade-open) |
| Material behaviour | **Never assigns `result.plan` — always `None`** |
| Consumers | `distributed/endpoints/execution.py` (unmounted; graph-less → "Graph not available" → always takes the `executed_without_routing` branch; the `scheduler.schedule` call is unreachable) · `distributed/endpoints/routing.py` (unmounted; calls `planner.plan_route(...)` at L186 and `planner.get_available_nodes()` at L106 — **methods that exist nowhere in the repository** → `AttributeError` caught → error responses) · `web/api/routing_endpoints.py` (never mounted, never tested) |
| Execution-path position | None — unmounted endpoint estate only |
| Tests | `tests/unit/distributed/schema/test_routing_schema_integration_x27.py` |
| XM8 pin | Not pinned |

**AC1 determination:** P1 owns concrete plan construction (dormant, unmounted, and unable to emit a plan through its sole consumer); P2 owns request/response integration (dormant, unmounted, structurally incapable of returning a plan). The two are **complementary in kind** — constructor vs orchestrator shell — and share no consumer.

---

## 4. D2 — Scheduler Authority Census (AC2)

### S1 — `chorais/runtime/distributed_scheduler.py` (333 lines)

| Property | Value |
|---|---|
| Responsibility owned (AC2) | **Sequential hop-chain executor** for the runtime `RoutePlan` shape (`primary_steps` / `fallback_steps` / `has_fallback()`); `ExecutionPhase` state machine; exponential backoff |
| Material behaviour | `_execute_step` is **simulated** (`asyncio.sleep(0.01)`, always success) — no real execution occurs |
| Consumer | `runtime/distributed_routing_endpoints.py::execute_plan` — the `scheduler.schedule(plan)` call is **commented out** ("Would need full RoutePlan object") and the endpoint **fabricates a success `ExecutionResult`** |
| Reachability | `schedule()` is **not reachable in production** |
| Tests | `tests/unit/runtime/test_routing_scheduler_x27.py` |
| XM8 pin | Not pinned |

### S2 — `chorais/routing/distributed_scheduler.py` (336 lines)

| Property | Value |
|---|---|
| Responsibility owned (AC2) | **Concurrent node executor** (semaphore, `max_concurrent=5`, retries 3, degraded threshold 0.5) for the plan shape `{route_id, nodes, fallback_plan}` |
| Material behaviour | The expected plan shape **matches no `RoutePlan` class in the repository** (`fallback_plan` exists only as a Dict field in the `distributed/endpoints/contracts.py` wire contract); no injected handler → returns SUCCESS "for testing" |
| Consumer | Only `get_execution_status()` is used, by `web/api/routing_endpoints.py` — which is **never mounted**, and whose own `execute_plan` is a stub |
| Reachability | `schedule()` is **not reachable in production** |
| Tests | `tests/unit/distributed/schema/test_routing_schema_integration_x27.py` |
| XM8 pin | Not pinned |

**AC2 determination:** S1 and S2 share the concept "execute a routing plan" but differ in mechanism (sequential hops vs concurrent nodes), input shape (runtime `RoutePlan` vs wire-shape dict that matches nothing), and consumer set (disjoint). Neither is reachable in production; neither performs real execution.

---

## 5. D3 — RoutePlan Authority Census (AC3)

Four `RoutePlan`-family artefacts exist in the tree:

| ID | Artefact | Semantic authority owned (AC3) | Execution position | Consumers | Status |
|---|---|---|---|---|---|
| V1 | `routing/route_planner.py` — `RoutePlan` + `RoutePlanBuilder` + `build_route_plan` | **Chord-side canonical planning artefact**: scena IR + persona IR + cluster state + registry state; frozen/slots; `canonical_hash`; validation invariants | **Live** — the executed chord planning authority | 9 routing-package consumers + `routing/__init__` export | **ACTIVE** |
| V2 | `runtime/distributed_routing.py` — `RoutePlan` (+ `RoutePlanStep`, `RouteNode`/`RouteEdge`/`RouteGraph`; enums `NodeType`/`EdgeType`/`RouteDecisionReason`/`RoutingStatus`; `EdgeType` = PRIMARY/FALLBACK/DELEGATION/CACHE_HIT/GOVERNANCE_CHECK — the surviving `EdgeType` from the WU-9 O4 record, residual folded into R11/WU-10) | CEIT-2.7.1 multi-hop request-plan vocabulary; **self-contained family** — only P1 and S1 consume it | Dormant — endpoint estate only | P1, S1 only | Estate-scoped |
| V3 | `runtime/fastlane/routing.py` — `RoutePlanSnapshot` (CEIT-2.8.4.10 cache projection) | Fastlane cache projection of a route plan | Dormant — **zero production feed** (`put_route_plan` has no production callers) | x30 fastlane suites | Estate-scoped |
| V4 | `routing/route_execution_plan.py` — `RouteExecutionPlan` (RET-1 L2 rename product) | Executed-path execution plan produced from the V1 planning artefact | **Live** — consumed by `DistributedRouter` (`RoutingDecision.execution_plan`) | `DistributedRouter`; CLI chain | **ACTIVE** |

**Live chord-side chain (verified):** CLI `validate` (`main.py` L1285–1288) and `governance analyze` (L1438–1445) → `ChordRunner.run` → `_route_execution` (L96/98) → `DistributedRouter().route_execution(scena_ir, persona_ir, cluster_state, registry_state, partition_count=1)` → `build_route_plan` (V1) → scorer → governance → `build_execution_plan` → `RouteExecutionPlan` (V4) → `_execute_runtime` → `run_chord_source` spine + `_routing` metadata.

**AC3 determination:** the chord planning authority is the **routing family, singular** — V1 (plan) feeding V4 (execution plan). V2 and V3 are estate-scoped vocabularies with no executed-path role. The name collision between V1 and V2 is exactly that — a collision — with zero semantic overlap.

---

## 6. D4 — Responsibility Overlap Matrix (AC4)

Classification scale per commission: None / Partial / Substantial.

| Pair | Interface-shape overlap | Responsibility overlap (AC4) | Mechanism overlap | Basis |
|---|---|---|---|---|
| P1 (runtime) vs P2 (routing) | **High** (same class name `DistributedPlanner`; same singleton-name pattern; `plan_for_*` entry style; role hierarchy) | **PARTIAL** | Low | P1 constructs plans from node lists; P2 orchestrates injected dependencies and never produces a plan. Complementary kinds: constructor vs shell. Zero shared consumers |
| S1 (runtime) vs S2 (routing) | **Moderate** (same module name; both "execute a plan") | **SUBSTANTIAL at concept level** (both execute route plans) — **PARTIAL at mechanism level** | Low | Sequential hop-chain state machine vs concurrent node executor; disjoint input shapes; disjoint consumers; neither reachable in production |
| V1 (routing RoutePlan) vs V2 (runtime RoutePlan) | Name collision only | **NONE** | None | Chord-side canonical planning artefact vs CEIT-2.7.1 multi-hop request plan; self-contained consumer sets (V1 → V4/spine chain; V2 → P1/S1 only) |
| V1/V4 vs V3 | Name-family adjacency | **NONE** | None | V3 is a cache projection with no production feed |

**AC4 determination:** no pair constitutes duplicated authority. The strongest overlap (S1/S2) is conceptual and mechanism-divergent; the P1/P2 overlap is largely surface-shape and naming. V1/V2 overlap is nil beyond the shared name.

---

## 7. D5 — Authority Conflict Matrix (AC5)

Classification scale per commission: None / Potential / Confirmed.

| Pair | Authority conflict (AC5) | Basis |
|---|---|---|
| P1 vs P2 | **POTENTIAL** (naming-driven) | Two classes named `DistributedPlanner` invite maintainer confusion; but zero shared consumers, both dormant, nothing mounted — no actual authority competition exists today |
| S1 vs S2 | **POTENTIAL** (naming-driven) | Two modules named `distributed_scheduler.py` in sibling packages; same reasoning as above |
| V1 vs V2 | **POTENTIAL** (naming-driven) | Two `RoutePlan` classes across the `runtime/` ↔ `routing/` boundary; zero semantic or consumer overlap |
| Executed chain vs endpoint estate | **NONE — confirmed** | Zero spine references (`runtime_loop.py`, `stage_executor.py`, `scena_executor.py` clean); sole production FastAPI factory (`web/app.py::create_app`) mounts only runtime/health/auth/stress/chaos routers; distributed/routing endpoint routers are test-mounted only (`tests/unit/distributed/endpoints/test_distributed_*_x27.py`) |

**AC5 determination:** no authority conflict is confirmed anywhere in the R11 estate. All potential conflicts are naming-driven and confined to the dormant distributed/web endpoint estate. Nothing in the R11 estate competes with the executed chain for any authority.

---

## 8. D6 — R11 Interpretation Assessment (AC6)

**R11's ratified requirement** (ADR-0094 Dispositions: "Merge the split-brain planner/scheduler"; normative annex WU-2 §6.1: "one planner implementation and one scheduler, with the `chorais/routing/` side owning chord-side planning inputs and `rt/` owning execution; duplicate modules converge").

**Determination: R11 means one authority and one ownership boundary — not one implementation.**

Basis:

1. **The original O2 split-brain was an authority fork, not an implementation fork.** The defect R11 names is two components each claiming (or appearing to claim) the planner/scheduler role. What the contract demands is a single ownership answer: who owns planning inputs, who owns execution.
2. **The contract's own end-state is ownership-shaped, not file-count-shaped.** WU-2 §6.1 does not require one `.py` file; it requires `routing/` to own chord-side planning inputs and `rt/` to own execution, with duplicates converging.
3. **That end-state is already materially true in the executed architecture.** Chord-side planning inputs are owned by the routing family (V1 `build_route_plan`, feeding V4 `RouteExecutionPlan` — the singular executed planning authority). Execution is owned by the spine (`run_chord_source` → `DefaultRuntimeLoop`). The P1/P2/S1/S2 estate is dormant endpoint machinery that holds no authority and touches neither owner.
4. **Interpreting R11 as "one implementation" would mandate merging dormant endpoint shells** — an estate-transforming act with no authority benefit, contrary to the commissioning premise and to the AD-56 precedent (similarly-named constructs resolved through responsibility analysis, not mechanical convergence).

Reading R11 as one-authority/one-ownership also matches its own history: the v2 half (`invocation_planner_v2`) was **discharged through RET-1 Wave 3 retirement** — removal, not merging — and that discharge was accepted as R11 progress by the retirement checkpoint.

---

## 9. ADR-0094 Conformance Assessment (AC7)

| Reading | Assessment | Basis |
|---|---|---|
| **Intent reading** (one planning authority, one execution authority, ownership per WU-2 §6.1) | **CONFORMANT** | Executed path has exactly one planning authority (routing family: V1 → V4) and one execution authority (spine). Chord-side planning inputs live in `routing/`; execution lives in the runtime spine. No competing authority exists anywhere |
| **Literal-surface reading** ("one `RoutePlan` vocabulary" as a surface count; "duplicate modules converge") | **PARTIALLY CONFORMANT** | Two `RoutePlan` classes remain (V1 live, V2 estate-scoped), and four similarly-named planner/scheduler modules remain. All divergence is confined to the dormant distributed/web endpoint estate |

**Determinations:**

- The residual non-conformance under the literal reading is **estate-scoped naming residue, not authority ambiguity**. No consumer of the executed path can reach a second `RoutePlan` vocabulary, a second planner authority, or a second scheduler authority.
- The executed-path obligations of R11 were progressively discharged: v2 half by RET-1 (Wave 3); the surviving `EdgeType` vocabulary documented by the WU-9 O4 record with its residual explicitly folded into R11/WU-10 (this assessment).
- A literal-reading completion (merging or renaming the dormant estate) would be an implementation act inside the distributed endpoint estate — SC5/E9-adjacent — and is a matter for E6/G6, not for a convergence work unit.

---

## 10. D7 — Recommended Dispositions (AC8)

| Family | Disposition | Rationale |
|---|---|---|
| **Planner family** (P1 `runtime/distributed_planner.py`, P2 `routing/distributed_planner.py`) | **RETAIN WITH CLARIFICATION** | Complementary responsibilities (constructor vs shell); no shared consumers; no authority conflict; both dormant. Convergence or rename is not evidenced by any authority need — AD-56 precedent applies (similarly-named constructs resolved through responsibility analysis, not mechanical convergence). Clarification = a record-only ownership note that the `DistributedPlanner` name collision is estate-scoped residue owned by the distributed/web endpoint estate |
| **Scheduler family** (S1 `runtime/distributed_scheduler.py`, S2 `routing/distributed_scheduler.py`) | **RETAIN WITH CLARIFICATION** | Substantial concept overlap but divergent mechanism, input shape, and consumers; neither reachable in production. Same AD-56 rationale; same record-only clarification of the module-name collision |
| **RoutePlan family** — V1 + V4 | **RETAIN** | Together they **are** the ratified one-RoutePlan-vocabulary in executed form (canonical planning artefact → execution plan → spine). Live, consumed, authority-clean |
| **RoutePlan family** — V2 (`runtime/distributed_routing.py`) | **RETAIN** (estate-scoped); any future act routes through **E6/G6** | Self-contained dormant CEIT-2.7.1 family consumed only by P1/S1; carries the surviving `EdgeType` vocabulary recorded at WU-9 O4. Distributed-schema adjacency (SC5/E9) makes any disposition an E6/G6 matter |
| **RoutePlan family** — V3 (`runtime/fastlane/routing.py` `RoutePlanSnapshot`) | **RETAIN** (estate-scoped); future act routes through **E6/G6** | Cache projection with zero production feed; fastlane estate-owned |

**Explicitly not recommended:** Converge (no authority conflict to resolve; merging dormant shells is estate transformation), Rename (no maintainer-facing ambiguity has been evidenced within the estate's own bounded context, and renames would be SC5-adjacent), Retire (retirement is an E6/G6 disposition, individually evidenced — not a WU-10 outcome).

**Optional, non-blocking companion:** a record-only ownership clarification (one paragraph in the tranche record or an E6/G6 note) stating that `DistributedPlanner` ×2, `distributed_scheduler.py` ×2, and `RoutePlan` ×2 name collisions are estate-scoped residue owned by the distributed/web endpoint estate. This is a governance record, not an implementation act.

---

## 11. D8 — Tranche-Level Answer

**Does ECOS-A require a WU-10 implementation act before closure?**

**No.** R11 has been discharged through:

1. **RET-1 Wave 3** — retirement of the v2 half (`invocation_planner_v2` and associated v2 planning machinery), accepted with discharge evidence.
2. **This classification** — the live half is evidenced as complementary/estate-scoped rather than duplicated authority, with the executed one-planning-authority / one-execution-authority posture verified directly against the live chain.
3. **Optionally** — the record-only ownership clarification of §10, if authority wishes to leave a permanent naming-residue marker. This requires no code.

**Residual findings (all dormant-estate-owned, all non-blocking):**

| Finding | Owner | Classification |
|---|---|---|
| Dead endpoint method calls (`planner.plan_route(...)`, `planner.get_available_nodes()` — methods that exist nowhere) in unmounted `distributed/endpoints/routing.py` | Distributed/web endpoint estate | Latent defect in dormant estate; non-blocking |
| Unmounted routers (`register_routing_endpoints` zero callers; `web/api/routing_endpoints.py` never mounted, never tested) | Distributed/web endpoint estate | Dormant surface; E6/G6 catalogued posture |
| S2 plan-shape mismatch (`{route_id, nodes, fallback_plan}` matches no `RoutePlan` class) | Distributed/web endpoint estate | Latent defect in dormant estate; non-blocking |
| Fastlane `RoutePlanSnapshot` cache with zero production feed | Fastlane estate | Dormant surface; future E6/G6 candidate |
| `DistributedPlanner`/`DistributedScheduler`/`RoutePlan` name collisions | Distributed/web endpoint estate | Naming residue; record-only clarification recommended |

None of these blocks ECOS-A progression, tranche reconciliation, or closure. They should be carried as forward-concern material owned by the distributed/web endpoint estate (and E6/G6 where retirement is ever considered), not as ECOS-A obligations.

---

## 12. Success-Criterion Answer

The commissioning directive required authority to be able to answer:

> Do we actually have duplicate planners and schedulers, or do we merely have multiple components that happen to be called planners and schedulers?

**Answer: we merely have multiple components that happen to be called planners and schedulers.**

The evidence: zero shared consumers, zero executed-path reachability, zero spine references, zero production mounting, complementary responsibilities (P1/P2), divergent mechanisms (S1/S2), and nil semantic overlap between the `RoutePlan` vocabularies (V1/V2). The duplication that R11 originally named — the split-brain — no longer exists in any form that touches the executed path.

---

## 13. Risks & Evidence Limits

| Risk / limit | Assessment |
|---|---|
| Static-analysis basis | Dormancy and mounting conclusions rest on: (a) `web/app.py::create_app` being the **only** `FastAPI(` factory in production (grep-verified), (b) zero production mount calls for the distributed/routing endpoint routers, (c) zero spine references. Dynamic mounting cannot be excluded by static analysis alone; residual risk is assessed as very low but is recorded honestly |
| SC5 / E9 adjacency | Any future act on the distributed endpoint estate (merge, rename, retirement) touches distributed-schema adjacency. All such acts must route through E6/G6 with SC5/E9 gating — this assessment performs none |
| XM8 | Zero impact: none of the four R11 modules (nor any endpoint file involved) is pinned in `lockdown_manifest.json`. Ledger remains at 77; no refreeze, no manifest changes |
| Latent defects in dormant estate | The dead method calls, plan-shape mismatch, and fabricated success results are real defects **in dormant code**. They are recorded (§11) and left unremediated per the commission (no implementation authorised) |
| Test census reliance | The endpoint routers are exercised only by x27 test suites; production behaviour cannot be inferred from those suites. This supports (does not undermine) the dormancy classification |
| Convergence assumption bias | Guarded against per commissioning premise: prior ECOS-A history (S7(a), orchestrator family) showed similarly-named constructs frequently resolve through responsibility analysis rather than mechanical convergence. This assessment applied that discipline and reached the same shape of conclusion |

---

## 14. Evidence Appendix

### A. Estate inventory (census 2026-10-16, post-WU-9)

| File | Lines | XM8 pin |
|---|---|---|
| `chorais/runtime/distributed_planner.py` | 382 | Not pinned |
| `chorais/routing/distributed_planner.py` | 393 | Not pinned |
| `chorais/runtime/distributed_scheduler.py` | 333 | Not pinned |
| `chorais/routing/distributed_scheduler.py` | 336 | Not pinned |

(For historical comparison: the WU-9 commissioning review measured the live half at 731 planner diff-lines and 618 scheduler diff-lines between the runtime/routing halves; this assessment's direct census records the absolute sizes above.)

### B. Test census

| Suite | Covers |
|---|---|
| `tests/unit/runtime/test_routing_planner_x27.py` | P1 |
| `tests/unit/runtime/test_routing_scheduler_x27.py` | S1 |
| `tests/unit/runtime/test_routing_model_x27.py` | V2 vocabulary |
| `tests/unit/distributed/schema/test_routing_schema_integration_x27.py` | P2, S2 |
| `tests/unit/distributed/endpoints/test_distributed_*_x27.py` | Distributed/routing endpoint routers (test-mounted only) |
| x30 fastlane suites | V3 `RoutePlanSnapshot` |
| CLI suites (via `validate`, `governance analyze`) | V1 → V4 live chain |

### C. Mounting evidence

- Sole production FastAPI factory: `web/app.py::create_app`; mounts runtime/health/auth/stress/chaos routers only.
- Distributed/routing endpoint routers: test-mounted only.
- Spine files `runtime_loop.py`, `stage_executor.py`, `scena_executor.py`: zero references to the R11 estate.

### D. Contract citations

- `docs/adr/ADR-0094-unified-stage-action-semantic-contract.md` — Decision item 6 ratifies "one `RoutePlan` vocabulary" and "the CEIT-2.7.1 planner/scheduler duplication merges (proposal R11)"; Dispositions: "R11 Merge the split-brain planner/scheduler".
- `WU2-SEMANTIC-CONTRACT-DRAFT.md` §6.1 — "one planner implementation and one scheduler, with the `chorais/routing/` side owning chord-side planning inputs and `rt/` owning execution; duplicate modules converge."

### E. Live-chain citation

- `main.py` L1285–1288 (`validate`), L1438–1445 (`governance analyze`) → `ChordRunner.run` → `_route_execution` (L96/98) → `DistributedRouter().route_execution(...)` → `build_route_plan` → `build_execution_plan` → `RouteExecutionPlan` → `run_chord_source` spine.

---

*End of WU-10 deliverable. Status: COMPLETE — disposition-ready for authority. No implementation authorised or performed. ECOS-A remains in READY FOR FINAL SCOPE REVIEW pending the authority disposition of this assessment.*