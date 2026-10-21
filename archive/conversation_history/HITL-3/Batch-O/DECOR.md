# Tranche DECOR — Batch O

Status: ACTIVE
Promoted from .fugue/state/tranche-decor.md, 2026-10-08 (authoritative programme record; working-state copy is a staging mirror).
DECOR anchor: DECOR-X.9.1 (HITL-3 Successor Tranche Activation) — activated 2026-10-08 by tech-lead authorisation (A2, verbatim in session-log.md §5)
Charter provenance: TIER-2

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| O-R1 | Formal name | Batch O is formally named Cluster Materialisation & Execution (A2, verbatim). |
| O-R2 | Roadmap amendment | Batch O replaces the previous "Full-System Determinism & SHA Pinning" Batch O definition (A2, verbatim; previous definition recorded at conversation_history/RC-Journey/HITL-3-to-RC-Alignment.md §3.4 L143–146; also §3.5, §8.2, §9.1). Disposition of the replaced scope is a roadmap matter requiring separate recorded authority; it is not Batch O work. |
| O-R3 | Scope | Scope comprises the six A1 objective areas — cluster implementation, cluster validation, cluster execution, cluster governance validation, multi-persona execution testing, cluster capability assessment — plus the adopted routed items from Batch N (SUCCESSOR_INPUTS §4 items 9–18 as work-unit recommendations O1–O8; §2 routing rows 1–2 deferred to charter evaluation per A3). Excluded: ADR-RX-01 implementation (A1 Exclusions; A3). |
| O-R4 | Activation-authority boundary | The A1 lift of "cluster activation NOT APPROVED" is bounded by its enumerated scope and applies to Batch O only. The lift expires with Batch O; post-closure cluster authority requires separate recorded authority. |
| O-R5 | Inherited constraints binding | The Batch N inherited constraints (governance, architectural, operational — Batch N DECOR.md L74–88) and the Batch N closure and ratification rulings bind Batch O, per A2 consumption. |
| O-R6 | Closure criteria | Batch O closure criteria are TBD at the first work session (charter evaluation), to be derived from the six A1 objective areas and the foundations record D5 (materialisation strategy, §6) / D6 (activation criteria, §7). Recorded default, amendable while the tranche is open — not verbatim-confirmed. |
| O-R7 | Documentation placement | Programme records: conversation_history/HITL-3/Batch-O/. Test results: tests/results/HITL-3/Batch-O/ (BRANCH_NAME/TRANCHE_ID convention). Fixtures: tests/fixtures/<purpose>/ where purpose names the work-unit focus. docs/architecture/, docs/design/, docs/adr/ are approval-gated: modifications require explicit tech-lead approval. (= N-R7, re-scoped to Batch O) |
| O-R8 | Methodology artefacts obligation | Per A2, Batch O shall generate: opening report (done — .fugue/state/tranche-open-report.md), DECOR (staged and promoted), work-unit recommendations (below), and methodology artefacts — using the Fugue lifecycle. The Batch N FM queue is NOT promoted; the post-reconciliation baseline review (SUCCESSOR_INPUTS §2 routing row 12) remains due and unchanged. |
| O-R9 | ChorusExecutor unfencing authority | Removal of the `ChorusExecutor` execution fence (`chorais/runtime/chorus_executor.py`; code `runtime.surface.unsupported`) is authorised when required by Batch O implementation — Batch O only, six A1 objective areas. Satisfies the separate-authority requirement of foundations §7 item G (D6-G; charter-evaluation risk R1). Alters no other standing authority boundary; ADR-RX-01 remains paused; no authority granted outside the recorded Batch O scope. |
| O-R10 | CR-11 gate ordering | Consensus activation precedes arbitration activation: Batch O shall implement and validate consensus capability before arbitration capability; activation of arbitration before consensus is not authorised. Satisfies the CR-11 requirement of foundations §7 item D (D6-D; charter-evaluation risk R3). |
| O-R11 | Execution commencement | The charter-evaluation outcome "READY WITH RECORDED RISKS" is accepted; Batch O execution commences with O4 (Cluster Entry Wiring) under the approved ordering O4 → O1 → O2 → O5 → O3, O6 as the execution-testing gate, O7 → O8 following — within the recorded authority boundaries, scope, non-goals, closure criteria, and standing pauses. ADR-RX-01 remains paused. |
| O-R12 | O5 commencement & O2 acceptance | O2 is accepted as complete (semantics record, validation evidence, test suite, session-log updates, and identity guarantees accepted as the authoritative O2 record); the recorded reference-scoping exclusion is accepted without amendment; no D-8 register modification is authorised; no capability promotion is implied. Batch O proceeds on the approved work-stream ordering; O5 (Cluster Governance Carriage) commences. Governing set: CHARTER_EVALUATION.md, O-R9, O-R10, O-R12. Consensus-before-arbitration remains binding; the ChorusExecutor fence remains unexercised unless explicitly required by later implementation. |

