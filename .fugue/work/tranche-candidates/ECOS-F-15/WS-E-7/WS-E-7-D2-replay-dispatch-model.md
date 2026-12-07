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
