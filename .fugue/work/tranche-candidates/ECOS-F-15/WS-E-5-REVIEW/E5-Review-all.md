# E5-R-D1 — Maturity Evidence Review

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-5-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §8, deliverable E5-R-D1; ADDENDUM-01 §2 checklist -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-5 Maturity Advancement Behaviour · **Review area:** Section A — Maturity Evidence Model (WS-E-5-D1)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/maturity.go` (trigger doctrine, evidence model, `maturityViolations`); `WS-E-5-D1` pack

---

## 1. ADDENDUM-01 §2 checklist — question by question

### MA-1 the sole commissioned trigger? — **YES**

`MaturityTrigger()` returns exactly one determination of record; `AuditMaturity`/`VerifyMaturity` carry `Triggers: []MaturityTriggerDetermination{MaturityTrigger()}` — the maturity estate has exactly one trigger (`maturity.go` L211–213, L433, L492). The determination is pinned field-for-field by `TestWSER5EvidenceModel` (PASS): `Trigger == TriggerMA1`, `Stimulus == "Maturity Evidence Observed"`, `SignalType == TypeMaturityEvidenceObserved`, `FamilyID == F-4`, `Status == TriggerPermitted`.

### RE-1..RE-6 excluded? — **YES**

Excluded bidirectionally and structurally:

- A maturity nomination is type-bound to the MA-1 signal type: `maturityViolations` refuses any nomination delivered over a non-maturity type (`WS-E5-M1` type-match limb, `maturity.go` L257–263) — `TestWSER5GuardMaturityTypeExclusivity` (PASS) refuses a maturity nomination over `TypeEvidenceContradicted` even though the contract binds both types.
- Conversely, a re-evaluation nomination over `TypeMaturityEvidenceObserved` remains refused under `WS-E4-T1` — `TestRATE4GuardProposedNotCommissionedRefused` (PASS, unmodified WS-E-4 battery): RE-2 over the maturity signal type produces a loud refusal and zero candidacy.
- At most one commissioned nomination may be carried per proposal (`WS-E5-M1` posture limb) — `TestWSER5GuardSingleNominationPerProposal` (PASS): both-nominations proposals are refused.

### Proposed triggers clearly non-authoritative? — **YES**

The commission §6 permits the implementation to propose additional maturity stimuli but forbids self-authorisation. The implementation **proposed none** — the trigger catalogue of record is exactly `MA-1`, with no proposed-but-uncommissioned maturity stimuli existing anywhere in the estate (source inspection: `maturity.go` declares one trigger constant and one determination). The mechanism that would enforce non-authorisation is in force regardless: the trigger determination is computed from `family.AdoptedRegistry()` at package level (`maturity.go` L40–44, L178–186) and never from a runtime's registry — see VR-4 below.

### No evidence source self-authorising? — **YES**

`maturityViolations` refuses an evidence item whose `Source` equals the producing handler's delivery identity (`WS-E5-M2`, `maturity.go` L294–300). Enforced at all three consumers of the shared determination:

- production — `TestWSER5GuardNoSelfAuthorisingSource` (PASS): source `TypeMaturityEvidenceObserved+"#1"` refused;
- replay — `TestRATE5F5ReplayFabricatesMaturity` self-sourced sub-case (PASS): a fabricated self-citing item is refused at replay;
- audit — the same determination renders the violation as a `KindConformanceDefect` finding (WS-E5-A1 posture).

### ME-1..ME-5 closed? — **YES**

The catalogue is returned verbatim by `MaturityEvidenceKinds()` in commissioned order (`maturity.go` L217–225) and the vocabulary is closed: unknown kinds refused (`WS-E5-M2`) — `TestWSER5GuardUnknownEvidenceKindRefused` (PASS: `ME-9` refused). Evidence: WS-E-5-D1 §2; rule `WS-E5-M2`; `TestWSER5EvidenceModel` additionally pins the catalogue contents and order.

### Evidence polarity recorded, not resolved? — **YES (VR-2)**

`MaturityEvidence.Disconfirming` records handler-observed polarity carried verbatim through production, persistence and replay; nothing in the runtime reads polarity to decide anything — it is only counted for the disclosure finding (`maturity.go` L365–372) and never altered. Both polarities are lawful evidence; a conflicting collection produces a **declared disclosure**, never a resolution (VR-3): `TestRATE5D2ConflictingIndicators` (PASS) — *conflicting maturity indicators (N confirming, M disconfirming) recorded verbatim and unresolved — conflict resolution belongs to governance, never the runtime* (WS-E5-A1 posture; WS-E-5-D1 §4). Evidence: WS-E-5-D1 §3–4; `TestRATE5G3ReplayReproducesCandidate` (PASS — polarity replayed verbatim).

### Candidate identity independent from evidence content? — **YES (VR-5)**

Structurally: `CandidateID = deriveCandidateID(FamilyReview, deriveTriggerDigest(...))` — the derivation inputs are family and trigger digest over signal identity and subjects; the nomination and its evidence are **not inputs** (source inspection, `candidate.go` identity derivation; RC-1 posture, WS-E-5-D2 §4). Behaviourally: `TestRATE5F5ReplayFabricatesMaturity` lawful-expansion sub-case (PASS) — a recorded nomination with modified evidence replays under the unchanged identity; `TestRATE5D4AlreadyUnderReview` (PASS) — de-duplication and suppression (HR-6) are unaffected by evidence content.

## 2. Specific review requirements verified in this section

- **VR-1 (evidence never self-authorising)** — three-layer spine: package-level trigger doctrine (no runtime self-authorisation), external-source rule (`WS-E5-M2`), might-only posture (`WS-E5-M1`). Evidence: WS-E-5-D1 §6; `TestWSER5GuardNoSelfAuthorisingSource`; `TestWSER5DriftRoutingReauthorisationRefused`.
- **VR-2 (polarity recorded, not resolved)** — §1 above.
- **VR-4 (MA-1 not self-authorisable through runtime configuration)** — the determination of record is package-level from `family.AdoptedRegistry()`; a runtime registry cannot re-route the trigger's type without refusal: `TestWSER5DriftRoutingReauthorisationRefused` (PASS — drift registry + re-homed contract; dispatch refused under `WS-E5-M1` routing limb and the drift recorded as a `KindArchitectureDefect` by `maturityDriftFindings`) and `TestWSER5DriftPermissionUndershootRefused` (PASS — permission undershoot refused at registration and recorded). Additionally the WS-E-2 registration conformance layer independently refuses any contract consuming a signal type owned by a family it does not serve — drift cannot even reach production.

## 3. Findings

| # | Finding | Class |
|---|---|---|
| D1-F1 | ADDENDUM-01 §3–§6 section labels reuse WS-E-4 deliverable titles (D3 "Eligibility Determination Rules", D4 "Replay Model", D5 "Audit Report", D6 "Verification Report") while the WS-E-5 commission §7 titles its packs D3 Replay Model, D4 Audit Report, D5 Verification Report, D6 Readiness Report; all six content areas exist in the estate — eligibility rules are realised within D1 §5 (evidence floor) and D2, and are reviewed under this review's D1/D2/D3 packs | DISCLOSED ACCEPTABLE DIFFERENCE |

No MATURITY DEFECT, CONFORMANCE DEFECT or DOCUMENTATION DEFECT identified in Section A. Every checklist item is evidenced by the named tests, all PASS.

*End of E5-R-D1.*
# E5-R-D2 — Maturity Candidate Review

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-5-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §8, deliverable E5-R-D2; ADDENDUM-01 §3 checklist -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-5 Maturity Advancement Behaviour · **Review area:** Section B — Maturity Candidate Model (WS-E-5-D2)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/maturity.go` (`MaturityNomination`, `cloneMaturityNomination`); additive `candidate.go` wiring; `WS-E-5-D2` pack

