# P7-WP-7 — Capability Recovery Assessment
## DEMO-AL:1 Surface Alignment — P7 Retirement Readiness

**Work Package:** P7-WP-7 (commissioned by the P7-WP-7 COMMISSIONING ACT,
verbatim at `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-WP7-COMMISSION-01.md`)
**Authority Basis:** AD-P7-REVIEW-01 rulings D-G and D-H
**Assessment Authority:** Zed (Technical Lead / Executor) — assessment only
**Classification:** Assessment Deliverable — non-implementation, non-retirement
**Date:** 2026-11-24
**Next Authority Event:** AD-P7-WP7-REVIEW-01

---

# 1. Assessment Method

Eight orphan capability domains were assessed against the eleven commissioned
criteria. Evidence was gathered by four parallel read-only static-analysis
passes (no code modified, no baselines touched), covering: distributed
execution; telemetry/mesh; chaos/stress; performance/governance/certification
and simulation. Findings are grounded in file inventories (LOC), mount and
import analysis, completeness greps (TODO/mock/fabricate/synthetic/
placeholder/stub), test-coverage enumeration, and dependency/reverse-dependency
mapping. Key file/line references are cited per domain.

**Inventory correction (material, recorded for authority).** The P7 proposal
inventory attributed the mounted chaos/stress surfaces to
`chorais/web/chaos/` and `chorais/web/stress/`. The corrected locations are
`chorais/chaos/chaos_endpoints.py` and `chorais/stress/stress_endpoints.py`,
mounted at `chorais/web/app.py:93–100` from the packages `chorais.chaos` and
`chorais.stress`. The call-site counts (13 chaos, 11 stress) are confirmed at
the corrected paths. This is a path-labelling correction, not a dependency
change; the WP-3 count baseline (117 total; 24 mounted; 93 orphaned) is
unaffected. Recorded here so the authority review sees it; no baseline
rewrite performed.

**Scoring convention.** All criteria are scored 1–5 where **5 is most
favourable to retention/recovery**: criteria 1–7 and 10 score value, alignment
and fit (5 = high); criteria 8 (Recovery Effort), 9 (Dependency Complexity)
and 11 (Retirement Cost) score favourability (5 = low effort / low complexity
/ low retirement cost). Maximum 55 per domain.

---

# 2. Domain-by-Domain Analysis

## WP7-D1 — Distributed Execution

**Estate:** `chorais/distributed/` (~7,144 LOC, 39 files) plus two parallel
unmounted planner/scheduler stacks (`chorais/routing/distributed_{planner,
scheduler}.py` 729 LOC; `chorais/runtime/distributed_{planner,scheduler}.py`
+ `distributed_routing_endpoints.py`).

**Findings.**

- **Fully unmounted everywhere.** Seven APIRouters defined
  (`endpoints/execution.py:62` `POST /api/distributed/execute[/batch]`;
  routing/safety/governance/provenance/registry/schema routers). `chorais/web/
  app.py:93–109` mounts none of them; `register_routing_endpoints` is called
  from nowhere; no presence reference; zero sutarti imports. Reachable only
  from tests (17 test files, 318 test functions, ~5,100 LOC — all mounting
  ephemeral apps with heavy `unittest.mock`).
- **Execution claims are synthetic.** `endpoints/execution.py:253–263`
  returns `status="success", results={"status": "executed_without_routing"}`
  when routing is unavailable — success reported for no work done.
  `chorais/routing/distributed_scheduler.py:232–241` returns
  `ExecutionStatus.SUCCESS` with no result when `execution_handler is None`,
  and the default factory constructs the scheduler with no handler. The
  planner defaults `graph=None`. No persistence, no trace receipts; audit is
  logger-only (`endpoints/audit.py:19`).
- **Confirmed authority violation** (recorded in P7 proposal WP-4):
  `execution.py:91–92` — body-declared roles authoritative;
  `endpoints/rbac.py:36` auth fallback is a TODO stub. Same pattern at
  `schema/endpoints.py:125`. Silent schema-validation swallow at
  `execution.py:146–148`.
