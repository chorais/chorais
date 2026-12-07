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
# WS-E-7-D2 — Replay Dispatch Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-7-COMMISSION-01 (COMMISSIONED) §7 deliverable D2; §4 runtime ownership; §5 non-goals -->
<!-- Architectural basis: WS-E-1 signal family contracts (F-8); WS-E-2 handler framework (D1 registration, D2 conformance); ADDENDUM-05 §10; HR-8 escalation discipline -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-7 Replay Execution Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/replay.go` (`ReplayHandler`, `NewReplayHandler`, `HandleSignal`, `replayContract`→`replayBehaviourContract`); registration in `runtime.go` (`NewRuntime` auto-registers the runtime replay handler immediately after the dead-letter sink)
- **Architectural basis:** commission §4 — the runtime owns replay request behaviour, replay dispatch, replay outcome assignment and replay lifecycle records for the F-8 Replay Family

---

## 1. The runtime replay handler of record

`ReplayHandler` is the runtime-owned replay behaviour handler, auto-registered over the contract of record `RUNTIME-REPLAY`:

- **Class:** Observer — replay observes and re-derives; it never produces candidacy and never produces governance (RI-1, RI-2). Because candidate production never consults Observer-class contracts, a replay carriage can never trigger candidate production by construction.
- **Families:** `["F-8"]`; **signal types:** `[SignalReplayRequested]`; **outcome class:** Operational; **durable outcomes:** true; **lineage fields:** the RL-1 minimum identifiers; **replay requirement:** Historical (Persisted); **explicit failure:** true.

## 2. Handler-side validation (a second, independent floor)

The handler re-validates independently of the request path — dispatch carriage is not trusted:

1. **RL-1** — the replay carriage itself must carry lineage (RAT-E7-F3).
2. **Target-kind floor** — the dispatch metadata must cite a lawful target kind (`WS-E7-D1`).
3. **Target and attribution floor** — target identity and attribution must be present (`WS-E7-D1`; RAT-E7-F4).
4. **Replay identity re-derivation** — the handler re-derives the replay identity from the dispatch lineage; a declared `replay-id` that does not reproduce refuses as fabrication (`WS-E7-R1`; RAT-E7-F6). A dispatch envelope cannot steer its own replay identity.

## 3. Routing — two target estates, two lock disciplines

- **Candidate path** — mirrors the WS-E-3 production path: holds the runtime lock for its whole body (emitters already run under the lock in production) and **never dispatches inside the lock**. Re-derives the recorded candidate through its handler of record.
- **Execution path** — takes **no** runtime lock: chain replay (`ReplayExecutionChain`) locks internally. Reconstructs the chain of record in RSQ order.

The serial deterministic dispatch posture is carried from the WS-E-2 review F-2 disclosure; replayability and auditability remain strengthened by the posture.

## 4. Escalation posture (RO-5, HR-8)

A refused execution chain is recorded RO-5 **first**, then its refusal propagates so the existing HR-8 machinery escalates one bounded hop to the dead-letter sink — the `DeadLettered` disposition is the concern trigger of record. Replay never resolves the concern itself and never self-authorises governance (commission §5; RI-1/RI-2).

Evidence: `TestWSER7ExecutionReplayEscalated` — RO-5 assigned, `DeadLettered` disposition of record present, audit clean over the escalated estate. PASS.

## 5. Dispatch evidence

Evidence: `TestRATE7G2ReplayDispatchOperational` (the delivered `ReplayRequested` carriage resolves through its `"type#n"` delivery identity to the runtime replay handler's contract of record), `TestRATE7I1RequestDispatchesReplaySignal` (request → dispatch with the request's own lineage), `TestWSER7GuardNoReplayMutation` (the replay carriage produces no failed or dead-lettered runtime record on the lawful path), `TestRATE7I5ReplayRetention` (carriage retention F-8 Operational → RET-1 transient; the outcome record bears the RET-3 guarantee) — all PASS.

*End of WS-E-7-D2.*
# WS-E-7-D3 — Replay Outcome Assignment Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-7-COMMISSION-01 (COMMISSIONED) §6 replay outcome architecture (RO-1..RO-5 as executable outcome classes); §7 deliverable D3 -->
<!-- Architectural basis: DG-10-DISPOSITION-01 §13 — the RO-1..RO-5 outcome space of record is closed; DG-10-COMMISSION-ADDENDUM-04 (RO criteria, RP-1..RP-5); RSQ sequencing of the WS-E-6 estate -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-7 Replay Execution Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/replay.go` (`ReplayOutcomeRecord`, `replayCandidateLocked`, `classifyCandidateReplay`, `replayExecution`, `deriveChainDigest`, outcome-class constants `ReplayOutcomeReproduced` … `ReplayOutcomeEscalated`, `replayOutcomeClassLawful`)
- **Architectural basis:** commission §6 — RO-1..RO-5 realised as executable outcome classes whose meaning, retention class, replay class and lifecycle rules are declared in the outcome catalogue (WS-E-7-D7)