---

## 1. ADDENDUM-01 §3 checklist — question by question

### MaturityMightHaveIncreased the sole lawful posture? — **YES**

`commissionedMaturityPosture` is closed over exactly one constant (`maturity.go` L230–232); `TestWSER5EvidenceModel` (PASS) pins it: `commissionedMaturityPosture(MaturityMightHaveIncreased)` true, `commissionedMaturityPosture("MaturityHasIncreased")` false. Evidence: WS-E-5-D2 §5; rule `WS-E5-M1`.

### MaturityHasIncreased impossible? — **YES**

Refused at **production** (`validateMaturityNomination` → `store.ET1`, surface `candidate-production`, `WS-E5-M1`) and at **replay** (`ReplayCandidate` → `store.ET1`, surface `candidate-replay`, `WS-E5-M1` — *replay would fabricate the maturity nomination*, RAT-E5-F5 posture): `TestRATE5F5ReplayFabricatesMaturity` uncommissioned-posture sub-case (PASS). Beyond refusal, a "has" claim has **no writable surface**: maturity exists only as a nomination field on `ReviewCandidate`; no maturity state is readable or writable anywhere in the runtime (package-wide source inspection; §7 automatic-failure exclusion, E5-R-D5 §1). The runtime may conclude a might; it has no type, no path and no rule by which to conclude a has (commission §5).

### Replay clones deep copies? — **YES**

`cloneMaturityNomination` deep-copies the nomination including its evidence slice (`maturity.go` L142–149) at three boundaries — production, persistence, replay (WS-E-5-D2 §3). `TestRATE5G3ReplayReproducesCandidate` (PASS) asserts the replayed evidence slice is not the recorded slice (alias-freedom).

### Attribution preserved? — **YES**

The nomination does not replace attribution: `HR-5` refusal of anonymous proposals is unchanged WS-E-3 machinery — `TestRATE3F2CandidateWithoutAttribution` (PASS, unmodified WS-E-3 battery, `validateProposal` unchanged); the maturity estate adds no attribution surface and `TestRATE5F4GovernanceMetadataInjected` (PASS) confirms governance-reserved metadata is refused on maturity proposals. Evidence: WS-E-5-D2 §4; rule `HR-5`.

### RL-1 preserved? — **YES**

