# Active Tranche

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Staging artefact — the authoritative programme record of this opening is:
> conversation_history/HITL-3/Batch-O/session-log.md
>
> Supersession note (2026-10-08): this file previously recorded Batch N
> (Status: CLOSED 2026-10-08). Batch N's verbatim working-state copy is
> preserved at conversation_history/HITL-3/Batch-N/state/active-tranche.md
> (closure-run preservation); this replacement is lossless.

Status: ACTIVE
Tranche: Batch O
Megatranche/Branch: HITL-3
Formal name: Cluster Materialisation & Execution
Opened: 2026-10-08
DECOR anchor: DECOR-X.9.1 (HITL-3 Successor Tranche Activation) — standing anchor per Batch L/M/N precedent
Charter provenance: TIER-2 (consumed per A2 direction: conversation_history/HITL-3/Batch-N/SUCCESSOR_INPUTS.md §2 routing rows 1–2, §4 capability gaps, §6 standing pauses; conversation_history/HITL-3/Batch-N/closure-record.md; conversation_history/HITL-3/Batch-N/BATCH_N_CAPABILITY_ASSESSMENT.md; no TIER-1 successor charter exists)
Predecessor: Batch N — CLOSED 2026-10-08; evidence: conversation_history/HITL-3/Batch-N/closure-authority-record.md §Closure Decision (verbatim); conversation_history/HITL-3/Batch-N/ratification-record.md §Ratification Outcome; chronology: conversation_history/HITL-3/Batch-N/session-log.md §8 (ratification), §10 (closure)
Location (programme records): conversation_history/HITL-3/Batch-O/
Results location: tests/results/HITL-3/Batch-O/

## Authority Grants (verbatim)

A1 pause lift (pause sources: conversation_history/HITL-3/Batch-N/DECOR.md L82 (N-R3); conversation_history/HITL-3/Batch-N/session-log.md §5 L222–224; conversation_history/HITL-3/Batch-N/SUCCESSOR_INPUTS.md §6 item 2 L143):

```text
Lift:

cluster activation NOT APPROVED

Scope:

Batch O only

Purpose:

Cluster Materialisation & Execution

Including:

- cluster implementation
- cluster validation
- cluster execution
- cluster governance validation
- multi-persona execution testing
- cluster capability assessment

Exclusions:

- ADR-RX-01 implementation
```

A2 opening authorisation (verbatim):

```text
I authorise opening HITL-3 Batch O.

Formal Name:

Cluster Materialisation & Execution

Roadmap Amendment:

Batch O replaces the previous
"Full-System Determinism & SHA Pinning"
Batch O definition.

Basis:

Batch N capability assessment determined:

- cluster readiness achieved
- cluster execution unavailable
- execution blockers known

Batch O exists to materialise and
execute governed cluster cognition.

Batch O shall consume:

- SUCCESSOR_INPUTS.md
- closure-record.md
- capability assessment findings

from Batch N.

Generate:

- opening report
- DECOR
- work-unit recommendations
- methodology artefacts

using the Fugue lifecycle.
```

A3 precondition decisions (verbatim, one per item):

```text
ADR-RX-01 remains paused.

CLI Mode B transport wiring:
DEFERRED to charter evaluation.

Legacy governance-field census:
DEFERRED to charter evaluation.
```

## Entry Preconditions (five-state)

| # | Precondition | State at Phase 2 | Final disposition |
|---|---|---|---|
| 1 | Cluster foundations availability (D1–D6, cluster-materialisation-foundations.md) | MET | MET — conversation_history/HITL-3/Batch-N/ratification-record.md L104–119 (tech-lead acceptance: complete, internally consistent, traceably evidenced, suitable for future promotion; promotion into docs/design/ remains a separate gated activity — routing row 6) |
| 2 | CLI Mode B transport wiring (+ N1 §9 R1 scope slice) | PENDING-DECISION | RESOLVED BY DECISION — A3: "CLI Mode B transport wiring: DEFERRED to charter evaluation." (precondition source: conversation_history/HITL-3/Batch-N/SUCCESSOR_INPUTS.md §2 routing row 1) |
| 3 | Repo-wide legacy governance-field census | PENDING-DECISION | RESOLVED BY DECISION — A3: "Legacy governance-field census: DEFERRED to charter evaluation." (precondition source: conversation_history/HITL-3/Batch-N/SUCCESSOR_INPUTS.md §2 routing row 2; §4.6 item 21) |
| 4 | ADR-RX separation honoured | MET | MET — the pause "no ADR-RX-01 implementation" remains in force and unchanged by closure (conversation_history/HITL-3/Batch-N/SUCCESSOR_INPUTS.md §6 L142; Batch N DECOR.md L81); A3 re-confirmation verbatim: "ADR-RX-01 remains paused."; carried forward as a binding constraint |

