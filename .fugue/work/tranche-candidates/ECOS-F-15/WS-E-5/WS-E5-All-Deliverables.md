# WS-E-5-D1 — Maturity Evidence Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-5-COMMISSION-01 (COMMISSIONED) §7, deliverable D1 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-4-REVIEW-DISPOSITION-01; WS-E-3-D1/D2 packs (candidate machinery of record) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-5 Maturity Advancement Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §15)
- **Realisation:** `lattice/internal/stimulus/behaviour/maturity.go` (`TriggerMA1`, `MaturityTriggerDetermination`, `MaturityEvidence`, `MaturityEvidenceKinds`)
- **Architectural basis:** commission §5 Core Principle — the runtime may conclude maturity *might* have increased, never *has*; only governance determines that. Commission §6 — no evidence source is self-authorising.

---

## 1. The trigger of record — MA-1

The commissioned maturity trigger is **MA-1 "Maturity Evidence Observed"**, carried over the F-4 Review family signal type `TypeMaturityEvidenceObserved`.

The determination of record is **computed from the doctrine registry (`family.AdoptedRegistry`) at package level** — never from a runtime's registry. A deployment registry cannot self-authorise the trigger, re-route its signal type or undershoot the doctrine family permission (`maturityDriftFindings` records any divergence as an architecture defect; `TestWSER5DriftRoutingReauthorisationRefused`, `TestWSER5DriftPermissionUndershootRefused` — both PASS).

| Field | Determination of record |
|---|---|
| `Trigger` | `MA-1` |
| `Stimulus` | Maturity Evidence Observed |
| `SignalType` | `TypeMaturityEvidenceObserved` |
| `FamilyID` | `F-4` (Review) |
| `Status` | `Permitted` — F-4 permits Candidate outcomes, so MA-1 deliveries may carry `MA-1` maturity nominations |

Provenance note: WS-E-4 proposed this stimulus without self-authorisation (RE-6 posture, proposed-not-commissioned for re-evaluation); WS-E-5 is the Authority's commissioning act for it as a **maturity** trigger. The two commissions remain distinct: a re-evaluation nomination over `TypeMaturityEvidenceObserved` is still refused (`WS-E4-T1` — `TestWSER5GuardMaturityTypeExclusivity`, PASS), and at most one commissioned nomination may be carried per proposal (`WS-E5-M1` — `TestWSER5GuardSingleNominationPerProposal`, PASS).

## 2. The evidence catalogue — ME-1..ME-5

The commissioned evidence kinds (commission §6), in commissioned order, returned verbatim by `MaturityEvidenceKinds()`:

| Kind | Name | Commission §6 model |
|---|---|---|
| `ME-1` | Usage Accumulation | utilisation observed against the subject |
| `ME-2` | Corroborating Evidence | independent observation agreeing with the subject |
| `ME-3` | Stability Duration | the subject has held stable over observed duration |
| `ME-4` | Re-Evaluation History | the subject's re-evaluation record (may be disconfirming) |
| `ME-5` | Governance Review History | the subject's governance review record |

The vocabulary is **closed**: an item carrying an unknown kind is refused (`WS-E5-M2` — `TestWSER5GuardUnknownEvidenceKindRefused`, PASS: `ME-9` refused).

## 3. The evidence item

`MaturityEvidence` records one collected input:

| Field | Rule |
|---|---|
| `Kind` | commissioned kind `ME-1`..`ME-5`; unknown kinds refused (`WS-E5-M2`) |
| `Detail` | the observation of record; non-empty (a bare claim is not evidence — `WS-E5-M2`) |
| `Source` | where the evidence was observed; non-empty and **external to the producing handler** — an item citing the handler's own delivery identity (`<signalType>#1`) is refused (no self-authorising evidence source, commission §6 — `TestWSER5GuardNoSelfAuthorisingSource`, PASS; replay-side `TestRATE5F5ReplayFabricatesMaturity` self-sourced sub-case, PASS) |
| `Disconfirming` | handler-recorded polarity: `false` (default) supports maturity; `true` records an indicator against maturity (e.g. an unresolved re-evaluation challenge). Both polarities are lawful evidence |

