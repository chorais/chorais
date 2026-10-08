# Active Tranche

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Staging artefact — the authoritative programme record of this opening is:
> conversation_history/HITL-3/Batch-N/session-log.md

Status: ACTIVE
Tranche: Batch N
Megatranche/Branch: HITL-3
Formal name: Production Cognition Materialisation
Opened: 2026-10-06
DECOR anchor: DECOR-X.9.1 (HITL-3 Successor Tranche Activation)
Charter provenance: TIER-2 (Batch M close-out report §5 — docs/design/cognition/m5s4f-close-out-report.md L124–132; Batch M DECOR reconciliation §9 — docs/design/cognition/m5s4f-decor-reconciliation.md L170–180; Batch M closure/certification rulings — session log §39; user charter 2026-10-06 adopted verbatim as the authoritative tranche-definition package per A2)
Predecessor: Batch M — CLOSED 2026-10-06, CERTIFIED — WITH DEFERRED ITEMS; evidence: conversation_history/HITL-3/Batch-M/session-log.md §39 L8540–8541 (close-out report L9, L24–26; commits fea5d41a → 36ea1854 pushed to origin/main)
Location (programme records): conversation_history/HITL-3/Batch-N/
Results location: tests/results/HITL-3/Batch-N/

## Authority Grants (verbatim)

A1 pause lifts (pause sources: Batch M session log; lifts recorded in session-log.md §5):

```text
Lift: "no Batch N"

Reason:
Batch N charter has been reviewed and accepted.
The tranche is authorised to transition from inter-tranche to active state.
```
(pause source: conversation_history/HITL-3/Batch-M/session-log.md §39 L8564–8566)

```text
Lift: "no handoff-contract implementation"

Scope:
Batch N N6 scope only.
```
(pause source: conversation_history/HITL-3/Batch-M/session-log.md §37 L8414–8416)

```text
Lift: "no cluster cognition work"

Scope:
Batch N N7 preparation and materialisation work only.

Cluster activation remains separately authorised and is not granted by this lift.
```
(pause source: conversation_history/HITL-3/Batch-M/session-log.md §39 L8564–8566)

```text
Carry Forward:

"no ADR-RX-01 implementation"
```
(source: conversation_history/HITL-3/Batch-M/session-log.md §39 L8564–8566)

A2 opening authorisation (verbatim):

```text
I authorise opening HITL-3 Batch N
Production Cognition Materialisation.

Batch N shall execute under the approved charter,
the inherited governance constraints,
and the Batch M closure and certification rulings.
```

A3 precondition decisions (verbatim, one per item):

```text
Production transport wiring
APPROVED

Governance ingress writer
APPROVED

Structured consumption
APPROVED

Handoff contract
APPROVED within Batch N scope

Cluster materialisation
APPROVED for preparation and materialisation
planning only

Cluster activation
NOT APPROVED
Remains a future authority decision
```

## Entry Preconditions (five-state)

| # | Precondition | State at Phase 2 | Final disposition |
|---|---|---|---|
| 1 | Certification decision (F-6 §3) | MET | MET — conversation_history/HITL-3/Batch-M/session-log.md §39 L8540 "COMPLETE and CLOSED", L8541 "CERTIFIED — WITH DEFERRED ITEMS"; docs/design/cognition/m5s4f-close-out-report.md L26 |
| 2 | Production transport wiring (CR-07 / O-1) | PENDING-DECISION | RESOLVED BY DECISION — A3: "Production transport wiring APPROVED" (precondition source: docs/design/cognition/m5s4f-decor-reconciliation.md §9 L172) |
| 3 | Governance-ingress writer (R5 / CR-08) | PENDING-DECISION | RESOLVED BY DECISION — A3: "Governance ingress writer APPROVED" (precondition source: docs/design/cognition/m5s4f-decor-reconciliation.md §9 L173) |
| 4 | Handoff-contract authority (F-3) | PAUSED | RESOLVED BY DECISION — A1 lift "no handoff-contract implementation" (Scope: Batch N N6 scope only; pause source §37 L8414–8416) + A3: "Handoff contract APPROVED within Batch N scope" |
| 5 | Structured-consumption decision (F-2) | PENDING-DECISION | RESOLVED BY DECISION — A3: "Structured consumption APPROVED" (precondition source: docs/design/cognition/m5s4f-decor-reconciliation.md §9 L174) |
| 6 | ADR-RX separation honoured (R-D5-4) | MET | MET — docs/design/cognition/m5s4d5-validation-report.md L56–60; docs/design/cognition/m5s4d6-validation-report.md §16 L600–610; docs/design/cognition/m5s4f-decor-reconciliation.md §9 L176; carried forward as binding constraint |

Final disposition: 2 MET · 4 resolved-by-decision. No non-MET state was silently converted to MET; every resolution is an explicit, separately captured authority decision (A1/A3).

## Standing Pauses Carried Forward

- "no ADR-RX-01 implementation" — CARRIED FORWARD per A1 (source: conversation_history/HITL-3/Batch-M/session-log.md §39 L8564–8566)
- Cluster cognition activation — NOT APPROVED; remains a future authority decision (A3; the A1 lift of "no cluster cognition work" explicitly excludes activation from its scope)
- R-D6-0 / DP-D7-2 behavioural-effect boundary — inherited from Batch M via routed items (docs/design/cognition/m5s4f-decor-reconciliation.md §9 L170–180)

## Transition Confidence

Score: 40 (LOW)
Reason: Tier-2 documentary substitute consumed (+5); explicit predecessor closure + ratification evidence (+15 — Batch M session log §39 L8540–8541 and close-out report); verbatim authority grants complete (+10 — A1, A2, A3); consistent lineage (+10 — charter ↔ Batch M rulings ↔ tranche map); startup state agrees with repository signals (+10 — tranche map recorded Batch-N not-started, and the Batch-N record/results directories exist). No Tier-1 charter (−10 — Tier 2 provenance). Net: 50 − 10 = 40. LOW (30–49): proceeding with warning — assumptions listed in .fugue/state/tranche-open-report.md. Decoupling rule: this score never licenses cluster activation (NOT APPROVED) or any action past a standing pause.

Reconciliation: 2026-10-08 — EVIDENCE PREPARED (closure/ratification unexercised) (report: conversation_history/HITL-3/Batch-N/reconciliation-report.md §Reconciliation Verdict)

Ratification: 2026-10-08 — RATIFIED (tech lead: figurativelycthulhu) (record: conversation_history/HITL-3/Batch-N/ratification-record.md §Ratification Outcome; chronology: session-log.md §8) — closure remains a separate lifecycle action; programme records protected per DECOR.md L94 (nominal protection; amendment only with explicit user approval)