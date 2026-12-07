# WS-E-7-D6 — Replay Verification Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-7-COMMISSION-01 (COMMISSIONED) §7 deliverable D6; §9 acceptance criteria AC-E7-1..15; §14 capability-map inputs; §15 acceptance gate -->
<!-- Architectural basis: commission §15 — replay outcomes replayable, auditable, attributable, classified, retention-aware; disclosure discipline carried from WS-E-2..WS-E-6 review postures -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-7 Replay Execution Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/replay.go` (`VerifyReplays`, `ReplayVerification`, `ReadinessReplays`, `ReplayGate`, `ReplayReadiness`); tests in `replay_test.go`
- **Architectural basis:** the five acceptance gates of the estate are structured as executable readiness determinations over the verification findings — a gate is READY when no blocking defect finding bears on its rules of record

---

## 1. Verification composition

`VerifyReplays(rt)` returns the full audit (`AuditReplays`) plus the six scope disclosures of record (all `KindDisclosed`, non-blocking):

1. **Candidate Derivation Mirror** (`WS-E7-R1`) — candidate replay re-derives candidacy through a disclosed mirror of the WS-E-3 production derivation; the tightening path is a shared-derivation-helper refactor in a future workstream.
2. **RO-5 Escalation Posture** (`WS-E7-X1`) — a refused chain is recorded RO-5 first, then escalates one bounded HR-8 hop; replay never self-authorises governance.
3. **RO-2 Assignment** (`WS-E7-X1`) — RO-2 is reachable only for Candidate targets; chain replay is identity-derived (reproduces or refuses).
4. **Replay Ledger Provider** (`WS-E7-D1`) — the in-memory provider is carried from the WS-E-2 provider split; store-backed providers implement the same interface in later milestones.
5. **Serial Deterministic Posture** (`WS-E7-D1`) — carried from the WS-E-2 review F-2 disclosure.
6. **Capability Map CP-1..CP-4** (`WS-E7-X1`) — the WS-E-5-D6 capability-map treatment of record (see WS-E-7-D7 §3).

## 2. Readiness gates (executable form)

`ReadinessReplays(rt)` derives five gates from the verification defects:

| Gate | Name | Rules of record | Blocking posture |
|---|---|---|---|
| A | Replay Request | `WS-E7-D1` | lineage, target-kind, target-identity, attribution floors |
| B | Replay Dispatch | `WS-E7-D1` | dispatch carriage floors |
| C | Outcome Assignment | `WS-E7-X1` | closed space, stage, retention, duplicate-identity floors |
| D | Lifecycle & Audit | `WS-E7-A1`, `WS-E7-R1`, `RL-1` | identity re-derivation, chain-digest reproduction, pairing |
| E | Governance Boundary | `WS-E7-D1`, `WS-E7-X1`, `RL-1` | no-mutation, no-governance floors |

Guard evidence: `TestWSER7ReadinessGates` — all five gates READY over the lawful estate; a recorded outcome whose `ChainDigest` does not reproduce makes **Gate D NOT-READY through executable evidence** (the gates are derived, never asserted). PASS.

## 3. Acceptance criteria posture (AC-E7-1..15)

All fifteen criteria map to executable evidence in WS-E7-TM-01. Summary of the verification estate:

- AC-E7-1..4 (request, dispatch, assignment, lifecycle) — operational; G1..G4, I1..I3.
- AC-E7-5..6 (audit, replayability) — G5, I4, G7 determinism.
- AC-E7-7..8 (RO-1..RO-5 operational, all outcomes classified) — G6 catalogue; RO-path tests; F6 closure floor.
- AC-E7-9..10 (no knowledge/governance mutation) — F1, F2, I6, `TestWSER7GuardNoReplayMutation`.
- AC-E7-11..12 (retention and replay guarantees preserved) — I5, G4, D5.
- AC-E7-13..14 (RL-1, RL-2) — F3, F4, G4, ledger floors.
- AC-E7-15 (replay execution subordinate to governance) — RO-5 escalation posture, I6, Gate E.

## 4. Test inventory (34 tests, all PASS)

Golden `TestRATE7G1..G7`; Dark `TestRATE7D1..D5`; Failure `TestRATE7F1..F6`; RO-path `TestWSER7CandidateReplayEquivalent`, `TestWSER7CandidateReplayDiverged`, `TestWSER7CandidateReplayFailedUnresolvableHandler`, `TestWSER7ExecutionReplayEscalated`; Guards `TestWSER7ReplayOutcomeClosure`, `TestWSER7GuardNoReplayMutation`, `TestWSER7GuardReplaySourceCarriage`, `TestWSER7GuardRequestIdentity`, `TestWSER7ReadinessGates`; Integration `TestRATE7I1..I7`.

Validation run of record (executor session): `go vet ./...`, `go build ./...`, `go test -count=1 ./...` — all packages pass; behaviour package 177 tests passing, 0 failing. Prior batteries unchanged: WS-E-6 45, WS-E-5 27, WS-E-4 29, WS-E-3 25. `gofmt -l` reports two pre-existing unrelated tracked files (`internal/contract/gen/latticecontracts_gen.go`, `internal/harness/harness.go`) outside the WS-E-7 write scope — untouched, disclosed.

## 5. Commission failure-condition posture

None of the commission §15 failure conditions occurred: replay mutated no knowledge (`F1`, guard), mutated no governance records (`F2`, I6), fabricated no lineage (`F3`, R1 floors), fabricated no attribution (F4), bypassed no outcome assignment (F5), produced no unclassified outcome (F6). Replay refusal behaviour is typed, named and recorded — never silent.

*End of WS-E-7-D6.*
