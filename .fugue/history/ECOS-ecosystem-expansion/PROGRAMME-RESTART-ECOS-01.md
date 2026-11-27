# Programme Restart — ECOS

> Authoritative Fugue record (Priority 1 evidence).
> Record type: PROGRAMME-RESTART-ECOS-01 (FM-M5 restart act).
> Program: ECOS (ECOS-ecosystem-expansion).
> Transition: OPEN · DORMANT → OPEN · INTER-TRANCHE.
> Executed 2026-11-27 under executor authority acting on the Authority
> commission **RESTART-ECOS-01** — the ECOS Programme Restart and Part-II
> Reconciliation Tranche direction.
>
> This act is a recording act executed under recorded commission authority.
> It consumes the dormancy record; it amends no doctrine, no ADR, no
> certified behaviour, and no standing pause.

Status: EXECUTED
Date: 2026-11-27
Authority: Programme Authority (Tech Lead) — commission RESTART-ECOS-01
("ECOS Programme Restart and Part-II Reconciliation Tranche, ECOS-F:POST-7-RESTART")
Act class: FM-M5 Programme Restart (DORMANT → OPEN · INTER-TRANCHE)

## 1. Dormancy record consumed

`.fugue/state/ecos/programme-dormancy.md` (PROGRAMME-DORMANCY-ECOS-01,
created 2026-11-22). The marker has been retired from the live state
domain and preserved **verbatim** at:

```text
.fugue/history/ECOS-ecosystem-expansion/PROGRAMME-DORMANCY-ECOS-01.md
```

No content of the dormancy record is altered by this act. Its recorded
residual item — "Lattice Tranche 7:1 uncommitted working state (repository
signal 2026-11-22)" — was subsequently resolved by the REGISTRY-ARCHITECTURE
preservation and closure chain (below) and by FCQR XM8 re-freeze; see §3.

## 2. Restart conditions satisfied

The dormancy record's restart conditions, checked against recorded state:

- **R1 — HOLD.** A recorded authority act directly directs ECOS
  reactivation: the RESTART-ECOS-01 commission directs programme restart
  and opening of reconciliation tranche ECOS-F:POST-7-RESTART.
- **R2 — DOES NOT HOLD (recorded, for completeness).** The ALPHA-DEMO
  closure determination did not select ECOS reactivation (ALPHA-DEMO
  programme review 2026-11-25: MISSION ACHIEVED, COMPLETE, CLOSED,
  HISTORICAL — FCQR successor concerns routed to the FCQR register, not
  to ECOS). This condition is recorded as NOT the basis of this restart.
- **R3 — HOLD.** A recorded authority determination establishes that
  remaining ECOS-scope work is required and cannot be consumed by any
  other open programme. Basis (consumed by reference):
  `ECOS-F/ECOS-F-post-closure-realignment-report-01.md` §4 — the
  remaining ECOS-F Part-II scope (understanding services; runtime &
  lifecycle owed item RE-EVALUATE engine deferred from ECOS-F:7:3;
  advanced repository capabilities OP-1..OP-16; programme-level
  certification CP-F) is not covered by any open programme or FCQR
  successor initiative (SI-1..SI-4 own distributed runtime, external
  delivery, DX and presence concerns, not ECOS-F Part-II scope); and
  FCQR-CURRENT-STATE records "G-7 ECOS Reactivation" as invalid as a
  work grouping — reactivation remains an ECOS-authority matter.

## 3. State acknowledged since dormancy (consumed, not amended)

- **REGISTRY-ARCHITECTURE FORMALLY CLOSED 2026-11-26** by
  `AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01` (verbatim:
  `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/
  AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01.md`) with closure review
  `AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-REVIEW-01`; certified realised
  architecture preserved at commits **Chorais
  c588f9b7f21243fb3e15dc7464d3b52accf715db** and **Lattice
  68f3ae61f70977a72ae80aa5e1a515fb2a293db3** (verified by exact hash in
  the closure determination); adopted corpus **ADR-0151..ADR-0159**;
  conformance models **D-CON-1/D-CON-2/D-CON-3**. Executor-final reviews:
  `AUTHORITY-REAL-LAT-FINAL-REVIEW-01`, `AUTHORITY-REAL-CHO-FINAL-REVIEW-01`.
  The dormancy marker's residual item "Lattice Tranche 7:1 uncommitted
  working state" is subsumed by this preservation (the Lattice estate was
  committed and preserved at the preservation commit).