- **Redundant in concern, zero in code.** It internally re-implements RBAC,
  governance evaluation, audit and provenance that the governed origin
  already provides (`require_permission`, provider governance metadata,
  bridge-published execution events with sha256 trace receipts). It shares
  no imports with sutarti and is not a dependency of the retained shared
  libs. Zero outbound deps on chord execution, lattice, cognition or
  governance.
- **Genuinely distinct capability:** multi-node route planning/scheduling —
  currently unreachable and returning synthetic success.

**Authority question:** *"Would we intentionally build it as part of the
Alpha demonstration programme?"* — **No** in its current form. Single-node
governed execution is already demonstrable through `/api/execute` with real
trace receipts; this estate's execution claims are fabricated, which is
exactly the class of behaviour DEMO-ALIGNMENT exists to eliminate. The
distributed-routing *concept* has future value; the current *implementation*
is a truthfulness and authority liability in-tree (a latent trap for any
future mount).

**Recommended classification: RETIRE** — with the sub-disposition that the
route-planning/scheduling and stability-envelope-propagation concepts
(`stability_envelope_propagation.py` 473 LOC real, tested) may be **ARCHIVED**
rather than deleted if authority prefers preservation (consistent with the
D-A/D-C preservation posture). The fabrication-bearing execution endpoints
should not survive in-tree in any case.

**Retirement conditions:** provenance trail per git history; remove the 17
test files with the estate; record the authority violation finding as
superseded-on-retirement; note the optional planner archive in the act.

## WP7-D2 — Telemetry & Monitoring

**Estate:** origin serving layer (real, mounted); `sutarti/engine/telemetry/`
(28 files, 3,372 LOC — real, deterministic, tested, wired only to the engine
runtime); `chorais/observability/` CLI tools (1,396 LOC, real);
transitional duplicates (`chorais/web/telemetry/chaos_telemetry.py`,
`chorais/web/mesh/telemetry_endpoints.py`, `live_ws.py`).

**Findings.**

- **Already largely demonstrable through the governed origin:**
  `/api/observe` (real `runtime.observability_log` tail/filter),
  `/api/live/{channel}` + `/ws/live` (real bridge publishing runtime summary,
  trace artefacts, execution events — `sutarti/web/live.py` explicitly
  anti-fabrication), `/api/presence/nodes|health|observability` (node
  visibility; fabricated metrics were removed in DEMO-AL:1), `/api/diagnostics`.
- **Gaps:** the four origin WS broadcast functions have **zero callers**
  (heartbeat-only streams); `TelemetryRuntime` is injected into the engine
  runtime but the serving runtime (`SutartiRuntime`) has zero telemetry
  references — wiring into the wrong runtime would fabricate coverage.
- Transitional duplicates (`chaos_telemetry.py` orphan; mesh telemetry
  routers) are part of the chorais-web surface retirement scope (D-B), not
  this domain's recovery question.

**Authority question:** **Yes** — a live, truthful activity surface is core
to the demonstration, and "Telemetry Recovery" is already a DEMO-AL:4 primary
objective in the authority's own tranche topology (AD-DA-03).

**Recommended classification: DEFER** — to DEMO-AL:4 intake. The mounted
surfaces remain as-is (real, governed); the WS-producer wiring (~0.5 day) and
`TelemetryRuntime` surfacing (1–2 days) are the DEMO-AL:4 recovery items.
The transitional duplicates retire with the P7 web-surface cutover.

## WP7-D3 — Mesh Topology

**Estate:** `chorais/web/mesh/` (10 files, 3,251 LOC; 34 orphaned
`enforce_permission(envelope,` sites) — routers for `/api/mesh/topology`,
`/nodes`, `/certification`, `/provenance`, `/fastlane`, `/capabilities`,
telemetry, performance, live WS. Origin membership machinery: real
(`RuntimePresence`, `join_mesh/leave_mesh`, `mesh_peers`, `/api/cluster/*`,
`/api/presence/cluster`); `sutarti/cluster/topology.py` (canonical-signed
cluster contract, real).