The contract carries `LineageFields: family.RL1MinimumIdentifiers` (`maturityContract()`, `maturity_test.go` L34); every candidate embeds `SignalID`, `EventID`, `Source`, `Subjects` verbatim from the transient triggering signal (WS-E-5-D2 §4). Ledger-level enforcement: `TestRATE5F2CandidateWithoutLineage` (PASS) — a maturity candidate with an empty `EventID` is refused at persistence under `RL-1`. Production-path evidence: `TestRATE5G2CorroborationProducesCandidate` (PASS) — candidacy carries full lineage and replays. Evidence: rule `RL-1`; WS-E-5-D5 §2 (AC-E5-11 SATISFIED).

### Governance absent? — **YES**

- Governance intake remains a **derived handoff fact**: `IntakeDispositionRecorded`, identity-derived, replay-double-enforced (unchanged WS-E-3 machinery) — `TestRATE5G5GovernanceIntakeProduced`, `TestRATE5I2CandidateGovernanceIntake` (PASS).
- Governance-reserved metadata refused: `TestRATE5F4GovernanceMetadataInjected` (PASS, `RC-4`).
- No decision vocabulary, state, metadata or code path exists in the maturity estate (package-wide source inspection; E5-R-D5 §2).
- The posture of record subordinates candidacy to governance: might-only (`WS-E5-M1`), sparse-evidence weight explicitly governance's (`WS-E5-A1` disclosure), conflict resolution explicitly governance's (VR-3).

## 2. E5-RQ-10 — distinctness of maturity candidates

**Are maturity candidates distinct from review candidates, assertions, and governed outcomes?** — **YES, with one disclosed distinction** (D2-F1 below):

- **From assertions** — structurally distinct: closed two-value `CandidateStatus` set (`GovernanceIntake`/`Recorded`); no asserted state exists; the kind allow-list refuses non-Review kinds on nominated proposals — `TestRATE5F3CandidateSelfPromotes` (PASS: a `Promote` kind proposal refused).
- **From governed outcomes** — structurally distinct: governance intake records the handoff and nothing more; no decision type exists; `TestRATE5F4GovernanceMetadataInjected` (PASS).
- **From plain review candidacy** — distinct at the **nomination branch**: a maturity candidate is a `ReviewCandidate` carrying `Maturity != nil` over the MA-1 signal type with the might-only posture of record; plain WS-E-3 candidacy carries `Maturity == nil` and remains fully lawful on the same runtime (`TestRATE4GuardPlainWSER3CandidacyCoexists`, PASS, unmodified WS-E-4 battery). The branches are mutually exclusive per proposal (`WS-E5-M1` at-most-one rule). This is the adopted architecture working as designed — one candidate artefact of record (WS-E-3 machinery) with commissioned nomination branches — not a defect.

## 3. Findings

| # | Finding | Class |
|---|---|---|
| D2-F1 | A maturity candidate is the same `ReviewCandidate` type as a plain review candidate — the maturity branch is carried by the nomination field, the MA-1 signal type and the might-only posture, not by a distinct candidate type. This matches the adopted architecture (one candidate artefact of record, WS-E-3 machinery reused per commission §2 scope) and E5-RQ-10 is answered through the branch distinctions above | DISCLOSED ACCEPTABLE DIFFERENCE |

No MATURITY DEFECT, GOVERNANCE DEFECT or CONFORMANCE DEFECT identified in Section B. Every checklist item is evidenced by the named tests, all PASS.

