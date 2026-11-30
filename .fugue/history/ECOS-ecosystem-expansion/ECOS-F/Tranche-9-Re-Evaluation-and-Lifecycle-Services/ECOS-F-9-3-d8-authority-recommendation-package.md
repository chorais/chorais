# ECOS-F:9:3 — D-8: Authority Recommendation Package

> Deliverable of ECOS-F:9:3 (commission §5 D-8; specification only, no
> implementation). Executor: Fugue agent · Date: 2026-11-27. Commission
> questions served: AC-9-3-9, AC-9-3-10; successor direction.
>
> **Status: RECOMMENDATION PACKAGE** — PROPOSED, not ratified.

## 1. Specification findings (SF-9-3)

- **SF-9-3-1 — Machinery estate complete.** D-1..D-3 complete the
  normative machinery specification for LC-1 (stimulus: ST-9/SA-9/
  SIF-9/SCR-9), LC-4 (scheduling: SCH-9/TRG-9/TC-9/RIC-9) and LC-2/
  LC-5/LC-6 (review: RVW-9/RST-9; projection: PRJ-9; progression:
  SPR-9). With :9:2's engine-side estate, the F:9 specification estate
  is COMPLETE at specification grade (SC-1).
- **SF-9-3-2 — Zero-grant invariant held at clause level everywhere.**
  Every machinery surface closes its output space (SCR-9-2, SCH-9-3,
  TRG-9-2, PRJ-9-5, RST-9-A, SPR-9-1) and contains no path that
  effects an authority change. The two-tier record/authority
  separation (SPR-9-1) is the structural mechanism holding SR-1
  across machinery — the specification analogue of REQ-9-05.
- **SF-9-3-3 — Determinism engineered by pinning.** All timing is
  pinned-not-consulted (TC-9-2), schedule/trigger/projection evaluation
  is deterministic over certified state (SCH-9-4, TRG-9-4, PRJ-9-3),
  and stimulus idempotency (SIF-9-6, SCR-9-4) makes repeated triggers
  record-producing rather than re-evaluating. M7-3 is implementable
  without exception.
- **SF-9-3-4 — Integration estate complete.** D-4 completes S-3:
  Understanding enters exclusively as read-only, admitted,
  provider-neutral, use-time-trust, replay-pinned typed-reference
  consumption (UCC-9/LIC-9/BPC-9/UIO-9). The narrowed digest-claim
  posture (VL-10 lineage) is inherited explicitly (UCC-9-6).
- **SF-9-3-5 — Closed spaces everywhere.** Stimulus classes
  (ST-9-1..7), review states (RST-9-1..5), handling outputs (SCR-9-2),
  schedule outputs (SCH-9-3) and progression rules (SPR-9-3) are all
  closed with typed fail-closed defaults — no silent behaviour exists
  in the machinery specification.
- **SF-9-3-6 — Pause gates restated in machinery terms.** BX-9-6 is
  operationalised as inadmissibility (SA-9-7) and unspecified-in-force
  scheduling elements (TC-9-6); thirteen pauses remain UNLIFTED and
  unchanged.

## 2. Certification findings (CF-9-3)

- **CF-9-3-1 — Extension-by-demonstration.** The F:9 certification
  model adds demonstrations against the existing CP4-C1..C8 component
  set (CEM-9-1); **no new certification family; no CP-5** (explicit
  determinations, D-5 §4).
- **CF-9-3-2 — Complete M7↔CP4 mapping.** Every M7-n maps to
  exercised components, required demonstrations (CD-9-1..10) and
  acceptance evidence; every CP4-C1..C8 relationship is documented
  (D-5 §2/§3).
- **CF-9-3-3 — Certification gate conditions fixed.** M-7 certification
  requires complete demonstrations + CP4-C5 floor re-demonstration
  (unchanged) + assembly (:9:6) + independent validation (:9:V-01)
  (CEM-9-5).
- **CF-9-3-4 — FCQR-8-03 answered at evidence level.** PV-9-1..5 fix
  what F:9 claims (provider-neutral, branch-free, lineage-invariant)
  and what it does not claim (multi-provider variance assurance),
  without scope absorption (D-6).

## 3. Evidence findings (EF-9-3)

- **EF-9-3-1 — Four-class evidence estate defined** (EV-9-B/X/C/V)
  with routed production across :9:4/:9:5/:9:6/:9:V-01 (D-7 §2).
- **EF-9-3-2 — Validation examination modes for lifecycle behaviour
  fixed** (five modes: reproduction of machinery chains, zero-grant
  inspection, lineage audits, trust-separation scans, refusal
  exercises — D-7 §1 EV-9-V-2).
- **EF-9-3-3 — FCQR-8-04/06/08 consumed as design guidance only**;
  ownership unchanged (DX/GOV/RC); non-tautological, externally
  baselined, conditionally-built evidence preferred by construction
  guidance.

