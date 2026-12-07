# E7-R-D1 — Request & Dispatch Review (Sections A, B)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-7-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §3 Sections A/B, §4 checklists D1/D2 -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-7 Replay Execution Behaviour · **Review areas:** Section A — Replay Request Model (WS-E-7-D1); Section B — Replay Dispatch Model (WS-E-7-D2)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/replay.go` (`ReplayRequest`, `RequestReplay`, `ReplayHandler`, `replayBehaviourContract`); packs WS-E-7-D1, WS-E-7-D2; test battery 34/34 PASS (fresh run 2026-12-07)

---

## 1. Section A — Replay Request Model (WS-E-7-D1): checklist

- **RL-1 enforced? — YES.** `RequestReplay` validates lineage (`validateLineage`) before any behaviour executes; a lineage-less request refuses with **nothing recorded** (RAT-E7-F3, PASS — zero replay-ledger entries after refusal). The same floor re-fires at the handler (per-carriage RL-1) and at the ledger (`RecordReplay` first floor), and the audit independently re-checks RL-1 over every recorded outcome (WS-E-7-D5 §1 item 2). Three enforcement layers, no reliance on one.
- **Target kinds closed? — YES.** The target-kind space of record is exactly {Candidate, Execution} (WS-E7-D1 refusals at request, handler and ledger — unknown kinds refuse by name with the lawful set quoted). Guarded implicitly by the closure posture: no third kind exists anywhere in the estate; a record citing a foreign kind refuses at `RecordReplay` before persistence.
- **Attribution required? — YES.** `RequestedBy` is mandatory at request (HR-5; RAT-E7-F4, PASS — request refused ET1 `WS-E7-D1`) and at the ledger (blank attribution refuses — the ledger-side twin of F4 asserted in the same test). No anonymous replay path exists.
- **Identity derived? — YES.** `deriveReplayIdentity` is a deterministic digest over the request's target and lineage (target kind, target id, requester, signal type, event, subjects); identity is never handler-supplied. `TestWSER7GuardRequestIdentity` (PASS) asserts the recorded `ReplayID` reproduces from `deriveReplayIdentity` and that a forged identity refuses at the ledger (RAT-E7-F6 posture). The audit re-derives every recorded identity independently (WS-E7-R1).
- **Duplicate requests collapse lawfully? — YES.** HR-6 idempotency: a duplicate request returns the outcome of record unchanged (`reflect.DeepEqual` — RAT-E7-D1, PASS) and records the collapse as a `ReplaySuppressed` dispatch-ledger disposition (RAT-E7-D4, PASS — recorded, never silent) at RET-3 retention.
- **No silent loss exists? — YES.** A dispatch that produces no outcome of record is a loud ET1 refusal (X1, `AC-E7-6` posture); a duplicate overwrite refuses at the ledger (RAT-E7-D5, PASS); refusals record nothing rather than recording partial state (F3).

Required evidence: G1 (PASS — lawful request produces RO-1), D1 (PASS — lawful collapse onto the outcome of record), F3 (PASS), F4 (PASS), `TestWSER7GuardRequestIdentity` (PASS). All present, all executable.

## 2. Section B — Replay Dispatch Model (WS-E-7-D2): checklist

- **ReplayHandler lawful? — YES.** `ReplayHandler` is the runtime-owned handler of record: it re-validates the carriage lineage, the target kind/identity/attribution and the declared replay identity before routing; the candidate path holds the runtime lock for its whole body and never dispatches inside the lock; the execution path does not hold the lock (chain replay locks internally). Lock discipline disclosed and reviewed (finding F-3 posture in WS-E-7-D2).
- **Observer-class behaviour preserved? — YES.** `replayBehaviourContract()` conforms to the F-8 family matrix: `ClassObserver`, Operational outcome class, durable outcomes, full RL-1 lineage fields, `GuaranteeHistorical` replay requirement — replay never produces candidacy or governance (RI-1/RI-2; G2, PASS — the `Handler` delivery identity `ReplayRequested#n` resolves to the contract of record via `contractForHandlerName`). The candidate replay path re-derives candidacy **without recording it** — the derived candidate exists only as the comparison input to classification; no candidate-ledger write occurs anywhere in `replayCandidateLocked` (F1 estate-unchanged, PASS).
- **Replay source carriage preserved? — YES.** Source is forced to `Replay` at request carriage and at the candidate-replay envelope (ADDENDUM-05 §10 — replay observation never conflatable with Historical observation); `TestWSER7GuardReplaySourceCarriage` (PASS) asserts the carriage of record.
- **Replay dispatch replayable? — YES.** The dispatch trail pairs its Delivered `ReplayRequested` carriage to every non-escalated outcome (audit item 8); the replay behaviour itself is deterministic — two independently constructed runtimes produce DeepEqual outcomes including execution chain digests (RAT-E7-G7, PASS).
- **Escalation posture bounded? — YES.** A refused execution chain is recorded RO-5 first, then propagates so the existing HR-8 machinery escalates exactly one bounded hop to the dead-letter sink — the DeadLettered disposition is the concern trigger of record; replay never resolves the concern and never self-authorises governance (commission §5). `TestWSER7ExecutionReplayEscalated` (PASS) demonstrates the full posture with the audit remaining clean over the escalated estate (the RO-5 posture verifies through its DeadLettered pairing — WS-E-7-D5 §2).

Required evidence: G2 (PASS), I1 (PASS — request dispatches the ReplayRequested signal of record), `TestWSER7ExecutionReplayEscalated` (PASS), `TestWSER7GuardReplaySourceCarriage` (PASS). All present, all executable.

## 3. Findings

| # | Finding | Class |
|---|---|---|
| — | No defect of any commissioned class identified in Sections A or B | — |

**No REPLAY, AUDIT, RETENTION, CLASSIFICATION, GOVERNANCE, CONFORMANCE or DOCUMENTATION DEFECT identified in Sections A, B.** Every checklist item is evidenced by the named tests, all PASS.

*End of E7-R-D1.*
