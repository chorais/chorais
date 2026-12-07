# E2-R-D5 — Dead-Letter Review (Section D)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-2-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §7, deliverable E2-R-D5 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-2 Handler Framework & Registration
- **Scope:** Section D — Dead-Letter Handler (WS-E-2-D4, HR-8 Escalation Discipline) · Review question E2-RQ-7
- **Ground truth:** `lattice/internal/stimulus/behaviour/deadletter.go` (`DeadLetterHandler`, `deadLetterContract`, `deadLetterContractName`), `runtime.go` (`escalationEnvelope`, bounded escalation loop), `behaviour_test.go` (RAT-E2-G4)

---

## 1. E2-RQ-7 — Does Dead-Letter processing satisfy the adopted model? **YES**

The adopted HR-8 discipline is realised as **bounded one-hop escalation into F-5**, the family that permits Operational outcomes:

- Every failed or unrouted primary outcome produces exactly one escalation Stimulus — a new Signal identity (`orig:escalation`) on F-5's `HandlerFailed` / `DispatchUnrouted` types, carrying the original's EventID, Source and Subjects verbatim plus the escalation linkage (`escalation-of`, `escalation-reason`, `escalated-handler` metadata). Envelopes are immutable after emission (IA-06 §3.2); the escalation is a derived envelope, lineage preserved.
- Escalation outcomes are **recorded and never re-escalated** — the hop is bounded by construction, and asserted executably: `TestRATE2G4DeadLetterRouting` fails the test if any ledger record ever carries more than one `:escalation` suffix.
- No resurrection by the dead-letter handler: the disposition is a recorded operational act; resurrection is by new stimulus (HR-8 doctrine, encoded in the contract's `Escalation` declaration).

## 2. The sink is itself an RL-1 enforcement point

`DeadLetterHandler` is deliberately fieldless: its entire `HandleSignal` is the RL-1 durable witness validation of the escalation envelope (SignalID, EventID, Source, Subjects). An escalation that cannot reconstruct lineage is refused explicitly — surfacing as a Failed record — never re-escalated and never silently consumed. A dead-letter record that could not reconstruct lineage would be precisely the lineage loss RL-1 exists to prevent.

## 3. Contract and classification

`RUNTIME-DEAD-LETTER` conforms to the F-5 family matrix exactly as the review fixture `DEAD-LETTER`: DeadLetter class, Operational outcome (F-5 prohibits Candidate and Governed — runtime does not govern), durable RET-3 ledger records with the full RL-1 lineage set, Historical replay requirement, explicit-failure declaration, HR-8 escalation declaration. It registers through the same conformance-gated path as every other handler (E2-R-D1 §1). Deliveries resolved to it record as `DispositionDeadLettered` with `EscalationOf` set to the original SignalID — the recorded disposition of record.

## 4. Executable evidence (G4, both paths)

| Path | Record 1 | Record 2 |
|---|---|---|
| **Unrouted** (F-6 type, no handler registered) | `Unrouted` · handler "" · Operational · RET-3 | `DeadLettered` · handler `DispatchUnrouted#1` · SignalID `sig-unrouted:escalation` · type `DispatchUnrouted` · `EscalationOf: sig-unrouted` · Operational · RET-3 · EventID/Source/Subjects preserved (`reflect.DeepEqual`) |
| **Handler failure** (injected failure) | `Failed` · `Err` carried · Operational · RET-3 | `DeadLettered` · handler `HandlerFailed#1` · type `HandlerFailed` · `EscalationOf: sig-fail` |

Both paths assert exact two-record dispatch returns — the escalation is never optional and never duplicated.

## 5. Findings

| # | Finding | Class | Detail |
|---|---|---|---|
| D5-F1 | Escalation retains the original envelope's category override only as Runtime | **DISCLOSED ACCEPTABLE DIFFERENCE** | The escalation envelope sets `SignalCategory: CategoryRuntime` (correct — it is a runtime fact) while preserving the original's Event/Source/Subject lineage. Original metadata is replaced by the escalation linkage block; the original SignalID is preserved through `EscalationOf` and the `escalation-of` metadata. No lineage surface is lost; retention stays RET-3 on the general F-5 path (class and retention deliberately not special-cased for the dead-letter contract). |
