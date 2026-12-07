# E6-R-D1 — Doctrine Matrices Review (Sections A, B, G, H)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-6-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §3 Sections A/B/G/H, §4 checklists D1/D2/D9/D10 -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-6 Governance Decision Execution · **Review areas:** Section A — Candidate Consequence Matrix (WS-E-6-D1); Section B — Promotion Classification Matrix (WS-E6-D8); Section G — Compensation Matrix (WS-E6-D9); Section H — Execution Concurrency Matrix (WS-E6-D10)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/execution.go` (`CandidateTypeMatrix`, `PromotionClassificationMatrix`, `CompensationMatrix`, `ConcurrencyMatrix`); packs WS-E-6-D1, WS-E6-D8, WS-E6-D9, WS-E6-D10

---

## 1. Section A — Candidate Consequence Matrix (WS-E-6-D1): checklist

- **All candidate-producing branches represented? — YES.** `CandidateTypeMatrix()` returns four rows — Review (WS-E-3), Re-Evaluation (WS-E-4), Maturity (WS-E-5), Compensation (WS-E-6) — discharging commission §4's minimum scope and the estate scan (WS-E-6-D1 §1–2). `candidateTypeOf` discriminates structurally (`compensation-kind` metadata precedence → Maturity → Re-Evaluation → Review); a candidate type outside the matrix refuses at `consequenceForCandidate` (WS-E6-E1).
- **No blank consequence mappings? — YES.** Every row carries a consequence derivation: Review/Re-Evaluation → Knowledge, Maturity → Maturity, Compensation → `compensation-target` (must cite a closed class — refusal, WS-E6-E1). Pinned by G1/G2/G3 (PASS — lawful consequences per branch) and I1/I4/I5/I6 (PASS — full chains per branch).
- **Closed consequence vocabulary enforced? — YES.** `ConsequenceClasses()` closes the set; unknown classes refuse at `consequenceClassLawful` (record, replay, compensation-target derivation). Evidence: `ReplayExecution` vocabulary floor; `TestWSER6GuardNoDurableRollback` asserts matrix rows == `ConsequenceClasses()` (PASS).
- **Replay requirement declared for every row? — YES.** Every row declares `GuaranteeAuthoritative` (WS-E-6-D1 §1 table; WS-E-1 adopted replay-guarantee doctrine carried forward).
- **Promotion classification declared? — YES.** Every row carries `Promotion` + non-blank `Justification` (Section B below).

## 2. Section B — Promotion Classification Matrix (WS-E6-D8): checklist

- **Every row classified? — YES.** Four rows, one per candidate type of record, all `PP-C Human Review Required`; `TestRATE6G7PromotionClassificationMatrixComplete` (PASS) and `TestWSER6PromotionDefaultSafetyRule` (PASS — matrix derived solely from the doctrine matrix; no blank rows, no unclassified type).
- **No implicit PP-A paths? — YES.** PP-A refuses outright at `checkPromotionGate` (RAT-E6-F4; `TestRATE6F4AutomaticPromotionWithoutSafeguards`, PASS) — structurally unreachable while the matrix classifies everything PP-C, and guard-tested so a future doctrine change cannot open a silent automatic path. `promotionClassificationFor` is a doctrine-matrix lookup; the runtime has no configuration path to widen it (WS-E5 VR-4 posture preserved).
- **PP-B explicitly justified? — YES (as unavailable).** `preDeclaredExecutionPolicies()` declares none: PP-B is implemented and guard-tested (`TestRATE6D5PolicyManagedExecutionUnavailable`, PASS — decision retained, execution absent, withholding detail of record) and remains unavailable until the Authority positively authorises a pre-declared policy. The unavailability itself is the explicit disposition of record (finding F-3).
- **PP-C rationale present? — YES.** Every row's justification cites the default safety rule (asserted verbatim by `TestWSER6PromotionDefaultSafetyRule`, PASS); PP-C semantics are precise: the recorded accepted decision with provenance **is** the governance review and approval (WS-E6-D8 §3).
- **Default safety rule preserved? — YES.** ADDENDUM-01 §6 holds: no class begins PP-A; nothing in the estate justifies PP-A or PP-B. Determination: PP-C-everywhere is a **programme posture of record**, not an implementation convenience (VR-4; E6-R-D5 §2.4).

