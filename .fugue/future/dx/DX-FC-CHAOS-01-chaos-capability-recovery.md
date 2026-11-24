# DX-FC-CHAOS-01 — Chaos Capability Recovery

FUTURE CONCERN RECORD

Concern ID:
DX-FC-CHAOS-01

Title:
Chaos Capability Recovery

Status:
OPEN

Classification:
Future Programme Concern (DX future capability concern)

Origin:
AD-AL4-CLOSE-01 §4–§5 — reclassified from DEMO-AL:4 deferred
recovery candidate (WP7-D5, R-6 DEFER) to future concern by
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

The Authority determined under AD-AL4-CLOSE-01 that Chaos Recovery
shall NOT be executed as a DEMO-AL:4 work package, accepting the
executor advisory (session-log §12) that the estate would require
substantial redesign rather than straightforward recovery, and that
the §8 exception threshold of AD-AL4-CLOSE-OR-EXTEND-01 was not met.

Original disposition chain preserved:

```text
P7-WP-7 WP7-D5 ............ DEFER TO DEMO-AL:4
AD-P7-WP7-REVIEW-01 R-6 ... binding preconditions recorded
AL4-WP2-COMMISSION-01 ..... MP-1..MP-6 preconditions adopted
AD-AL4-CLOSE-OR-EXTEND-01 . extension declined (provisional)
Executor advisory §12 ..... evidence-backed support for closure
AD-AL4-CLOSE-01 ........... FUTURE CONCERN (this record)
```

The Platform Authority additionally recorded under R-6 that
carefully-labelled simulation-based chaos demonstrations may provide
substantial demonstration value — the domain is demonstration-positive
but not recovery-ready.

---

## Original Assessment Findings (evidence only)

Recorded during DEMO-AL:4 close-out reconnaissance; not repaired, not
resolved, carried as starting evidence for any future chaos work:

- The active chaos estate resides in `chorais/chaos/`
  (`chaos_endpoints.py`, `chaos_adapter.py`, `chaos_models.py`,
  `mesh_chaos_engine.py`, `cascade_validation.py`), mounted ONLY from
  `chorais/web/app.py:85` — the legacy duplicate web-surface layer
  whose sibling route modules were retired in P7 Stage 4A/4B
  (AD-P7-PHASE4-COMPOSITE-01). No active serving entry imports
  `chorais.web.app`.
- The governed origin (`sutarti/web/api.py`, `create_sutarti_api`)
  serves NO chaos routes; `/api/mesh/chaos/stats` is P6-pinned ABSENT
  in `tests/unit/test_sutarti_p6_surface_truthfulness_x146.py`
  (`test_absent_capabilities_are_not_served`).
- A second, orphaned runtime chaos estate exists at
  `chorais/runtime/chaos/` (`engine.py`, `governance_endpoints.py`,
  `partition_endpoints.py`, `telemetry.py`, `websocket_handlers.py`,
  `governance_denial.py`, `partition.py`) with zero importers outside
  itself — the DP-PH4-1 deferred estate (sixteen orphaned
  runtime-chaos endpoint sites, ruled DEFER under
  AD-P7-PHASE4-COMPOSITE-01 §4).
- The engine performs UNLABELLED node-failure simulation
  (`mesh_chaos_engine.py`: "Node failure simulation") against a
  module-level scenario store; no simulated/observed/measured
  distinction exists anywhere in the estate.
- Chaos surfaces are POST scenario-creation endpoints
  (`POST /api/mesh/chaos/scenarios/*`), outside the GET-only
  read-only discipline now applied to demonstration surfaces.
- The archive assessment (AL4-WP2-ARCHIVE-REVIEW.md) established
  `RECOVER-AS-IS = 0` across the archived estate generally; chaos
  inherits that finding.

---

## Truthfulness Concerns

- Simulated failure events are indistinguishable from observed
  runtime events in the current estate — a direct DA-P1 violation
  risk if surfaced.
- Scenario results are produced by an in-process simulation engine,
  not by fault injection against real runtime pathways; presenting
  them as resilience evidence would fabricate capability.
- The estate sits outside the truthfulness-disciplined surface model
  (truthful Unknown, unavailable registers, evidence chains)
  established by DPI-WP-1, AL4-WP-4 and AL4-WP-5.

---

## Simulation-Labelling Requirements

Any future recovery shall visibly distinguish, per R-6 (binding):

```text
simulated events
observed events
measured outcomes
```

Labelling must be present in payloads, presentation surfaces and
narrative claims — not merely in documentation.

---

## Authorisation Redesign Requirements

- Current authorisation is body-declared
  `enforce_permission(envelope, ...)` (14 call sites in
  `chaos_endpoints.py`) — the envelope/envelope-body pattern ruled
  truthfulness-negative for D1 in AD-P7-WP7-REVIEW-01 R-2.
- Zero use of the WS-3 unified model (`require_permission` /
  `ROUTE_PERMISSIONS`); `AL4-MESH-AC-8` (no competing authorisation
  model) would fail without redesign.
- Any recovered surface must be re-homed onto the governed origin
  (`sutarti/web/api.py`) with registered READ-governed routes;
  mutation surfaces, if retained at all, require explicit authority
  treatment (EXECUTE-governed or removed).

---

## Rationale for Non-Admission to DEMO-AL:4

- Recovery-ready prerequisites do not exist: wrong serving layer,
  competing authorisation model, unlabelled simulation, POST-mutation
  surfaces.
- Alpha success does not demonstrably depend on chaos demonstrations
  (AD-AL4-CLOSE-OR-EXTEND-01 §8 exception test not met).
- The delivered capability chain (Telemetry → Fabric → Performance)
  already demonstrates Observe / Understand / Trace / Explain /
  Measure on truthful foundations.
- Option B extension would have been two redesigns, not an
  extension of existing recovery momentum (executor advisory §12).

---

## Recovery Prerequisites

A future chaos recovery commission shall require, at minimum:

1. A dedicated authority commission (D7 → DPI-WP-1 precedent);
   no admission via general tranche intake.
2. WS-3-conformant authorisation on the governed origin; no
   envelope-body permission declarations.
3. R-6-conformant simulated/observed/measured labelling as a
   first-class design element.
4. Either real fault-injection pathways against runtime state, or
   explicitly-labelled simulation confined to demonstration surfaces.
5. GET-only read-only presentation discipline for demonstration
   surfaces; mutation pathways separately governed or excluded.
6. Truthful Unknown handling where no producer exists.
7. P6 pin supersession for `/api/mesh/chaos/stats` with an authority
   citation, if that path is commissioned.
8. Disposition decision for the orphaned `chorais/runtime/chaos/`
   estate (recover as design input, archive, or retire) before any
   implementation work.

---

## Non-Reopening Clause

This record does not reopen DEMO-AL:4 (CLOSED), P7, or any other
programme. It exists solely as a future-programme intake candidate.
No delivery work is authorised by this record.
