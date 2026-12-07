# WS-E-SR-D4 — Handler Signature Catalogue

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §8 -->
<!-- Review executor session; no authority act is created by this pack. -->
<!-- AMENDED 2026-12-07: HR-1 retitled, HR-3 rewritten, HR-8 added, DEAD-LETTER handler added — per AUTHORITY-ECOS-F-15-WS-E-RETENTION-DISPOSITION-01 §9 (AC-D6 amendment set, adopted). -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** AMENDED — approved change register applied (RETENTION-DISPOSITION-01 §9): HR-1/HR-3 amended, HR-8 added, `DEAD-LETTER` handler added
- **Parent review:** `WS-E-SR-review-report.md` §2 ST-3 (Handler determination)
- **Ground truth:** `lattice/internal/stimulus/envelope.go` (SignalHandler interface), `dispatch.go` (Dispatcher, DispatchOutcome); M-B4-3 ratified properties (SRP-4/HM-1..4, CXL-1..3, RET-1..4, RAT-B4-3-15/17/19)

---

## 1. Handler contract (HR-1 … HR-7, RECOMMENDED)

| ID | Requirement | Grounding |
|---|---|---|
| **HR-1** | **Closed handling** (retitled per AC-D4 §3.1, adopted). Every handler execution resolves to exactly one **recorded, classified outcome** of a closed, family-matrixed set (Observational / Operational / Candidate / Governed — RETENTION-DISPOSITION-01 §3), or a **typed failure** — never a silent drop, never partial hidden state. Generalises the SCR-9-2 closed-handling discipline from the ST-9 machinery plane to all handler classes. | SCR-9-2; `dispatch.go` DispatchOutcome (delivered/failed/Unrouted); CONC-2; RETENTION-DISPOSITION-01 §3 |
| HR-2 | **Cloned immutable input.** The handler receives a clone of the immutable `SignalEnvelope`; the envelope is never mutated in flight (clone-per-handler delivery, RAT-B4-3-17). | `envelope.go`; RAT-B4-3-17 |
| HR-3 | **Classified outcomes only** (rewritten per AC-D4 §3.2, adopted). Handler outputs are recorded outcomes of the closed classification — Observational, Operational, Candidate, or Governed — **per the handler's family outcome matrix** (AC-D3 §2). A handler never governs, promotes or mutates knowledge except through a separate governed process. | SR-5; ADDENDUM-05 §6 (`envelope.go` L176–183); RETENTION-DISPOSITION-01 §§3, 9 |
| HR-4 | **Mandatory lineage propagation.** Every candidate or record a handler produces carries `SignalID`, `EventID` (ER-S2 lineage anchor), `Subjects[]`, and `Source` (Historical/Replay) from its envelope. | DP-DA-F (mandatory candidate lineage); ER-S2 |
| HR-5 | **Attribution.** Understanding-emission signals carry DP-ID-E attribution; handlers preserve attribution into downstream candidates unchanged. | DP-ID-E |
| HR-6 | **Idempotent replay.** Handler-level bounded retries (RET-1..4) never duplicate Events/Engrams/Assertions on retry (RET-2); re-dispatch preserves generation order (RAT-B4-3-15); Replay-sourced envelopes never re-produce history. | RET-1..4; RAT-B4-3-15; ADDENDUM-05 §7 |
| HR-7 | **Context honesty.** Handlers honour context/cancellation (CXL-1..3) and run within the bounded dispatcher (SRP-3/CONC-1 — no unbounded queues or goroutines). | CXL-1..3; SRP-3; CONC-1 |
| HR-8 | **Escalation discipline** (ADDED per AC-D4 §3.5, adopted). A handler never self-elevates its outcome class. Cross-family escalation is by emitting a new Stimulus/Signal into the family that permits the target outcome — chains stay acyclic and lineage-complete. | AC-D3 §3.4; AC-D4 §3.5; RETENTION-DISPOSITION-01 §9 |

**Interface (realised, unchanged):** `SignalHandler` = registered consumer of `SignalEnvelope` with context; explicit registration (HM-3); zero-or-many handlers per type (HM-4); handlers are extensions, not the surface (SRP-4/HM-1); composable and replaceable (HM-1).

## 2. Handler classes (derivation from family)

Handler signature class, required lineage, replay semantics and audit classification **derive from the handler's family** (D1 §5 derivation authority). Four classes cover the inventory:

