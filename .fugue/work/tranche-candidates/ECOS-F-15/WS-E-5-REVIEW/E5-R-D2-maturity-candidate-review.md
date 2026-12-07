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