**Findings.**

- **No `/api/mesh/*` route exists on the origin** — the operator-observed
  404s are structural. Presence mesh pages call ~6 unmounted route families
  and correctly render Truthful Unknown (P6).
- **No runtime data source.** Topology is a process-global in-memory
  singleton (`models.py:324–341`) populated only by `POST /topology`, the
  simulator, or tests — never derived from `runtime.mesh_peers`. Mounting
  as-is would serve empty or push-fabricated topology (AP-1 exposure).
- **Two parallel topology models** (`MeshTopology` in-memory singleton vs
  `ClusterTopology` canonical contract) — bridging without a ratified
  decision would fabricate a relationship between them.
- **Authorisation seam:** the 34 orphaned sites assume the envelope model;
  the guards are `if envelope:` no-ops without it — silent non-enforcement
  is the sharper risk.
- **No fabric-graph endpoint exists anywhere** over HTTP; the only topology→
  graph builder is `chorais/web/mesh/adapter.py:306` (requires populated
  MeshTopology).

**Authority question:** **Yes, conditionally** — a Lattice fabric
visualisation is a named future direction (authority context review §9), and
mesh is core Chorais identity. But the estate in its current form cannot be
mounted truthfully; recovery requires the real-data bridge first.

**Recommended classification: DEFER** — to DEMO-AL:4 intake (consistent with
the authority's own "Mesh Recovery" objective and the D-F pattern). Do not
retire wholesale now: the visualisation data models and adapter have
recovery value for the fabric direction. Pre-conditions for any future
recovery: (1) real-data bridge from `runtime.mesh_peers`/cluster state before
any mount; (2) ratify which topology model is authoritative; (3) re-wire the
34 envelope sites to governed `require_permission`; (4) never mount the
simulator-fed population path.

## WP7-D4 — Performance

**Estate:** `chorais/performance/` (2,380 LOC; unmounted `/api/performance/*`
router with an explicit mock result at `certification_endpoints.py:202` —
"Create mock load test result for demonstration"), `chorais/web/mesh/
performance_*` (495 LOC, unmounted), plus mounted-but-synthetic stress/chaos
metric engines (see D5/D6).

**Findings.**

- **Real compute exists but is unsurfaced:** trace artefacts under
  `outputs/traces/` (`execution_id`, `created_at`, sha256-verified chain,
  per-stage engine events, `trace_hash`) written by
  `persist_run_trace_artefact`; CLI `ExecutionTiming`/Profiler v1 real.
- **Critical gap:** engine-trace events carry no wall-clock timestamps
  (deliberate — determinism hash stability). Wall-clock capture must be a
  sidecar, never inside the hashed stream.
- **Fabrication present:** mock load result (`certification_endpoints.py:202`);
  synthetic stress/chaos metrics that look like utilisation evidence.
- Presence `performance/` pages call unmounted routes → Truthful Unknown.

**Authority question:** **Partially** — performance credibility derived from
real trace evidence would strengthen the demo; the existing synthetic-metric
machinery would not (and must never be mounted).

**Recommended classification: DEFER** — to DEMO-AL:4, with binding
pre-conditions: (1) any recovery derives from real trace artefacts via a
sidecar wall-clock capture; (2) the mock-bearing `/api/performance/load/test`
and synthetic metric engines are never mounted on the governed origin;
(3) derive-from-evidence fits the Runtime→Evidence→Presentation flow exactly.

## WP7-D5 — Chaos Engineering

**Estate:** mounted `chorais/chaos/` (`chaos_endpoints.py` 458 LOC, 13 call
sites, prefix `/api/mesh/chaos`, mounted `app.py:103`) + engines
(`mesh_chaos_engine.py` 557, `chaos_adapter.py` 322, models 216,
`cascade_validation.py` 347 orphan-adjacent); orphaned `chorais/runtime/chaos/`
(2,066 LOC, 16 call sites — partition/denial simulators, WS broadcaster,
unmounted routers).

**Findings.**

- **Real orchestration, simulated injection.** The engine comment says it
  outright (`mesh_chaos_engine.py:76` "Simulate chaos events over duration").
  No node fails, no edge is removed — events are record-keeping only. The
  success metric is **vacuous** (`chaos_adapter.py:268`: success ⟺ no
  failed events; failures only increment if event creation raises, which it
  practically cannot).
- **Auth is optional, not deny-by-default:** `envelope: Optional[...]` +
  inline `enforce_permission(envelope, "MONITOR")` — no envelope → no check.
  A third RBAC vocabulary (`MONITOR`/`ADMIN_ACTION`) distinct from both the
  origin `Permission` enum and `runtime/chaos` namespaced strings.
- **Wire-time defects:** exported factory wrappers return undefined names
  (`chaos_endpoints.py:443–457` → NameError); `runtime/chaos/engine.py`
  broadcasts plain dicts where `telemetry.py:130–138` expects
  `ChaosEventMetadata.to_dict()` (AttributeError on first real use).
- Typed evidence stores are real (`ChaosEvent`/`ChaosTestResult` into
  queryable stores surfaced via `/results`, `/stats`) — mechanically easy to
  surface, but the evidence is synthetic-load evidence.
- Zero fabrication-marker greps — the code is internally honest about being
  a simulation; the risk is misreading simulated metrics as real fault data.

**Authority question:** **Yes, conditionally** — failure-and-recovery
demonstrations would strengthen Alpha *if the simulation is labelled as
simulation everywhere it is surfaced*. Unlabelled, it repeats the C6/C7
truthfulness-violation class.

**Recommended classification: DEFER** — to DEMO-AL:4 intake (D-F already
defers the mounted surfaces). Pre-conditions for recovery: (1) collapse onto
the governed RBAC vocabulary with `require_permission` + published
`ROUTE_PERMISSIONS`; (2) every surfaced value labelled as simulated;
(3) fix the vacuous success semantics or report them as structural; (4) fix
or retire the `runtime/chaos` orphan estate (defects above); (5) making
injection *real* is a Large undertaking, out of scope for a port.

## WP7-D6 — Stress Testing

**Estate:** mounted `chorais/stress/` (`stress_endpoints.py` 399 LOC, 11 call
sites, prefix `/api/mesh/stress`) + `mesh_stress_engine.py` (347) +
`stress_adapter.py` (298); a third unmounted stress engine
(`chorais/performance/stress_engine.py` 408 — the only one running a real
caller-supplied `operation_func`).

**Findings.**

- Same posture as D5: real stores/results pipeline; load generation is
  synthetic (`_simulate_request` sleeps jittered latency from a hardcoded
  table — no real traffic hits routing/schema/certification/provenance/
  fastlane). Real parts: metric recording, latency percentiles, throughput
  computation.
- Same optional-envelope auth pattern and vocabulary drift; same
  test-coverage shape (unit-level, no mounted-app e2e).

**Authority question:** **Partially** — scale/resilience demonstration value
exists, but current synthetic load would need truthful labelling.

**Recommended classification: DEFER** — to DEMO-AL:4 intake (D-F), under the
same pre-conditions as D5, plus: the `performance/stress_engine.py` real-load
engine is the preferred recovery nucleus if a load capability is wanted.

## WP7-D7 — Governance & Provenance

**Estate:** origin surfaces (real: `/api/security/policy`, trace receipts
with sha256 chain verification and `governance_outcomes`, runtime summary);
`chorais/governance/` engine layer (17 modules, 7,006 LOC — real, CLI-only,
no HTTP routes); `.fugue/` governance file estate (2,396 files — charters,
DECOR, session logs, closure records — read by nothing at the HTTP layer);
orphaned distributed governance/provenance routers (3,318 LOC, duplicate
provenance definitions at `endpoints/governance.py:54` vs
`endpoints/provenance.py:42`, broken orphan auth signature); orphaned
`providers/governance_endpoints.py` + `provenance_endpoints.py` (461 LOC).

**Findings.**

- **Governance-record HTTP surface: none on the origin.** The platform's
  strongest governance asset (the `.fugue/` evidence estate) is invisible to
  the demonstration surface.
- The governance engine layer is real and largely CLI-reachable; the
  orphaned distributed routers should not be ported (duplicate definitions;
  broken `enforce_permission(envelope, "write")` signature vs
  `enforcer.py:269` which expects `(Permission, ...)` — guaranteed
  TypeError/misbehaviour if mounted).
- Recovery is a read-only derivation problem: index `.fugue/` history and
  `outputs/traces/` through allow-listed traversal (the
  `SutartiLiveBridge.get_artifact` guard pattern at `sutarti/web/live.py:
  134–141` already exists).

**Authority question:** **Yes — unambiguously.** Recovery reinforces the
governance-first identity of the platform and directly serves the programme's
Demonstration Provenance Integrity outcome (every demonstration claim
traceable to live runtime state, recorded evidence, or governed
determination) and CC-7 defensibility. It also matches the recorded future
trajectory (Operator → Authority → Evidence → Institutional surface).

**Recommended classification: COMPLETE-AND-INTEGRATE** — the highest-value
recovery in the register. Scope discipline note: this constitutes a new
truthful runtime surface, i.e. scope expansion requiring separate authority
(AD-DA-02 admission: "Evidence Generation" / "Readiness Improvement"
categories; cf. the P6 ruling that new surfaces need separate authority).
Recommended execution home: DEMO-AL:4 or a dedicated work package under
Demonstration Provenance Integrity, sequenced **before** D8 (D8 depends on
it). Minimal slice: read-only `/api/governance/records` index over the
`.fugue/` estate + `/api/provenance/traces` over `outputs/traces/` — no
fabrication risk because it derives from records that already exist.

## WP7-D8 — Certification & Simulation

**Estate:** `chorais/simulator/` (`mesh_simulator.py` 420 + `mesh_endpoints.py`
379, 13 orphaned call sites — the simulator estate from the inventory);
provider certification chain (`certification.py` 289 + models 217 + adapter
275 + endpoints 257; 8 orphaned call sites; **real** HMAC-signed chain
engine, tested in `tests/test_provider_systems_x286.py`); performance
certification (1,545 LOC, mixed, mock-bearing endpoint); envelope/runtime
certification modules (internal, tested).

**Findings.**

- **The mesh simulator fabricates by design.** It mutates an in-process
  global topology context with random/synthetic mesh state (health, posture,
  trust rank, certification expiry, latency spikes) — it does not
  parameterise real components. Mounting it on the governed origin would
  directly re-introduce the fabricated-certification posture that DEMO-AL:1
  eliminated (WS/P6 work).
- Provider certification engine: real chain signing/verification; only the
  HTTP skin is orphaned and auth-broken (same dead `enforce_permission
  (envelope, string)` signature as D7's estate).
- No served evidence source for certification exists today (blocked on D7);
  presence cert pages correctly render Unknown by design (CAND-0146-D1 D6).

**Authority question:** **No** for the simulator as built (we would not
intentionally build a synthetic-state fabricator for Alpha); **not yet** for
evidence-backed certification (real value, but dependent on D7's record
surface and on defining "certified" from recorded evidence).

**Recommended classification: RETIRE** — for the mesh simulator estate
(fabrication-by-design; an AP-1 liability in-tree and a latent trap via its
13 broken call sites), with the sub-disposition that the provider
certification **engine** (real, tested) may be **ARCHIVED** rather than
deleted as a candidate for future evidence-backed certification once D7
exists. The mock-bearing performance-certification endpoint must never be
mounted (see D4).

---

# 3. Scoring Matrix

| # | Criterion | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Demonstration Value | 2 | 4 | 3 | 3 | 3 | 3 | 4 | 2 |
| 2 | Alpha Programme Value | 2 | 4 | 3 | 2 | 3 | 3 | 4 | 2 |
| 3 | Chorais Alignment | 3 | 4 | 4 | 3 | 3 | 2 | 5 | 2 |
| 4 | Chord Alignment | 2 | 3 | 3 | 3 | 2 | 2 | 3 | 2 |
| 5 | Lattice Alignment | 2 | 3 | 4 | 2 | 2 | 2 | 4 | 2 |
| 6 | Governance Value | 1 | 4 | 2 | 2 | 2 | 2 | 5 | 1 |
| 7 | Operational Value | 1 | 4 | 3 | 3 | 2 | 2 | 3 | 2 |
| 8 | Recovery Effort (5 = low) | 2 | 4 | 2 | 3 | 3 | 3 | 3 | 1 |
| 9 | Dependency Complexity (5 = low) | 3 | 3 | 2 | 3 | 2 | 2 | 3 | 2 |
| 10 | Architectural Fit | 2 | 4 | 2 | 3 | 2 | 2 | 4 | 2 |
| 11 | Retirement Cost (5 = low) | 4 | 5 | 2 | 3 | 2 | 2 | 4 | 2 |
| | **Total (/55)** | **24** | **38** | **31** | **27** | **26** | **25** | **38** | **20** |

Reading: D2 and D7 lead (real machinery, high governance/demonstration
value, modest effort). D1 and D8 trail (synthetic execution claims and
fabrication-by-design respectively, plus authority-pattern liabilities).

---

# 4. Recovery Opportunity Summary

| Rank | Domain | Opportunity | Effort | Home |
|---|---|---|---|---|
| 1 | D7 Governance & Provenance | Read-only `.fugue/` + trace-provenance index on the origin; the institutional-surface foundation; no fabrication risk (derives from existing records) | Medium | DEMO-AL:4 / dedicated WP (separate authority) |
| 2 | D2 Telemetry | Wire idle observability WS producers (~0.5 day); surface `TelemetryRuntime` on the serving runtime (1–2 days) | Small–Medium | DEMO-AL:4 |
| 3 | D3 Mesh Topology | Real-data bridge from `runtime.mesh_peers` → topology surface; fabric-graph via ratified topology model | Medium (slice) / Large (full) | DEMO-AL:4 |
| 4 | D5/D6 Chaos/Stress | Governed-origin port of the mounted simulation harness with truthful simulation labelling; `performance/stress_engine.py` as the real-load nucleus | Medium (~1.5–2 days) | DEMO-AL:4 |
| 5 | D4 Performance | Sidecar wall-clock capture + trace-derived performance summary | Medium | DEMO-AL:4 |

Cross-domain sequencing note: D8 certification recovery is blocked on D7
(no evidence source exists to derive certification from). D3's topology-model
ratification should precede any mesh mount. All D2–D6 recoveries share one
binding precondition: collapse every non-origin auth pattern (envelope-optional,
string-vocabulary) onto the governed `require_permission` model with published
`ROUTE_PERMISSIONS` before any mount.

---

# 5. Retirement Impact Summary

**Recommended retirement scope (pending AD-P7-WP7-REVIEW-01):**

| Estate | LOC (source) | Associated tests | Rationale |
|---|---|---|---|
| `chorais/distributed/` execution endpoint estate (D1) | ~7,144 (39 files; planner/scheduler sub-stack optionally ARCHIVED) | 17 files, ~5,100 LOC | Synthetic execution claims, confirmed authority violation, redundant to governed `/api/execute`; unmounted, zero reverse-deps |
| `chorais/simulator/` (D8) | ~820 | 2 files | Fabrication-by-design; AP-1 liability; 13 broken auth call sites |
| D1/D8 sub-notes | provider cert endpoints skin (~257) and mock-bearing `performance/certification_endpoints.py` routes never mounted | — | Broken auth signature; mock results |

Not retired under this register: D2–D6 estates (deferred to DEMO-AL:4 with
pre-conditions); the retained shared libs `chorais/web/rbac` and
`chorais/web/live` (D-B exclusion); the chorais web surface layer itself
(retires under the already-authorised P7 phase-4 cutover scope, D-B/D-C).

**Preservation posture.** Consistent with the D-A/D-C preservation rulings,
this register recommends RETIRE only where the estate is either
truthfulness-negative (fabricated success, fabrication-by-design) or
authority-unsafe (body-declared roles, dead auth signatures) — not merely
unmounted. Where a concept has future value (planner/scheduler, stability
envelope propagation, provider cert engine), ARCHIVE sub-dispositions are
offered so nothing of strategic value is lost. All retirement actions carry
the Condition-4 provenance trail (git history is the preservation
mechanism; optional archive copies at authority discretion).

**Latent-trap elimination.** Retirement of D1 and D8 removes the two largest
concentrations of the dead `enforce_permission(envelope, string)` signature
(30 provider sites overlap D7/D8 estates and the web-surface cutover;
13 simulator sites; distributed estate's own violations), materially reducing
the risk of a future mount resurrecting an authority-unsafe path.

---

# 6. Recommended Classification Register

| Domain | Classification | Score | One-line basis |
|---|---|---|---|
| WP7-D1 Distributed Execution | **RETIRE** (planner/envelope concepts ARCHIVE-optional) | 24 | Synthetic execution claims + authority violation; governed execution already demonstrable at origin |
| WP7-D2 Telemetry & Monitoring | **DEFER** → DEMO-AL:4 | 38 | Largely real and already demonstrable; small wiring gaps; duplicates retire with web surface |
| WP7-D3 Mesh Topology | **DEFER** → DEMO-AL:4 | 31 | Fabric visualisation is a named direction; estate must not be mounted until real-data bridge + model ratification |
| WP7-D4 Performance | **DEFER** → DEMO-AL:4 | 27 | Derive from real trace evidence; never mount the mock-bearing endpoints |
| WP7-D5 Chaos Engineering | **DEFER** → DEMO-AL:4 | 26 | Working simulation harness; recoverable only with truthful labelling + governed RBAC |
| WP7-D6 Stress Testing | **DEFER** → DEMO-AL:4 | 25 | Same as D5; real-load engine is the preferred recovery nucleus |
| WP7-D7 Governance & Provenance | **COMPLETE-AND-INTEGRATE** (separate authority required) | 38 | Strongest strategic value; serves Demonstration Provenance Integrity and CC-7; execution home DEMO-AL:4 or dedicated WP |
| WP7-D8 Certification & Simulation | **RETIRE** (provider cert engine ARCHIVE-optional) | 20 | Simulator fabricates by design; evidence-backed certification blocked on D7 |

---

# 7. Authority Decision Points for AD-P7-WP7-REVIEW-01

1. **D1 disposition:** RETIRE as recommended, or ARCHIVE the full estate
   (preservation posture)? Sub-question: retain the planner/scheduler +
   stability-envelope-propagation stack as ARCHIVE?
2. **D8 disposition:** RETIRE the simulator as recommended; ARCHIVE or
   RETIRE the provider certification engine?
3. **D7 execution home and authority vehicle:** DEMO-AL:4 intake vs a
   dedicated work package under Demonstration Provenance Integrity; note the
   AD-DA-02 scope-expansion requirement for any new truthful surface.
4. **D2–D6 deferral confirmation:** confirm all five defer to DEMO-AL:4
   intake with the recorded pre-conditions as binding.
5. **Inventory correction receipt:** the chaos/stress path-labelling
   correction (§1) — confirm no baseline rewrite required.
6. **Interplay with P7 phase 4:** confirm that web-surface retirement
   cutover (D-B/D-C) may proceed for the transitional surfaces irrespective
   of the D2–D6 deferrals, with the orphan-domain retirement scope now
   defined by this register.

---

**Deliverable status:** assessment complete. No implementation changes made.
No retirement executed. Presented for authority review.

**DETERMINATION SOUGHT:** AD-P7-WP7-REVIEW-01
