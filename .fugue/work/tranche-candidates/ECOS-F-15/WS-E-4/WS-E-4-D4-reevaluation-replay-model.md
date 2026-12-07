# WS-E-4-D4 — Re-Evaluation Replay Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-4-COMMISSION-01 (COMMISSIONED) §7, deliverable D4; dark tests D2/D5, failure test F6 §10–12 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-3-D4 (replay model of record); REI-3 — all re-evaluation outcomes remain replayable -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-4 Re-Evaluation Behaviour
- **Status:** CANDIDATE — replay evidence attached, awaiting Authority acceptance gate (commission §14)
- **Realisation:** `lattice/internal/stimulus/behaviour/candidate.go` — `ReplayCandidate` nomination violations and deep-copy; `reevaluation.go` — `nominationViolations` (single determination of record shared by replay and audit)
- **Replay posture of record:** replay is deterministic reconstruction over recorded lineage — it never re-executes behaviour and never fabricates (RAT-E3-D2 posture, extended to nominations)

---

## 1. What replay must reproduce

A replayed re-evaluation candidate is an **equivalent reconstruction**: identical fields, independently owned slices and pointers. `ReplayCandidate` re-derives everything from the recorded candidate's RL-1 lineage and refuses any record it could not have produced:

1. **RL-1 lineage floor** — `SignalID`, `EventID`, `Source`, `Subjects` must validate (unchanged from WS-E-3).
2. **Family and identity** — F-4 family; trigger digest reproduces from lineage; `CandidateID` reproduces from digest (rule `WS-E3-R1`).
3. **Status and intake closure** — `GovernanceIntake` status, derived `IntakeID`, disposition `Recorded`, self-consistent references (`RC-3`) — replay cannot fabricate a governance state.
4. **Attribution** — `HR-5` refuses lineage-free anonymous replay.
5. **Nomination conformance (WS-E-4)** — the recorded nomination must still be a trigger of record over the recorded signal type, with confidence carriage lawful for its kind.

## 2. Nomination violations at replay (RAT-E4-F6)

Replay and audit share one determination of record — `nominationViolations(n, signalType)` — evaluated in deterministic order:

| Order | Condition | Refusal |
|---|---|---|
| 1 | kind is not a commissioned permitted trigger | `WS-E4-T1` — *"replay would fabricate the nomination"* |
| 2 | recorded signal type ≠ the trigger's signal type of record | `WS-E4-T1` — *"replay would fabricate the nomination"* |
| 3 | `ConfidenceObserved` non-nil on a kind other than RE-3 | `WS-E4-C1` — *"replay would fabricate the nomination"* |

The first violation returns immediately; a nil nomination produces no violations — plain WS-E-3 candidacy replays unchanged (`TestRATE4GuardPlainWSER3CandidacyCoexists`, PASS).

## 3. Fabrication is refused, not corrected

Replay never "fixes" a defective record: a nomination that could not lawfully have been produced is a **fabrication attempt** and is refused with a typed ET-1 error. Evidence — `TestRATE4F6ReplayFabricatesNomination` (PASS): a fully lineage-consistent synthetic candidate (subjects included, digest and identity correctly derived) whose RE-3 nomination's `ConfidenceObserved` is mutated to a non-RE-3 kind is refused at replay with rule `WS-E4-T1`/`WS-E4-C1` posture — identity alone is insufficient to legitimise a nomination (the mutation order pitfall: T1/type checks run before C1, so fixtures must keep the kind/type lawful to reach the C1 refusal).

## 4. Deep-copy at the replay boundary

The replayed copy deep-copies every handler- or ledger-owned reference:

```go
replayed := candidate
replayed.Subjects     = cloneSubjects(candidate.Subjects)
replayed.Metadata     = cloneCandidateMetadata(candidate.Metadata)
replayed.ReEvaluation = cloneNomination(candidate.ReEvaluation)   // incl. *float64
```

Evidence — `TestRATE4G4ReplayReproducesCandidate` (PASS): the replayed nomination reproduces field-for-field and the replayed confidence pointer is **not** the recorded pointer; `TestRATE4I3ReplayCandidate` (PASS) extends the reproduction to RE-4.

## 5. Confidence absence is preserved (RAT-E4-D5)

A nil `ConfidenceObserved` on a lawfully produced RE-3 candidate is a **preserved absence**: production, persistence and replay all carry `nil` through — no boundary fabricates `0.0` (QF doctrine *Absent ≠ 0.0*). Evidence — `TestRATE4D5ConfidenceAbsentPreserved` (PASS).

## 6. Historical replay (RAT-E4-D2)

`TestRATE4D2HistoricalReplay` (PASS): a RE-2 candidate recorded against the evidence clock replays as an equivalent reconstruction — identical identity, lineage, nomination and intake — demonstrating that historical re-evaluation candidates remain fully reconstructible (AC-E4-4; Gate D).

## 7. Replay guarantees at the family dimension

Re-evaluation candidates inherit the WS-E-1 family contracts unchanged: F-4 Review retention is RET-4 Authoritative with `AUTHORITATIVE` replay guarantee, and F-2-routed deliveries (RE-1) raise the durable floor via the WS-E-2 DurableFloor. Nothing in the re-evaluation estate weakens any replay guarantee (AC-E4-12; RL-2 preserved — WS-E-3-D6 posture carried forward).

*End of WS-E-4-D4.*