O-R9–O-R11 were recorded post-activation by the tech-lead Execution Authority Addendum 2026-10-08 (authority: figurativelycthulhu; verbatim in session-log.md §O.2); they are binding for Batch O. O-R12 was recorded post-activation by the tech-lead O5 Execution Continuation (authority: figurativelycthulhu; directive undated, received 2026-10-09; verbatim in session-log.md §O.6); it is binding for Batch O. O-R12 mapping provenance: the ruling ID is cited only by the directive's own governing list — no other record defines O-R12; this registry therefore reads O-R12 as the directive itself (O2 acceptance; reference-scoping exclusion accepted without amendment; D-8 register frozen; O5 commencement). If the tech lead intended a narrower O-R12, this verbatim record self-corrects and the registry is amended under recorded authority.

**O-R10 status note (recorded post-activation, 2026-10-09).** The tech-lead O6 Execution Continuation (received 2026-10-09; verbatim in session-log.md §O.10) records: "O-R10 is now considered evidenced and satisfied." The ordering gate — consensus implemented and validated before arbitration is introduced — is cleared by the accepted O3 record (session-log.md §O.9). Satisfaction of the ordering gate is not an activation authority: no directive to date authorises arbitration implementation or activation, and the same directive restricts O6 to "no arbitration work". Any future arbitration work requires its own explicit recorded authority.

**Batch O governance position (recorded post-activation, 2026-10-09).** The tech-lead O3 Execution Continuation (directive undated, received 2026-10-09; verbatim in session-log.md §O.8) accepted O5 as complete and recorded the following principles as the Batch O governance position — binding, with no ruling ID cited by the directive (none is minted; an ID may be assigned by the tech lead under recorded authority):

- envelope-borne governance takes precedence
- authored cluster governance is subordinate
- engine defaults remain the final fallback
- cluster admissibility ceilings are enforced before fan-out execution
- governance carriage does not expand rights outside the declared envelope

These ratify the O5 carriage precedence model as implemented (rights > spec > default; ceiling before fan-out; carriage translates declared rights only).

Standing rules:

| ID | Rule | Content |
|---|---|---|
| O-S1 | Full-suite discipline | The Fugue Governance Core never runs the full test suite; validation outputs go to tests/results/HITL-3/Batch-O/. (= N-S1, re-scoped) |
| O-S2 | Test modernisation | Tests may be modernised with stronger-or-equal expectations as language and runtime evolve. (= N-S2) |
| O-S3 | Impasse ordering | On implementation impasse: retrofit > rewrite > remove. (= N-S3) |
| O-S4 | No unsolicited commits | No git commits without explicit user direction. (= N-S4) |
| O-S5 | Real-wired tests | Real-wired tests preferred; tests/mvp/scena/_snapshot_hub_stub.py mixin is the precedent for stub usage. (= N-S5) |
| O-S6 | Conflict surfacing | Contradictions are surfaced, never silently resolved. (= N-S6) |
| O-S7 | Pause-and-ask | Pause and ask on uncertainty, including suspected specification staleness. (= N-S7) |
| O-S8 | No speculative implementation | No speculative implementation. (= N-S8) |

## Mandate and Scope

Batch O exists to materialise and execute governed cluster cognition (A2, verbatim basis).

The Batch N capability assessment determined: cluster readiness achieved; cluster execution unavailable; execution blockers known. Batch O is the tranche that turns the Batch N materialisation foundations (cluster-materialisation-foundations.md D1–D6) into a materialised, executed, and governance-validated cluster capability, under the A1 lift of the "cluster activation NOT APPROVED" pause — bounded to Batch O and its six enumerated objective areas.

Batch O shall consume from Batch N: SUCCESSOR_INPUTS.md, closure-record.md, and the capability assessment findings (A2). Per A2 it shall generate: opening report, DECOR, work-unit recommendations, and methodology artefacts — using the Fugue lifecycle.