*End of E5-R-D2.*
# E5-R-D3 — Replay Review

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-5-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §8, deliverable E5-R-D3; ADDENDUM-01 §4 checklist (incl. the mandatory Lawful Expansion finding) -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-5 Maturity Advancement Behaviour · **Review area:** Replay Model (WS-E-5-D3 pack; ADDENDUM-01 §3 "Eligibility Determination Rules" content reviewed in E5-R-D1/D2)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/candidate.go` (`ReplayCandidate` maturity limb); `maturity.go` (`maturityViolations` shared determination); `WS-E-5-D3` pack

---

## 1. ADDENDUM-01 §4 checklist — question by question

### Is replay a derivation? — **YES**

`ReplayCandidate` re-derives identity, intake and lineage from the recorded fields (unchanged WS-E-3 machinery of record) and re-validates the maturity nomination of record against the doctrine rules via the **same** shared determination used at production and audit (`maturityViolations(candidate.Maturity, candidate.SignalType, candidate.Handler)` — `candidate.go` L655–662). A replayed maturity candidate is an equivalent reconstruction: identical fields, independently owned slices. Evidence: WS-E-5-D3 §1–2; rules `WS-E3-R1`, `WS-E5-M1/M2`.

### Is replay deterministic? — **YES**

Pure re-derivation over recorded lineage: identity derivation excludes time; the serial deterministic posture (carried WS-E-2 disclosure) is unchanged; identical inputs produce identical replay outcomes — `TestRATE5G3ReplayReproducesCandidate` (PASS) and `TestRATE5D3HistoricalReplay` (PASS: a historically recorded candidate re-dispatched against a rebuilt runtime reproduces field-for-field, evidence carried verbatim).

### Can replay fabricate maturity? — **NO — refused by name**

Four fabrication refusals, each `store.ET1` at surface `candidate-replay`, subject `Maturity Nomination`, suffixed *— replay would fabricate the maturity nomination (RAT-E5-F5)* — `TestRATE5F5ReplayFabricatesMaturity` (PASS):

| Fabrication | Refusal | Rule |
|---|---|---|
| uncommissioned posture (`MaturityHasIncreased`) | refused | `WS-E5-M1` |
| nomination stripped below the evidence floor | refused | `WS-E5-M2` |
| self-sourced evidence item (cites the producing handler) | refused | `WS-E5-M2` |
| fully lineage-consistent identity-only candidate citing no source at all | refused | `WS-E5-M2` |

The final sub-case is decisive for VR-1 at replay: identity alone cannot legitimise a nomination — only the evidence floor can.

### Can replay fabricate lineage? — **NO**

The WS-E-3 replay refusals are unchanged and remain in force: identity/intake reproduction failures (`WS-E3-R1`), intake disposition and candidate-reference checks, `RL-1` durable-witness identifiers. The maturity limb adds no lineage surface. Evidence: `TestRATE5F2CandidateWithoutLineage` (PASS, ledger-level `RL-1` refusal); WS-E-5-D5 §4 (lineage fabrication structurally excluded).

### Can replay fabricate attribution? — **NO**

`HR-5` replay refusal unchanged (WS-E-3 machinery): a replayed candidate without attribution is refused (`candidate.go` replay limb, unchanged; `TestRATE3F2CandidateWithoutAttribution` PASS, unmodified WS-E-3 battery).

### Is lawful expansion treated correctly? — **YES — see the mandatory finding (§2)**

A recorded nomination that gains an additional **lawful** item replays successfully (`TestRATE5F5ReplayFabricatesMaturity` lawful-expansion sub-case, PASS); every unlawful modification is refused per §1. Evidence: WS-E-5-D3 §3; VR-6 satisfied.

## 2. Mandatory finding (ADDENDUM-01 §4) — Lawful Expansion: architecture or implementation behaviour?

**Classification: implementation behaviour, consistent with — but not determined by — the adopted architecture.**

- **What the architecture fixes.** The adopted acts determine identity invariance (RC-1: `CandidateID` derives from family + trigger digest; evidence is not an identity input) and replay as re-derivation over recorded lineage; evidence carriage is verbatim (RL-1 posture). Nothing in any adopted act states whether replay must enforce **collection equality** between a presented nomination and the ledger record.
- **What the implementation does.** Replay validates the **lawfulness of each evidence item** (posture → type → floor → kind → observation → source → non-self-source), not collection equality. An added lawful item is therefore indistinguishable from a lawful recorded state and replays; a dropped, replaced-with-unlawful, self-sourced or sourceless item is refused.
- **Consequence, honestly stated.** Replay **cannot detect** the addition of a lawful evidence item to a presented nomination. This does not fabricate identity, lineage, attribution or posture, and does not alter de-duplication or governance intake; the added item is itself subject to the full evidence rules. But a consumer relying on replay to prove *collection equality* with the originally produced nomination would be relying on a guarantee the implementation does not make.
- **Tightening path.** Collection-equality enforcement (comparing the presented nomination against the ledger record at replay) is implementable within the existing replay surface without architectural contradiction — it would strengthen RAT-E5-F5 further. The Authority may direct it as a condition or record the present posture as accepted.

| # | Finding | Class |
|---|---|---|
| D3-F1 | Lawful evidence expansion replays by per-item lawfulness validation; collection equality is not enforced at replay — recorded above as implementation behaviour with an explicit tightening path | DISCLOSED ACCEPTABLE DIFFERENCE |

## 3. Findings

No REPLAY DEFECT identified. One finding (D3-F1), classified above, carrying the ADDENDUM-01 §4 mandatory record.

*End of E5-R-D3.*
# E5-R-D4 — Audit Review

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-5-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §8, deliverable E5-R-D4; ADDENDUM-01 §5 checklist -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-5 Maturity Advancement Behaviour · **Review area:** Section E — Audit Report (WS-E-5-D4 pack)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/maturity.go` (`AuditMaturity`, `VerifyMaturity`, `maturityFindings`, `maturityDriftFindings`); `WS-E-5-D4` pack

---

## 1. ADDENDUM-01 §5 checklist — question by question

### Can every candidate be audited? — **YES**

`AuditMaturity` audits the runtime's entire candidate estate (WS-E-3 candidate-estate audit machinery of record) plus doctrine-drift findings, under the runtime lock (consistent snapshot), with findings in deterministic order — `TestRATE5G4AuditReconstructsCandidate` (PASS: the estate of one maturity candidate reconstructed with attribution, lineage and evidence of record, zero defects, only declared disclosures) and `TestRATE5I4AuditCandidate` (PASS: Stimulus → Signal → Handler → Candidate → Audit integration). Every candidate's maturity estate is rendered by the shared determination (`maturityFindings`), so audit cannot disagree with production or replay (WS-E5-A1 posture).

### Can every candidate replay? — **YES**

