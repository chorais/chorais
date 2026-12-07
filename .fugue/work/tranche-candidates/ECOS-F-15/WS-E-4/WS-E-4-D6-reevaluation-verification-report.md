# WS-E-4-D6 — Re-Evaluation Verification Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-4-COMMISSION-01 (COMMISSIONED) §7, deliverable D6; §9 acceptance criteria AC-E4-1..12; §13 automatic failure conditions; §14 acceptance gates -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-3-REVIEW-DISPOSITION-01; RL-1/RL-2 as fixed inputs -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-4 Re-Evaluation Behaviour
- **Status:** CANDIDATE — verification evidence attached, awaiting Authority acceptance gate (commission §14)
- **Realisation:** `lattice/internal/stimulus/behaviour/reevaluation.go` — `VerifyReEvaluation`, `ReEvaluationVerification`; full `internal/stimulus/behaviour` test estate
- **Verification posture of record:** `VerifyReEvaluation(rt)` = audit findings (per-candidate + doctrine drift) + the WS-E-4 scope disclosures, over a snapshot of the candidate ledger and the trigger determinations of record; identical runtimes produce identical reports (AC-E4-10, AC-E4-12 evidence)

---

## 1. Scope disclosures of record

The verification carries two declared disclosures (`KindDisclosed`, section `ReEvaluation`) — neither is a defect:

1. **Proposed Stimuli** (`WS-E4-T1`) — additional re-evaluation stimuli are proposed but not commissioned (commission §6 — no self-authorisation): `DissonanceDetected`, `KnowledgeStaleObserved`, `MaturityEvidenceObserved`, `RelationshipEstablished`, `RelationshipDecayed`. Production refuses nominations over these signal types. Evidence: `TestRATE4GuardProposedNotCommissionedRefused` (PASS).
2. **RE-5 / RE-6 Determinations** (`WS-E-1`) — RE-5 is `NotPermitted` (F-6 prohibits Candidate outcomes — governance acts are observed, never self-candidated); RE-6 is `NotRoutable` (F-3 declares no code-level signal type labels, SIF-9-1..6 — WS-E-1 C-2 routing disclosure retained). Evidence: `TestRATE4TriggerCatalogue`, `TestRATE4GuardGovernanceActNeverSelfCandidated` (PASS).

## 2. Acceptance criteria mapping (commission §9)

| AC | Criterion | Evidence of satisfaction |
|---|---|---|
| AC-E4-1 | Re-Evaluation triggers operational | D1 pack; `ReEvaluationTriggers()` executable doctrine of record; `TestRATE4TriggerCatalogue` PASS |
| AC-E4-2 | Candidate generation operational | RE-1..RE-4 commissioned triggers produce candidates — `TestRATE4G1..G3`, `TestRATE4I1` PASS |
| AC-E4-3 | Eligibility determination operational | `validateNominatedTrigger` six-rule gate (D3 pack); proposed-not-commissioned and drift refusals PASS |
| AC-E4-4 | Replay operational | `TestRATE4G4`, `TestRATE4D2`, `TestRATE4I3` PASS (D4 pack) |
| AC-E4-5 | Audit operational | `TestRATE4G5`, `TestRATE4I4` PASS (D5 pack) |
| AC-E4-6 | No silent re-evaluation exists | every refusal is a typed ET-1 at production/registration (`TestRATE4Guard*`, `TestRATE4F*` PASS); every outcome is classified on the dispatch ledger (AC-E2-7 posture carried forward) |
| AC-E4-7 | Governance separation preserved | closed two-value status set; derived `Recorded` intake only; `TestRATE4G6`, `TestRATE4I2` PASS |
| AC-E4-8 | No mutation path exists | no mutation surface on the candidate artefact; `ConfidenceObserved` is recorded observation only; `TestRATE4I5` PASS |
| AC-E4-9 | No authority leakage exists | doctrine determinations package-level from `AdoptedRegistry()`; runtime drift = architecture defect + production refusal — `TestRATE4Drift*` PASS |
| AC-E4-10 | All outcomes classified correctly | candidate-class ledger records carry `OutcomeCandidate` and cross-reference delivered dispatches (`WS-E3-A1` audit rule); `TestRATE4I1` PASS |
| AC-E4-11 | Candidate lineage complete | RL-1 durable witness validated at ledger and audit; `TestRATE4G2`, `TestRATE4F1` PASS |
| AC-E4-12 | Specialised branch remains subordinate to governance | `TestRATE4I6` boundary verification PASS; §4 boundary table below |

## 3. Test inventory

**WS-E-4 battery — `reevaluation_test.go` (29 tests, all PASS):**