A1 objective areas (the tranche's authorised scope):

- cluster implementation
- cluster validation
- cluster execution
- cluster governance validation
- multi-persona execution testing
- cluster capability assessment

### Non-Goals

- **ADR-RX-01 implementation** — excluded by A1; A3: "ADR-RX-01 remains paused."; the reactive-architecture stream remains separate.
- **Memory integration** — memory_outputs consumption, CR-17, DP-3 remain future work.
- **Retirement programmes** — CR-12, CR-13, CR-06 remain tech-lead retirement/consolidation streams.
- **Inherited posture decisions** — runtime-carriage, runtime-normalisation, and in-recovery posture forks remain post-closure tech-lead decisions (SUCCESSOR_INPUTS §2 rows 3–5); Batch O does not reopen them.
- **Foundations promotion into docs/design/** — remains gated (routing row 6; ratification performed no promotion — ratification-record.md L117–119).
- **Batch N methodology (FM) promotion** — gated on the post-reconciliation baseline review (routing row 12); the FM queue is not promoted into Batch O.
- **Large-scale architecture replacement** — no major runtime rewrites outside the A1-authorised cluster materialisation scope; no alternative cognition architecture; no re-certification of Batch N deliverables.
- **Roadmap scope replaced by the amendment** — the previous "Full-System Determinism & SHA Pinning" Batch O definition is superseded (O-R2); its disposition requires separate recorded authority.

## Work-Unit Recommendations (non-binding — for charter evaluation at the first work session)

Work-unit recommendations per A2 ("Generate … work-unit recommendations"). These are recommendations only; they authorise no implementation. The charter evaluation at the first work session confirms scope, ordering, and closure criteria (O-R6).

- **O1 — Cluster Executor Materialisation** (origin: SUCCESSOR_INPUTS §4.2 items 9, 10, 13 — cluster executor body + unfencing (foundations §2.1 L42; §7 L177), cluster fan-out execution (foundations §5.2 L148), arbiter evaluation path execution wiring (foundations §3.3 L102); foundations D1 architecture, D2 arbitration).
- **O2 — Cluster Actor Identity & Determinism** (origin: §4.2 item 11 — cluster-actor identity/determinism semantics; foundations §6 step 5 L160).
- **O3 — Consensus Surface** (origin: §4.2 item 12 — consensus surface over cognition outputs; foundations §4.3 L123).
- **O4 — Cluster Entry Wiring** (origin: §4.3 item 14 — non-persona actor resolution engine/runtime.py L350–355; CLI --cluster cognition_integration.py L26–30; bridge PersonaModel check).
- **O5 — Cluster Governance Carriage** (origin: §4.3 item 15 — governance carriage on a cluster execution path; foundations §7 L173 criterion C).
- **O6 — Coverage-before-activation Corpus** (origin: §4.4 item 16 — persona materialisation corpus; foundations §6 step 2 L157; §7 L176 criteria B/F; recorded destination: activation precondition).
- **O7 — Validation Practices** (origin: §4.4 items 17–18 — fresh-live full-pipeline replay of the consumer trio; live-skip branch validation).
- **O8 — Cluster Capability Assessment** (origin: A1 objective area — cluster capability assessment).

Notes:

- **CR-11 gate-ordering decision** (§4.1 item 6 — consensus vs arbitration activation order/interaction; foundations §7 L174): an in-tranche authority decision during execution, not an entry gate. **RESOLVED post-activation by O-R10 — consensus activation precedes arbitration activation; arbitration-before-consensus is not authorised.**
- The interaction between the A1 execution authorisation and the inherited coverage-before-activation constraint (foundations §7; Batch N governance constraints) is to be dispositioned at charter evaluation (pause-and-ask, O-S7). **Dispositioned by CHARTER_EVALUATION.md §8/§9: O6 is the recorded execution-testing gate; criterion C5.**

## Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| SUCCESSOR_INPUTS.md §4.2 (items 9, 10, 13; foundations §2.1/§5.2/§3.3) | Cluster executor body + unfencing; cluster fan-out execution; arbiter evaluation path wiring | O1 (recommendation) | Adopted — work-unit recommendation, subject to charter evaluation |
| SUCCESSOR_INPUTS.md §4.2 item 11 (foundations §6 step 5 L160) | Cluster-actor identity/determinism semantics | O2 (recommendation) | Adopted — work-unit recommendation, subject to charter evaluation |
| SUCCESSOR_INPUTS.md §4.2 item 12 (foundations §4.3 L123) | Consensus surface over cognition outputs | O3 (recommendation) | Adopted — work-unit recommendation, subject to charter evaluation |
| SUCCESSOR_INPUTS.md §4.3 item 14 (assessment §10 item 14) | Non-persona actor resolution (engine/runtime.py L350–355); CLI --cluster (cognition_integration.py L26–30); bridge PersonaModel check | O4 (recommendation) | Adopted — work-unit recommendation, subject to charter evaluation |
| SUCCESSOR_INPUTS.md §4.3 item 15 (foundations §7 L173 criterion C) | Governance carriage on a cluster execution path | O5 (recommendation) | Adopted — work-unit recommendation, subject to charter evaluation |
| SUCCESSOR_INPUTS.md §4.4 item 16 (foundations §6 step 2 L157; §7 L176 criteria B/F) | Coverage-before-activation persona materialisation corpus | O6 (recommendation) | Adopted — recommendation; recorded activation precondition |
| SUCCESSOR_INPUTS.md §4.4 items 17–18 | Fresh-live full-pipeline replay; live-skip branch validation | O7 (recommendation) | Adopted — work-unit recommendation, subject to charter evaluation |
| A1 objective areas (verbatim) | Cluster capability assessment | O8 (recommendation) | Adopted — A1 objective area |
| A2 "Generate" directive | Work-unit recommendations; methodology artefacts | Opening report; DECOR; charter evaluation | Obligation recorded (O-R8) |
| SUCCESSOR_INPUTS.md §2 routing row 1 | CLI Mode B transport wiring (+ N1 §9 R1 scope slice) | Charter evaluation | Deferred by A3: "CLI Mode B transport wiring: DEFERRED to charter evaluation." |
| SUCCESSOR_INPUTS.md §2 routing row 2 | Repo-wide legacy governance-field census | Charter evaluation | Deferred by A3: "Legacy governance-field census: DEFERRED to charter evaluation." |
| SUCCESSOR_INPUTS.md §4.1 item 1 (N-R3; Batch N DECOR.md L82) | Cluster cognition activation | Batch O (A1 lift) | Resolved for Batch O by A1 (Batch O only; six objective areas); remains open for successor tranches (O-R4) |
| SUCCESSOR_INPUTS.md §4.1 item 6 (foundations §7 L174) | CR-11 gate-ordering decision | In-tranche authority decision during execution | Carried into Batch O; not an entry gate |
| SUCCESSOR_INPUTS.md §2 rows 3–5, 6, 7, 8, 9, 12, 13; §3; §4.5–§4.6; §5 | Posture forks; foundations promotion; skeleton-docstring drift; exact-shape metadata residual; session-log header staleness; FM queue; Batch M deferrals; deferred/unknown items | Unchanged (as recorded in SUCCESSOR_INPUTS) | Not routed into Batch O — cited, not re-routed |

## Inherited Constraints and Standing Pauses

Inherited constraints (binding, per O-R5 — from Batch N DECOR.md L74–88):

- Governance: Activation Default OFF; coverage before activation; traceability-first operation; governance metadata preservation; R-C5 traceability requirements.
- Architectural: ADR-RX separation remains mandatory; reactive architecture work must not block Batch O; event/signal substrate remains outside scope.
- Operational: pause-and-ask remains mandatory on uncertainty; specification drift must be surfaced; no silent contradictions; no speculative implementation.

Standing pauses:

- "no ADR-RX-01 implementation" — CARRIED FORWARD; not lifted by A1 (source: conversation_history/HITL-3/Batch-M/session-log.md §39 L8564–8566; Batch N DECOR.md L81; SUCCESSOR_INPUTS §6 L142; A3: "ADR-RX-01 remains paused.").
- "cluster activation NOT APPROVED" — LIFTED per A1 for Batch O only (six enumerated objective areas; excludes ADR-RX-01 implementation). Expires with Batch O (O-R4).

Inherited boundary:

- R-D6-0 / DP-D7-2 behavioural-effect boundary — inherited from Batch M via Batch N routed items; underlies the unchanged posture-fork destinations (SUCCESSOR_INPUTS §2 rows 3–5).

## Exit Expectations

- Batch O closes when the closure criteria (O-R6, to be set at the first work session charter evaluation, derived from the six A1 objective areas and foundations D5/D6) are met.
- Closure evidence: reconciliation of declared work against recorded programme outputs, with every DECOR item and work item dispositioned (RECORDED / PARTIAL-RECORDED / UNRECORDED / UNDECLARED / DEFERRED); deferred items routed only to destinations evidenced by recorded rulings or user statement.
- Test results recorded under tests/results/HITL-3/Batch-O/; fixtures under tests/fixtures/<purpose>/ (O-R7).
- Closure and ratification are tech-lead authority decisions, recorded verbatim in programme records; Fugue skills never close or ratify.
- On ratification, all Batch O programme records become protected (nominal protection; amendment only with explicit user approval).
- Standing pauses in force at exit unless lifted by recorded authority: "no ADR-RX-01 implementation". The A1 cluster-authorisation lift expires with Batch O — post-closure cluster execution/activation requires separate recorded authority (O-R4).
- The Batch N post-reconciliation baseline review (routing row 12) remains due and unchanged.