# E3-R-D4 — Governance Boundary Review (§5 Specific Verifications)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-3-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §6, deliverable E3-R-D4 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-3 Review Candidate Generation
- **Scope:** §5 specific verifications — Candidate ≠ Governed Outcome · Candidate ≠ Assertion · No Promotion/Approval/Assertion Path · Duplicate handling · De-duplication · Governance intake replay · Review questions E3-RQ-7, E3-RQ-8
- **Ground truth:** `lattice/internal/stimulus/behaviour/candidate.go` (closed status set L81–102, kind allow-list L76–79, reserved metadata L396–404, ledger boundary refusals L271–307, audit check 5 L708–714), package-wide source inspection, `candidate_test.go` (RAT-E3-F3, F4, F5, F6, I2, I5)

---

## 1. E3-RQ-7 — Has Governance remained outside the runtime? **YES**

The runtime produces a **recorded handoff**, never a governance act. Four structural facts, each executable:

1. **No decision vocabulary exists.** `GovernanceIntake` carries exactly {IntakeID, CandidateID, Disposition, At} with `Disposition` closed to `Recorded` (L158–170). There is no approver field, no decision field, no outcome field — not merely unset, but absent from the type.
2. **No governance state is producible.** The `CandidateStatus` set is closed at exactly two values (L89–97); the only persistable one is `GovernanceIntake`. The ledger refuses any other status by typed ET-1 (RC-3, L279–282) — a candidate cannot be recorded as approved, promoted, adopted or asserted because **no such state exists in the type system**.
3. **No governance metadata passes through.** The seven reserved keys (`approved`, `promoted`, `adopted`, `asserted`, `governance-decision`, `governance-disposition`, `governance-outcome`) are refused at proposal validation (RC-4, L421–426) — commission §13's "governance metadata accepted" automatic failure condition is executable and refuting (`TestRATE3F5GovernanceMetadataInjected` PASS).
4. **No governance code path exists.** Package-wide inspection of `internal/stimulus/behaviour/`: every occurrence of Approve/Promote/Adopt/Assert vocabulary is either (a) a refusal message or comment citing its own prohibition, or (b) the WS-E-2 `governanceContract` fixture — an F-6 Governance *notifier* that observes governance acts, exercises none. No function in the package issues, records or transforms a governance decision.

Gate E (has Governance remained outside the runtime?) is answered structurally: the runtime's only governance-adjacent output is the intake handoff fact, whose identity is *derived* from the candidate — governance cannot even be *reached* by asserting an intake (`deriveIntakeID` mismatch refused at ledger and replay). `TestRATE3I5EvolutionConsumptionBoundary` verifies the downstream boundary: candidates are consumable by future evolution work, but consumption is not performed here.

## 2. Candidate ≠ Governed Outcome — **structurally enforced**

- The candidate path's only durable output is `ReviewCandidate` at `CandidateStatusGovernanceIntake` with disposition `Recorded` — a handoff fact. The `Governed` outcome class is emitted only by Governance-notifier contracts under WS-E-2 classification (F-6), a path the candidate production never touches (production consults only `OutcomeCandidate`-class contracts, RC-1).
- Audit check 5 classifies any governance outcome state in the candidate estate as an **architecture defect** (L708–714) — the boundary is continuously re-verified, not merely asserted once.
- Replay refuses non-intake statuses by name ("a state WS-E-3 cannot produce", L572–575).
- The three-resolution model is closed: RT-4 candidate at intake, F-5 Operational suppression, loud refusal — no fourth path emits a Governed outcome (AC-E3-8, AC-E3-10).

## 3. Candidate ≠ Assertion — **structurally enforced**

- The proposal kind is allow-listed to `CandidateKindReview` (L79, L413–416): any other kind is refused before identity derivation. `TestRATE3F4ReviewCandidateBecomesAssertion` proves the refusal.
- No assertion-producing code exists in the WS-E-3 estate — the derivation chain terminates at candidacy + intake; there is no successor state to assert into.
- The candidate ledger stores only `FamilyReview` candidates (family refusal WS-E3-E1, L275–278); Derived-Assertion production (F-2 territory, WS-D generation) is a different family and a different layer entirely — commission §2's explicit limitation is preserved (`TestWSER3CandidateScopeF4Only` PASS; `TypeDerivedAssertionProduced` routing untouched in the frozen WS-E-1 estate).

## 4. No Promotion Path · No Approval Path · No Assertion Path — **verified**

| Path | Search | Result |
|---|---|---|
| Promotion | Package-wide source inspection (`Approv|Promot|Adopt|Assert`); `CandidateStatus` set; reserved metadata keys | **None.** Vocabulary appears only in prohibition messages/comments and the F-6 fixture contract name. No state transition, function or metadata key can move a candidate (or anything else) toward promotion. |
| Approval | Same | **None.** `IntakeDispositionRecorded` is the sole disposition; no approval disposition, approver field or approval branch exists. |
| Assertion | Same; `CandidateKind` allow-list | **None.** The only lawful kind is Review candidacy; assertion production is not a WS-E-3 concept at any layer of the estate. |

Commission §13's automatic failure conditions — candidate becomes assertion; candidate becomes governance outcome; governance metadata accepted; replay fabricates lineage/attribution — are each executable refusal paths (RAT-E3-F3, F4, F5, F1, F2, F6, I2), all PASS. None can be triggered to success by any test constructed to attempt it.

## 5. Duplicate handling · de-duplication · intake replay (executable evidence)

- **Duplicate handling:** same-signal duplicates collapse with Detail `"duplicate stimulus: candidate <id> …"` (RAT-E3-D1 PASS); a same-trigger different-signal re-proposal collapses with Detail `"already under review: candidate <id> (intake <id>) …"` (RAT-E3-D4 PASS). Both collapses are recorded F-5 Operational RET-3 dispatch-ledger facts with full RL-1 identifiers — no silent drop (AC-E3-9, AC-E3-10).
- **De-duplication behaviour:** identity is `deriveCandidateID("F-4", deriveTriggerDigest(type, event, canonicalSubjects))` — runtime-derived, canonical (subject-order-insensitive), handler-uninfluenced. One candidate per trigger is a property of the identity function, not a policy check (HR-6). Audit check 4 independently re-verifies ledger uniqueness (AC-E3-9).
- **Governance intake replay:** intake identity re-derivation at replay (WS-E3-R1, three distinct intake refusal fields) plus ledger-path derivation enforcement (RC-3) — double-enforced; fabrication refused by name (RAT-E3-F6 PASS). Detail in E3-R-D2 §2.

## 6. Findings

| # | Finding | Class | Detail |
|---|---|---|---|
| D4-F1 | Governance intake is produced unconditionally at candidacy | **DISCLOSED ACCEPTABLE DIFFERENCE** | Every recorded candidate enters governance intake at production (`Status` has exactly one persistable value). This is the faithful reading of commission §5/§11 Gate C — WS-E-3 produces the *intake handoff*, governance decides later; a candidate "awaiting intake" state would itself be a silent intermediate. The intake records entry, not decision. No governance defect. |

No CANDIDATE DEFECT, REPLAY DEFECT, AUDIT DEFECT or GOVERNANCE DEFECT identified in the governance boundary review.
