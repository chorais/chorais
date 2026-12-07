# E1-R-D2 — Outcome Classification Review (Section B)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-1-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §5, deliverable D2 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-1 Signal Family Contracts
- **Scope:** Section B — Family Outcome Matrix (WS-E-1-D2) · Review questions E1-RQ-2, E1-RQ-7
- **Ground truth:** `lattice/internal/stimulus/family/outcome.go` (`OutcomeClass`, `ParseOutcomeClass`), `family.go` (matrices), `verify.go` (Governance/Boundary sections), `family_test.go` (RAT-E1-G2, G5, F1, F4)

---

## 1. Unambiguous outcome-space definitions (E1-RQ-2)

All eight families define Permitted / Required / Prohibited over the closed four-class set with no ambiguity:

- **Closed:** every class is Permitted or Prohibited per family (Closure invariant, `validateFamily`; unclosed spaces refused at registration — RAT-E1-G1 proves the CLOSURE refusal fires).
- **Disjoint:** Permitted ∩ Prohibited = ∅ (checked per family, RAT-E1-G2).
- **Required ⊆ Permitted** (checked per family, RAT-E1-G2).
- **Requirement semantics explicit:** F-3 (SCR-9-2 exactly-one closed set) and F-4 (candidacy-or-recorded-de-duplication) carry `RequirementNote` so their Required columns cannot be misread as "every signal yields this class".
- **Unknown classes impossible:** `ParseOutcomeClass` refuses anything outside the four classes (ET-1, AC-E1-9; RAT-E1-F4 proves the refusal fires). Unknown-class family declarations are refused at registration.

Doctrine-of-record spot checks verified in test: F-3 Required = {Governed, Candidate, Operational}; F-4 Required = {Candidate}; F-5 prohibits Candidate + Governed (runtime does not govern).

## 2. Consistency of the revised behavioural model (E1-RQ-7)

The adopted chain **Stimulus → Signal → Handler → Classified Outcome** is applied consistently:

1. **Package doctrine:** the `family` package doc states the chain as governing law and confines Candidate → Governance → Evolution to a specialised branch (ADOPTION-01 §2). No code path routes every outcome through candidature.
2. **Outcome classes are universal, evolution is not:** the four classes cover observational (F-1, F-7), operational (F-5, F-8), candidate (F-2, F-3, F-4) and governed (F-3, F-6) outcomes without forcing any family through the evolution branch — the falsification result (AC pack) is honoured by construction.
3. **Handler conformance is family-relative, not global:** a Candidate outcome is legal on F-4 but prohibited on F-5 (proven both ways: accepted for `REEVAL-CANDIDATE`, refused for a Candidate-on-F-5 probe — RAT-E1-G5/F1).
4. **No silent paths:** `crossArtefactFindings` enforces required-outcome reachability (AC-E1-8); silent termination is refused at registration (RAT-E1-F5, ET-1 HR-1).
5. **Invariants binding:** Recording (= Resolved + Classified + Observable, never "persisted forever") is enforced by the independence of classification from retention; Closure by the closed spaces.

**Boundaries verified** (ADDENDUM-01 §4): enum distinctness (Candidate ≠ Governed etc., BEHAVIOUR-BOUNDARY check); runtime-does-not-govern (F-5 prohibition asserted); candidates-only-propose (CandidateProducer semantics); governed-outcomes-reflect-decisions (GovernanceNotifier semantics); signals remain non-record classes (SIG-2/DP-UE-C untouched); MUT-1..8 untouched.

## 3. WS-B equivalence check (Authority Intent §8)

The behavioural classification is the analogue of WS-B's structural conformance: closed vocabulary (four classes ↔ record classes), typed refusals (ET-1 with rule provenance ↔ ET-1 structural refusals), registration-time validation, and deterministic verification. The classification layer is complete and self-consistent.

## 4. Findings

| # | Classification | Finding | Disposition |
|---|---|---|---|
| B-1 | DISCLOSED ACCEPTABLE DIFFERENCE | Review-pack type vocabulary used SNAKE_CASE review labels (`MATURITY_EVIDENCE_OBSERVED`); realised registry uses CamelCase labels | Reconciled 1:1 in WS-E-1-D1 §2; WS-E-SR-D3 not invalidated. No action |

**Section B verdict:** outcome classification is unambiguous and the revised model is applied consistently; no CONFORMANCE DEFECT found.

*End of E1-R-D2.*