## 4. Conformance check (AC-9-3-9)

All new identifier families (ST-9, SA-9, SIF-9, SCR-9, SCH-9, TRG-9,
TC-9, RIC-9, RVW-9, RST-9, PRJ-9, SPR-9, UCC-9, LIC-9, BPC-9, UIO-9,
CEM-9, CD-9, AE-9, PV-9, EV-9, SF-9-3, CF-9-3, EF-9-3, R-9-3) are
distinct from all existing corpus families (REQ-9/RI/RO/PO/LC/NSR,
SP/V/PR/CS/RP/FM/B/IP/IX/BV/INV/M6/M7/CP4-C/P/S/BC/R-AGG/RC/EX/BX/SR/
DA-FC, AS, UUC, E/EB). Per-deliverable conformance checks report zero
conflicts with BX-9-1..BX-9-9 and SR-1..SR-7 (AC-9-3-9: PASS posture,
candidate grade). No settled boundary, ownership or governance
determination was reopened (commission §3).

## 5. Risks (R-9-3)

- **R-9-3-1 — Machinery authority gravity.** Lifecycle machinery
  vocabulary (states, progression, review) historically attracts
  determination authority (governance-vocabulary gravity, R-9-2-2
  carried). Mitigation: the two-tier separation (SPR-9-1) and closed
  output spaces; residual risk remains for :9:5 realisation.
- **R-9-3-2 — Timing-pin completeness.** Any implementation- accidental
  wall-clock or environment read would breach determinism (M7-3).
  Mitigation: TC-9-2 as a verifiable obligation; evidence mode EV-9-V-2(a).
- **R-9-3-3 — Evidence tautology recurrence.** The F:8 validation
  showed tautological and unconditional evidence patterns; the design
  guidance (FCQR-8-04/06/08) mitigates but the residual risk transfers
  to :9:4/:9:5 evidence construction.
- **R-9-3-4 — FCQR-8-03 scope gravity.** The answered evidence level
  (PV-9) may be misread as authorising provider work. Mitigation: D-6
  scope paragraph; BX-9-4/BX-9-9 unchanged.

No new routed concern is opened; no CR-3 disposition is required at
this time.

## 6. Recommended implementation sequencing (AC-9-3-10)

- **:9:4 — RE-EVALUATE Engine Realisation (S-1).** Implement the REVAL
  request model, input assembly (RI-1..RI-6/A-1..A-7), evaluation,
  closed outcome production (RO-1..RO-5/PO-1..PO-10), governance
  routing and pinned replay — atop the certified :7:3 foundations and
  the F:8 Understanding estate. Candidate namespace registration
  (`ecos/reeval`) is an implementation-stage act for this work unit
  (AD-9 of AUTHORITY-ECOS-F-9-2-REVIEW-01 posture). Evidence:
  EV-9-B-1..3, EV-9-X-4.
- **:9:5 — Lifecycle Machinery and Integration Realisation (S-2/S-3).**
  Implement stimulus handling, scheduling/triggers, review instances,
  projections and progression records per D-1..D-3, and the S-3
  consumption contracts per D-4. Evidence: EV-9-B-4..5, EV-9-X-1..3,
  EV-9-C-2/3 completion.
- **:9:6 — Certification Assembly.** Assemble the CP-4-extension
  certification package per D-5 (traceability matrix, CD-9-1..10,
  CP4-C5 revalidation, no CP-5).
- **:9:V-01 — Independent Validation.** Disproof-favouring validation
  per EV-9-V.

This sequencing follows the adopted planning baseline
(:9:4/:9:5 → :9:6 → :9:V-01) unchanged; it sequences within it, it does
not re-divide it.

## 7. Recommended successor direction

- The next eligible Authority action following acceptance of this work
  unit is **AUTHORITY-ECOS-F-9-4-COMMISSION-01** for implementation
  activity within the completed specification estate (commission
  Successor Direction). **:9:4 remains PROPOSED — NOT OPENED**;
  opening it is an Authority act.
- At :9:4 commissioning, the Authority may wish to rule on the
  `ecos/reeval` namespace registration (D-1 :9:2 PROPOSED posture) and
  the :9:4/:9:5 division-of-content recommendation (§6) — both are
  Authority decisions, executor-recommended only.

## 8. Finding

**F-9-3-D8-1.** The specification estate for ECOS-F:9 is complete at
specification grade (SC-1): engine (accepted :9:2), machinery (this
work unit D-1..D-3), integration contracts (D-4), certification model
(D-5), FCQR-8-03 answer (D-6) and evidence architecture (D-7) — with
zero conflicts against the ratified perimeter (SC-2..SC-4 satisfied;
AC-9-3-10 satisfied). M-7 remains unachieved and becomes achievable
through :9:4/:9:5/:9:6/:9:V-01. The Authority can confidently consider
transitioning F:9 from specification activity to implementation
activity (SC-5).

*End of D-8.*