## 4. Polarity model — recorded, never resolved

An evidence item records an observation; it never resolves one (commission §6 ME-4/ME-5 are histories that may cut either way). The runtime's discipline:

- polarity is handler-recorded and replayed verbatim;
- conflicting indicators (mixed confirming/disconfirming collections) are **recorded verbatim and unresolved** as a declared disclosure — conflict resolution belongs to governance, never the runtime (RAT-E5-D2; `TestRATE5D2ConflictingIndicators`, PASS).

## 5. The evidence floor — WS-E5-M2

A maturity nomination carries **at least one lawful evidence item**. Maturity without evidence is refused, never concluded (RAT-E5-F1; `TestRATE5F1MaturityWithoutEvidence`, PASS). The floor is enforced identically at production, replay and audit because all three consume the same shared determination (`maturityViolations`) — eligibility, replay and audit cannot disagree.

Sparse evidence is *lawful but disclosed*: a single-item collection produces a declared disclosure (`sparse maturity evidence (single item) — candidacy is recorded; the corroboration posture is governance's to weigh`, RAT-E5-D1; `TestRATE5D1SparseEvidence`, PASS). The floor is the runtime's; corroboration weight is governance's.

## 6. No self-authorisation — the doctrine spine

Three layers, each independently evidenced:

1. **Trigger doctrine is package-level** — computed from `family.AdoptedRegistry()`, immune to runtime registry mutation (§1).
2. **Evidence sources are external** — the producing handler may never cite itself as an evidence source (`WS-E5-M2`).
3. **Posture is might-only** — the sole lawful nomination posture is `MaturityMightHaveIncreased` (D2 pack §5); a `MaturityHasIncreased` claim is refused at production and at replay (`TestRATE5F5ReplayFabricatesMaturity`, PASS).

No evidence source is self-authorising; no posture asserts a *has*; no registry can re-authorise a trigger.

*End of WS-E-5-D1.*
# WS-E-5-D2 — Maturity Candidate Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-5-COMMISSION-01 (COMMISSIONED) §7, deliverable D2 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-4-REVIEW-DISPOSITION-01; WS-E-3-D1/D2 packs (candidate machinery of record); WS-E-4-D2 pack (nomination carriage pattern) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-5 Maturity Advancement Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §15)
- **Realisation:** `lattice/internal/stimulus/behaviour/maturity.go` (`MaturityNomination`, `cloneMaturityNomination`); additive extension of `CandidateProposal`/`ReviewCandidate` in `candidate.go`
- **Architectural basis:** commission §5 Core Principle — the runtime may conclude maturity *might* have increased, never *has*; the candidate artefact of record remains the WS-E-3 `ReviewCandidate`

---

## 1. The nomination

`MaturityNomination` is a handler's declaration that its proposal is a commissioned maturity candidacy:

| Field | Type | Rule |
|---|---|---|
| `Kind` | `string` | the maturity posture of record — only **`MaturityMightHaveIncreased`** is lawful (`WS-E5-M1`) |
| `Basis` | `string` | optional handler-declared basis; non-governance context |
| `Evidence` | `[]MaturityEvidence` | collected evidence of record; at least one lawful item (`WS-E5-M2`); replayed verbatim |

The nomination is **handler-supplied context**; everything lawful about it is validated against the doctrine determinations (D1 pack). The runtime derives candidacy, lineage and identity exactly as in WS-E-3, so a maturity nomination can never influence a candidate's identity (RC-1).

## 2. Carriage