- **Register revision posture:** the contract register moved Revision 11
  → 12 during REGISTRY-ARCHITECTURE with full regeneration (RA session-log
  §26); Revision 11 remains supported for old-revision conformance
  exercise. Successor ECOS work generates against Revision 12.
- **ALPHA-DEMO and DEMO-ALIGNMENT:** HISTORICAL — MISSION ACHIEVED;
  ALPHA READINESS = READY (AD-ALPHA-DEMO-PROGRAMME-REVIEW-01;
  AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01, both 2026-11-25).
- **FCQR:** OPEN · ACTIVE · AUTHORITATIVE
  (`.fugue/future/fcqr/FCQR-CURRENT-STATE.md`); 29 OPEN / 2 CLOSED;
  **XM8 re-frozen 2026-11-25, digest c9561e06…** — the ECOS debt-register
  §E3 item (XM8 hash reconciliation, freeze event expected at programme
  closure) is thereby RESOLVED; the dormancy record's residual is updated
  by citation only (the preserved dormancy copy is not mutated).
- **ECOS-F closure posture unchanged:** ECOS-F CLOSED at :7 (CP-4 and M-5
  achieved and validated; :7:0–:7:5 and :7:V-01 closed; six PASS closure
  review findings; thirteen ECOS-F standing pauses UNLIFTED; doctrines
  D-1..D-7 in force; P-CON-01..P-CON-07 binding).

## 4. Effect of this act

- ECOS programme state: **OPEN · INTER-TRANCHE** (live state domain
  `.fugue/state/ecos/` — the dormancy marker is retired; the
  prior-tranche reference records ECOS-F:7 as the last closed tranche).
- No tranche is opened by this act. Tranche opening is a separate act:
  the reconciliation tranche **ECOS-F:POST-7-RESTART** is opened under
  the same commission (see `.fugue/state/ecos/active-tranche.md` and the
  tranche-open summary in the tranche records directory).
- Standing pauses: all thirteen ECOS-F standing pauses carried forward
  **UNLIFTED**. P-CON-01..P-CON-07, ADR-RX-01, O-R10, DP-7 claim
  boundary, B1–B9, the certified-corpus freeze (ADR-0151..ADR-0159) and
  D-CON-1 stage discipline CR-1..CR-9 remain in force, unchanged.
- Dormant successor topology ECOS-G/ECOS-H/ECOS-I remains **NOT OPENED**
  (charters not generated); topology amendments require recorded authority.

## 5. Records acts executed with this act (additive)

- Promotion copy of the dormancy marker filed (above) — discharges the
  records act owed per the dormancy marker's promotion note (FC-6).
- This restart record filed.
- Programme registry (`.fugue/programmes/INDEX.md`) refreshed: ECOS row
  moved OPEN · DORMANT → OPEN · ACTIVE-TRANCHE at refresh 51; the stale
  REGISTRY-ARCHITECTURE active-tranche row repaired per R-4 (state domain
  wins: FORMALLY CLOSED) with the refresh-50 row preserved losslessly.
- ECOS state domain updated: `active-tranche.md` created (ECOS-F:POST-7-
  RESTART); prior-tranche supersession preserved losslessly at
  `ECOS-F/state/prior-tranche-ECOS-F-7-superseded.md`; tranche-map
  restart addendum appended (additive).

## 6. Non-authorisations

This act grants no implementation authority, no doctrine contact, no
pause lift, no discovery/federation runtime construction, no trust
propagation, no identity aliasing, no provider onboarding, and no
opening of ECOS-G, ECOS-H or ECOS-I. The next constitutional decision
(tranche commission beyond the reconciliation tranche, if any) is
reserved to the Authority on the evidence of the reconciliation
deliverables.

*End of restart record.*