Final disposition: 2 MET · 2 resolved-by-decision (deferred to charter evaluation). No non-MET state was silently converted to MET; both non-MET items were resolved by an explicit, separately captured A3 decision and remain deferred — they are NOT counted as MET.

## Standing Pauses Carried Forward

- "no ADR-RX-01 implementation" — CARRIED FORWARD; not lifted by A1 (A1 Exclusions: "ADR-RX-01 implementation"; A3: "ADR-RX-01 remains paused.") (source: conversation_history/HITL-3/Batch-M/session-log.md §39 L8564–8566; Batch N DECOR.md L81; SUCCESSOR_INPUTS.md §6 L142)

Lifted (not carried forward):

- "cluster activation NOT APPROVED" — LIFTED per A1, scope: Batch O only, the six enumerated objective areas, excluding ADR-RX-01 implementation. The lift expires with Batch O; post-closure cluster authority requires separate recorded authority (O-R4).

## Transition Confidence

Score: 40 (LOW)
Reason: Tier-2 documentary substitute consumed (+5); explicit predecessor closure + ratification evidence (+15 — closure-authority-record.md; ratification-record.md; session-log §8/§10); verbatim authority grants complete (+10 — A1, A2, A3); consistent lineage (+10 — A2 roadmap amendment ↔ SUCCESSOR_INPUTS destinations ↔ tranche map); startup state agrees with repository signals (+10 — startup-report/initial-decor regenerated 2026-10-08 record inter-tranche state; Batch-O record/results directories created this session). No Tier-1 charter (−10 — Batch N closed without leaving a successor charter; Tier 2 provenance per A2 direction). Net: 50 − 10 = 40. LOW (30–49): proceeding with warning — assumptions listed in .fugue/state/tranche-open-report.md. Decoupling rule: this score never extends the A1 lift beyond its enumerated scope (Batch O only; six objective areas), never lifts "no ADR-RX-01 implementation", and never authorises implementation ahead of charter evaluation.

## Reconciliation Status (Phase 8 append — append-only)

Reconciliation: 2026-10-12 — COMPLETE — EVIDENCE PREPARED (report: conversation_history/HITL-3/Batch-O/reconciliation-report.md §Reconciliation Verdict; session-log §O.18). Dispositions: 19 RECORDED / 2 PARTIAL-RECORDED / 0 UNRECORDED / 1 UNDECLARED (resolved by verbatim grant) / 2 DEFERRED. Routing: 16 rows, 0 UNKNOWN destinations. Open items: none. Confidence: 45 (LOW). Closure-criterion note for the closure decision: C1's unfencing half NOT EVIDENCED; C7 PARTIALLY EVIDENCED (O-R9 available and unexercised; fence intact). Closure/ratification remain unexercised tech-lead authority decisions — reconciliation never closes or ratifies. Standing pauses in force: "no ADR-RX-01 implementation"; A1 lift expires with Batch O (O-R4). Baseline Review Procedure remains due (O-R8).

## Ratification Status (append-only)

Ratification: 2026-10-12 — RATIFIED (record: conversation_history/HITL-3/Batch-O/ratification-record.md §Ratification Statement; chronology: session-log §O.19). All authorised work streams (O4, O1, O2, O5, O3, O6, O7, O8) accepted as executed; reconciliation findings, capability assessment, baseline review (now complete and accepted — supersedes the "remains due" note above), and V-2 resolution (D1) accepted as recorded. All Batch O programme records now protected — nominal protection; amendment only with explicit user approval (DECOR.md L139–141). Standing pauses in force: "no ADR-RX-01 implementation"; A1 lift expires with Batch O (O-R4); ChorusExecutor fence intact, O-R9 available and unexercised. Tranche remains ACTIVE pending closure — closure is the next tech-lead authority decision. Promotion application remains a separate authority review (conversation_history/governance/PROMOTION_APPLICATION_PACKAGE.md), unauthorised by this ratification.