`CandidateProposal` gains `Maturity *MaturityNomination`; `ReviewCandidate` gains the same field, carried verbatim from the lawful proposal. The field is **additive and nil-defaulted**: a nil nomination is plain WS-E-3 candidacy, which is why the entire WS-E-3 battery (25 named tests) and the WS-E-4 battery (29 named tests) pass unmodified. Evidence: WS-E-4's `TestRATE4GuardPlainWSER3CandidacyCoexists` (PASS — plain candidacy produced and replayed on a contract that carries both nomination paths).

## 3. Cloning discipline

`cloneMaturityNomination` deep-copies the nomination including its evidence slice. Clones occur at three boundaries, so recorded and replayed candidates never alias handler state:

1. **Production** — `produceCandidates` clones the proposal's nomination into the candidate.
2. **Persistence** — the candidate ledger clones alongside `Subjects`/`Metadata` (the ledger owns its durable state).
3. **Replay** — `ReplayCandidate` clones into the replayed copy (D3 pack).

Evidence: `TestRATE5G3ReplayReproducesCandidate` (PASS) additionally asserts the replayed evidence slice is **not** the recorded slice.

## 4. What the candidate still is

A nominated candidate is a `ReviewCandidate` — F-4, RT-4 Authoritative, at `GovernanceIntake` status with a derived `Recorded` intake:

- **Identity** — unchanged derivation: `CandidateID = deriveCandidateID("F-4", deriveTriggerDigest(...))`; the nomination never influences identity (RC-1). De-duplication and suppression (HR-6) behave identically (`TestRATE5D4AlreadyUnderReview`, PASS — recorded operational outcome).
- **RL-1 durable witness** — `SignalID`, `EventID`, `Source`, `Subjects` embedded verbatim from the transient triggering signal. Evidence: `TestRATE5G2CorroborationProducesCandidate` (PASS); `TestRATE5F2CandidateWithoutLineage` (PASS — refusal).
- **Status** — the closed two-value `CandidateStatus` set is untouched; no approved, promoted, adopted or asserted state exists anywhere in the type (RC-3; commission §14 automatic failure conditions remain structurally excluded — D5 pack §4).
- **Attribution** — the nomination does not replace attribution: `HR-5` still refuses anonymous proposals (`TestRATE5F2CandidateWithoutAttribution` posture, PASS), and `RC-4` still refuses governance-reserved metadata and non-Review kinds on nominated proposals (`TestRATE5F3`, `TestRATE5F4` — PASS).

## 5. The might-vs-has posture (commission §5)

The sole lawful posture of record is `MaturityMightHaveIncreased`: the candidate proposes maturity **for governance determination and asserts nothing**.

- A nomination carrying any other posture (e.g. `MaturityHasIncreased`) is refused at production and at replay as a fabrication of authority (`WS-E5-M1`; `TestRATE5F5ReplayFabricatesMaturity` uncommissioned-posture sub-case, PASS).
- `TestWSER5EvidenceModel` (PASS) pins the catalogue: `commissionedMaturityPosture("MaturityMightHaveIncreased")` is true; `commissionedMaturityPosture("MaturityHasIncreased")` is false.
- The verification of record carries the posture as a declared disclosure (D5 pack §3): *the runtime may conclude that maturity might have increased, never that it has; only governance determines maturity*.

The runtime may therefore conclude a **might**; it has no type, no path and no rule by which to conclude a **has**.

## 6. Mutual exclusion with the re-evaluation branch

The WS-E-4 and WS-E-5 nomination paths coexist on the same proposal type, and the production gate enforces **at most one commissioned nomination per proposal** (`WS-E5-M1`): the two postures are distinct behavioural branches, never a combined claim (`TestWSER5GuardSingleNominationPerProposal`, PASS — both-nominations proposal refused). A maturity nomination over a non-maturity signal type is refused by the same rule's type-match limb (`TestWSER5GuardMaturityTypeExclusivity`, PASS — nomination over `TypeEvidenceContradicted` refused; the contract binds both types, only `TypeMaturityEvidenceObserved` carries the trigger).

