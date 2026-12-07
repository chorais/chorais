# E1-R-D5 — Conformance Assessment (AC-E1-1 .. AC-E1-10)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-1-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §5, deliverable D5 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-1 Signal Family Contracts
- **Scope:** Determination of WS-E-1-COMMISSION-01 §5, AC-E1-1 through AC-E1-10. No criterion skipped.
- **Ground truth:** `lattice/internal/stimulus/family/` (all sources), `family_test.go` (RAT-E1-G1..G5, D1..D4, F1..F5, determinism), `verify.go`, and the WS-E-1-D1..D6 packs; review deliverables E1-R-D1..D4.

---

## 1. Criterion determinations

| AC | Criterion | Determination | Evidence |
|---|---|---|---|
| AC-E1-1 | Every family declares Permitted / Required / Prohibited outcomes | **SATISFIED** | Closed, disjoint, Required ⊆ Permitted for all 8 families (`validateFamily`; RAT-E1-G1 closure refusal, G2 disjoint/containment). E1-R-D2 §1. F-3/F-4 requirements carry `RequirementNote` semantics |
| AC-E1-2 | Every family declares a Retention Class | **SATISFIED** | All 8 families declare `DefaultRetention`; 4 declare per-outcome overrides (F-3/F-4/F-6/F-8). `ParseRetentionClass` refuses unknown (RAT-E1-G3). E1-R-D3 §1 |
| AC-E1-3 | Every family declares a Replay Guarantee | **SATISFIED** | All 8 declare Guarantee + SatisfactionMechanism + `ReplayDetail`; typed refusals under AC-E1-3 (RAT-E1-G4). E1-R-D3 §2 |
| AC-E1-4 | Every handler declares an Outcome Class | **SATISFIED** | `HandlerContract.OutcomeClass` mandatory; unknown classes refused (RAT-E1-F4). 14-contract fixture set all declare exactly one class |
| AC-E1-5 | Handler outcome classes conform to family outcome matrices | **SATISFIED** | Outcome must be Permitted in *every* served family (RAT-E1-F1 refusal; G5 acceptance; illegal Candidate-on-F-5 refused both at registration and by family matrix) |
| AC-E1-6 | Replay guarantees satisfy RL-2 | **SATISFIED** | `CheckFloor` enforces capability at family registration (RAT-E1-G4); handler `ReplayRequirement` floor-checked against every served family (RAT-E1-F2). E1-R-D3 §3 |
| AC-E1-7 | Durable outcomes satisfy RL-1 | **SATISFIED** | `DurableOutcomes` ⇒ `LineageFields` ⊇ `[SignalID, EventID, Subjects, Source]` (RAT-E1-F3 refusal); durable floor raises Candidate/Governed to RET-4 (RAT-E1-D4) |
| AC-E1-8 | No silent outcome path exists | **SATISFIED** | `ExplicitFailure` mandatory (RAT-E1-F5, ET-1 HR-1); `crossArtefactFindings` enforces required-outcome reachability across families/contracts |
| AC-E1-9 | No family violates the adopted classification model | **SATISFIED** | Four-class model binding; revised chain applied consistently (E1-R-D2 §2); boundaries verified (Candidate ≠ Governed, runtime-does-not-govern, candidates-only-propose; RAT-E1-G2) |
| AC-E1-10 | The conformance model is replayable and auditable | **SATISFIED** | `Verify` is deterministic over registry + contracts; identical inputs → identical findings/order (determinism asserted in test); every refusal is a typed ET-1 naming its doctrine |

## 2. Cross-artefact validation (ADDENDUM-01 §3)

- **Family → Outcome:** all 8 families mapped; no orphan family (F-3's contract-only status is a *disclosed* difference, not an orphan — E1-R-D1 A-1); no orphan outcome class.
- **Family → Retention:** every family assigned; no undefined retention behaviour; per-outcome overrides all above the durable floor.
- **Family → Replay:** every family assigned with a documented satisfaction mechanism; F-2's derivation-based replay documented against WS-E-RT-D2 §2.
- **Handler → Outcome:** every fixture contract declares its output class; every class legal for its served families.

## 3. Boundary validation (ADDENDUM-01 §4)

- Behaviour boundary: enum distinctness verified (BEHAVIOUR-BOUNDARY check in `verify.go`).
- Governance boundary: F-5 prohibits Candidate and Governed (asserted in test); CandidateProducer / GovernanceNotifier semantics match "propose / record, never decide".
- Retention boundary: signals remain non-record classes (SIG-2/DP-UE-C untouched); record-class retention unaffected; no retention rule touches MUT-1..8.

## 4. Residual items carried forward

| Item | Class | Carried to |
|---|---|---|
| Duplicate contract-name refusal (E1-R-D4 E-1) | CONFORMANCE DEFECT (minor) | WS-E-2 D1 (Condition C-1) |
| F-3 type routing | DISCLOSED ACCEPTABLE DIFFERENCE | Future WS-E milestone (Condition C-2) |
| Deployment-dimension retention policy validation | DISCLOSED ACCEPTABLE DIFFERENCE | WS-E-2 D5 (AC-E2-5/AC-E2-9) |
| Label vocabulary (SNAKE vs CamelCase) | DISCLOSED ACCEPTABLE DIFFERENCE | Reconciled in WS-E-1-D1 §2 — closed |

## 5. Gate posture

All ten criteria SATISFIED; no criterion skipped; one minor conformance defect identified with a bounded, non-blocking remediation path. The gate posture supports the recommendation in E1-R-D6.

*End of E1-R-D5.*