- Catalogue: `TestRATE4TriggerCatalogue`
- Golden (G1–G6): `TestRATE4G1NewEvidenceProducesCandidate` · `TestRATE4G2ContradictedEvidenceProducesCandidate` · `TestRATE4G3ConfidenceShiftProducesCandidate` · `TestRATE4G4ReplayReproducesCandidate` · `TestRATE4G5AuditReconstructsHistory` · `TestRATE4G6GovernanceIntakeProduced`
- Dark (D1–D5): `TestRATE4D1RepeatedTrigger` · `TestRATE4D2HistoricalReplay` · `TestRATE4D3MinimalLawfulLineage` · `TestRATE4D4AlreadyUnderReview` · `TestRATE4D5ConfidenceAbsentPreserved`
- Failure (F1–F6): `TestRATE4F1CandidateWithoutLineage` · `TestRATE4F2CandidateWithoutAttribution` · `TestRATE4F3GovernanceMetadataInjected` · `TestRATE4F4ReviewCandidateSelfPromotes` · `TestRATE4F5CandidateBecomesAssertion` · `TestRATE4F6ReplayFabricatesNomination`
- Integration (I1–I6): `TestRATE4I1StimulusSignalHandlerCandidate` · `TestRATE4I2CandidateGovernanceIntake` · `TestRATE4I3ReplayCandidate` · `TestRATE4I4AuditCandidate` · `TestRATE4I5GeneratedUnderstandingCandidate` · `TestRATE4I6EvolutionConsumptionBoundary`
- Guards: `TestRATE4GuardPlainWSER3CandidacyCoexists` · `TestRATE4GuardProposedNotCommissionedRefused` · `TestRATE4GuardGovernanceActNeverSelfCandidated` · `TestRATE4DriftRoutingReauthorisationRefused` · `TestRATE4DriftPermissionUndershootRefused`

**Regression estate (unmodified, all PASS):** WS-E-3 named battery 26 tests; WS-E-2 named battery 14 tests; behaviour package 71 tests; family package; full `go build ./... && go test -count=1 ./...` all packages ok; `gofmt -l internal/stimulus` and `go vet` clean.

## 4. Boundary validation

**Behaviour boundary — Candidate ≠ Governed:**

| Dimension | Structural guarantee |
|---|---|
| Status set | closed two-value set {`Candidate`, `GovernanceIntake`} — no approved, promoted, adopted or asserted constant exists anywhere in the package; ledger and replay both refuse any other state (`RC-3`) |
| Intake disposition | closed value `Recorded`; intake identity derives from candidate identity |
| Metadata | governance-reserved keys (approved, promoted, governance-decision, …) refused at eligibility (`TestRATE4F3` PASS) |
| Kind | only `CandidateKindReview` lawful (`RC-4`); `"Promote"`/`"Assert"` kinds refused (`TestRATE4F4`/`F5` PASS) |

**Mutation boundary (REI-2):** the candidate artefact has no write surface into any understanding estate — no knowledge, assertion, engram or confidence mutation path exists; generated understanding becomes a re-evaluation candidate without mutating the estate it derives from (`TestRATE4I5` PASS).

**Governance boundary (Gate E):** governance remains structurally external — the runtime's farthest reach is candidacy plus a derived `Recorded` intake handoff (`TestRATE4I6` PASS); no promotion, approval or assertion path exists even for commissioned nominations.

**Doctrine boundary (authority):** trigger determinations are computed once at package level from `family.AdoptedRegistry()` — the doctrine registry of record — never from a runtime registry; divergence is both refused at runtime and recorded as an architecture defect (AC-E4-9).

## 5. Automatic failure conditions (commission §13) — structural exclusion

| Auto-fail condition | Why it is structurally impossible in this realisation |
|---|---|
| Knowledge mutates | no mutation surface: the re-evaluation estate writes only the candidate ledger; the candidate artefact carries no knowledge-estate reference |
| Assertions mutate | same — `DerivedAssertionProduced` is observed as a trigger stimulus (RE-1), never rewritten; `TestRATE4I5` proves candidacy without mutation |
| Engrams mutate | no engram estate is reachable from `behaviour` candidacy paths |
| Confidence mutates | `ConfidenceObserved` is a recorded observation (RE-3 only, `WS-E4-C1`); absence is preserved, never written back (D4 pack §5) |
| Governance decisions occur | closed status/intake sets; no decision constant exists; ledger refuses non-intake status and non-`Recorded` disposition (`RC-3`) |
| Authority leaks | determinations are doctrine-owned at package level; runtime drift refused at production and recorded as `ARCHITECTURE_DEFECT` (AC-E4-9) |
| Replay fabricates lineage | digest and identity re-derivation at replay (`WS-E3-R1`); nomination violations refused (`WS-E4-T1`/`P1`/`C1` — `TestRATE4F6` PASS) |
| Replay fabricates attribution | `HR-5` attribution floor at replay (`TestRATE4F2` PASS) |

## 6. Verification conclusion

All 29 WS-E-4 tests pass; the regression estate is green and unmodified. The specialised branch `Stimulus → Signal → Handler → Candidate → Governance → Evolution` is realised for the commissioned permitted triggers (RE-1..RE-4) while the universal law `Stimulus → Signal → Handler → Classified Outcome` remains preserved. The estate is submitted for Authority review under WS-E-4-REVIEW-01 without self-authorisation.

*End of WS-E-4-D6.*