*End of WS-E-5-D2.*
# WS-E-5-D3 — Maturity Replay Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-5-COMMISSION-01 (COMMISSIONED) §7, deliverable D3 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-4-REVIEW-DISPOSITION-01; WS-E-3-D4 pack (replay machinery of record); WS-E-4-D4 pack (nomination replay pattern) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-5 Maturity Advancement Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §15)
- **Realisation:** `lattice/internal/stimulus/behaviour/candidate.go` (`ReplayCandidate` maturity-violation limb, replay clone); `maturity.go` (`maturityViolations` shared determination)
- **Architectural basis:** AC-E5-3 (candidate replay operational); AC-E5-10 (no replay fabrication); REI-3 (all re-evaluation/maturity outcomes replayable, attributable, auditable)

---

## 1. Replay is re-derivation over recorded lineage

`ReplayCandidate` reproduces a recorded candidate by re-deriving identity, intake and lineage from the recorded fields — exactly the WS-E-3 machinery of record — and now additionally re-validates the maturity nomination of record against the doctrine rules. A replayed maturity candidate is an **equivalent reconstruction**: identical fields, independently owned slices.

## 2. Fabrication refusal at replay (RAT-E5-F5)

Before the replayed copy is constructed, `ReplayCandidate` consumes the same shared determination used at production (`maturityViolations(candidate.Maturity, candidate.SignalType, candidate.Handler)`). Any violation refuses the replay with `ET-1` at surface `candidate-replay`, subject `Maturity Nomination`, suffixed *— replay would fabricate the maturity nomination (RAT-E5-F5)*. Because production, replay and audit share one determination, they cannot disagree.

Refused fabrications, each evidenced (`TestRATE5F5ReplayFabricatesMaturity`, PASS):

| Fabrication | Refusal | Rule |
|---|---|---|
| uncommissioned posture (`MaturityHasIncreased`) | replay refused | `WS-E5-M1` |
| nomination stripped below the evidence floor | replay refused | `WS-E5-M2` |
| self-sourced evidence item (cites the producing handler) | replay refused | `WS-E5-M2` |
| identity-only candidate citing no source at all | replay refused | `WS-E5-M2` |

The final sub-case is fully lineage-consistent (lawful subjects, derived digest, derived ID, `Recorded` intake) — identity alone cannot legitimise the nomination; only the evidence floor can.

## 3. Lawful evidence expansion replays

Replay validates the **lawfulness of each evidence item**, not collection equality: a recorded nomination that gains an additional *lawful* item (commissioned kind, non-empty observation, external source) replays successfully, because the identity of record is invariant to evidence content (RC-1) and every item of the expanded collection satisfies the floor. Unlawful modifications — posture changes, floor violations, self-sourcing — are refused per §2. Evidence: `TestRATE5F5ReplayFabricatesMaturity` lawful-expansion sub-case (PASS).

## 4. Deep-copy discipline at replay

The replayed copy deep-copies the nomination: `replayed.Maturity = cloneMaturityNomination(candidate.Maturity)` — the replayed evidence slice is independently owned, never aliased to the recorded candidate or the handler (D2 pack §3, boundary 3). Evidence: `TestRATE5G3ReplayReproducesCandidate` (PASS — slice identity asserted distinct).

## 5. Historical replay (RAT-E5-D3)

A historically recorded maturity candidate replays to an equivalent reconstruction on a fresh runtime: `TestRATE5D3HistoricalReplay` (PASS) re-dispatches the same stimulus envelope against a rebuilt runtime and asserts the reproduced candidate matches the recorded one field-for-field, with the evidence collection carried verbatim.

## 6. What replay still refuses

The maturity limb is additive to the WS-E-3/WS-E-4 replay refusals, all of which remain in force: identity/intake reproduction failures (`WS-E3-R1`), missing attribution (`HR-5`), uncommissioned re-evaluation triggers (`WS-E4-T1`). The replay surface therefore fabricates nothing: no lineage, no attribution, no nomination, no evidence, no posture.

