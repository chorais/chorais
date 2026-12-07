# WS-E-7-D1 — Replay Request Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-7-COMMISSION-01 (COMMISSIONED) §7 deliverable D1; §5 non-goals; §9 invariants RI-1..RI-6 -->
<!-- Architectural basis: DG-10-DISPOSITION-01 §13 (closed RO-1..RO-5 space); DG-10-COMMISSION-ADDENDUM-04; RL-1 (RETENTION-DISPOSITION-01 §5); ADDENDUM-05 §10 (source discipline); HR-5/HR-6 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-7 Replay Execution Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/replay.go` (`ReplayRequest`, `RequestReplay`, `deriveReplayIdentity`, `ReplayLedger`, `MemoryReplayLedger`) — rules of record `WS-E7-D1`, `WS-E7-R1`, `WS-E7-X1`, `WS-E7-A1`; runtime wiring in `runtime.go` (`WithReplayLedger`, `Replays()`)
- **Architectural basis:** commission §2 core question — what happens when replay becomes first-class behaviour; §4 runtime ownership (replay request behaviour); §5 explicit non-goals (side-effect controlled, replay-outcome driven)

---

## 1. The request of record

`ReplayRequest` is one lawful request that a replayable artefact of record be replayed. The request itself is RL-1 lineage-bearing: a replay request without lineage is refused before any behaviour executes, with nothing recorded (RAT-E7-F3).

Fields of record: `TargetKind` (the closed target kinds of record — `Candidate`, `Execution`), `TargetID` (the artefact of record), `RequestedBy` (HR-5 attribution — no anonymous replay), plus the RL-1 durable witness identifiers of the request itself (`SignalID`, `EventID`, `Source`, `Subjects`).

**Signal-type discipline:** requests dispatch as `SignalReplayRequested`; the signal type of record is runtime-derived, never carried on the request. The request struct carries no signal-type field — the identity derivation uses the dispatch signal type of record, so a request cannot steer its own replay identity.

## 2. `RequestReplay` — validation before any behaviour

Refusals of record, in enforcement order; every refusal leaves nothing recorded:

1. **CXL-1** — a nil context refuses.
2. **RL-1 durable witness** — `SignalID`, `EventID`, `Source`, non-empty `Subjects` validated (RAT-E7-F3).
3. **Target kind floor** — a target kind outside the closed `{Candidate, Execution}` space refuses (`WS-E7-D1`).
4. **Target identity floor** — an empty `TargetID` refuses: nothing to replay is recorded, never guessed (`WS-E7-D1`).
5. **Attribution floor** — an empty `RequestedBy` refuses: no anonymous replay (HR-5; RAT-E7-F4).

## 3. Replay identity — runtime-derived, never asserted

`deriveReplayIdentity` derives the replay identity of record as a deterministic digest over the request's target kind, target identity, attribution and trigger lineage (signal type of record, event, canonical subjects). Identity is runtime-derived so replay reproduces it from lineage alone; a declared identity that does not reproduce refuses (`WS-E7-R1`; RAT-E7-F6). Guard: `TestWSER7GuardRequestIdentity` — the recorded `ReplayID` equals the derivation, and a fabricated identity is refused at the ledger of record. PASS.

## 4. HR-6 idempotency — one outcome per target, collapse never silent

A duplicate request (same target kind and target identity) collapses onto the replay outcome of record:

- the collapse is recorded as a `ReplaySuppressed` dispatch-ledger disposition — a recorded operational F-5 runtime fact at RET-3 Historical retention, carrying the request's own lineage and a detail citing the replay target and the outcome of record — never a silent drop (RAT-E7-D1, RAT-E7-D4);
- the returned outcome is the existing outcome of record, `Suppressed: true` (RAT-E7-D5 — the outcome of record is preserved, never overwritten).

Evidence: `TestRATE7D1DuplicateRequestCollapses`, `TestRATE7D4SuppressionRecorded`, `TestRATE7D5NoSilentOverwrite` — all PASS.

## 5. Dispatch carriage — Replay source, never conflated

A fresh request dispatches into F-8 as a `ReplayRequested` signal with **Source forced to `Replay`** (ADDENDUM-05 §10 — the replay observation of record is never conflatable with Historical observation) and the runtime metadata of record: `replay-target-kind`, `replay-target-id`, `replay-requested-by`, `replay-id`.

Guard: `TestWSER7GuardReplaySourceCarriage` — both the dispatch carriage and the outcome of record carry the Replay source. PASS.

## 6. No silent replay loss

After dispatch, the runtime scans the replay ledger for the derived identity; a replay that produced no outcome of record is a loud typed refusal (`WS-E7-X1`, AC-E7-6 — no silent candidate loss posture carried to replay). Evidence: `TestRATE7G1` (lawful request → assigned outcome), `TestRATE7I2` (dispatch yields exactly its outcome of record) — PASS.

## 7. Replay ledger provider

`MemoryReplayLedger` is the default provider behind the `ReplayLedger` interface (`RecordReplay`, `Entries`), selectable through `WithReplayLedger` and clock-injectable through `WithReplayClock` for deterministic evidence. The in-memory provider boundary is carried from the WS-E-2 provider split (WS-E-2 review F-4 posture); store-backed providers implement the same interface in later milestones.

*End of WS-E-7-D1.*