| Class | Signature intent | Permitted outputs | Families served |
|---|---|---|---|
| **Observer** | Observe and carry — enrich telemetry, carry evidence to IA-08 | Telemetry, evidence carriage | F-1, F-4 (decay/relationship), F-7 |
| **Candidate Producer** | Emit governed candidates | Re-Evaluation Candidates, Dissonance/Transition Candidates, Review Candidates | F-2, F-4 (confidence/contradiction) |
| **Router** | Closed-set routing under SCR-9-2-style handling | REVAL request / lifecycle record / both / typed failure | F-3, F-5, F-8 |
| **Governance Notifier** | Record governance acts | Lifecycle records, telemetry | F-6, F-4 (promotion observation) |

A handler classifies into exactly one class; multi-role handlers compose (HM-1) rather than conflate.

## 3. Catalogue — candidate production handler set for WS-E

| Handler | Class | Family / types consumed | Input | Output (governed) | Required lineage | Attribution | Replay semantics |
|---|---|---|---|---|---|---|---|
| `MATURITY-EVIDENCE` | Observer | F-2/F-4: `UNDERSTANDING_COMPLETED`, `MATURITY_EVIDENCE_OBSERVED`, `KNOWLEDGE_UTILISED` | Cloned envelope + IA-08 evidence intake | Maturity-evidence carriage to IA-08 assessment axes | SignalID, EventID, Subjects, Source | DP-ID-E where understanding-emitted | Idempotent carriage; duplicate evidence collapses on Subjects+EventID |
| `REEVAL-CANDIDATE` | Candidate Producer | F-4: `CONFIDENCE_SHIFTED` (and ST-9 REVAL requests via F-3) | Cloned envelope + T-channel context | **Re-Evaluation Candidate** (persisted via `internal/evolution` trigger records; execution stays governance-decided) | SignalID, EventID, Subjects, Source + assessment refs | Preserved from envelope | Idempotent — one candidate per (Subject, trigger-digest); RET-2 honoured |
| `GOVERNANCE-OBSERVER` | Governance Notifier | F-6: `GOVERNANCE_ACT_OBSERVED`, `ENGRAM_PROMOTED_OBSERVED`, `LIFECYCLE_ADVANCED` | Cloned envelope + act reference | Lifecycle record and/or telemetry | SignalID, EventID, Subjects, Source + governance-act ref | Act attribution preserved | Audit-only; replay re-observes, never re-executes the act |
| `REPLAY-AUDIT` | Router | F-8: `REPLAY_REQUESTED` → `REPLAY_COMPLETED`/`REPLAY_OUTCOME_ASSIGNED` | Cloned envelope + EventID range | RO-1..RO-5 outcome classification; audit trail | Full envelope lineage + digest refs | Requester recorded | Order-preserving re-dispatch; Historical/Replay source never conflated |
| `LIFECYCLE-ROUTER` | Router | F-3: ST-9 machinery types | Cloned envelope + typed identity | SCR-9-2 closed set: REVAL request / lifecycle record / both / typed failure | Typed identity (SIF-9-1..6), SignalID, Source | Machinery attribution | Fail-closed; typed failures surfaced to F-5 |
| `DISSONANCE-CANDIDATE` | Candidate Producer | F-2/F-4: `DISSONANCE_DETECTED`, `EVIDENCE_CONTRADICTED` | Cloned envelope + conflicting refs | Dissonance/Maturity Transition Candidate | SignalID, EventID, Subjects, Source | Preserved | Idempotent per conflict-digest |
| `DEAD-LETTER` (ADDED per AC-D6 §3, adopted) | Router | F-5: `DISPATCH_UNROUTED`, typed failures | Cloned envelope + failure context | Dead-letter ledger entry (Retention RT-3 Historical; RL-1 identifiers embedded) — disposition is a recorded operational act; resurrection is by new stimulus | SignalID, EventID, Subjects, Source | Preserved | Ledger replayable; unroutable signals never vanish (HR-1); ledger is the estate's dead-letter surface (`DispatchOutcome: Unrouted`) |

**Fact:** zero production handlers are registered today (code inventory gap #3); the surface is ratified correct with zero handlers (RAT-B4-3-19). This catalogue is WS-E's first inhabitation plan.

## 4. Prohibitions

- No handler emits unadjudicated knowledge, formulae, or governance decisions (HR-3; DP-DA-C; WS-B-1-D3).
- No handler persists intermediate state outside recorded outcomes (HR-1; SRP-3).
- No handler treats a Signal as an interpretation (parent report §2 ST-2).
- No handler is registered against a type without a recorded family conformance check (D1 §5).

## 5. Acceptance contribution

Satisfies commission §8 (Handler Signature Review) and feeds D6 (replay per handler) and D8 (WS-E-1/WS-E-2 milestones).

*End of WS-E-SR-D4.*