*End of WS-E-5-D3.*
# WS-E-5-D4 — Maturity Audit Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-5-COMMISSION-01 (COMMISSIONED) §7, deliverable D4 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-4-REVIEW-DISPOSITION-01; WS-E-3-D5 pack (candidate-estate audit machinery of record); WS-E-4-D5 pack (audit pattern) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-5 Maturity Advancement Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §15)
- **Realisation:** `lattice/internal/stimulus/behaviour/maturity.go` (`AuditMaturity`, `MaturityAuditReport`, `maturityFindings`, `maturityDriftFindings`)
- **Architectural basis:** AC-E5-4 (candidate audit operational); AC-E5-5/6 (attribution and lineage complete); REI-3 (outcomes auditable); WS-E5-A1 (every maturity nomination audited against the evidence model of record)

---

## 1. Composition

`AuditMaturity(rt)` produces the deterministic `MaturityAuditReport` over the runtime's maturity estate:

| Component | Source |
|---|---|
| `Candidates` | count of recorded candidates (candidate-estate audit machinery of record, WS-E-3-D5) |
| `Triggers` | the doctrine maturity trigger determination of record (`MA-1`) |
| `Findings` | candidate-estate audit findings (base) **then** doctrine-drift findings of the runtime registry (`maturityDriftFindings`) |

Findings compose in deterministic order; identical runtimes produce identical reports. The runtime lock is held for the duration of the audit, so the report is a consistent snapshot.

## 2. Per-candidate maturity findings (WS-E5-A1)

`maturityFindings` renders one candidate's maturity estate:

- **Doctrine violations** — the shared determination (`maturityViolations`) rendered as `KindConformanceDefect` findings, subject = `CandidateID`, rule `WS-E5-M1`/`WS-E5-M2`. Nil nominations produce no findings — plain WS-E-3 candidacy remains outside the maturity estate.
- **Sparse evidence (disclosure)** — a single-item collection is lawful but disclosed: *sparse maturity evidence (single item) — candidacy is recorded; the corroboration posture is governance's to weigh* (RAT-E5-D1; `TestRATE5D1SparseEvidence`, PASS).
- **Conflicting indicators (disclosure)** — mixed confirming/disconfirming collections are recorded verbatim and unresolved: *conflicting maturity indicators (N confirming, M disconfirming) recorded verbatim and unresolved — conflict resolution belongs to governance, never the runtime* (RAT-E5-D2; `TestRATE5D2ConflictingIndicators`, PASS).

The runtime records both disclosures and resolves neither — polarity and corroboration weight are governance's to weigh, never the runtime's.

## 3. Doctrine-drift findings

`maturityDriftFindings(reg)` compares the runtime registry against the doctrine determination of record for `MA-1`:

- routing divergence (type re-routed or unroutable) → `KindArchitectureDefect`, rule `WS-E5-M1`, subject `MA-1`, detail *…authority leakage*;
- permission undershoot (runtime family prohibits Candidate) → `KindArchitectureDefect`, rule `WS-E5-M3`, subject `MA-1`.

Evidence: `TestWSER5DriftRoutingReauthorisationRefused` (PASS — drift registry + re-homed contract; production refused at dispatch and the audit-bearing verification records the architecture defect); `TestWSER5DriftPermissionUndershootRefused` (PASS — registration refused and the architecture defect recorded).

## 4. Finding classes

| Class | Meaning | Blocking |
|---|---|---|
| `KindConformanceDefect` | a recorded nomination violates the evidence model of record | yes (`Defects()`) |
| `KindArchitectureDefect` | the runtime registry diverges from doctrine routing/permission | yes (`Defects()`) |
| `KindDisclosed` | declared scope disclosures (posture, evidence model, sparse evidence, conflicting indicators) | no (`Disclosures()`) |

`Defects()` excludes disclosures; `Disclosures()` returns only declared disclosures — the classification is closed, never ambiguous.

