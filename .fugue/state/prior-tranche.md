# Prior Tranche — HITL-3 Batch O

> Authoritative inter-tranche reference, created at fugue-tranche-closure v1.0 Phase 13 (state retirement, 2026-10-12). This file and `.fugue/state/tranche-map.md` are the only programme-continuity state in `.fugue/state/`; all tranche-local working-state artefacts were retired after their verbatim preservation.

## Tranche Identifier

HITL-3 Batch O (megatranche/branch: HITL-3; DECOR anchor DECOR-X.9.1 — HITL-3 Successor Tranche Activation)

## Tranche Name

Cluster Materialisation & Execution (formal name per O-R1; roadmap amendment per O-R2 — replaced the previous "Full-System Determinism & SHA Pinning" Batch O definition, whose disposition remains a separate-authority roadmap matter)

## Closure Date

2026-10-12 (opened 2026-10-08; ratified 2026-10-12; closed 2026-10-12)

## Closure Authority

figurativelycthulhu — Tech Lead. Verbatim decision: conversation_history/HITL-3/Batch-O/closure-authority-record.md §Closure Decision ("I authorise execution of fugue-tranche-closure for HITL-3 Batch O"; Batch O CLOSURE READY). Chronology: conversation_history/HITL-3/Batch-O/session-log.md §O.20.

## Closure Record Location

conversation_history/HITL-3/Batch-O/closure-record.md (historical interpretation, fifteen sections) · closure-authority-record.md (verbatim authority) · TRANCHE_CLOSURE_REPORT.md (Phase 14 verification) · ratification-record.md (RATIFIED 2026-10-12) · reconciliation-report.md (RECONCILIATION COMPLETE — EVIDENCE PREPARED). All Batch O programme records are protected post-ratification (DECOR.md L139–141); preserved working-state evidence: conversation_history/HITL-3/Batch-O/state/ (seven verbatim copies, created before any closure mutation).

## Successor-Input Location

conversation_history/HITL-3/Batch-O/SUCCESSOR_INPUTS.md (16 routing rows, 0 UNKNOWN destinations; 2 deferred items; 16 capability gaps; baseline-review state; pauses; consumption notes) · SUCCESSOR_TRANCHE_CHARTER.md (draft successor charter — Status: DRAFT, Authority: NOT APPROVED, successor identity TBD BY AUTHORITY; becomes consumable only if approved by a human authority). Consumption occurs through fugue-tranche-open at the next opening.

## Standing Pauses

1. **"no ADR-RX-01 implementation"** — in force (source: conversation_history/HITL-3/Batch-M/session-log.md §39 L8564–8566; Batch O DECOR.md L127; re-confirmed by the closure authority).
2. **Cluster execution/activation authority — expired with Batch O** (O-R4, DECOR.md L15): post-closure cluster execution/activation requires separate recorded authority.
3. **O-R9 unfencing authority — unexercised and Batch-O-bounded (expired with the tranche)**: the ChorusExecutor fence remains intact; a successor unfencing act requires its own recorded authority (reconciliation Routing row 1 basis).

No closure artefact lifts, narrows, or reclassifies any pause or authority boundary.

## Deferred Items

- CLI Mode B transport wiring (+ N1 §9 R1 slice) — destination unchanged: successor-tranche entry precondition / separate governance-ingress authority decision (reconciliation row 22; Routing row 9).
- Repo-wide legacy governance-field census — destination unchanged: successor-tranche governance census task (row 23; Routing row 10).
- Full routed remainder set: reconciliation-report.md §Routing Table rows 1–16 (headline: C1 unfencing act — natural first act under its own recorded authority; provider-backed cluster path; dissent-sourcing mandate; consensus/contract placement; docstring grant; posture forks ×3; CLI persistence/trace/verbose-debug; packaging `cognition*`; foundations promotion; roadmap divergence; Sutarti internals; xm8 re-freeze — owned by the authority holding that manifest).
- Promotion application (twelve approved baseline-review findings) — awaits its separate authority review of conversation_history/governance/PROMOTION_APPLICATION_PACKAGE.md; never applied by Batch O or its closure.

## Capability Summary

On the deterministic path (as accepted at ratification): **governed deterministic cluster cognition materialised and demonstrated end-to-end** — engine route and published `chorais cognition run --cluster` CLI operational; governance carriage and ceilings-before-fan-out operational (five-principle position binding); identity/determinism guarantees operational; consensus surface operational (six-key record; arbitration inert); coverage-before-activation corpus satisfied (252+2 cells, ledgered, 252/252 cross-check); validation practices executed and evidenced (fresh-live trio replay, live-skip both branches, 281/0 cumulative gate). Absent/not implemented (accepted limitations): provider-backed cluster execution; arbitration; the C1 unfencing act (fence intact); verbose/debug observability (UNKNOWN). Claim triage preserved: 10 reasonable / 6 premature / 5 false (BATCH_O_CAPABILITY_ASSESSMENT.md §10). Nothing promoted by closure.

## Final Disposition

**CLOSED** — successful tranche; the authorised objective ("Batch O exists to materialise and execute governed cluster cognition") achieved within the recorded authority boundaries; the outstanding limitations accepted by the authority as outcomes that do not invalidate or block closure. Future work, authority decisions, and capability gaps are carried forward exclusively through the recorded successor inputs and the DRAFT successor charter.