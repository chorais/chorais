# WS-E-1-D2 — Family Outcome Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-1-COMMISSION-01 (COMMISSIONED) §4, deliverable D2 -->
<!-- Checklist: AUTHORITY-ECOS-F-15-WS-E-1-COMMISSION-01 ADDENDUM-01 §2 (D2) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Milestone:** WS-E-1 Signal Family Contracts
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance
- **Realisation:** `lattice/internal/stimulus/family/outcome.go` (`OutcomeClass`, `AllOutcomeClasses`, `ParseOutcomeClass`) · `family.go` (`Permitted/Required/Prohibited`, `RequirementNote`) · `verify.go` (`validateFamily` Governance section, `crossArtefactFindings`)
- **Architectural basis:** RETENTION-DISPOSITION-01 §3 (four classes, Recording/Closure invariants, adopted); WS-E-SR-D1 §6 (amended matrices, adopted)

---

## 1. The four outcome classes (binding)

| Class | Meaning | Binding doctrine |
|---|---|---|
| **Observational** | Observed and carried; no estate effect | Recording invariant |
| **Operational** | Explicit operational act (routing, dispatch record, dead-letter disposition, typed failure) | Closed handling; no silent drop |
| **Candidate** | Proposal for governance — candidates only propose, never decide | DP-DA-C |
| **Governed** | Recorded outcome of a governance decision — runtime does not govern | HR-3; ADDENDUM-05 §6 |

`ParseOutcomeClass` refuses anything outside the four classes as a typed ET-1 (AC-E1-9; RAT-E1-F4). Every handler output belongs to exactly one class (AC-E1-4).

## 2. Family outcome matrices (doctrine of record)

| Family | Permitted | Required | Prohibited | Closure note |
|---|---|---|---|---|
| F-1 Usage | Observational | — | Operational · Candidate · Governed | Closed (1+3 = 4) |
| F-2 Interpretation | Observational · Candidate | — | Operational · Governed | Closed (2+2 = 4) |
| F-3 Lifecycle | Governed · Candidate · Operational | Governed · Candidate · Operational (SCR-9-2 exactly-one) | Observational | Closed (3+1 = 4) |
| F-4 Review | Candidate · Observational | Candidate | Operational · Governed | Closed (2+2 = 4) |
| F-5 Runtime | Observational · Operational | — | Candidate · Governed | Closed (2+2 = 4) |
| F-6 Governance | Observational · Governed | — | Operational · Candidate | Closed (2+2 = 4) |
| F-7 Discovery | Observational | — | Operational · Candidate · Governed | Closed (1+3 = 4) |
| F-8 Replay | Observational · Operational | — | Candidate · Governed | Closed (2+2 = 4) |

Requirement semantics of record (`RequirementNote`):

- **F-3:** SCR-9-2 — every lifecycle stimulus resolves to exactly one of the closed set (Governed record / Candidate request / Operational typed failure); never zero, never more than one.
- **F-4:** every review signal resolves to Review Candidacy (Candidate) or a recorded Observational de-duplication — never unrecorded termination (ADR-0136 D1).
- **F-5:** closed space — recording and explicit outcomes only; candidacy and knowledge-plane effects prohibited (runtime does not govern).
- **F-6:** acts are observed and recorded with an act reference — never executed, never self-candidated, never ranked.

## 3. Checklist disposition (ADDENDUM-01 §2, D2)

For every family — [x] Permitted, [x] Required, [x] Prohibited declared using the four classes (§2, encoded in `adoptedFamilies`).

Conformance:
- [x] Recording invariant present — Recording = Resolved + Classified + Observable; retention-independent (D3 makes the independence executable: `RetentionFor` never alters classification)
- [x] Closure invariant present — every class Permitted or Prohibited per family; `validateFamily` raises a CLOSURE architecture defect otherwise (RAT-E1-G1 refusal path proves it fires)
- [x] No undefined outcomes — `ParseOutcomeClass` ET-1 refusal (RAT-E1-F4 proves the refusal fires)

Acceptance:
- [x] AC-E1-1 satisfied — RAT-E1-G2 (closure, disjointness, Required ⊆ Permitted across all eight families)
- [x] AC-E1-5 satisfied — handler outcome classes conform to the matrices (registration refusal RAT-E1-F1; re-asserted in RAT-E1-G5)
- [x] AC-E1-9 satisfied — no family violates the adopted classification model (RAT-E1-G2, RAT-E1-F4; `boundaryFindings` governance-boundary check)

## 4. Handler conformance against the matrices (evidence)

The production fixture set (D5) proves conformance in both directions:

| Probe | Result |
|---|---|
| `Candidate` outcome declared on F-5 (prohibited) | Refused, ET-1 AC-E1-1 (RAT-E1-F1) |
| `Candidate` outcome declared on F-2 **and** F-4 (permitted in both) | Accepted — `DISSONANCE-CANDIDATE` |
| `Governed` outcome on F-3/F-6 | Accepted — Notifier-class contracts only |
| Required-outcome reachability (F-3 all three classes; F-4 Candidate) | Verified — no silent outcome path (AC-E1-8, `crossArtefactFindings`) |

## 5. Boundary validation (ADDENDUM-01 §4)

- [x] Candidate ≠ Governed — enum distinctness checked (`boundaryFindings`, BEHAVIOUR-BOUNDARY)
- [x] Operational ≠ Candidate; Observational ≠ Candidate — same check
- [x] Runtime does not govern — F-5 Prohibited contains Candidate + Governed (asserted in RAT-E1-G2)
- [x] Candidates only propose — CandidateProducer class semantics; no handler governs except through a separate governed process (HR-3)
- [x] Governed outcomes reflect decisions — GovernanceNotifier class records decisions, never executes them

*End of WS-E-1-D2.*
