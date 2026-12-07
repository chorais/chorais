# WS-E-3-D5 — Review Candidate Audit Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-3-COMMISSION-01 (COMMISSIONED) §5, deliverable D5 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-3 Review Candidate Generation
- **Status:** CANDIDATE — audit evidence attached, awaiting Authority acceptance gate (commission §12)
- **Realisation:** `lattice/internal/stimulus/behaviour/candidate.go` — `CandidateAuditReport`, `AuditCandidates`, `candidateAuditFindings`
- **Determinism:** findings compose in candidate-ledger append order over a snapshot of both ledgers — identical estates produce identical reports (AC-E3-10)

---

## 1. Audit checks of record

`AuditCandidates(rt)` cross-audits the candidate estate against the dispatch ledger. Per candidate, in fixed order:

| # | Check | Rule | Finding kind | Fail condition |
|---|---|---|---|---|
| 1 | RL-1 lineage completeness | `RL-1` | CONFORMANCE_DEFECT | SignalID, EventID, Source or Subjects missing |
| 2 | Replay reproduction | `WS-E3-R1` | CONFORMANCE_DEFECT | `ReplayCandidate` refuses — lineage does not reproduce identity, or a non-recordable state is recorded |
| 3 | Cross-ledger traceability | `WS-E3-A1` | CONFORMANCE_DEFECT | no delivered candidate-class dispatch record matches the candidate's `SignalID` + `Handler` — lineage would dangle |
| 4 | De-duplication integrity | `AC-E3-9` | CONFORMANCE_DEFECT | duplicate `CandidateID` in the candidate ledger |
| 5 | Governance boundary | `RC-3` | ARCHITECTURE_DEFECT | family ≠ F-4, status ≠ `GovernanceIntake`, intake disposition ≠ `Recorded`, or intake-candidate reference inconsistent |

`CandidateAuditReport` carries the candidate count and the findings; `Defects()` returns the non-disclosure findings.

## 2. Live result over the implementation estate

Over the deterministic fixture estate (production, duplicate collapse, second trigger — `TestWSER3CandidateEvidenceDeterministic`):

- **Candidates:** 2
- **Defects:** none — checks 1–5 clean
- **Disclosures:** none at audit (the WS-E3-E1 scope disclosure is a verification-time disclosure, D6 pack)

Evidence: `TestRATE3G6` (audit reconstruction succeeds over a single production), `TestRATE3I4` (audit clean over production + collapse), `TestWSER3CandidateEvidenceDeterministic` (DeepEqual of audit findings across independent runs; candidate count 2).

## 3. What the audit proves

- **Lineage never dangles (RL-1 / RL-2 posture)** — every candidate embeds its transient trigger's identifiers (check 1) and cross-references a delivered dispatch record (check 3); together these discharge the Durable Witness Rule for the candidate estate.
- **Replay is truthful (AC-E3-5)** — every recorded candidate re-derives from its own lineage (check 2); nothing in the ledger depends on unreproducible state.
- **De-duplication is unambiguous (AC-E3-9)** — exactly one candidate per trigger; the collapse path never writes a second candidacy.
- **The governance boundary holds (RC-3)** — no recorded candidate carries a governance-outcome state; candidacy is governance-eligible, never governance-approved.

*End of WS-E-3-D5.*