## 5. Audit evidence (G4 / I4)

- **RAT-E5-G4** `TestRATE5G4AuditReconstructsCandidate` (PASS): the audit report over a runtime holding one maturity candidate reconstructs the candidate's estate — attribution, lineage, evidence of record — with no defects and only the declared disclosures.
- **RAT-E5-I4** `TestRATE5I4AuditCandidate` (PASS): the integration path Stimulus → Signal → Handler → Candidate → Audit; the audit report carries the candidate and the trigger determination of record.
- **AC-E5-5/AC-E5-6**: attribution and lineage are audited through the WS-E-3 candidate-estate machinery (unchanged), with the maturity nomination carried verbatim — `TestRATE5G2CorroborationProducesCandidate` (PASS).

*End of WS-E-5-D4.*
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
# WS-E-5-D6 — Maturity Readiness Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-5-COMMISSION-01 (COMMISSIONED) §7, deliverable D6; §13 Gates A–E; §15 missing-capability response -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-4-REVIEW-DISPOSITION-01; WS-E-3-D6 pack (readiness machinery of record) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-5 Maturity Advancement Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §15)
- **Realisation:** `lattice/internal/stimulus/behaviour/maturity.go` (`ReadinessMaturity`, `MaturityReadiness`, `MaturityGate`)
- **Architectural basis:** commission §13 — Gates A–E in executable form; §15 — missing-capability response for the Authority's capability map

---

## 1. Gate derivation

`ReadinessMaturity(rt)` derives the five acceptance gates of commission §13 from the verification findings of record: a gate is **READY** when no blocking defect finding bears on its rules; otherwise **NOT-READY**, with the blocking findings named in its basis. Each basis names both the rules of record the gate stands on and the runtime evidence observed. Identical runtimes produce identical reports.

| Gate | Name | Rules of record | Clean-runtime determination |
|---|---|---|---|
| A | Maturity Evidence | `WS-E5-M2` | READY — evidence floor over the closed ME-1..ME-5 catalogue; no self-authorising evidence source |
| B | Maturity Candidate Production | `WS-E5-M1`, `WS-E5-M3` | READY — posture and family permission over trigger `MA-1` (`TypeMaturityEvidenceObserved` via F-4, doctrine Permitted) |
| C | Governance Intake | `RC-3` | READY — intake recorded at candidacy, identity-derived, disposition `Recorded`; governance external to the runtime |
| D | Replay | `WS-E3-R1`, `RL-1`, `WS-E5-M1`, `WS-E5-M2` | READY — replay re-derivation over recorded lineage with fabrication refused and RL-1 witness embedded |
| E | Governance Separation | `RC-3`, `WS-E5-M1`, `WS-E5-M3` | READY — closed two-value status set, Review-only kind allow-list, no promotion/approval/assertion path |

Evidence: `TestWSER5ReadinessGates` (PASS — five gates, commissioned names verified, all READY, `Candidates == 1`, zero defects on a clean runtime).

## 2. Acceptance posture

All five gates are READY on the verified estate; every criterion AC-E5-1..12 is satisfied (D5 pack §2); the full 27-test WS-E-5 battery passes with the WS-E-3 (25) and WS-E-4 (29) batteries unmodified. **WS-E-5 is COMPLETE · REVIEW-READY · UNCOMMITTED** — the acceptance gate of commission §15 belongs to the Authority.

## 3. Commission §15 — capability-map completeness response

The commission §15 directs: *should any remaining capabilities not be sufficiently designed or missing from the above capability map, provide adequate context for the Authority to introduce them into the mapping at an appropriate point in the sequence.*

The implementation estate surfaces five areas not presently mapped. None blocks WS-E-5; each is offered with context for the Authority's sequencing determination.

### 3.1 Retention & Replay Conformance Surveillance