---

## 1. Assignment is exhaustive and closed

Every replay assigns exactly one class within the closed RO-1..RO-5 space of record; the space is closed (`replayOutcomeClassLawful`) and the ledger refuses any class outside it (RAT-E7-F6). Assignment happens exactly once per replay identity — a duplicate replay identity is refused, never overwritten (RAT-E7-D5).

## 2. Candidate targets — RO-1, RO-2, RO-3, RO-4

The candidate path re-derives the recorded candidate through its handler of record and classifies field-by-field:

1. **No candidate of record** → **RO-4 Failed** — recorded lawfully, never silently (RAT-E7-D2).
2. **Handler unresolvable or no `CandidateEmitter` capability** → **RO-4** — the derivation cannot run.
3. **Handler abstains on replay where recorded candidacy exists** → **RO-3 Diverged** — a materially different result, recorded and never corrected (replay would otherwise fabricate the candidacy).
4. **Replayed proposal refused** (RC-4/HR-5/reserved-governance-metadata; WS-E-4 nominated-trigger floors; WS-E-5 maturity nomination floors) → **RO-3**.
5. **Derived candidate identity does not reproduce the recorded identity** → **RO-3** (RAT-E7-F6 posture).
6. **Field-by-field comparison reproduces** → **RO-1 Reproduced**.
7. **A field differs** → **RO-2 Equivalent**, naming the first differing field.

**Classification exclusions of record:** the ledger-stamped timestamps (`CreatedAt`, `GovernanceIntake.At`) and the normalised Source (the Replay carriage) are excluded — a replay is expected to carry its own carriage and its own clock stamp; without these exclusions RO-1 would be unreachable.

**Derivation mirror disclosure:** the derived candidate is rebuilt through a disclosed mirror of the WS-E-3 production derivation (`candidate.go` remains untouched — the accepted WS-E-3..6 estates are fixed inputs); the tightening path is a shared-derivation-helper refactor in a future workstream.

## 3. Execution targets — RO-1, RO-4, RO-5

The execution path reconstructs the chain of record in RSQ order:

1. **No execution of record** → **RO-4** (RAT-E7-D2).
2. **Chain replay refuses** → **RO-5 Escalated** — recorded first, then the refusal propagates to the HR-8 dead-letter hop (WS-E-7-D2 §4).
3. **Chain replays** → **RO-1 Reproduced**, with `ChainDigest` — the derived digest over the chain's candidate, decision, execution and compensation identities — recorded on the outcome for audit re-verification.

**RO-2/RO-3 are unreachable for execution targets** (disclosed in WS-E-7-D7): chain replay is identity-derived — it reproduces or refuses; there is no partial-equivalence posture over a chain of record.

## 4. Fabrication resistance

Assignment is a derivation over records of record: no assignment path accepts a handler-supplied class, identity or digest. The ledger independently re-derives the replay identity and refuses mismatch (`WS-E7-R1`), the closed class space (`WS-E7-X1`), the Completed stage (`WS-E7-X1`; RAT-E7-F5) and the RET-3 Historical floor (RL-2).

Evidence: `TestRATE7G1` (RO-1 candidate), `TestRATE7G7` (RO-1 execution, deterministic), `TestWSER7CandidateReplayEquivalent` (RO-2 names the differing field), `TestWSER7CandidateReplayDiverged` (RO-3 over governance-metadata carriage), `TestRATE7D2` (RO-4, detail cites its dark-path test), `TestWSER7CandidateReplayFailedUnresolvableHandler` (RO-4 over an unresolvable handler of record), `TestWSER7ExecutionReplayEscalated` (RO-5), `TestRATE7F5`/`TestRATE7F6` (ledger floors) — all PASS.