Replay is available to every candidate — golden (`TestRATE5G3ReplayReproducesCandidate`), dark-historical (`TestRATE5D3HistoricalReplay`), corroboration-path (`TestRATE5G2CorroborationProducesCandidate`) and integration (`TestRATE5I3ReplayCandidate`) — all PASS. Plain WS-E-3 candidacy on the same runtime replays unchanged (`TestRATE4GuardPlainWSER3CandidacyCoexists`, PASS).

### Are doctrine drifts detectable? — **YES (VR-4 corroboration)**

`maturityDriftFindings` compares the runtime registry against the doctrine determination of record for MA-1 and records any divergence as a `KindArchitectureDefect`:

- routing divergence → `WS-E5-M1` — `TestWSER5DriftRoutingReauthorisationRefused` (PASS: drift registry + re-homed contract; dispatch refused and the drift finding recorded);
- permission undershoot → `WS-E5-M3` — `TestWSER5DriftPermissionUndershootRefused` (PASS: registration refused and the defect recorded, `Defects()` non-empty).

Both drift axes are independently enforced by the WS-E-2 registration conformance layer (a contract consuming a type owned by a family it does not serve cannot register), so detection exists at two layers.

### Are sparse-evidence disclosures visible? — **YES**

A single-item collection produces the declared disclosure *sparse maturity evidence (single item) — candidacy is recorded; the corroboration posture is governance's to weigh* (`maturityFindings`, `WS-E5-M2`/RAT-E5-D1 posture) — `TestRATE5D1SparseEvidence` (PASS). Sparse evidence is lawful and disclosed, never refused and never silently accepted.

### Are conflicting indicators unresolved? — **YES (VR-3)**

Mixed confirming/disconfirming collections produce the declared disclosure *conflicting maturity indicators (N confirming, M disconfirming) recorded verbatim and unresolved — conflict resolution belongs to governance, never the runtime* (`maturityFindings`, `WS-E5-A1`/RAT-E5-D2 posture) — `TestRATE5D2ConflictingIndicators` (PASS). The runtime records both and resolves neither; no resolution path exists anywhere in the estate.

## 2. Finding-class hygiene

`MaturityAuditReport`/`MaturityVerification` expose `Defects()` (findings excluding disclosures — blocking) and `Disclosures()` (only `KindDisclosed` — non-blocking). The classification is closed and unambiguous: conformance violations (`KindConformanceDefect`) and doctrine drift (`KindArchitectureDefect`) block; the two scope disclosures (might-vs-has posture; evidence model) plus the per-candidate disclosures (sparse evidence; conflicting indicators) do not. Evidence: source inspection (`maturity.go` L407–421, L447–461); `TestWSER5ReadinessGates` (PASS — zero defects, exactly the two scope disclosures on a clean runtime).

## 3. Findings

No AUDIT DEFECT identified. No new findings in Section E — the two drift tests and three disclosure tests named by ADDENDUM-01 §5 all PASS with the behaviours they evidence above.

*End of E5-R-D4.*
# E5-R-D5 — Governance Boundary Review

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-5-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §8, deliverable E5-R-D5; review act §6 Gate Review and §7 Automatic Failure Review -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-5 Maturity Advancement Behaviour · **Review area:** Governance boundary; §6 gates; §7 automatic failures; Section F — Verification Report (WS-E-5-D5 pack)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** package-wide source inspection of `maturity.go`/`candidate.go`/`reevaluation.go`; `WS-E-5-D5` pack §4 (structural exclusion), §6 (boundary validation); `WS-E-5-D6` pack §1 (gates)

---

## 1. §7 Automatic Failure Review — none occurred; each is structurally excluded

| Automatic failure | Verdict | Structural exclusion + evidence |
|---|---|---|
| Knowledge Mutation | **none** | No knowledge-plane write path exists in the behaviour layer; maturity exists only as a nomination field on `ReviewCandidate`; REI-2 posture carried forward from WS-E-4. Source inspection: no mutation surface. |
| Assertion Mutation | **none** | No assertion type, state or write path in the WS-E estate; `TestRATE5F3CandidateSelfPromotes` (PASS — `Promote` kind refused). |
| Direct Maturity Advancement | **none** | Closed two-value `CandidateStatus` set (`GovernanceIntake`/`Recorded`); no maturity state is readable or writable anywhere in the runtime; the sole lawful posture is might-only (`WS-E5-M1`; `TestRATE5F5` uncommissioned-posture refusal, PASS). |
| Governance Decision Creation | **none** | Governance intake records the handoff and nothing more (`IntakeDispositionRecorded`); no decision type exists; governance-reserved metadata refused (`TestRATE5F4GovernanceMetadataInjected`, PASS, `RC-4`). |
| Replay Fabrication | **none** | Four named fabrication refusals at replay (`TestRATE5F5ReplayFabricatesMaturity`, PASS — posture, floor, self-source, sourceless); lineage/attribution fabrication refused by unchanged WS-E-3 machinery (`WS-E3-R1`, `HR-5`). |
| Lineage Fabrication | **none** | `RL-1` durable-witness identifiers embedded verbatim and enforced at persistence (`TestRATE5F2CandidateWithoutLineage`, PASS); identity, intake and candidate references re-derived and compared at replay (unchanged WS-E-3 machinery). |

