# E5-R-TM-01 — Acceptance Traceability Matrix (AC-E5-1..12)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-5-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §5; ADDENDUM-01 §8 acceptance traceability matrix -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-5 Maturity Advancement Behaviour
- **Purpose:** map every acceptance criterion AC-E5-1..12 to at least one test, at least one implementation surface and at least one review section — the ADDENDUM-01 §8 three-column traceability rule, with no criterion skipped
- **Ground truth:** `lattice/internal/stimulus/behaviour/maturity.go` (evidence model, nomination validation, replay posture, audit), `candidate.go` (shared production/ledger/replay machinery), `maturity_test.go` (27 tests), family estate declarations
- **Fresh validation 2026-12-07:** behaviour suite 98/98 (WS-E-5 27/27), family 15/15, full build + test 43 packages ok — every test cited below passes at the recorded commit state

---

## 1. Matrix of record

| Criterion | Requirement (commission §8) | Disposition | Test evidence | Implementation surface | Review section |
|---|---|---|---|---|---|
| AC-E5-1 | Maturity evidence collection operational | **SATISFIED** | `TestWSER5EvidenceModel` (closed ME-1..ME-5 catalogue, recorded polarity) | `MaturityEvidenceKinds()` / `MaturityEvidence` — maturity.go L213, L101 | E5-R-D1 §1 |
| AC-E5-2 | Maturity candidate generation operational | **SATISFIED** | `TestRATE5G1UsageAccumulationProducesCandidate`, `TestRATE5G2CorroborationProducesCandidate` | `produceCandidates` nomination branch → `validateMaturityNomination` — candidate.go L516, maturity.go L316 | E5-R-D1 §1, E5-R-D2 §1 |
| AC-E5-3 | Maturity candidate replay operational | **SATISFIED** | `TestRATE5G3ReplayReproducesCandidate`, `TestRATE5D3HistoricalReplay`, `TestRATE5I3ReplayCandidate` | `ReplayCandidate` deep-clone re-derivation (`cloneMaturityNomination`) — candidate.go L605, L661–668 | E5-R-D3 §1 |
| AC-E5-4 | Maturity candidate audit operational | **SATISFIED** | `TestRATE5G4AuditReconstructsCandidate`, `TestRATE5I4AuditCandidate` | `AuditMaturity` deterministic estate audit — maturity.go L426 | E5-R-D4 §1 |
| AC-E5-5 | Candidate attribution complete | **SATISFIED** | `TestRATE3F2CandidateWithoutAttribution` (unmodified WS-E-3 battery), `TestRATE5F4GovernanceMetadataInjected` | `validateProposal` HR-5 refusal; attribution carried verbatim into candidate of record — candidate.go | E5-R-D2 §1 |
| AC-E5-6 | Candidate lineage complete | **SATISFIED** | `TestRATE5F2CandidateWithoutLineage` (ledger-level RL-1 refusal, ET-1 "RL-1"), `TestRATE5G2` | `validateLineage` + candidate-ledger RL-1 persistence check — candidate.go | E5-R-D5 §1 |
| AC-E5-7 | Governance intake operational | **SATISFIED** | `TestRATE5G5GovernanceIntakeProduced`, `TestRATE5I2CandidateGovernanceIntake` | `deriveIntakeID(candidateID)` identity-derived intake, disposition closed over `Recorded` — candidate.go | E5-R-D5 §2 |
| AC-E5-8 | Governance separation preserved | **SATISFIED** | `TestRATE5F3CandidateSelfPromotes`, `TestRATE5F4GovernanceMetadataInjected` | Closed posture/status set (`commissionedMaturityPosture` over `MaturityMightHaveIncreased`) — maturity.go L230; reserved-metadata refusal | E5-R-D5 §1–2 |
| AC-E5-9 | No maturity promotion exists | **SATISFIED** | `TestRATE5F3CandidateSelfPromotes` (kind allow-list refusal, RC-4) | `maturityViolations` kind allow-list — no promotion/approval/adoption path in the WS-E-5 estate | E5-R-D5 §1 |
| AC-E5-10 | No replay fabrication exists | **SATISFIED** | `TestRATE5F5ReplayFabricatesMaturity` (floor-stripping fabrication refused by name) | `ReplayCandidate` shared determination: posture re-validated at replay, nomination re-derived — candidate.go | E5-R-D3 §1–2 |
| AC-E5-11 | RL-1 preserved | **SATISFIED** | `TestRATE5G2` (durable witness embedded verbatim), `TestRATE5F2` | `LineageFields: family.RL1MinimumIdentifiers` across F-4 contract declarations; ledger refusal path | E5-R-D2 §1 |
| AC-E5-12 | RL-2 preserved | **SATISFIED** | Family suite 15/15 (unmodified); no retention/replay dimension moved in the WS-E-5 diff | F-4 declarations unchanged — RET-4 Authoritative, `Observational → RET-2`, `GuaranteeAuthoritative`/`MechanismPersisted` | E5-R-D5 §3 |

## 2. Traceability completeness

Every criterion maps to ≥1 test (all passing), ≥1 implementation surface and ≥1 review section — the ADDENDUM-01 §8 rule is met with no skipped criterion. Criterion-level review dispositions with citation detail are recorded in E5-R-D5 (§5 verification report checklist: AC-E5-1..12 individually evidenced) and the shared-determination cross-references of E5-R-D1..D4. The matrix is deterministic: it is derivable from the commission §8 text, the `maturity_test.go` inventory (27 tests) and the `maturity.go` surface alone, and is therefore replayable and auditable in the ADDENDUM-01 §10 sense.