*End of WS-E-7-D3.*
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
# WS-E-7-D5 — Replay Audit Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-7-COMMISSION-01 (COMMISSIONED) §7 deliverable D5; §10 failure tests; §13 integration tests -->
<!-- Architectural basis: RI-3..RI-6 (outcomes recorded, classified, reconstructable, attributable); WS-E7-A1 audit cross-reference; WS-E7-R1 fabrication refusal -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-7 Replay Execution Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/replay.go` (`AuditReplays`, `ReplayAuditReport` with `Defects()`/`Disclosures()`)
- **Architectural basis:** every outcome must be auditable through persisted lineage and deterministic reconstruction; findings compose in deterministic order (append-order iteration, no map iteration in finding order)

---

## 1. What the audit verifies

`AuditReplays(rt)` returns `ReplayAuditReport{Replays, Findings}` — the count of replay outcomes of record plus the audit findings. It holds no runtime lock (execution chain replay locks internally). Per outcome record, in deterministic order:

1. **Replay identity re-derivation** — `ReplayID` must reproduce from the recorded lineage (`WS-E7-R1`; RAT-E7-F6).
2. **RL-1 durable witness re-check** — lineage revalidated over the record itself.
3. **Closed outcome space** — class within RO-1..RO-5 (`WS-E7-X1`; RAT-E7-F6).
4. **Stage floor** — `Completed` only (`WS-E7-X1`; RAT-E7-F5).
5. **Retention floor** — RET-3 Historical (RL-2).
6. **Duplicate replay identity** — no duplicated outcome of record (`WS-E7-X1`; RAT-E7-D5).
7. **Execution-target chain re-verification** — for **RO-1** execution-target outcomes: the cited execution of record must still exist, its chain must still replay, and the recorded `ChainDigest` must reproduce (`WS-E7-R1`; RAT-E7-G7). For **RO-5** outcomes the refusal *is* the disclosed posture of record — the concern trigger of record is the DeadLettered pairing below; re-running that refusal would defect the estate's own lawful posture. For **RO-4** outcomes the absence of the artefact of record is the recorded posture. **RO-2/RO-3 on execution targets are unreachable of record** and defect as `WS-E7-X1` if ever observed.
8. **Dispatch-trail pairing** — every non-escalated outcome must pair a `Delivered` `ReplayRequested` dispatch record over the same `SignalID` (`WS-E7-A1`); RO-5's carriage of record is the Failed attempt escalated to the DeadLettered concern trigger, paired below.
9. **RO-5 escalation pairing** — every RO-5 outcome must pair a `DeadLettered` disposition over the same event lineage (HR-8; `WS-E7-A1`).
10. **Suppression pairing** — every `ReplaySuppressed` disposition must cite a replay target of record in its detail (`WS-E7-A1`; RAT-E7-D4).

## 2. Audit posture over postured outcomes

The audit verifies **reproduction claims**, not the absence of lawful failures: an RO-4 or RO-5 outcome of record is itself the lawful record of a non-reproducing replay. Re-running those failures as defects would make any estate containing a lawful escalation permanently defective — the audit instead verifies each posture's own evidence of record (RO-4: the cited artefact's recorded absence; RO-5: the DeadLettered concern trigger). RO-1 claims remain fully re-verifiable (chain + digest).

## 3. Determinism

Findings compose in deterministic order: append-order iteration over the ledger entries and the dispatch trail; no map iteration participates in finding order. Identical estates produce identical reports.

Evidence: `TestRATE7G5ReplayAuditReconstruction` (zero findings over a lawful candidate replay), `TestRATE7I4ReplayAudits`, `TestWSER7ExecutionReplayEscalated` (audit clean over an escalated estate — the RO-5 posture verifies through its DeadLettered pairing), `TestWSER7ReadinessGates` (a non-reproducing chain digest produces a named `WS-E7-R1` audit finding and blocks Gate D) — all PASS.

*End of WS-E-7-D5.*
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
# WS-E-7-D7 — Replay Outcome Catalogue

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-7-COMMISSION-01 (COMMISSIONED) §7 deliverable D7; §6 replay outcome architecture; §14 capability-map inputs -->
<!-- Architectural basis: DG-10-DISPOSITION-01 §13 — the closed RO-1..RO-5 space of record; DG-10-COMMISSION-ADDENDUM-04 (RO criteria); WS-E-5-D6 capability map (CP-1..CP-4) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-7 Replay Execution Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/replay.go` (`ReplayOutcomeCatalogue`, `ReplayOutcomeRow`, `ReplayOutcomeClasses`)
- **Architectural basis:** five outcome classes, no blank rows, no invented classes (AC-E7-7; RAT-E7-G6)

