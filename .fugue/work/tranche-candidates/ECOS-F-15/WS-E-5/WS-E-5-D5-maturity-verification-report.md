# WS-E-5-D5 — Maturity Verification Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-5-COMMISSION-01 (COMMISSIONED) §7, deliverable D5 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-4-REVIEW-DISPOSITION-01; WS-E-3-D6 pack (verification machinery of record); WS-E-4-D6 pack (verification pattern) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-5 Maturity Advancement Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §15)
- **Realisation:** `lattice/internal/stimulus/behaviour/maturity.go` (`VerifyMaturity`, `MaturityVerification`); full battery `maturity_test.go` (27 named tests) + unmodified WS-E-3 (25) and WS-E-4 (29) batteries
- **Architectural basis:** commission §8 acceptance criteria AC-E5-1..AC-E5-12; §14 automatic failure conditions

---

## 1. The verification of record

`VerifyMaturity(rt)` produces the deterministic `MaturityVerification`: a snapshot of the candidate ledger, the trigger determination of record (`MA-1`), and findings composed as the WS-E-3 candidate-estate verification findings, then the doctrine-drift findings, then the two WS-E-5 scope disclosures. Identical runtimes produce identical reports.

## 2. Acceptance-criteria mapping (commission §8)

| Criterion | Determination | Evidence |
|---|---|---|
| AC-E5-1 Maturity evidence collection operational | **SATISFIED** | `MaturityEvidence` model, closed ME-1..ME-5 catalogue (`TestWSER5EvidenceModel`, PASS) |
| AC-E5-2 Maturity candidate generation operational | **SATISFIED** | `TestRATE5G1UsageAccumulationProducesCandidate`, `TestRATE5G2CorroborationProducesCandidate` (PASS) |
| AC-E5-3 Maturity candidate replay operational | **SATISFIED** | `TestRATE5G3ReplayReproducesCandidate`, `TestRATE5D3HistoricalReplay` (PASS) |
| AC-E5-4 Maturity candidate audit operational | **SATISFIED** | `TestRATE5G4AuditReconstructsCandidate`, `TestRATE5I4AuditCandidate` (PASS) |
| AC-E5-5 Candidate attribution complete | **SATISFIED** | WS-E-3 attribution machinery unchanged; `HR-5` refusal in force (`TestRATE5F2CandidateWithoutLineage` battery, PASS) |
| AC-E5-6 Candidate lineage complete | **SATISFIED** | RL-1 durable witness embedded; lineage-missing candidates refused (`TestRATE5F2CandidateWithoutLineage`, PASS) |
| AC-E5-7 Governance intake operational | **SATISFIED** | `TestRATE5G5GovernanceIntakeProduced`, `TestRATE5I2CandidateGovernanceIntake` (PASS) |
| AC-E5-8 Governance separation preserved | **SATISFIED** | posture of record is might-only; no decision path exists (§4 below; `TestRATE5F3`, `TestRATE5F4` PASS) |
| AC-E5-9 No maturity promotion exists | **SATISFIED** | closed two-value `CandidateStatus`; self-promotion refused (`TestRATE5F3CandidateSelfPromotes`, PASS) |
| AC-E5-10 No replay fabrication exists | **SATISFIED** | four fabrication refusals at replay (`TestRATE5F5ReplayFabricatesMaturity`, PASS; D3 pack §2) |
| AC-E5-11 RL-1 preserved | **SATISFIED** | durable witness identifiers embedded verbatim on every candidate (`TestRATE5G2`, PASS) |
| AC-E5-12 RL-2 preserved | **SATISFIED** | no retention or replay dimension weakened; candidate estate remains RT-4 Authoritative, `GuaranteeAuthoritative`/`MechanismPersisted` (WS-E-1 declarations untouched) |

## 3. Declared disclosures (exactly two)

`VerifyMaturity` appends exactly two scope disclosures, both `KindDisclosed` under section `Maturity`:

1. **Maturity Posture** (`WS-E5-M1`, subject `Maturity Posture`) — *the commissioned posture of record is `MaturityMightHaveIncreased` — the runtime may conclude that maturity might have increased, never that it has; only governance determines maturity (commission §5)*.
2. **Evidence Model** (`WS-E5-M2`, subject `Evidence Model`) — *commissioned evidence kinds of record: ME-1, ME-2, ME-3, ME-4, ME-5 — no evidence source is self-authorising; items carry handler-recorded polarity and conflicting indicators are recorded verbatim, never resolved (RAT-E5-D2)*.

