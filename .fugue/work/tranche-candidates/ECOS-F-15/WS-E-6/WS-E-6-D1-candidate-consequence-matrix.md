# WS-E-6-D1 — Candidate Consequence Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01 (COMMISSIONED) §5, §11 deliverable D1; ADDENDUM-01 §2–§3 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-1..WS-E-5 dispositions (fixed inputs); WS-E-3/4/5 candidate-production packs -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-6 Governance Decision Execution
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/execution.go` (`CandidateTypeMatrix`, `CandidateTypeRow`, `consequenceForCandidate`, `candidateTypeOf`)
- **Architectural basis:** commission §4 — a definitive Candidate Type Matrix covering all realised candidate-producing branches; §5 — candidate → consequence mapping

---

## 1. The matrix of record

`CandidateTypeMatrix()` returns four rows — every currently realised candidate-producing branch, with no field left blank (ADDENDUM-01 §7 posture applied to D1):

| CandidateType | Identification | DecisionClasses | Consequences | ExecutionMechanism | ReplayRequirement | Promotion |
|---|---|---|---|---|---|---|
| `Review` (WS-E-3) | plain candidacy — no nominated branch, no compensation carriage | closed GD-1..GD-5 | Knowledge | Decision Execution of record (D4) | AUTHORITATIVE | PP-C |
| `Re-Evaluation` (WS-E-4) | commissioned trigger nomination carried (RE-1..RE-6 of record) | closed GD-1..GD-5 | Knowledge | Decision Execution of record (D4) | AUTHORITATIVE | PP-C |
| `Maturity` (WS-E-5) | `MaturityMightHaveIncreased` posture over ME-1..ME-5 evidence | closed GD-1..GD-5 | Maturity | Decision Execution of record (D4) | AUTHORITATIVE | PP-C |
| `Compensation` (WS-E-6) | compensation-kind carriage referencing an execution of record (D9) | closed GD-1..GD-5 | all six classes — derived from the candidate's `compensation-target` carriage (ConsequencesNote of record) | Decision Execution of record (D4) | AUTHORITATIVE | PP-C |

The Review/Re-Evaluation/Maturity rows discharge commission §4's minimum scope ("and any others discovered in the estate"): the estate scan found one further realised branch — **Compensation candidacy**, produced by WS-E-6's own execution layer (D9 pack). It is a first-class row, not a special case.

## 2. Type derivation — structural, never asserted

`candidateTypeOf(c)` discriminates by the candidate's structural carriers, in precedence order:

1. `Metadata["compensation-kind"]` non-empty → **Compensation** (the WS-E-6 carriage);
2. `c.Maturity != nil` → **Maturity** (the WS-E-5 nomination);
3. `c.ReEvaluation != nil` → **Re-Evaluation** (the WS-E-4 nomination);
4. otherwise → **Review** (plain WS-E-3 candidacy).

No caller may assert a type: the consequence of an accepted decision derives from the type (`consequenceForCandidate`), and a compensation candidate's consequence derives from its `compensation-target` carriage — which must cite a closed consequence class or the decision is refused (`WS-E6-E1`; `TestRATE6F6ReplayFabricatesExecutionOutcome` posture).

## 3. Closed vocabularies underneath the matrix

- **Decision classes** — `DecisionClasses()` returns exactly GD-1 Accepted, GD-2 Rejected, GD-3 Deferred, GD-4 Superseded, GD-5 Expired (`TestWSER6DecisionModelClosure`, PASS — including refusals of `GD-6`, `"Accepted"`, `""`).
- **Consequence classes** — `ConsequenceClasses()` returns exactly Knowledge, Lifecycle, Maturity, Confidence, Relationship, Trust (commission §10; `TestWSER6GuardNoDurableRollback` covers the matrix over all six).
- **Candidate type of an unknown carrier** — a candidate type outside the matrix carries no execution mechanism and is refused by name (`WS-E6-E1`, `consequenceForCandidate` default limb).

## 4. Acceptance criteria evidenced

- **AC-E6-2** (mapping complete) — `TestRATE6G7PromotionClassificationMatrixComplete` (PASS: every row fully populated; decision classes equal the closed set; replay requirement AUTHORITATIVE; promotion classification derives from the matrix). Golden `TestRATE6G1/G2/G3` (PASS) demonstrate the Review → Knowledge, Re-Evaluation → Knowledge and Maturity → Maturity derivations of record.
- **AC-E6-12/AC-E6-9** — the matrix is the sole execution-mechanism source: nothing outside it executes (`TestRATE6F3ExecutionBypassesGovernance`, PASS — a forged bypass is detected mechanically).

*End of WS-E-6-D1.*