**Context.** RL-2 makes deployment-policy undershoot a *conformance failure*, and `maturityDriftFindings` (with its WS-E-4 counterpart) detects registry drift against doctrine **at verification time**. But drift is a property of *deployments over time*, not only of a runtime at a moment: a deployment may conform at acceptance and drift later (policy registry replaced, family estate re-issued, retention policy tightened below a replay floor).

**Suggested mapping.** A surveillance milestone (WS-E-6a candidate, or folded into WS-E-6 Replay Execution Behaviour): periodic or on-mutation re-verification of deployment policy against the doctrine replay floor, with conformance-failure records emitted into F-5/F-8. Depends only on WS-E-1..2 machinery already realised.

### 3.2 Escalation & Dead-Letter Evolution Behaviour

**Context.** HR-8 escalation discipline and the dead-letter handler are realised as *operational* machinery (WS-E-2 disposition F-5 accepted the escalation-metadata posture). Their *evolution* behaviour is unmapped: does a dead-lettered maturity or re-evaluation delivery re-enter the candidate estate, and under what family, outcome class and retention class?

**Suggested mapping.** A milestone after WS-E-6 (replay) — escalation re-entry is only safely definable once replay outcome assignment (RO-1..RO-5) exists, because re-entry must be replayable and lineage-preserving to satisfy RL-1/RL-2.

### 3.3 Family & Contract Lifecycle Behaviour

**Context.** The F-1..F-8 estate is doctrine-fixed (ADOPTION-01); adding a signal type or family today is a governance act with no runtime behaviour. WS-E-5 needed none — but future evolution behaviour (e.g. new maturity evidence kinds beyond ME-5, new triggers beyond MA-1) will require *commissioned onboarding*: contract registration, outcome-space extension and conformance re-validation as signal-driven behaviour rather than code change.

**Suggested mapping.** A future WS-E milestone (post-closure or WS-F): signal-driven family/contract onboarding with governance-gated activation. The closed-vocabulary refusal discipline of WS-E-5 (`ME-9` refused) is the pattern such onboarding must generalise without violating.

### 3.4 Suppression & De-duplication Aggregate Lifecycle

**Context.** De-duplication and suppression (HR-6, `CandidateSuppressed`) currently record operational outcomes; F-4 classifies `Observational` outcomes at RET-2 Aggregated with **SUMMARY-class replay by aggregate**. No behaviour yet governs the *lifecycle of those aggregates* — compaction, summarisation, or aggregate replay execution — although F-4's replay declaration depends on them.

**Suggested mapping.** Either folded into WS-E-6 (Replay Execution Behaviour — aggregate replay is a replay concern) or a small follow-on; the RT-2 aggregate mechanics of F-1/F-7 make it cross-family, so the Authority may prefer a dedicated milestone after WS-E-7.

### 3.5 WS-E Preservation Package

**Context.** The WS-E-2 review disposition §9 directs that the dispositions and their evidence estates be included in a future **WS-E Preservation Package**. No milestone in the §15 capability map owns its assembly.

**Suggested mapping.** A closure-preparation milestone after WS-E-7 (and WS-E-8 if commissioned), ahead of WS-E Closure: assemble contracts, conformance evidence, replay evidence, retention evidence, dispatch-ledger verification and the review/disposition chain (including REVIEW-NOTE-01's recorded observation) into the preservation package. Purely aggregative; depends on all prior milestones' evidence estates.

## 4. Sequencing observation

Of the five areas, only 3.1 (conformance surveillance) and 3.4 (aggregate lifecycle) touch realised machinery directly; 3.2 and 3.3 are new behaviour; 3.5 is aggregation. None reopens a prior disposition, and none alters the adopted behavioural chain `Stimulus → Signal → Handler → Classified Outcome` or the specialised branch realised by WS-E-3..5. The Authority may therefore sequence them into the remaining WS-E map, defer them to WS-F, or record them as closure observations without disturbing WS-E-5's acceptance.

*End of WS-E-5-D6.*
