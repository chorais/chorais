# E6-R-D2 — Decision & Execution Review (Sections C, D)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-6-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §3 Sections C/D, §4 checklists D3/D4 -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-6 Governance Decision Execution · **Review areas:** Section C — Governance Decision Model (WS-E-6-D3); Section D — Decision Execution Model (WS-E-6-D4)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/execution.go` (`DecisionClasses`, `GovernanceDecision`, `deriveDecisionID`, `IntakeDecision`, `MemoryDecisionLedger`, `executeDecision`, `checkPromotionGate`, `MemoryExecutionLedger`, `deriveExecutionID`, `recordExecutionSuppression`, `recordExecutionConflict`); packs WS-E-6-D3, WS-E-6-D4

---

## 1. Section C — Governance Decision Model (WS-E-6-D3): checklist

- **GD-1..GD-5 only? — YES.** `DecisionClasses()` returns exactly the five commissioned classes in commissioned order; the vocabulary is closed (`decisionClassLawful` refuses unknown classes at intake, ledger record and replay). `TestWSER6DecisionModelClosure` (PASS) pins the set and refuses `GD-6`, `"Accepted"`, `"approved"` and `""` — no governance-state expansion.
- **Decision identity re-derived? — YES.** `DecisionID = deriveDecisionID(IntakeID, Class, DecidedBy)` — asserted identities refuse at intake, ledger record and replay (RAT-E6-F5 posture; `ReplayDecision` re-derivation floor). One (intake, class, provenance) triple has exactly one identity, so duplicate decision replay re-derives and collapses onto the decision of record (D6/D7 posture).
- **Candidate ≠ Decision preserved? — YES.** The decision must cite a candidate of record whose recorded governance intake equals the cited `IntakeID`; audit defects any dangling or inconsistent decision reference (WS-E-6-D6 §2.3). Additionally the metadata boundary refuses every reserved execution key (`executed`, `execution-outcome`, `execution-result`, `consequence`) — a decision may never carry its own execution outcome (`TestWSER6GuardMetadataExecutionKeys`, PASS — every reserved key refused).
- **Decision provenance mandatory? — YES.** Empty `DecidedBy` refuses at intake (WS-E6-D1 rule) and at replay (WS-E6-R1); `TestWSER6DecisionProvenance` (PASS) exercises both floors. Provenance and timestamp of record (`DecidedBy`/`DecidedAt`) are carried into every execution (RSQ-3).
- **No governance-state expansion? — YES.** The runtime has **no path by which it creates** a governance decision: source inspection confirms the only non-test `GovernanceDecision` constructions are zero-value refusals inside `ReplayDecision`; decisions arrive exclusively through `IntakeDecision` with recorded provenance. `TestWSER6ReadinessGates` (PASS) additionally demonstrates the gates go NOT-READY when a governance-bypass defect exists — the boundary is enforced, not asserted.

## 2. Section D — Decision Execution Model (WS-E-6-D4): checklist

- **One decision → one execution identity? — YES.** `ExecutionID = deriveExecutionID(DecisionID, ConsequenceClass)` — a deterministic digest; one decision yields one execution per consequence class. Identity is re-derived at record time, at replay and at audit; divergence refuses as fabrication (F10/F11, PASS).
- **Duplicate suppression operational? — YES.** The identity loop collapses same-decision re-execution onto the execution of record with a recorded operational outcome (`DispositionExecutionSuppressed`, RET-3) — G10, D6, D7, F7 (PASS); G8 (PASS) proves single execution under one decision.
- **Concurrency operational? — YES.** The cross-decision loop classifies by the D10 matrix of record: CM-2 collapse (recorded suppression), CM-3/CM-1 classified refusal (`DispositionExecutionConflict` — D9, PASS), CM-4 policy-less refusal (WS-E6-X1).
- **Compensation-before-record ordering present? — YES.** `generateCompensation` runs before `RecordExecution`; a generation failure refuses the execution — an execution of record without its governance-bound compensation candidate cannot exist (F9, PASS; G11/D8, PASS; audit obligation floor WS-E-6-D6 §2.8). VR-1 determination: E6-R-D5 §2.1.
- **No silent execution path exists? — YES.** `DecisionOutcome` carries exactly one recorded resolution — executed, retained-without-execution (`noExecutionDetail` per class), suppressed-collapse, or classified-conflict — each with a `Detail` of record; non-accepted classes are retained with their explanation (D1/D2/D3, PASS); promotion withholding is detailed (D5, PASS). Source inspection confirms no early-return path that accepts a decision and records nothing.

## 3. Additional review observations

- **Recorded-decision adoption (behaviour note, finding F-8):** `IntakeDecision` adopts the **recorded** (ledger-stamped) decision for downstream execution and outcome, so an executed consequence always carries the decision provenance of record. Reviewed as an RSQ-3 correctness property, not a defect: a consumed unstamped decision would carry zero `DecidedAt` and fail `ReplayExecution`'s provenance floor; adopting the recorded form removes that class of divergence structurally.
- **Duplicate-decision replay operational outcome (finding F-7):** a re-intake whose execution of record exists records `DispositionExecutionSuppressed` at the dispatch ledger before returning the preserved execution — RAT-E6-D6's "recorded operational outcome" pass condition is satisfied at the ledger, not merely as a return value. Reviewed as strengthening the no-silent-path posture.
- **Ledger floors (defence in depth):** `MemoryDecisionLedger.RecordDecision` and `MemoryExecutionLedger.RecordExecution` independently enforce chain references, provenance, GD-1-only, closed vocabularies, RL-1 lineage and identity derivation — forged records refuse at the ledger itself (F10, PASS), so the intake/execution logic is not the sole enforcement layer.

## 4. Findings

| # | Finding | Class |
|---|---|---|
| F-7 | Duplicate-decision replay records an operational suppression outcome at the dispatch ledger before returning the preserved execution (behaviour note; strengthening disclosure) | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-8 | `IntakeDecision` adopts the recorded (ledger-stamped) decision downstream — an RSQ-3 correctness property recorded for the review, not a divergence | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-9 | In-memory ledger providers and the serial deterministic posture carried forward from WS-E-2 (F-2/F-4 precedent) — replayability and auditability remain strengthened by the posture | DISCLOSED ACCEPTABLE DIFFERENCE |

No EXECUTION DEFECT, REPLAY DEFECT, GOVERNANCE DEFECT or DOCUMENTATION DEFECT identified in Sections C, D. Every checklist item is evidenced by the named tests, all PASS.

*End of E6-R-D2.*