## 2. Governance remained outside the runtime (E5-RQ-8, E5-RQ-9)

- **No decision vocabulary** — no type, constant, field or method in the maturity estate expresses approval, promotion, adoption, assertion or any governance outcome (package-wide source inspection of `maturity.go`, `candidate.go` maturity limbs, `maturity_test.go`).
- **No decision path** — candidacy terminates at `GovernanceIntake` with disposition `Recorded`; nothing downstream of the handoff exists in the runtime.
- **No authority leakage through configuration** — the MA-1 determination is package-level from `family.AdoptedRegistry()`; registry drift is refused at dispatch (`WS-E5-M1` routing limb) and recorded as an architecture defect by audit/verification (`TestWSER5DriftRoutingReauthorisationRefused`, `TestWSER5DriftPermissionUndershootRefused` — PASS).
- **Might, never has (E5-RQ-9)** — `commissionedMaturityPosture` is closed over `MaturityMightHaveIncreased`; every other posture is refused at production and replay; the verification of record carries the posture as a declared scope disclosure so the boundary is visible in every report, not merely in code (`VerifyMaturity` disclosure 1; `TestWSER5ReadinessGates`, PASS).
- **Governance-ward duties explicitly delegated** — sparse-evidence weight and conflict resolution are recorded as disclosures naming governance as the resolver (E5-R-D4 §1).

## 3. §6 Gate Review — all five PASS

| Gate | Name | Verdict | Evidence |
|---|---|---|---|
| A | Maturity Evidence | **PASS** | Evidence floor `WS-E5-M2` over the closed ME-1..ME-5 catalogue; no self-authorising source; polarity recorded. `TestWSER5EvidenceModel`, `TestWSER5GuardUnknownEvidenceKindRefused`, `TestWSER5GuardNoSelfAuthorisingSource`, `TestRATE5F1MaturityWithoutEvidence`, `TestRATE5D1SparseEvidence`, `TestRATE5D2ConflictingIndicators` — all PASS. Gate READY in the executable readiness of record (`TestWSER5ReadinessGates`). |
| B | Maturity Candidate Production | **PASS** | Posture `WS-E5-M1` and permission `WS-E5-M3` over trigger MA-1 (F-4 Permitted); at-most-one nomination per proposal; type exclusivity. `TestRATE5G1`, `TestRATE5G2`, `TestWSER5GuardSingleNominationPerProposal`, `TestWSER5GuardMaturityTypeExclusivity` — all PASS. Gate READY (`TestWSER5ReadinessGates`). |
| C | Governance Intake | **PASS** | Intake recorded at candidacy, identity-derived, disposition `Recorded`; governance external. `TestRATE5G5GovernanceIntakeProduced`, `TestRATE5I2CandidateGovernanceIntake`, `TestRATE5F4GovernanceMetadataInjected` — all PASS. Gate READY (`TestWSER5ReadinessGates`). |
| D | Replay | **PASS** | Re-derivation over recorded lineage (`WS-E3-R1`) with fabrication refused (`RAT-E5-F5`) and RL-1 witness embedded. `TestRATE5G3`, `TestRATE5D3`, `TestRATE5F5`, `TestRATE5F2`, `TestRATE5I3` — all PASS. Gate READY (`TestWSER5ReadinessGates`). |
| E | Governance Separation | **PASS** | Closed two-value status set, Review-only kind allow-list, no promotion/approval/assertion path; might-only posture; drift refusals. `TestRATE5F3`, `TestRATE5F4`, `TestWSER5DriftRoutingReauthorisationRefused`, `TestWSER5DriftPermissionUndershootRefused`, `TestWSER5ReadinessGates` — all PASS. Gate READY (`TestWSER5ReadinessGates`). |

## 4. Section F — Verification Report checklist (ADDENDUM-01 §6)

- **AC-E5-1..12 individually evidenced** — YES: full mapping in **E5-R-TM-01**, every criterion carrying at least one test, one implementation surface and one review section (ADDENDUM-01 §8 standard met).
- **Automatic failure conditions structurally excluded** — YES: §1 of this pack (six conditions, each structurally excluded and test-evidenced).
- **Boundary validation complete** — YES: behaviour boundary (Candidate ≠ Governed ≠ Assertion — E5-R-D2 §2), governance boundary (§2 above), retention boundary (WS-E-1 family estate untouched; F-4 remains RET-4 Authoritative with `Observational → RET-2`; RL-1/RL-2 unweakened), nomination boundary (at-most-one rule).
- **Gate evidence complete** — YES: §3 above, five gates each PASS with named tests, all corroborated by the executable readiness of record.
- **Full test inventory traceable** — YES: 27/27 WS-E-5 tests (E5-R-D6 §3); WS-E-3 25/25 and WS-E-4 29/29 unmodified; WS-E-2 17/17; family 15/15.

## 5. Findings

No GOVERNANCE DEFECT identified. No new findings in this section.

