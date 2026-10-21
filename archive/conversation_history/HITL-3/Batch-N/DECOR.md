# Tranche DECOR — Batch N

Status: ACTIVE
DECOR anchor: DECOR-X.9.1 (HITL-3 Successor Tranche Activation) — activated 2026-10-06 by tech-lead authorisation (A2, verbatim in session-log.md §5)
Charter provenance: TIER-2
Promoted from .fugue/state/tranche-decor.md, 2026-10-06 (authoritative programme record; working-state copy is a staging mirror)

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| N-R1 | Formal name | Batch N is formally named Production Cognition Materialisation. |
| N-R2 | Scope | Scope comprises charter work units N1–N7 plus routed items — included: production transport wiring, governance ingress writer, structured consumption adoption, handoff contract implementation, cluster cognition stream preparation; excluded: ADR-RX implementation, reactive architecture stream, memory-output integration, renderer retirement, stub consolidation, client-family consolidation, major architectural rewrites. |
| N-R3 | Cluster activation boundary | Cluster activation is NOT APPROVED (A3). N7 covers preparation and materialisation planning only; the A1 lift of "no cluster cognition work" explicitly excludes activation. Any activation work requires separate authority. |
| N-R4 | Standing-pause lifts and carry-forward | Lifted: "no Batch N" (unconditional); "no handoff-contract implementation" (Batch N N6 scope only); "no cluster cognition work" (Batch N N7 preparation and materialisation work only; activation excluded). Carried forward: "no ADR-RX-01 implementation". |
| N-R5 | Inherited constraints binding | The charter inherited constraints (governance, architectural, operational) and the Batch M closure and certification rulings bind Batch N, per the A2 authorisation. |
| N-R6 | Closure criteria | Batch N closure criteria are the charter Success Criteria (production materialisation; governance materialisation; consumption materialisation; contract materialisation; cluster readiness). |
| N-R7 | Documentation placement | Programme records: conversation_history/HITL-3/Batch-N/. Test results: tests/results/HITL-3/Batch-N/ (BRANCH_NAME/TRANCHE_ID convention). Chord fixtures: tests/fixtures/<purpose>/ where purpose names the work-unit focus (e.g. persona, scena, execution, concurrency). docs/architecture/, docs/design/, docs/adr/ are approval-gated: modifications require explicit tech-lead approval. |

## Mandate and Scope

Batch N exists to materialise the Batch M certified cognition runtime into a governed production capability.

Batch M successfully demonstrated and certified the single-persona cognition runtime. Batch N is responsible for moving the certified capability into production-oriented operation while preserving governance discipline, traceability guarantees, certification assumptions, and coverage-before-activation principles established by Batch M.

Batch N shall complete the remaining production-integrated cognition work deferred from Batch M and establish the foundations required for future distributed cognition capabilities.

Strategic objective: "Can the certified cognition runtime operate as a governed production capability?" — while preserving: Determinism, Traceability, Governance Control, Output Conformance, Structured Consumption.

Work units:

- **N1 — Production Transport Materialisation** (origin: Batch M deferred item CR-07 / O-1). Deliver: production provider transport integration; bridge cognition execution into real provider paths; validate governance consistency across production transport.
- **N2 — Governance Metadata Materialisation** (origin: R5 / CR-08). Deliver: production governance ingress writer; governance metadata propagation; governance context persistence; governance trace continuity.
- **N3 — Structured Consumption Adoption** (origin: F-2 empirical base). Deliver: structured extraction; structured consumption pipeline; consumer-facing consumption contracts; consumption validation.
- **N4 — Output Conformance**. Deliver: output normalisation; contract conformance; governance metadata conformance; structured-response guarantees; malformed-response handling; conformance testing. Success question: "Can production cognition outputs be trusted and consumed predictably?"
- **N5 — Parsing Robustness**. Deliver: parser resilience; recovery behaviour; conformance validation; edge-condition handling; consumer robustness; failure-mode governance. Success question: "Can downstream consumers safely consume production cognition output?"
- **N6 — Handoff Contract Completion** (origin: F-3; design validated in Batch M; authorised per A1 lift scoped to N6 and A3 "APPROVED within Batch N scope"). Deliver: implementation of the validated handoff contract; verification against Batch M design outputs; consumer-producer contract validation.
- **N7 — Cluster Materialisation Foundations** (origin: CR-05, CR-11, O7). Deliver: cluster execution architecture; arbitration preparation; consensus preparation; persona-distribution preparation; materialisation strategy; activation criteria. Purpose: prepare cluster cognition — not automatically activate cluster cognition. Any activation work requires separate authority.

Success criteria (closure criteria per N-R6):

