# WS-E-3-D4 — Candidate Replay Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-3-COMMISSION-01 (COMMISSIONED) §5, deliverable D4; production rule RC-2 §6 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-3 Review Candidate Generation
- **Status:** CANDIDATE — replay evidence attached, awaiting Authority acceptance gate (commission §12)
- **Realisation:** `lattice/internal/stimulus/behaviour/candidate.go` — `canonicalSubjects`, `digestLine`, `deriveTriggerDigest`, `deriveCandidateID`, `deriveIntakeID`, `ReplayCandidate`; dedup/collapse in `Runtime.produceCandidates`
- **Replay doctrine:** replay **re-derives, never fabricates**; replay **never re-executes governance** (commission §13 automatic failure conditions)

---

## 1. Derivation chain of record

Every identity field of a candidate is a deterministic function of recorded lineage — wall-clock-free (UR-F3 posture), handler-independent:

```
canonical Subjects (sorted by class, identifier)
    ↓
TriggerDigest = SHA-256(SignalType, EventID, canonical Subjects)   — runtime-derived, never handler-supplied
    ↓
CandidateID   = SHA-256(Family="F-4", TriggerDigest)               — the de-duplication identity (one candidate per trigger, HR-6)
    ↓
IntakeID      = SHA-256(CandidateID)                               — the governance handoff identity (RC-3)
```

Because each link derives from the previous, replay reconstructs the entire chain from the RL-1 lineage fields alone (`SignalID`, `EventID`, `Source`, `Subjects`) plus `SignalType` — no ledger state, no clock, no handler input.

## 2. Replay algorithm

`ReplayCandidate(candidate) (ReviewCandidate, error)` verifies, in order, refusing on the first failure with a typed ET-1:

1. **RL-1 lineage completeness** — `validateLineage` (rule `RL-1`).
2. **Family of record** — must be F-4 (rule `WS-E3-R1`).
3. **Trigger reproduction** — recorded `TriggerDigest` must equal the re-derived digest (rule `WS-E3-R1`, RAT-E3-F6).
4. **Candidate identity reproduction** — recorded `CandidateID` must equal `deriveCandidateID(F-4, trigger)` (rule `WS-E3-R1`).
5. **Status closure** — must be `GovernanceIntake`; any other value is a state WS-E-3 cannot produce and is refused as fabrication (rule `WS-E3-R1`; RC-3).
6. **Intake reproduction** — `IntakeID` must derive from the candidate identity; disposition must be `Recorded`; intake-candidate reference must be self-consistent (rule `WS-E3-R1`).
7. **Attribution presence** — replay reproduces recorded attribution and refuses lineage-free anonymous candidacy (rule `HR-5`).

On success, replay returns an **equivalent reconstruction**: a re-derived copy with independently owned slices — deep-equal to the recorded candidate, never mutating it.

## 3. Idempotency and de-duplication (HR-6, AC-E3-9)

De-duplication acts on the derived identity **after** eligibility (D2 pack): a proposal whose `CandidateID` already exists in the candidate ledger collapses onto the recorded candidate.

| Case | Detection | Recorded outcome |
|---|---|---|
| **Duplicate stimulus** (same SignalID re-delivered — RAT-E3-D1) | same `CandidateID`, stored candidate's `SignalID` matches | `CandidateSuppressed` dispatch record, `Detail` = *"duplicate stimulus: candidate <id> already carries this trigger; collapsed without re-production (HR-6, AC-E3-9)"* |
| **Already under review** (different SignalID over the same trigger — RAT-E3-D4) | same `CandidateID`, stored candidate's `SignalID` differs | `CandidateSuppressed` dispatch record, `Detail` = *"already under review: candidate <id> (intake <id>) already carries this trigger; collapsed without re-production (HR-6, AC-E3-9)"* |

The collapse is an F-5 Operational runtime fact at RET-3 on the dispatch ledger (consistent with every other runtime disposition); the candidacy of record is the original candidate. The collapse is **never silent** (AC-E3-10) and **never re-produces history** (HR-6).

## 4. Fabrication refusal posture

A replay that cannot reproduce the recorded candidate is a typed refusal, never a silent "fix" — the commission's automatic failure conditions *"replay fabricates lineage"* and *"replay fabricates attribution"* are structurally excluded: replay derives every verifiable field from recorded lineage and refuses mismatches; it has no write path at all.

Evidence: `TestRATE3G5` (replay reproduces outcome), `TestRATE3D2` (historical replay — equivalent reconstruction, independent of later ledger activity), `TestRATE3D3` (minimal lawful lineage replays), `TestRATE3I3` (replay preserves intake, never re-executes governance), `TestRATE3F6` (fabricated identity, trigger, intake and governance-outcome state each refused, rule `WS-E3-R1`), `TestWSER3CandidateEvidenceDeterministic` (identical runs → identical evidence).

*End of WS-E-3-D4.*
