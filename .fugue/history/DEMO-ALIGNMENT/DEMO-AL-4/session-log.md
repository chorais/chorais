# DEMO-AL:4 Capability Alignment — Session Log

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:4 Capability Alignment
**Authority Basis:** AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01 (verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01.md`)
**Method:** FM-M7 Fugue-Fast (composite determination; exception-only escalation)
**Status:** OPEN

---

## §1 — Tranche Opening and AL4-WP-1 Commission Receipt (2026-11-24)

DEMO-AL:4 Capability Alignment was opened by authority determination
AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01, which simultaneously closed DPI-WP-1
(all nine acceptance criteria ratified PASS).

Tranche mandate: recover previously deferred capability only where
demonstrable, truthful, governed and operationally meaningful. Recovery
shall not occur solely because code exists.

Binding preconditions carried from AD-P7-WP7-REVIEW-01 (R-3..R-7):

- Telemetry — governed origin authoritative; no fabricated telemetry;
  truthful runtime signals only.
- Mesh — no simulator-fed topology; real-data sourcing; topology
  authority ratification before exposure.
- Performance — evidence-derived only; no mock metrics.
- Chaos — simulation explicitly labelled; governed RBAC.
- Stress — real-load pathways preferred; synthetic activity labelled.

First commissioned work stream: **AL4-WP-1 Telemetry & Monitoring
Recovery** (AL4-T1..T6 binding). Mesh, Chaos, Stress and Performance
recovery are non-scope until telemetry completes.

---

## §2 — W1/W2 Telemetry & Provenance Source Inventory (2026-11-24)

Assessment phase authorised under the commission's assess-and-recover
scope. Inventory of candidate truthful telemetry sources conducted.

Findings recorded in
`tests/results/DEMO-ALIGNMENT/DEMO-AL-4/AL4-WP-1/AL4-WP-1-INVENTORY.md`.

Mounted truthful sources: observability event log, observability
callbacks (live-feed wiring), execution state, health state, startup
time, live-feed broadcast, persisted trace artefacts, existing raw event
tail (`/api/observe`).

Unmounted: the engine telemetry subsystem (`sutarti/engine/telemetry`) —
real governed code, but no engine runtime is reachable from the operator
origin (execution flows through `run_chord_file`); recorded as truthful
absence, not recovered under this WP. Archived mesh telemetry endpoints
remain retired. Gap identified: no governed telemetry aggregation view
existed — no counts by type/level/component, no execution totals, no
wired-versus-unmounted statement.

Fabrication risks identified and excluded: message-text-derived failure
counts (inference), engine-capability claims from code existence,
fabricated uptime without startup timestamp, coverage claims beyond
observed history.

---

## §3 — W3/W5 Design and Implementation Complete (2026-11-24)

Design recorded in `AL4-WP-1-SURFACE-DESIGN.md`.

Implemented:

- `sutarti/web/telemetry.py` (NEW): `build_telemetry_summary(runtime)` —
  truthful aggregation over runtime state only; `engine_telemetry`
  truthful-absence declaration with authority citation.
- `sutarti/web/api.py`: `GET /api/telemetry/summary` route,
  READ-gated; module docstring updated.
- `sutarti/web/authorisation.py`: route classified READ; published via
  `GET /api/security/policy`.
- `tests/unit/test_sutarti_telemetry_surface_al4wp1.py` (NEW): 15 tests
  asserting AL4-T1..T6 by name.

Truthful-absence decision recorded: the engine telemetry estate is NOT
wired to the origin under this WP (that would be new capability scope);
it is declared unmounted on every summary response. Successor candidate
work item if the demonstration requires it.

---

## §4 — W5 Verification Complete (2026-11-24)

- AL4 surface suite: 15/15 passed
  (`tests/results/DEMO-ALIGNMENT/DEMO-AL-4/AL4-WP-1/AL4-test-output.txt`).
- Inherited invariants: 61 passed — operator authorisation suite
  (WS-1/WS-3 incl. unclassified-route invariant), engine telemetry
  governance/dashboards dark suites, DPI-WP-1 suite
  (`AL4-inherited-invariants-output.txt`).
- No historical `.fugue/history/**` record modified.
- No deferred estate (mesh, chaos, stress, performance) touched.
- No exception trigger fired.

---

## §5 — AL4-WP-1 Completion (2026-11-24)

Under FM-M7 delegated completion authority (no exception trigger fired):

```text
AL4-T1  PASS
AL4-T2  PASS
AL4-T3  PASS
AL4-T4  PASS
AL4-T5  PASS
AL4-T6  PASS

AL4-WP-1 STATUS = COMPLETE
```

Completion bundle:
`tests/results/DEMO-ALIGNMENT/DEMO-AL-4/AL4-WP-1/`
(AL4-WP-1-INVENTORY.md, AL4-WP-1-SURFACE-DESIGN.md, AL4-WP-1-EVIDENCE.md,
AL4-WP-1-ACCEPTANCE.md, AL4-test-output.txt,
AL4-inherited-invariants-output.txt).

Residuals recorded: engine telemetry wiring (truthful absence declared;
successor candidate); presence SPA telemetry presentation (API-level
surface only, DPI-WP-1 posture); mesh/chaos/stress/performance recovery
remain non-scope per commission.

Next authorised work under DEMO-AL:4: mesh topology recovery intake
(subject to R-4 preconditions) or successor telemetry work item — at
authority direction.

---

## §6 — AL4-WP-2 Commission Receipt (2026-11-24)

AL4-WP-2-COMMISSION-01 was issued by Programme Authority: **Mesh
Topology & Distributed Fabric Recovery** — an assessment-only work
package. No implementation, no re-enabling of archived artefacts; every
recovered capability must be classified and justified against present
runtime reality.

Binding preconditions (R-4): MP-1 no simulator-fed topology; MP-2 no
synthetic node state; MP-3 no fabricated cluster membership; MP-4
real-data sources before presentation; MP-5 topology authority explicitly
identified; MP-6 Unknown preferred over invention.

Required deliverables: AL4-WP2-TOPOLOGY-AUTHORITY.md,
AL4-WP2-ARCHIVE-REVIEW.md, AL4-WP2-FABRIC-ASSESSMENT.md,
AL4-WP2-DISTRIBUTED-ASSESSMENT.md, AL4-WP2-COMPLETION.md.

Assessment phase begins.

---

## §7 — W-A/W-B Estate Inventories Complete (2026-11-24)

**Active runtime estate** surveyed directly: `SutartiRuntime`
mesh state (mesh_peers recorded via real join_mesh, honest
`health_status: "unknown"`, no heartbeat protocol), cluster manifests,
distributed-registry convergence, presence/cluster REST surface,
live-feed broadcast; unmounted `sutarti/cluster/` estate (~1,800 lines,
deterministic contract models, dark/golden/fastlane-tested, no origin
pathway); `sutarti/mesh/clustering.py` concept library (HITL-1 tests
only); live `chorais/routing/route_planner.py`.

**Archived estate** inventoried (read-only survey):
`archive/DEMO-ALIGNMENT/chorais/{web/mesh,simulator,distributed}` and
`archive/P7/distributed-concepts/` — every file classified by data
source, authorisation pattern, size, dependencies.

Key findings:

- Three competing authorisation vocabularies in the archive (dead
  `enforce_permission(envelope, "MONITOR")` signatures; local
  viewer/operator/admin hierarchies with hardcoded/body-declared roles;
  live central ROUTE_PERMISSIONS model). No archived surface publishes
  to ROUTE_PERMISSIONS.
- Silent-degradation-to-success pervasive in archived distributed
  endpoints (missing backends → empty success; safety fail-open).
- Simulator estate and its ingestion/stream/performance skins are
  simulator-fed by design (MP-1 violations if recovered).
- Reinstatement trap noted: retained R-4 model assets make the archived
  skins one `__init__` amendment from importing cleanly — skins stay
  retired.
- Two live-tree defects surfaced: `chorais/runtime/distributed_routing_endpoints.py`
  (unguarded imports of retired modules; body-declared-role pattern; no
  live consumers) and dormant `presence/src/routes/stability/*` pages
  fetching nonexistent `/api/stability/*` routes (C9 intake scope).

---

## §8 — AL4-WP-2 Completion (2026-11-24)

Completion bundle recorded under
`tests/results/DEMO-ALIGNMENT/DEMO-AL-4/AL4-WP-2/`:

- `AL4-WP2-TOPOLOGY-AUTHORITY.md` — topology authority is the serving
  `SutartiRuntime` itself; no second authority; absence of an inter-node
  protocol recorded as topology truth (edges do not exist; peer health
  Unknown).
- `AL4-WP2-ARCHIVE-REVIEW.md` — 22-item disposition register:
  RECOVER-AS-IS 0; REDESIGN 4 (envelope/contracts shapes, deterministic
  schema framework, envelope propagation, P7 runtime planner — design
  inputs only, strict re-sourcing conditions); ARCHIVE 6; RETIRE 14.
- `AL4-WP2-FABRIC-ASSESSMENT.md` — truthful fabric visualisation:
  PROVEN (narrow, runtime-derived core; presence mesh page already the
  truthful-Unknown exemplar) and REJECTED (rich posture/trust/latency/
  routing-flow views until real producers exist). Lattice alignment
  recorded as future value, no current capability claimed.
- `AL4-WP2-DISTRIBUTED-ASSESSMENT.md` — runtime reality separated from
  presentation for every candidate; `sutarti.cluster` estate identified
  as the strongest honest distributed-execution candidate but mounting
  requires a dedicated commission (new capability scope).
- `AL4-WP2-COMPLETION.md` — AL4-MESH-AC-1..10 ALL PASS; preconditions
  MP-1..MP-6 upheld; residuals recorded for authority decision.

No implementation performed; no archived artefact re-enabled; no live
file modified. Under the commission's §10, completion is the deliverable
state; recovery authority (if warranted) is a successor act.

---

## §9 — AD-AL4-WP2-REVIEW-01 Receipt and AL4-WP-4 Commission (2026-11-24)

AD-AL4-WP2-REVIEW-01 was issued by Programme Authority and entered
verbatim as
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL4-WP2-REVIEW-01.md`.

Disposition recorded:

- AL4-WP-2 CLOSED; AL4-MESH-AC-1..10 ratified PASS; no variance.
- R-2: archive recovery policy adopted — RECOVER-AS-IS = 0; archived
  assets are Design Inputs / Schema Vocabulary / Reference
  Implementations, not recovery targets.
- R-3: topology authority RATIFIED — SutartiRuntime is the sole
  topology authority; no competing authority may be introduced.
- R-4: narrow runtime-derived fabric path accepted as proven.
- R-5: rich fabric rejected until real producers exist.
- R-6: archived concepts may inform future design, not implementation.
- R-7: archived distributed estate non-recoverable; sutarti.cluster
  recognised as strongest truthful distributed candidate for a future
  dedicated commission; no implementation authority granted.
- R-8: recorded live-tree defects are valid residuals, not blockers.

Successor commissioned: **AL4-WP-4 Runtime-Derived Fabric Surface**
(design principle: Show Reality Not Possibility; sources limited to
SutartiRuntime presence, mesh_peers, cluster_membership, cluster
manifests, registry convergence, real observability activity, real
execution evidence; acceptance criteria AL4-FABRIC-AC-1..10; FM-M7
delegated completion). The Authority intentionally bypasses any
archive-recovery phase.

Execution begins.

---

## §10 — AL4-WP-4 Completion (2026-11-24)

**Work package:** AL4-WP-4 Runtime-Derived Fabric Surface
**Outcome:** COMPLETE under FM-M7 delegated completion
(AL4-WP-4-COMMISSION-01 §9)

### Implementation

- `sutarti/web/topology.py` (NEW): stateless runtime-derived topology
  derivation (`build_topology`). Sources: local runtime state, recorded
  `mesh_peers` (health verbatim, "unknown" preserved), `cluster_membership`
  (membership-only members render unknown), declared cluster manifests
  (cwd scan convention), `distributed_registry.get_convergence_status()`
  (verbatim, incl. call-varying `local_hash`). Every producer-less field
  renders unknown/null/[] or is omitted; topology-level `unavailable`
  register declares each absence with reason.
- `GET /api/mesh/topology` mounted READ-governed
  (`require_permission(Permission.READ)`); `ROUTE_PERMISSIONS` entry added
  (published at `/api/security/policy`). GET-only — no POST, no caller-posted
  topology, no archived skin or authorisation model revived. Route path
  shared with the SPA's existing truthful-unknown fetch path = mesh-page
  integration, not archive revival.
- Mesh page (`presence/src/routes/mesh/+page.svelte`): SurfaceUnknown detail
  refreshed (surface now exists, still truthful-unknown on failure); new
  Unknown health stat so health stats reconcile with node total.
- SPA rebuilt (`presence` → `chorais/web/static`); static-bundle churn
  disclosed.
- New suite `tests/unit/test_sutarti_fabric_surface_al4wp4.py`: 30 tests
  asserting AL4-FABRIC-AC-1..10 by name.

### Declared baseline change

P6 truthful-unknown pin `/api/mesh/topology` (404) superseded by this
commission's surface; pin updated with authority citation.
`/api/mesh/chaos/stats` remains pinned absent (chaos deferred). One
documented schema deviation: `node_port: null` vs SPA `number` — preferred
over fabricating a port.

### Verification

- Primary suite: 30 passed → `tests/results/DEMO-ALIGNMENT/DEMO-AL-4/AL4-WP-4/AL4-WP4-test-output.txt`
- Inherited invariants (WS-3 authorisation, AL4-WP-1 telemetry, DPI-WP-1,
  P6 truthfulness, WP-4): 109 passed →
  `tests/results/DEMO-ALIGNMENT/DEMO-AL-4/AL4-WP-4/AL4-WP4-inherited-invariants-output.txt`
- Two transient failures recorded and resolved: convergence-assert fix
  (call-varying `local_hash` → structural fidelity), P6 pin supersession
  (commission-sanctioned).

### Acceptance

```
AL4-FABRIC-AC-1 .. AL4-FABRIC-AC-10 : ALL PASS
Exception triggers .................. : NONE FIRED
AL4-WP-4 = COMPLETE (delegated)
```

Deliverables: AL4-WP4-DESIGN.md · AL4-WP4-EVIDENCE.md ·
AL4-WP4-ACCEPTANCE.md · AL4-WP4-COMPLETION.md (in
`tests/results/DEMO-ALIGNMENT/DEMO-AL-4/AL4-WP-4/`).

### Estate status

AL4-WP-4 estate + AL4-WP-2 bundle are uncommitted in the working tree;
commit split proposed in AL4-WP4-COMPLETION.md §7, pending Authority
instruction.

Successor direction: Performance / Chaos / Stress recovery (each requiring
own commission under binding preconditions) or a DEMO-AL:4 completion
bundle, at Authority discretion.

---

## §11 — AL4-WP-5 Completion + Housekeeping (2026-11-24)

**Work package:** AL4-WP-5 Performance Evidence Surface (+ parallel
housekeeping track)
**Outcome:** COMPLETE under FM-M7 delegated completion
(AL4-WP-5-COMMISSION-01 §8)

### Commission receipt

AL4-WP-5-COMMISSION-01 recorded verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AL4-WP5-COMMISSION-01.md`.
Evidence inputs limited to §3 authorised sources; no synthetic metric
source authorised or introduced.

### Implementation

- `sutarti/web/performance.py` (NEW): `build_performance_evidence` —
  execution durations from real `started_at`/`completed_at` (running/failed
  contexts contribute nothing; no inference), observability event timing
  (totals, first/last, trailing-hour, rate-over-uptime only when uptime
  exists), trace-corpus inventory (corrupt artefacts counted, never masked),
  registry `last_sync` freshness. Every derivation labelled in-payload;
  producer-less metrics declared in an `unavailable` register.
- `GET /api/performance/summary` mounted READ-governed; `ROUTE_PERMISSIONS`
  entry published. GET-only; caller-submitted metrics structurally
  impossible.
- Design boundary recorded: the dormant SPA performance pages fetch the
  archived-shape `/api/mesh/performance/dashboard` contract (routing
  latency, fastlane hit rates, certification times — all R-5-rejected, no
  producers). Contract NOT adopted; it is a design input only. Dormant
  pages remain truthful-unknown; truthful SPA view is a recorded successor
  presentation decision.
- New suite `tests/unit/test_sutarti_performance_surface_al4wp5.py`: 27
  tests asserting AL4-PERF-AC-1..8 by name.

### Housekeeping track

- HK-1: `chorais/runtime/distributed_routing_endpoints.py` ARCHIVED →
  `archive/DEMO-ALIGNMENT/chorais/runtime/` (git-tracked rename). Verified
  zero importers live + tests; unimportable (imports live-absent planner /
  scheduler modules); recorded R-8 defect now dispositioned.
- HK-2: dormant stability pages (6) RETAINED truthful-unknown, routed to
  future stability-recovery commission (redesign disposition R-6; no
  synthetic backend introduced).
- HK-3: residual inventory produced (AL4-HOUSEKEEPING.md §3) — all
  residuals possess recorded destinations.

### Verification

- Primary suite: 27 passed → `AL4-WP5-test-output.txt`
- Inherited invariants (WS-3, WP-1, DPI, P6, WP-4, WP-5): 136 passed →
  `AL4-WP5-inherited-invariants-output.txt`. No baseline supersession
  required (additive route; P6 pins unaffected).
- Three development-time test corrections recorded (doc-word substring
  scans → structural checks; derivation key assertion; `last_sync` vs
  `snapshot_timestamp`).

### Acceptance

```
AL4-PERF-AC-1 .. AL4-PERF-AC-8 : ALL PASS
HK-1..HK-3 .................... : DISPOSITIONED
Exception triggers ............. : NONE FIRED
AL4-WP-5 = COMPLETE (delegated)
```

Deliverables in `tests/results/DEMO-ALIGNMENT/DEMO-AL-4/AL4-WP-5/`:
AL4-WP5-INVENTORY · DESIGN · EVIDENCE · ACCEPTANCE · COMPLETION ·
AL4-HOUSEKEEPING.

### Estate status

AL4-WP-4 + AL4-WP-5 estates uncommitted (AL4-WP-2 committed 0f4a2761);
commit split proposed in AL4-WP5-COMPLETION.md §7, pending Authority
instruction.

Remaining DEMO-AL:4 recovery candidates: Chaos (R-6), Stress (R-7) — each
requires own commission — or DEMO-AL:4 completion bundle, at Authority
discretion.

---

## §12 — Executor advisory: AD-AL4-CLOSE-OR-EXTEND-01 (2026-11-24)

Determination recorded verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL4-CLOSE-OR-EXTEND-01.md`.
The Authority seeks confirmation: Option A (close) vs Option B (extend
into AL4-WP-6 Chaos / AL4-WP-7 Stress). Provisional view: Option A.

Executor advisory, evidence-backed: **support Option A.**

Evidence gathered against the remaining recovery candidates:

1. **The chaos/stress estate is not recovery-ready.**
   `chorais/chaos/*` and `chorais/stress/*` are mounted only from
   `chorais/web/app.py` (lines 84–85) — the legacy duplicate web-surface
   layer whose `runtime`/`health`/`auth_stub` route modules were retired
   in P7 Stage 4A/4B. The governed origin (`sutarti/web/api.py`,
   `create_sutarti_api`) serves no chaos or stress routes; `/api/mesh/chaos/stats`
   remains P6-pinned ABSENT in `test_sutarti_p6_surface_truthfulness_x146.py`.
   No active serving entry imports `chorais.web.app`.

2. **Authorisation model competes with WS-3.**
   Both endpoint modules authorise via body-declared
   `enforce_permission(envelope, ...)` (14 sites in chaos_endpoints.py,
   12 in stress_endpoints.py) — the exact pattern the Authority ruled
   truthfulness-negative for D1 in AD-P7-WP7-REVIEW-01 R-2. Zero use of
   `require_permission`/`ROUTE_PERMISSIONS` (AL4-MESH-AC-8 would fail
   without redesign).

3. **Simulation is unlabelled and surfaces are mutating.**
   `mesh_chaos_engine.py` performs "Node failure simulation" with a
   module-level scenario store; endpoints are POST scenario-creation
   surfaces (`POST /api/mesh/chaos/scenarios/*`). R-6 requires visible
   simulated/observed/measured distinction; the GET-only/read-only
   demonstration-surface discipline would require a redesign, not a port.

4. **§8 exception test not met.** Alpha success does not demonstrably
   depend on resilience/fault-recovery/load demonstrations that the
   existing surfaces cannot communicate: Telemetry → Fabric → Performance
   now demonstrate Observe/Understand/Trace/Explain/Measure on the
   governed origin, all truthful-unknown compliant (inherited invariant
   run: 136 passed).

Conclusion: Option B is two redesigns (new governed surfaces, WS-3
authorisation, R-6 labelling, real producers), not an extension of
existing recovery. Chaos/Stress are best routed as future enhancement
work under a dedicated commission (D7→DPI-WP-1 precedent), with R-6/R-7
preconditions remaining binding. Await AD-AL4-CLOSE-01.

No estate changes made under this advisory. Session-log §12 and the
determination record are uncommitted pending Authority instruction.

---

## §13 — AD-AL4-CLOSE-01 executed: DEMO-AL:4 CLOSED; future concerns filed (2026-11-24)

Determination recorded verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL4-CLOSE-01.md`.

The Authority accepted the §12 advisory (§8 exception threshold not met)
and closed DEMO-AL:4. Executor direction: file DX-FC-CHAOS-01 and
DX-FC-STRESS-01 via the standard Fugue future-concern process.

### Future-concern filings

- `.fugue/future/dx/DX-FC-CHAOS-01-chaos-capability-recovery.md` —
  provenance chain (WP7-D5 DEFER → R-6 → AL4-WP2 MP-1..6 → close-or-extend
  → AD-AL4-CLOSE-01), original assessment findings (legacy web-layer
  mounting, P6 pin, orphaned `chorais/runtime/chaos/` estate with zero
  importers, unlabelled simulation, POST-mutation surfaces), truthfulness
  concerns, R-6 labelling requirements, WS-3 authorisation redesign
  requirements, non-admission rationale, 8 recovery prerequisites,
  non-reopening clause.
- `.fugue/future/dx/DX-FC-STRESS-01-stress-capability-recovery.md` —
  provenance chain (WP7-D6 DEFER → R-7 → close-or-extend →
  AD-AL4-CLOSE-01), original assessment findings (fully-synthetic load
  generation via in-process request simulators, legacy web-layer mounting,
  envelope-body authorisation, related R-5-rejected archived performance
  contract), runtime-vs-simulation concerns, evidence requirements
  (AL4-WP-5 pattern), authorisation redesign requirements,
  non-admission rationale, 8 recovery prerequisites, non-reopening
  clause.
- `.fugue/future/dx/future-concerns.md` — new "Routed from DEMO-AL:4
  (2026-11-24)" index section added, mirroring the ECOS-E routing
  precedent; shared recovery prerequisites recorded.

### Final recovery register (per AD-AL4-CLOSE-01 §7)

Telemetry RECOVERED · Fabric RECOVERED · Performance Evidence RECOVERED ·
Mesh Authority RATIFIED · Archived Mesh Estate DISPOSITIONED · Distributed
Estate NOT RECOVERED · Chaos FUTURE CONCERN · Stress FUTURE CONCERN.

### Programme state

DEMO-AL:1 CLOSED · DEMO-AL:2 CLOSED · DPI-WP-1 CLOSED · DEMO-AL:4 CLOSED.
Next authority event: DEMO-AL:3 (Runtime Alignment) opening determination.
Session-log §12–§13, both AUTHORITY records, and both DX-FC filings are
uncommitted pending Authority instruction.

---
