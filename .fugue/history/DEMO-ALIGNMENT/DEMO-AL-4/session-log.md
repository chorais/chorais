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
