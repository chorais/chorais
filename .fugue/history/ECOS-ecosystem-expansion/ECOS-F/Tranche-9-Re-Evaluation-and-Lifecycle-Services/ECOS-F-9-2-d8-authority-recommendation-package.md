# ECOS-F:9:2 — D-8: Authority Recommendation Package

> Deliverable of ECOS-F:9:2 (commission §5 D-8; specification only).
> Executor: Fugue agent · Date: 2026-11-27. Acceptance criteria served:
> AC-9-2-8; SC-5 posture.
>
> **Status: RECOMMENDATION.** Nothing herein is an authority act. All
> recommendations await Authority review (PROPOSED — NOT OPENED).

## 1. Specification findings

| # | Finding |
|---|---|
| SF-1 | RE-EVALUATE is normatively specified as a governed, single-node, non-granting engine: REVAL request model (D-1), zero-grant-path requirement (REQ-9-05), closed outcome space (D-3), governance routing for every outcome (REQ-9-04) — the architectural realisation of SR-1 |
| SF-2 | Six input classes (RI-1..RI-6) with seven common admissibility rules (A-1..A-7) cover the commissioned input enumeration and bind every input to the certified, provenance-monotonic, use-time-trust, pause-respecting posture |
| SF-3 | The outcome space is closed and fail-closed: five valid classes (RO-1..RO-5) and ten prohibitions (PO-1..PO-10); any uncovered condition produces RO-5 and never defaults to a granting behaviour |
| SF-4 | The lifecycle model (LC-1..LC-6) is closed: every lifecycle arrow terminates in a record, a re-evaluation outcome, or a governance act — the scope-aggregation watch item (R-AGG-1) is answered structurally, not only by exclusion lists |
| SF-5 | All ratified constraints are expressed in normative language (NSR-1..NSR-7 + BX-9 mapping table) with zero conflicts across the estate (D-5 conformance check) |
| SF-6 | Every milestone condition M7-1..M7-10 maps to specification clauses, named implementation obligations (:9:4/:9:5) and evidence obligations; :9:6/:9:V-01 carry the M7-10 posture (D-6) |

## 2. Risks

| # | Risk | Mitigation |
|---|---|---|
| R-AGG-1..R-AGG-5 | Standing F:9 aggregation-risk register (adopted AD-6, AUTHORITY-ECOS-F-9-1-REVIEW-01) | Carried unchanged; the structural closure of the lifecycle model (SF-4) reduces R-AGG-1 exposure at specification grade |
| R-9-2-1 (new) | **Determinism exposure:** M7-3 requires deterministic outcomes, but lifecycle machinery introduces potential nondeterminism sources (resolver state, wall-clock scheduling, external stimulus timing) | REQ-9-03 requires every nondeterminism source to be pinned into the replay context or excluded from evaluation inputs; :9:3 must extend the same discipline to the S-2 schedule/stimulus models; :9:4 must demonstrate it |
| R-9-2-2 (new) | **Governance-vocabulary gravity:** "review" and "reconsideration" (LC-2/LC-3) adjoin governance vocabulary; specification language could drift toward decision semantics | LC-3 fixes reconsideration as a governance-side act; SR-1/NSR-1 and PO-1/PO-5 close the drift; SD-2 of the :9:1 review bars perimeter revisits except through Authority routing |
| R-9-2-3 (new) | **Namespace proposal exposure:** the `ecos/reeval` candidate namespace (D-1) is a Registry-Seam-visible design decision deferred to :9:4 | Kept explicitly PROPOSED and implementation-stage; registration follows the :8:9 precedent; no BX-9-5 contact at specification grade |
| R-9-2-4 (new) | **Half-estate ambiguity:** realisation commissioned against the first half alone would under-specify M7-10 posture | D-6 §2 and D-7 mark the estate incomplete without :9:3; recommendation that :9:4 commissioning not precede :9:3 acceptance |

## 3. Concern inventory

- **No new CR-3 concern is opened by ECOS-F:9:2.** No specification
  clause approached a BX-9 exclusion or governing constraint in a way
  NSR-7 contact discipline required routing: the two nearest approaches
  (BX-9-1 consumption/execution distinction; reconsideration vocabulary)
  were resolved against already-ratified text (AD-4 clarification; SR-1).
- RC-1 CLOSED; RC-8-6-1 CLOSED; RC-9-0-1 CLOSED; RC-2..RC-6 UNCHANGED
  (carried posture).

## 4. Unresolved observations

None at blocker grade. Three record-keeping observations:

1. The :9:0 D-6 → :9:2 D-7 sequencing divergence (S-3 contracts and
   certification mapping placed in :9:3) — flagged in D-7 §2 for
   Authority ratification or re-division.
2. The `ecos/reeval` namespace remains PROPOSED until :9:4 (R-9-2-3).
3. Session-log §1 naming divergence (corpus "Runtime & Lifecycle
   Services" vs commission title) — carried, no action.

## 5. Recommended next Authority action

Upon review and acceptance of ECOS-F:9:2, the Authority may consider:

- **AUTHORITY-ECOS-F-9-2-REVIEW-01** — submission review and acceptance
  determination (including ratification of the specification estate and
  the D-7 division); then, upon acceptance,
- consideration of **AUTHORITY-ECOS-F-9-3-COMMISSION-01** for the second
  half of the specification estate (D-7 §2 content).

**PROPOSED — NOT OPENED.** No successor work package is opened by this
submission. ECOS-F:9 remains OPEN · ACTIVE-TRANCHE; M-7 remains
unachieved; all thirteen standing pauses remain UNLIFTED.

*End of D-8.*
