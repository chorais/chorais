# DX-FC-STRESS-01 — Stress Capability Recovery

FUTURE CONCERN RECORD

Concern ID:
DX-FC-STRESS-01

Title:
Stress Capability Recovery

Status:
OPEN

Classification:
Future Programme Concern (DX future capability concern)

Origin:
AD-AL4-CLOSE-01 §4–§5 — reclassified from DEMO-AL:4 deferred
recovery candidate (WP7-D6, R-7 DEFER) to future concern by
authority determination
(`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL4-CLOSE-01.md`,
2026-11-24)

Lineage:
DEMO-ALIGNMENT / Capability Alignment / Deferred recovery intake

Authority:
Programme Authority, DEMO-ALIGNMENT

Consumer:
Future DX capability evaluation (uncommissioned)

---

## Context

The Authority determined under AD-AL4-CLOSE-01 that Stress Recovery
shall NOT be executed as a DEMO-AL:4 work package, accepting the
executor advisory (session-log §12) that the estate would require
substantial redesign rather than straightforward recovery, and that
the §8 exception threshold of AD-AL4-CLOSE-OR-EXTEND-01 was not met.

Original disposition chain preserved:

```text
P7-WP-7 WP7-D6 ............ DEFER TO DEMO-AL:4
AD-P7-WP7-REVIEW-01 R-7 ... binding preconditions recorded
AL4-WP2-COMMISSION-01 ..... MP-1..MP-6 preconditions adopted
AD-AL4-CLOSE-OR-EXTEND-01 . extension declined (provisional)
Executor advisory §12 ..... evidence-backed support for closure
AD-AL4-CLOSE-01 ........... FUTURE CONCERN (this record)
```

The Platform Authority recorded under R-7 that stress capability is
demonstration-positive and that future recovery should preferentially
build upon real-load execution paths where available.

---

## Original Assessment Findings (evidence only)

Recorded during DEMO-AL:4 close-out reconnaissance; not repaired, not
resolved, carried as starting evidence for any future stress work:

- The active stress estate resides in `chorais/stress/`
  (`stress_endpoints.py`, `stress_adapter.py`, `stress_models.py`,
  `mesh_stress_engine.py`), mounted ONLY from `chorais/web/app.py:84`
  — the legacy duplicate web-surface layer whose sibling route
  modules were retired in P7 Stage 4A/4B
  (AD-P7-PHASE4-COMPOSITE-01). No active serving entry imports
  `chorais.web.app`.
- The governed origin (`sutarti/web/api.py`, `create_sutarti_api`)
  serves NO stress routes; no stress path appears in
  `ROUTE_PERMISSIONS`.
- The engine is FULLY SYNTHETIC: load is produced by
  `_simulate_request`, `_simulate_latency_request` and
  `_simulate_resource_constrained_request`
  (`chorais/stress/mesh_stress_engine.py:289-318`) — in-process
  simulated request generators, not load against real execution
  pathways.
- Results accumulate in a module-level scenario store; scenario
  creation and execution are POST mutation endpoints
  (`POST /api/mesh/stress/*`, prefix `/api/mesh/stress`).
- Related retired estate: `chorais/performance/stress_engine.py`
  persists outside the archived performance estate; the archived
  mesh performance dashboard contract (routing latency, fastlane
  hit rates) was R-5-rejected and NOT adopted by AL4-WP-5.
- The archive assessment (AL4-WP2-ARCHIVE-REVIEW.md) established
  `RECOVER-AS-IS = 0` across the archived estate generally; stress
  inherits that finding.

---

## Runtime-vs-Simulation Concerns

- Every load figure the current engine can produce is simulated:
  latency, throughput and resource-constrained behaviour are
  generated in-process, never observed against real subsystems.
- R-7 (binding) prefers real-load execution pathways; the current
  estate has no pathway that executes real work under load.
- Presenting simulated load results as platform scale/resilience
  evidence would violate DA-P1 and the AL4-WP-5 evidence model
  (observed values or labelled derivations only).

---

## Evidence Requirements

Any future recovery shall satisfy:

1. Load figures derived from real execution activity, or
2. explicitly-labelled synthetic activity, clearly distinguished
   from observed outcomes (R-7 binding); and
3. evidence-chain traceability in the AL4-WP-5 pattern:

```text
Metric
  ↓
Evidence
  ↓
Runtime Source
```

4. an unavailable register for any scale/resilience metric lacking
   a real producer (AL4-PERF-AC-4 pattern).

---

## Authorisation Redesign Requirements

- Current authorisation is body-declared
  `enforce_permission(envelope, ...)` (12 call sites in
  `stress_endpoints.py`) — the envelope-body pattern ruled
  truthfulness-negative for D1 in AD-P7-WP7-REVIEW-01 R-2.
- Zero use of the WS-3 unified model (`require_permission` /
  `ROUTE_PERMISSIONS`); `AL4-MESH-AC-8` would fail without redesign.
- Any recovered surface must be re-homed onto the governed origin
  (`sutarti/web/api.py`) with registered READ-governed routes;
  stress-execution mutations, if retained, require explicit authority
  treatment (EXECUTE-governed or excluded from demonstration scope).

---

## Rationale for Non-Admission to DEMO-AL:4

- Recovery-ready prerequisites do not exist: wrong serving layer,
  competing authorisation model, fully-synthetic load generation,
  POST-mutation surfaces.
- Alpha success does not demonstrably depend on load demonstrations
  (AD-AL4-CLOSE-OR-EXTEND-01 §8 exception test not met).
- The delivered capability chain (Telemetry → Fabric → Performance)
  already demonstrates Observe / Understand / Trace / Explain /
  Measure on truthful foundations; performance evidence exists via
  AL4-WP-5 without synthetic load.
- Option B extension would have been two redesigns, not an
  extension of existing recovery momentum (executor advisory §12).

---

## Recovery Prerequisites

A future stress recovery commission shall require, at minimum:

1. A dedicated authority commission (D7 → DPI-WP-1 precedent); no
   admission via general tranche intake.
2. WS-3-conformant authorisation on the governed origin; no
   envelope-body permission declarations.
3. Real-load pathways preferred (R-7): load against actual runtime
   execution, with any synthetic activity explicitly labelled.
4. Evidence-chain traceability per the AL4-WP-5 model; no
   simulated/mocked metric presented as runtime data (R-5 heritage).
5. GET-only read-only presentation discipline for demonstration
   surfaces; stress-execution mutations separately governed or
   excluded.
6. Truthful Unknown handling where no producer exists.
7. Disposition of `chorais/performance/stress_engine.py` and the
   relationship to the R-5-rejected archived performance contract
   before any implementation work.
8. Coordination with DX-FC-CHAOS-01 where simulated activity
   labelling, authorisation redesign and governed-origin re-homing
   are shared concerns.

---

## Non-Reopening Clause

This record does not reopen DEMO-AL:4 (CLOSED), P7, or any other
programme. It exists solely as a future-programme intake candidate.
No delivery work is authorised by this record.