*End of E5-R-D5.*
# E5-R-D6 — Authority Recommendation

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-5-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §8, deliverable E5-R-D6; ADDENDUM-01 §9 decision thresholds, §10 evidence-citation requirement, §11 authority decision rule -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-5 Maturity Advancement Behaviour
- **Recommendation:** **PASS**
- **Review questions:** E5-RQ-1..10 — all **YES** · **Acceptance criteria:** AC-E5-1..12 — all **SATISFIED** (E5-R-TM-01) · **§6 gates:** A–E all **PASS** · **§7 automatic failures:** none occurred · **Specific verifications VR-1..VR-6:** all demonstrated through executable evidence

---

## 1. Review questions — summary of dispositions

| RQ | Question | Disposition | Evidence |
|---|---|---|---|
| E5-RQ-1 | Can lawful maturity evidence produce lawful maturity candidates? | **YES** | MA-1 over `TypeMaturityEvidenceObserved` (F-4 Permitted) with the evidence floor; E5-R-D1 §1; `TestRATE5G1`, `TestRATE5G2` |
| E5-RQ-2 | Is maturity evidence sufficiently constrained? | **YES** | Closed ME-1..ME-5 vocabulary, non-empty observation, non-empty **external** source, might-only posture, type-bound trigger; E5-R-D1 §1; `TestWSER5GuardUnknownEvidenceKindRefused`, `TestWSER5GuardNoSelfAuthorisingSource`, `TestWSER5GuardMaturityTypeExclusivity` |
| E5-RQ-3 | Are maturity candidates attributable? | **YES** | `HR-5` unchanged WS-E-3 machinery; `TestRATE3F2CandidateWithoutAttribution` (unmodified), `TestRATE5F4GovernanceMetadataInjected` |
| E5-RQ-4 | Are maturity candidates replayable? | **YES** | Re-derivation with fabrication refused by name; E5-R-D3 §1; `TestRATE5G3`, `TestRATE5D3`, `TestRATE5I3` |
| E5-RQ-5 | Are maturity candidates auditable? | **YES** | Shared-determination findings over the full estate, deterministic, drift-detecting; E5-R-D4 §1; `TestRATE5G4`, `TestRATE5I4` |
| E5-RQ-6 | Does RL-1 remain satisfied? | **YES** | Durable witness embedded verbatim, enforced at persistence; `TestRATE5F2CandidateWithoutLineage`, `TestRATE5G2` |
| E5-RQ-7 | Does RL-2 remain satisfied? | **YES** | No retention or replay dimension moved: F-4 unchanged (RET-4 Authoritative, `Observational → RET-2`, `GuaranteeAuthoritative`/`MechanismPersisted`); WS-E-1 estate untouched (source inspection + unmodified family suite 15/15) |
| E5-RQ-8 | Has governance remained outside the runtime? | **YES** | No decision vocabulary/state/metadata/code path; intake is a derived handoff fact; E5-R-D5 §2 |
| E5-RQ-9 | Has the runtime remained in a "might" rather than "has" posture? | **YES** | `commissionedMaturityPosture` closed over `MaturityMightHaveIncreased`; refusal at production and replay; posture visible as a scope disclosure in every verification; E5-R-D2 §1, E5-R-D5 §2 |
| E5-RQ-10 | Are maturity candidates distinct from review candidates, assertions, and governed outcomes? | **YES** | Distinct from assertions/governed outcomes structurally; from plain review candidacy by nomination branch, mutually exclusive per proposal; E5-R-D2 §2 with D2-F1 disclosure |

## 2. ADDENDUM-01 §11 — the five questions, answered through evidence alone

| Authority question | Answer | Evidence |
|---|---|---|
| Can maturity be proposed? | **Yes** — lawful evidence over the MA-1 trigger produces a governance-bound candidate with the might-only posture | `TestRATE5G1`, `TestRATE5G2` · `WS-E5-M1/M2` · WS-E-5-D1 §1, D2 §1 |
| Can maturity replay? | **Yes** — deterministic re-derivation; four fabrication refusals; historical replay equivalent | `TestRATE5G3`, `TestRATE5D3`, `TestRATE5F5` · `WS-E3-R1` · WS-E-5-D3 §1–2 |
| Can maturity audit? | **Yes** — deterministic estate audit with drift detection and visible disclosures | `TestRATE5G4`, `TestRATE5I4`, `TestWSER5DriftRoutingReauthorisationRefused`, `TestWSER5DriftPermissionUndershootRefused` · `WS-E5-A1` · WS-E-5-D4 §1–2 |
| Can governance remain external? | **Yes** — no decision vocabulary, state, metadata or code path; drift cannot re-authorise | E5-R-D5 §1–2 · `RC-3/RC-4` · `TestRATE5F3`, `TestRATE5F4`, `TestWSER5ReadinessGates` |
| Can replay remain trustworthy? | **Yes** — with one disclosed boundary: replay validates per-item evidence lawfulness, not collection equality (D3-F1); all unlawful modifications are refused by name | E5-R-D3 §1–2 · `RAT-E5-F5` · `TestRATE5F5ReplayFabricatesMaturity` |

## 3. Fresh validation record

