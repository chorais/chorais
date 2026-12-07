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