---

## 1. The catalogue of record

| Class | Name | Meaning (of record) | Retention | Replay guarantee | Lifecycle rule | Assignment |
|---|---|---|---|---|---|---|
| RO-1 | Reproduced | replay reproduced the recorded artefact from identical inputs, runtime and output | RET-3 Historical | HISTORICAL / Persisted | immutable outcome of record; duplicate requests collapse onto it without re-execution (HR-6) | Candidate and Execution targets |
| RO-2 | Equivalent | replay produced semantically equivalent output over different runtime artefacts; the differing field is disclosed, never corrected | RET-3 Historical | HISTORICAL / Persisted | immutable outcome of record; the disclosure is part of the record of the replay | Candidate targets only (disclosed: chain replay is identity-derived — it reproduces or refuses) |
| RO-3 | Diverged | replay produced a materially different result; divergence is recorded and disclosed, never corrected | RET-3 Historical | HISTORICAL / Persisted | immutable outcome of record; divergence is never auto-corrected and never silently accepted | Candidate targets only |
| RO-4 | Failed | replay could not complete | RET-3 Historical | HISTORICAL / Persisted | immutable outcome of record; the recorded failure is the replay outcome — never a silent termination | Candidate and Execution targets |
| RO-5 | Escalated | replay generated a governance concern: recorded, then escalated one bounded hop to the dead-letter sink (HR-8) | RET-3 Historical | HISTORICAL / Persisted | immutable outcome of record; the DeadLettered disposition is the concern trigger of record — replay never resolves the concern itself | Execution targets only |

Every outcome record carries the RET-3 Historical class and the HISTORICAL/Persisted replay guarantee — the outcome record, not the transient request carriage, bears the F-8 replay guarantee (RL-2).

## 2. Reachability posture (disclosed)

- **RO-2/RO-3 are Candidate-only of record.** Chain replay is identity-derived: an execution chain of record reproduces (RO-1) or refuses (RO-4/RO-5); there is no partial-equivalence posture over a chain. The audit defects an RO-2/RO-3 execution-target outcome as unreachable if ever observed (`WS-E7-X1`).
- **RO-5 is Execution-only of record** — a refused chain of record is the only replay posture that generates a governance concern.
- **RO-1 is the reproduction claim** and is therefore the only class whose recorded `ChainDigest` is re-verified by audit over the chain of record.

## 3. Capability-map treatment (commission §14)

The WS-E-5-D6 capability-map observations, treated as formal inputs (disclosed as `KindDisclosed` in `VerifyReplays`, Rule `WS-E7-X1`, Subject "Capability Map CP-1..CP-4"):

- **CP-1 Retention & Replay Conformance Surveillance** — **consumed partially**: the WS-E-7 verification and audit estate (`AuditReplays`, `VerifyReplays`, `ReadinessReplays`) is itself an executable conformance-surveillance surface over the replay and retention floors; full standalone surveillance remains a future WS-E concern.
- **CP-2 Escalation & Dead-Letter Evolution Behaviour** — **boundary-observed**: the RO-5 escalation posture exercises the existing HR-8 one-hop escalation and dead-letter estate without extending it; evolution of the escalation behaviour itself remains estate-unchanged and future-scoped.
- **CP-3 Family & Contract Lifecycle Behaviour** — **not consumed**: family and contract lifecycle remain future WS-E concerns; the replay estate treats adopted contracts as fixed inputs.
- **CP-4 Suppression & De-duplication Aggregate Lifecycle** — **not consumed**: replay de-duplication is per-identity collapse (HR-6 posture, RAT-E7-D1/D4/D5); aggregate suppression lifecycle remains future-scoped.

No capability outside the commissioned scope was implemented; no stimulus catalogue beyond RO-1..RO-5 was self-authorised.

Evidence: `TestRATE7G6ReplayOutcomeCatalogueComplete` (five rows, no blanks, class order matches the closed space), `TestWSER7ReplayOutcomeClosure` (closure posture over lawful and unlawful class candidates) — PASS.

*End of WS-E-7-D7.*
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