## 3. Section G — Compensation Matrix (WS-E6-D9): checklist

- **Every consequence class mapped? — YES.** Six rows, one per closed consequence class (`TestWSER6GuardNoDurableRollback` asserts row-count == `ConsequenceClasses()`, PASS); no blank rows.
- **Durable classes use RB-2? — YES.** Knowledge, Maturity, Confidence, Relationship, Trust: `RollbackAllowed=false`, `CompensationRequired=true`, each with a named compensation type and code of record (catalogue matches ADDENDUM-02 §3 examples and closes over the full consequence set).
- **Rollback boundaries preserved? — YES.** Lifecycle alone carries `RollbackAllowed=true` (RB-1, transient execution state). `TestWSER6GuardNoDurableRollback` (PASS) refuses rollback on every durable row; `TestRATE6F8DurableRollbackAttempted` (PASS) exercises the boundary. Consistent with MUT-1..8 (RQ-10; E6-R-D5 §1.10).
- **Compensation candidate generation defined? — YES.** `generateCompensation`: ordinary F-4 Review candidacy at governance intake; signal type `ExecutionCompensation:<Code>`; identity/trigger/intake derive exactly as WS-E-3 candidacy (so replay reproduces and pending compensation collapses without duplication — D8); metadata carriage `compensation-kind`/`compensation-target`/`compensation-of`/`compensation-decision`; RL-1 lineage embedded; Handler carried for dispatch cross-reference (WS-E3-A1 posture). Evidence: G11, D8, I6 (PASS); audit obligation floor (WS-E-6-D6 §2.8).
- **Compensation replay defined? — YES.** Chain Step 4 discovers compensation by `compensation-of == ExecutionID` and replays each via `ReplayCandidate`; identity collapse guarantees the replayed set is exactly the set of record (D8 posture). Evidence: G4/D4 chain replay, I6 (PASS).

**VR-1 determination (compensation-before-record sufficiency):** SATISFIED — see E6-R-D5 §2.1.

## 4. Section H — Execution Concurrency Matrix (WS-E6-D10): checklist

- **CM-1 classified? — YES.** Lifecycle → CM-1 Single (one decision, one execution; cross-decision re-execution conservatively refused and classified).
- **CM-2 classified? — YES.** Knowledge, Confidence → CM-2 Idempotent (collapse onto the execution of record — G9/D6 posture).
- **CM-3 classified? — YES.** Maturity, Relationship, Trust → CM-3 Exclusive (classified conflict — D9).
- **CM-4 dispositioned? — YES (disclosed).** No consequence class is CM-4; `TestWSER6GuardNoDurableRollback` (PASS) refuses any CM-4 classification; a policy-less competing execution refuses (WS-E6-X1). Catalogue closed over CM-1..CM-4 for completeness (finding F-10).
- **Duplicate suppression behaviour explicit? — YES.** Same-decision and CM-2 attempts record `DispositionExecutionSuppressed` operational outcomes; CM-3/CM-1 attempts record `DispositionExecutionConflict` classified refusals — detection (identity + cross-decision loops), suppression (recorded, never silent), replay (preserved execution replays identically). Evidence: G8, G10, D6, D7, F7, D9 (PASS); audit concurrency counts (WS-E-6-D6 §2.9).

## 5. Findings

| # | Finding | Class |
|---|---|---|
| F-6 | Compensation candidacy is generated for **every** durable consequence class — Knowledge included — a superset of the ADDENDUM-02 §3 examples, taken as the conservative reading of "durable knowledge must use compensation"; no doctrine conflict, disclosed for Authority visibility | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-10 | CM-4 Competing is classified in the closed catalogue but unused of record — a competing-execution resolution policy is not commissioned; the catalogue completeness vs unused-class posture is disclosed in WS-E6-D10 and asserted by guard test | DISCLOSED ACCEPTABLE DIFFERENCE |

No EXECUTION, REPLAY, AUDIT, COMPENSATION, CONCURRENCY, GOVERNANCE or DOCUMENTATION DEFECT identified in Sections A, B, G, H. Every checklist item is evidenced by the named tests, all PASS.

*End of E6-R-D1.*
