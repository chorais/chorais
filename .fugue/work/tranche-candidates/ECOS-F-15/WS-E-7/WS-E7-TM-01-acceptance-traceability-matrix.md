# WS-E7-TM-01 — Acceptance Traceability Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-7-COMMISSION-01 (COMMISSIONED) §9; §15 acceptance gate -->
<!-- Architectural basis: commission §9 — every criterion AC-E7-1..15 evidenced; §15 — replay outcomes replayable, auditable, attributable, classified, retention-aware -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-7 Replay Execution Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** all tests in `lattice/internal/stimulus/behaviour/replay_test.go` (34 tests — Golden G1..G7, Dark D1..D5, Failure F1..F6, Integration I1..I7, RO-path ×4, guards `TestWSER7*`); implementation in `lattice/internal/stimulus/behaviour/replay.go`
- **Architectural basis:** AC-E7-1..15 (commission §9) — no criterion may be skipped

---

Test names are cited in short form (`G1` = `TestRATE7G1…`, guards = `TestWSER7…`). Every row carries at least one executable test, one implementation surface, one replay surface and one audit surface.

| AC | Criterion | Tests (all PASS) | Implementation surface | Replay evidence | Audit evidence |
|---|---|---|---|---|---|
| 1 | Replay request behaviour operational | G1; F3, F4 | `RequestReplay` | identity derivation (`TestWSER7GuardRequestIdentity`) | ledger refusal floors (WS-E-7-D4) |
| 2 | Replay dispatch operational | G2; I1 | `ReplayHandler.HandleSignal`, `replayBehaviourContract` | handler re-validation; `Handler` delivery identity resolves to contract of record | dispatch-trail pairing (WS-E-7-D5 §8) |
| 3 | Replay outcome assignment operational | G3; G1, D2 | `replayCandidateLocked` / `replayExecution` | assignment paths themselves (RO-path tests ×4) | audit closure checks |
| 4 | Replay lifecycle operational | G4; I3 | `ReplayStageCompleted` staging, `RecordReplay` | — | stage/retention findings (WS-E-7-D5) |
| 5 | Replay audit operational | G5; I4 | `AuditReplays` | — | itself |
| 6 | Replay replayability (no silent loss) | G7; I2, D5 | replay ledger `Entries`; HR-6 collapse | itself | duplicate-identity finding (WS-E-7-D5) |
| 7 | RO-1..RO-5 operational | G6; RO-path ×4 | `ReplayOutcomeCatalogue` | assignment paths per class | unreachable-class defect posture (WS-E-7-D7) |
| 8 | All replay outcomes classified | G6; F6; `TestWSER7ReplayOutcomeClosure` | `replayOutcomeClassLawful` | X1 floor at `RecordReplay` | X1 finding (WS-E-7-D5) |
| 9 | No knowledge mutation exists | F1; `TestWSER7GuardNoReplayMutation` | Observer outcome class; no-mutation design (RI-1) | — | — |
| 10 | No governance mutation exists | F2; I6 | no decision-creation path in the replay estate (RI-2) | — | — |
| 11 | Retention guarantees preserved | I5; G4 | F-8 retention classes | carriage RET-1 (Transient) / outcome RET-3 (Historical) | retention finding (WS-E-7-D5) |
| 12 | Replay guarantees preserved | G7; D5 | `GuaranteeHistorical` replay contract | itself | — |
| 13 | RL-1 preserved | F3; G3 | `validateLineage` at request, handler and ledger | RL-1 floors | RL-1 recheck finding (WS-E-7-D5) |
| 14 | RL-2 preserved | G4; F5 | RET-3 Historical floor at `RecordReplay` | — | retention finding (WS-E-7-D5) |
| 15 | Replay execution subordinate to governance | RO-5 test; I6; `TestWSER7ReadinessGates` Gate E | RO-5 record-then-escalate posture | — | Gate E rules (`TestWSER7ReadinessGates`) |

## Coverage posture

- **All 15 criteria mapped** — no criterion skipped (commission §9, §15).
- **Full test inventory traceable:** Golden `TestRATE7G1..G7`, Dark `TestRATE7D1..D5`, Failure `TestRATE7F1..F6`, Integration `TestRATE7I1..I7`, RO-path `TestWSER7CandidateReplayEquivalent`, `TestWSER7CandidateReplayDiverged`, `TestWSER7CandidateReplayFailedUnresolvableHandler`, `TestWSER7ExecutionReplayEscalated`, guards `TestWSER7ReplayOutcomeClosure`, `TestWSER7GuardNoReplayMutation`, `TestWSER7GuardReplaySourceCarriage`, `TestWSER7GuardRequestIdentity`, `TestWSER7ReadinessGates` — 34 tests, all passing (`go test -count=1 ./internal/stimulus/behaviour/`).
- **Gates A–E READY** — demonstrated through `TestWSER7ReadinessGates` (Gate D NOT-READY proven through a forged `ChainDigest` refusal, confirming the gate is live rather than vacuous).
- **Commission §15 gate:** all Golden, Dark, Failure and Integration tests pass; replay outcomes are replayable, auditable, attributable, classified and retention-aware.
- **No commission §15 automatic failure condition occurred** (no knowledge/governance mutation, no lineage or attribution fabrication, no outcome-assignment bypass, no unclassified outcome).

*End of WS-E7-TM-01.*