- **Production materialisation** — the cognition runtime operates across production transport paths.
- **Governance materialisation** — governance ingress functionality is operational; governance metadata survives end-to-end processing; traceability remains intact.
- **Consumption materialisation** — structured consumption is operational; output conformance is demonstrably reliable; parsing robustness is verified.
- **Contract materialisation** — all authorised contract work is implemented and verified.
- **Cluster readiness** — cluster cognition foundations are defined; activation criteria are documented; any cluster activation remains explicitly authorised.

### Non-Goals

- **Reactive architecture** — ADR-RX, hooks, signals, events, triggers, actions remain separate streams.
- **Memory integration** — memory_outputs consumption, CR-17, DP-3 deferred to future work.
- **Retirement programmes** — CR-12, CR-13, CR-06 remain tech-lead retirement/consolidation streams.
- **Large-scale architecture replacement** — no major runtime rewrites; no alternative cognition architecture; no re-certification of Batch M deliverables.

## Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| docs/design/cognition/m5s4f-decor-reconciliation.md §9 L172 | Production transport wiring (CR-07 / O-1) | N1 | Adopted |
| docs/design/cognition/m5s4f-decor-reconciliation.md §9 L173 | Governance ingress writer (R5 / CR-08) | N2 | Adopted |
| docs/design/cognition/m5s4f-decor-reconciliation.md §9 L174 | Structured consumption adoption (F-2) | N3 | Adopted |
| docs/design/cognition/m5s4f-decor-reconciliation.md §9 L170–180; pause source: conversation_history/HITL-3/Batch-M/session-log.md §37 L8414–8416 | Handoff contract implementation (F-3) | N6 | Adopted (A1 lift N6-only + A3 "APPROVED within Batch N scope") |
| docs/design/cognition/m5s4f-decor-reconciliation.md §9 L170–180 (CR-05 / CR-11 / O7) | Cluster cognition stream preparation (arbitration, consensus, persona distribution) | N7 | Adopted — preparation and materialisation planning only; activation NOT APPROVED (N-R3) |
| docs/design/cognition/m5s4f-decor-reconciliation.md §9 L170–180 | Reactive architecture (ADR-RX stream) | — separate stream | Rejected for Batch N ("no ADR-RX-01 implementation" carried forward) |
| docs/design/cognition/m5s4f-decor-reconciliation.md §9 L170–180 | Memory-output integration (memory_outputs, CR-17, DP-3) | — future work | Deferred |
| docs/design/cognition/m5s4f-decor-reconciliation.md §9 L170–180 | Renderer retirement; stub consolidation; client-family consolidation (CR-12 / CR-13 / CR-06 streams) | — tech-lead streams | Deferred |
| docs/design/cognition/m5s4f-decor-reconciliation.md §9 L170–180 | Major architectural rewrites | — | Rejected for Batch N (non-goal) |
| Charter (2026-10-06) — no predecessor routing | N4 Output Conformance | N4 | Adopted (charter addition) |
| Charter (2026-10-06) — no predecessor routing | N5 Parsing Robustness | N5 | Adopted (charter addition) |

## Inherited Constraints and Standing Pauses

Inherited constraints (binding, per N-R5):

- Governance: Activation Default OFF; coverage before activation; traceability-first operation; governance metadata preservation; R-C5 traceability requirements.
- Architectural: ADR-RX separation remains mandatory; reactive architecture work must not block Batch N; event/signal substrate remains outside scope.
- Operational: pause-and-ask remains mandatory on uncertainty; specification drift must be surfaced; no silent contradictions; no speculative implementation.

Standing pauses:

- "no ADR-RX-01 implementation" — CARRIED FORWARD per A1 (source: conversation_history/HITL-3/Batch-M/session-log.md §39 L8564–8566).
- Cluster cognition activation — NOT APPROVED; remains a future authority decision (A3; N-R3).

Inherited boundary:

- R-D6-0 / DP-D7-2 behavioural-effect boundary — inherited from Batch M via routed items (docs/design/cognition/m5s4f-decor-reconciliation.md §9 L170–180).

## Exit Expectations

- Batch N closes when the charter Success Criteria (N-R6) are met: production materialisation; governance materialisation; consumption materialisation; contract materialisation; cluster readiness (foundations defined, activation criteria documented, activation remains explicitly authorised).
- Closure evidence: reconciliation of declared work (N1–N7) against recorded programme outputs, with every DECOR item and work item dispositioned (RECORDED / PARTIAL-RECORDED / UNRECORDED / UNDECLARED / DEFERRED); deferred items routed only to destinations evidenced by recorded rulings or user statement.
- Test results recorded under tests/results/HITL-3/Batch-N/; chord fixtures under tests/fixtures/<purpose>/ (N-R7).
- Closure and ratification are tech-lead authority decisions, recorded verbatim in programme records; Fugue skills never close or ratify.
- On ratification, all Batch N programme records become protected (nominal protection; amendment only with explicit user approval).
- Standing pauses in force at exit unless lifted by recorded authority: "no ADR-RX-01 implementation"; cluster activation NOT APPROVED.