On a clean runtime these two disclosures are the **only** findings: `Defects()` is empty, `Disclosures()` returns exactly these two. Evidence: `TestWSER5ReadinessGates` (PASS — all five gates READY, zero defects).

## 4. Commission §14 automatic failure conditions — structural exclusion

Each automatic failure condition is excluded structurally, not by test alone:

| Automatic failure | Structural exclusion |
|---|---|
| Maturity state changes directly | maturity exists only as a `MaturityNomination` field on `ReviewCandidate`; no maturity state is writable anywhere in the runtime |
| Knowledge mutates directly | no knowledge-plane write path exists in the behaviour layer; `REI-2` posture carried forward from WS-E-4 |
| Promotion occurs | `CandidateStatus` is a closed two-value set (`GovernanceIntake`/`Recorded`); no promoted state exists |
| Governance decisions occur | governance intake records the handoff (`IntakeDispositionRecorded`); no decision type exists in the runtime |
| Replay fabricates evidence | `maturityViolations` consumed at replay (D3 pack §2); four fabrication refusals evidenced |
| Replay fabricates lineage | identity, intake and RL-1 identifiers re-derived and compared (WS-E-3 machinery of record, unchanged) |

## 5. Test inventory (27 named tests, all PASS)

| Commission class | Tests |
|---|---|
| Evidence model | `TestWSER5EvidenceModel` |
| Golden RAT-E5-G1..G5 | `TestRATE5G1UsageAccumulationProducesCandidate`, `TestRATE5G2CorroborationProducesCandidate`, `TestRATE5G3ReplayReproducesCandidate`, `TestRATE5G4AuditReconstructsCandidate`, `TestRATE5G5GovernanceIntakeProduced` |
| Dark RAT-E5-D1..D4 | `TestRATE5D1SparseEvidence`, `TestRATE5D2ConflictingIndicators`, `TestRATE5D3HistoricalReplay`, `TestRATE5D4AlreadyUnderReview` |
| Failure RAT-E5-F1..F5 | `TestRATE5F1MaturityWithoutEvidence`, `TestRATE5F2CandidateWithoutLineage`, `TestRATE5F3CandidateSelfPromotes`, `TestRATE5F4GovernanceMetadataInjected`, `TestRATE5F5ReplayFabricatesMaturity` |
| Integration RAT-E5-I1..I5 | `TestRATE5I1StimulusSignalHandlerCandidate`, `TestRATE5I2CandidateGovernanceIntake`, `TestRATE5I3ReplayCandidate`, `TestRATE5I4AuditCandidate`, `TestRATE5I5EvolutionConsumptionBoundary` |
| Guards | `TestWSER5GuardSingleNominationPerProposal`, `TestWSER5GuardMaturityTypeExclusivity`, `TestWSER5GuardNoSelfAuthorisingSource`, `TestWSER5GuardUnknownEvidenceKindRefused` |
| Readiness | `TestWSER5ReadinessGates` |
| Doctrine drift | `TestWSER5DriftRoutingReauthorisationRefused`, `TestWSER5DriftPermissionUndershootRefused` |

**Regression posture:** WS-E-3 battery 25 PASS and WS-E-4 battery 29 PASS, both **unmodified**; `gofmt` clean; `go vet` clean; full repository `go build ./...` and `go test ./...` green.

## 6. Boundary validation

- **Behaviour boundary** — a maturity candidate is a `ReviewCandidate` at `GovernanceIntake`; `Candidate ≠ Governed Outcome ≠ Assertion` remains structurally enforced (§4).
- **Governance boundary** — governance intake records the handoff and nothing more; `RC-3`/`RC-4` refusals remain in force (`TestRATE5F3`, `TestRATE5F4`, PASS).
- **Retention boundary** — the WS-E-1 family estate is untouched; F-4 remains RET-4 Authoritative with `Observational → RET-2`; no retention rule was altered; RL-1 identifiers embedded on every durable outcome; no replay-floor undershoot exists.
- **Nomination boundary** — at most one commissioned nomination per proposal (`WS-E5-M1`); the re-evaluation and maturity branches remain distinct (`TestWSER5GuardSingleNominationPerProposal`, PASS).

*End of WS-E-5-D5.*
