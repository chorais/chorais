# WS-E-4-D2 — Re-Evaluation Candidate Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-4-COMMISSION-01 (COMMISSIONED) §7, deliverable D2 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-3-REVIEW-DISPOSITION-01; WS-E-3-D1/D2 packs (candidate machinery of record) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-4 Re-Evaluation Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §14)
- **Realisation:** `lattice/internal/stimulus/behaviour/reevaluation.go` (`ReEvaluationNomination`, `cloneNomination`); additive extension of `CandidateProposal`/`ReviewCandidate` in `candidate.go`
- **Architectural basis:** REI-1 — re-evaluation produces Candidates, never decisions; the candidate artefact of record remains the WS-E-3 `ReviewCandidate`

---

## 1. The nomination

`ReEvaluationNomination` is a handler's declaration that its proposal is a commissioned re-evaluation trigger:

| Field | Type | Rule |
|---|---|---|
| `Kind` | `string` | commissioned trigger of record (`RE-1`..`RE-6`); only **Permitted** determinations are lawful (`WS-E4-T1`) |
| `Basis` | `string` | optional handler-declared basis; non-governance context |
| `ConfidenceObserved` | `*float64` | lawful **only on RE-3** (`WS-E4-C1`); nil is a preserved absence — never fabricated as a value (RAT-E4-D5; QF doctrine *Absent ≠ 0.0*) |

The nomination is **handler-supplied context**; everything lawful about it is validated against the doctrine determinations (D3 pack). The runtime derives candidacy, lineage and identity exactly as in WS-E-3, so a nomination can never influence a candidate's identity (RC-1; D1 pack §5).

## 2. Carriage

`CandidateProposal` gains `ReEvaluation *ReEvaluationNomination`; `ReviewCandidate` gains the same field, carried verbatim from the lawful proposal. The field is **additive and nil-defaulted**: a nil nomination is plain WS-E-3 candidacy, which is why the entire WS-E-3 battery (26 named tests) passes unmodified. Evidence: `TestRATE4GuardPlainWSER3CandidacyCoexists` (PASS — plain candidacy produced and replayed on the same contract that carries the commissioned triggers, `ReEvaluation == nil` asserted).

## 3. Cloning discipline

`cloneNomination` deep-copies the nomination including the `*float64` confidence pointer. Clones occur at three boundaries, so recorded and replayed candidates never alias handler state:

1. **Production** — `produceCandidates` clones the proposal's nomination into the candidate.
2. **Persistence** — `MemoryCandidateLedger.RecordCandidate` clones alongside `Subjects`/`Metadata` (the ledger owns its durable state).
3. **Replay** — `ReplayCandidate` clones into the replayed copy (D4 pack).

Evidence: `TestRATE4G4ReplayReproducesCandidate` (PASS) additionally asserts the replayed confidence pointer is **not** the recorded pointer.

## 4. What the candidate still is

A nominated candidate is a `ReviewCandidate` — F-4, RT-4 Authoritative, at `GovernanceIntake` status with a derived `Recorded` intake:

- **Identity** — unchanged derivation: digest over family + trigger digest (one candidate per trigger, HR-6).
- **RL-1 durable witness** — `SignalID`, `EventID`, `Source`, `Subjects` embedded verbatim from the transient triggering signal (REI-4). Evidence: `TestRATE4G2ContradictedEvidenceProducesCandidate` (PASS).
- **Status** — the closed two-value set is untouched; no approved, promoted, adopted or asserted state exists anywhere in the type (RC-3; commission §13 automatic failure conditions remain structurally excluded — D6 pack §5).
- **Attribution** — the nomination does not replace attribution: `HR-5` still refuses anonymous proposals (`TestRATE4F2CandidateWithoutAttribution`, PASS), and `RC-4` still refuses governance-reserved metadata and non-Review kinds on nominated proposals (`TestRATE4F3..F5`, PASS).

## 5. Confidence carriage (RE-3 only)

`ConfidenceObserved` records a **confidence observation at nomination time** — it is not a confidence mutation and cannot mutate any Confidence estate (REI-2). Discipline:

- non-nil on any kind other than RE-3 → refused (`WS-E4-C1`);
- nil on RE-3 → lawful absence, preserved through production, persistence and replay (`TestRATE4D5ConfidenceAbsentPreserved`, PASS — no `0.0` fabricated at any boundary).

*End of WS-E-4-D2.*