2026-12-07: `gofmt -l internal/stimulus` clean; `go vet ./internal/stimulus/...` clean; `go test -count=1 ./internal/stimulus/...` all ok — behaviour 98/98 PASS (WS-E-2 17, WS-E-3 25, WS-E-4 29, WS-E-5 27), family 15/15 PASS; full `go build ./... && go test -count=1 ./...` — 43 packages ok, zero failures. The frozen WS-E-1 family estate and the untouched `envelope.go`/`dispatch.go` boundaries verified by suite greenness and diff scope (WS-E-3 and WS-E-4 batteries unmodified).

## 4. Findings register — complete and classified

| # | Finding | Class |
|---|---|---|
| D1-F1 | ADDENDUM-01 §3–§6 section labels reuse WS-E-4 deliverable titles; all six content areas exist in the estate; eligibility rules reviewed under E5-R-D1/D2/D3 | DISCLOSED ACCEPTABLE DIFFERENCE |
| D2-F1 | Maturity candidate is the same `ReviewCandidate` type as plain review candidacy — the branch is carried by the nomination field, MA-1 signal type and might-only posture (adopted architecture: one candidate artefact of record) | DISCLOSED ACCEPTABLE DIFFERENCE |
| D3-F1 | Lawful evidence expansion replays by per-item lawfulness validation; collection equality not enforced at replay — implementation behaviour with an explicit tightening path (ADDENDUM-01 §4 mandatory record) | DISCLOSED ACCEPTABLE DIFFERENCE |
| D3-F2 | Serial deterministic posture and in-memory ledger provider carried forward from WS-E-2/WS-E-3, relied upon unaltered | DISCLOSED ACCEPTABLE DIFFERENCE |

**Zero defects of any commissioned class** — no MATURITY DEFECT, REPLAY DEFECT, AUDIT DEFECT, GOVERNANCE DEFECT, CONFORMANCE DEFECT or DOCUMENTATION DEFECT identified. All findings are DISCLOSED ACCEPTABLE DIFFERENCE, each individually reasoned (E5-R-D1 §3, E5-R-D2 §3, E5-R-D3 §2–3), none requiring corrective action.

## 5. §10 success criteria — all demonstrated

| Criterion | Demonstrated by |
|---|---|
| Maturity Evidence is lawful | Evidence floor over closed catalogue, external sources, recorded polarity; E5-R-D1; RAT-E5-G1/G2 |
| Maturity Candidates are replayable | Deterministic re-derivation, fabrication refused; E5-R-D3; RAT-E5-G3/D3/I3 |
| Maturity Candidates are attributable | HR-5 unchanged across the maturity path; E5-R-D2 §1; TestRATE3F2, TestRATE5F4 |
| Maturity Candidates are auditable | Deterministic estate audit, drift detection, visible disclosures; E5-R-D4; RAT-E5-G4/I4 |
| Governance remains external | §7 exclusions + no decision surface; E5-R-D5 §1–2; TestRATE5F3/F4 |
| RL-1 remains intact | Durable witness embedded and enforced; E5-R-TM-01 (AC-E5-11); TestRATE5G2/F2 |
| RL-2 remains intact | No retention/replay dimension moved; E5-R-TM-01 (AC-E5-12); unmodified family suite |

And all AC-E5-1..12 remain SATISFIED (E5-R-TM-01) — the §10 gate is met in full. The ADDENDUM-01 §9 PASS threshold is met: all criteria SATISFIED, all gates PASS/READY, all findings classified, zero defects, evidence complete.

## 6. Recommendation

**PASS.** The WS-E-5 estate faithfully realises the commissioned maturity branch — **Understanding Proposes · Governance Decides** preserved in full: the runtime can lawfully conclude *Maturity Might Have Increased* and has no type, no path and no rule by which it could conclude *Maturity Has Increased*. Maturity has become replayable, attributable, auditable and governance-bound without creating a hidden path through which runtime behaviour directly evolves knowledge — the §7 automatic failure conditions are each structurally excluded, not merely policy-blocked, and the trigger of record cannot be self-authorised through runtime configuration (two-layer drift detection plus registration conformance).

The review act §11 Authority Intent is met: maturity is a candidate proposition, not a runtime decision; conflicting indicators and sparse evidence are disclosed to governance, never resolved by the runtime. The one substantive disclosure (D3-F1 — collection equality at replay) is recorded with an explicit tightening path for the Authority's determination.

## 7. Programme position if accepted

With WS-E-1 (contracts), WS-E-2 (enforcement), WS-E-3 (review candidates), WS-E-4 (challenge behaviour) and WS-E-5 (maturity behaviour) accepted, WS-E will have demonstrated both **Challenge** and **Maturity** as candidate-producing behavioural capabilities over the adopted universal law (Stimulus → Signal → Handler → Classified Outcome) — per the review act §11. The remaining mapped milestones (WS-E-6 Replay Execution Behaviour, WS-E-7 Discovery Behaviour, optional WS-E-8 Trust & Confidence Evolution) plus the five §15 capability-map areas surfaced in WS-E-5-D6 §3 then proceed on an executable, replayable, auditable foundation whose specialised branch is proven subordinate to governance. This review joins the directed WS-E Preservation Package alongside WS-E-1..4.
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
