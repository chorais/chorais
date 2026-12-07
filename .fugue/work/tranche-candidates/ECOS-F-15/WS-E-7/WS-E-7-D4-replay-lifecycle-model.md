# WS-E-7-D4 — Replay Lifecycle Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-7-COMMISSION-01 (COMMISSIONED) §7 deliverable D4; §6 replay outcome architecture (lifecycle rules per outcome); §9 invariants RI-3..RI-6 -->
<!-- Architectural basis: RL-1 (RETENTION-DISPOSITION-01 §5); RL-2 floor constraint; HR-6 idempotency; WS-E-1 family retention classes (F-8: requests transient, outcomes Historical) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-7 Replay Execution Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/replay.go` (`ReplayOutcomeRecord`, `ReplayStageCompleted`, `MemoryReplayLedger.RecordReplay`); retention doctrine in `family` (F-8 retention classes)
- **Architectural basis:** the request carriage is RET-1 transient by doctrine; the outcome record of the replay bears the F-8 replay guarantee at RET-3 Historical (RL-2)

---

## 1. Two-carriage lifecycle of record

- **Request carriage** — the `ReplayRequested` dispatch is Operational at F-8's RET-1 transient retention (expected doctrine, not a defect).
- **Outcome record** — the classified `ReplayOutcomeRecord` is the durable RET-3 Historical record through which the F-8 replay guarantee is borne. Every outcome record embeds the request's RL-1 lineage verbatim (`SignalID`, `EventID`, `Source`, `Subjects`, signal type of record), so lineage never dangles after the transient request expires (RI-6).

## 2. Lifecycle stages of record

The replay lifecycle of record is a single closed stage: `Completed` (`ReplayStageCompleted`). Outcomes at any other stage are unrecordable — outcome assignment may never be bypassed (RAT-E7-F5). The ledger refuses any other stage (`WS-E7-X1`).

## 3. Record validation order (the ledger floors, in enforcement order)

`MemoryReplayLedger.RecordReplay` enforces, in order:

1. **RL-1 durable witness** — full lineage validation (RAT-E7-F3).
2. **Target-kind floor** — closed `{Candidate, Execution}` (`WS-E7-D1`).
3. **Identity floor** — target identity, replay identity and attribution present (HR-5; RAT-E7-F4).
4. **Closed outcome space** — class within RO-1..RO-5 (RAT-E7-F6).
5. **Stage floor** — `Completed` only (RAT-E7-F5).
6. **Retention floor** — RET-3 Historical (RL-2).
7. **Identity re-derivation** — `ReplayID` must reproduce from the recorded lineage (`WS-E7-R1`; RAT-E7-F6).
8. **Duplicate identity floor** — a duplicate replay identity refuses; the outcome of record is preserved, never silently overwritten (RAT-E7-D5).

## 4. Immutability and determinism

Records are append-only; `Entries()` returns the ledger in append order — the replayable, auditable history of the replay estate. Timestamps are stamped by the injectable ledger clock when unset (deterministic under an evidence clock; never `time.Now` in reproducible paths). Subjects are cloned at record time (ledger-held state is never aliased).

Evidence: `TestRATE7G3ReplayOutcomeAssigned`, `TestRATE7G4ReplayLifecycleRecord` (stage, retention, clock-stamped `At`), `TestRATE7I3OutcomeCarriesLifecycle`, `TestRATE7I5ReplayRetention` (transient carriage / Historical outcome split), `TestRATE7F3RequestWithoutLineageRefused` (refusal records nothing), `TestRATE7F4AnonymousReplayRefused`, `TestRATE7F5StageBypassRefused`, `TestRATE7F6UnclassifiedOutcomeRefused`, `TestRATE7D5NoSilentOverwrite` — all PASS.

*End of WS-E-7-D4.*
