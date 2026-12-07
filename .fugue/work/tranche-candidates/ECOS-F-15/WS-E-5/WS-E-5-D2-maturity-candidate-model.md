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
