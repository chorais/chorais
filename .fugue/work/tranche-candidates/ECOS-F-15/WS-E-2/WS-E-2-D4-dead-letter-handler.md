# WS-E-2-D4 — Dead-Letter Handler

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-2-COMMISSION-01 (COMMISSIONED) §4, deliverable D4 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-2 Handler Framework & Registration
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §12)
- **Realisation:** `lattice/internal/stimulus/behaviour/deadletter.go` — `DeadLetterHandler`, `NewDeadLetterHandler`, `deadLetterContract`, `deadLetterContractName`; escalation machinery in `runtime.go` (`escalationEnvelope`, bounded escalation loop in `Dispatch`, `DispositionDeadLettered` recording in `recordFor`)
- **Architectural basis:** AC-D6 amendment D4 (HR-8 Escalation Discipline, DEAD-LETTER handler); WS-E-ARCHITECTURE-ADOPTION-01 §§2–8; HR-1..HR-8 map (WS-E-1-D5 §3)

---

## 1. Handler of record

`DeadLetterHandler` is the runtime-owned explicit failure sink (HR-8). Its contract `RUNTIME-DEAD-LETTER` mirrors the WS-E-1 review DEAD-LETTER fixture shape exactly — DeadLetter handler class, F-5 family, `HandlerFailed` + `DispatchUnrouted` signal types, Operational outcome (F-5 prohibits candidacy and governance), durable RET-3 ledger records, full RL-1 lineage declaration, HISTORICAL replay requirement, explicit failure (HR-1) — and is registered through the **same conformance-gated `Register` path** as every other handler at construction. The name is deliberately distinct from review fixture names: the contract name is the registry identity of record (Condition C-1), and the runtime never relies on shadowing.

Doctrine (HR-8): the disposition is a **recorded operational act**; resurrection is by new stimulus, never by the dead-letter handler itself.

## 2. Single-writer recording model

The handler's enforcement role is the RL-1 durable witness check: an escalation whose envelope cannot demonstrate lineage (SignalID, EventID, Source, Subjects) returns an error — a dead-letter record that could not reconstruct lineage would be exactly the lineage loss RL-1 exists to prevent. It holds no ledger reference and performs no recording.

Recording is **runtime-owned, single-writer to the ledger**: `recordFor` resolves a delivered outcome to its bound contract; a delivery resolved to a `ClassDeadLetter` contract records `Disposition = DeadLettered` at the general path's class and retention (Operational, F-5 RET-3) with the escalation lineage embedded. This removes the earlier handler-side ledger writes, which interleaved entries mid-dispatch and scrambled append order — ledger evidence must be exactly append order (D3 §4).

Escalation envelopes carry linkage metadata (`escalation-of`, `escalation-reason`, `escalated-handler`) plus the original's Event, Source and Subject lineage verbatim (RL-1: lineage never dangles across the escalation boundary).

## 3. Bounded escalation (HR-8)

Every failed or unrouted primary outcome escalates **exactly one hop**: a new Stimulus into F-5 — the family that permits Operational outcomes — dispatched to the dead-letter handler. Escalation outcomes are recorded (as DeadLettered) and **never re-escalated**: the hop is bounded by construction (no record ever carries a second-hop derivation; `TestRATE2G4DeadLetterRouting` asserts `countSuffix(signalID, ":escalation") ≤ 1` across all records and ledger entries).

Two dead-letter paths, one model:

| Path | Primary record | Escalation → dead-letter record |
|---|---|---|
| Unrouted (no handler for the type) | `Unrouted`, Operational, RET-3, Handler empty | `DeadLettered`, Handler `DispatchUnrouted#1`, SignalID `<orig>:escalation`, type `DispatchUnrouted`, `EscalationOf` = orig SignalID, EventID/Source/Subjects preserved |
| Handler failure | `Failed`, Operational, RET-3, `Err` populated, HR-1 explicit | `DeadLettered`, Handler `HandlerFailed#1`, SignalID `<orig>:escalation`, type `HandlerFailed`, `EscalationOf` = orig SignalID |

Direct dispatches of `HandlerFailed`/`DispatchUnrouted`-type envelopes to the dead-letter contract record identically through the same `recordFor` branch — one unified path (CONC-2: nothing unroutable vanishes; HR-1, HR-6).

## 4. Refused escalations

An escalation failing the handler's RL-1 check surfaces as an explicit **Failed** ledger record and is never re-escalated — the bounded hop closes even on refusal. No escalation failure is silent (AC-E2-7).

## 5. Checklist disposition (commission §4, D4)

- [x] Dead-Letter Handler operational — both unrouted and failed paths dead-letter (AC-E2-4; RAT-E2-G4)
- [x] HR-8 escalation discipline — one bounded hop, recorded, never re-escalated
- [x] HR-1 — dead-letter contract declares explicit failure; refused escalations are explicit records
- [x] RL-1 — escalation envelopes preserve Event/Source/Subject lineage; handler enforces the witness floor
- [x] Single-writer ledger discipline — append order is exactly dispatch order (D3 §4)
- [x] Runtime does not govern — dead-letter disposition is Operational only (governance boundary, ADDENDUM-01 §4)

## 6. Test evidence

`go test ./internal/stimulus/behaviour/` — RAT-E2-G4 (both paths: 2-record evidence, DeadLettered disposition, lineage preservation, bounded escalation) PASS; TestRATE2F4 (handler failure is an explicit Failed record, never silent) PASS. Full `go test ./...` green.

*End of WS-E-2-D4.*
