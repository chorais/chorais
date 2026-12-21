# Walkthrough Matrix — Documentation Designator Catalogue (DOC-WT)

**Purpose.** Catalogue of guided, multi-stage walkthrough designators combining several Chord/Chorais capabilities into complete working compositions. Each designator is a structured planning record — NOT generated documentation. This file is a catalogue and generation instruction source only.

**Not generated content.** No walkthrough in this matrix has been written. A future `docs-examples` skill (NOT YET IMPLEMENTED — its implementation is NOT commissioned by this addendum) will consume these records to produce the actual walkthroughs.

**Parent authority.**
- Parent commission: `AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01`
- Addendum: `DOC-MATRIX-01` (Additive Documentation Designator Matrices and Future Documentation-Skill Consumption), recorded 2026-12-14
- Owning future concern: `ECOS-J-DEVELOPER-DOCUMENTATION-01` (future commissioning destination ECOS-J, Plugin Formalisation; NOT YET OPENED)
- Executor: Zed · Date of record: 2026-12-14

**Additive recording rule (addendum §6).** Future workstreams, tranches and programmes SHALL add or update designators here as capabilities are accepted. Identifiers are stable after assignment: never renumbered, never removed, never silently replaced. Corrections must be attributable. Deferred requirements are preserved, not dropped.

**Identifier verification (addendum §3).** The repository (`docs/` and `.fugue/`) was searched for `DOC-EX` / `DOC-WT` / `DOC-TUT` before adoption. No pre-existing assigned identifiers were found — the only occurrences were the addendum's own proposed-convention text. No collision; conventions adopted as proposed.

**Field contract (addendum §4).** Every designator below carries all mandatory fields. Unknown values are explicitly marked `UNRECORDED` — never fabricated.

**Readiness policy (addendum §5).** Realisation-appropriate readiness applies:
- R5 capabilities (WS-1 Execution Foundations; System Probe is the only R5 end-user surface) may support complete operational walkthroughs without limitation.
- R4 capabilities (WS3-A, WS3-B) support conceptual/labelled content; generated walkthroughs must be clearly labelled runtime-realised, not complete end-user walkthroughs.
- `UNRECORDED` realisation (WS-4, CLOSED/ACCEPTED with test evidence) is treated as ≤R4: conceptual/labelled content only.
- EVIDENCE-PENDING placeholders (not realised / not authorised) must never be presented as end-user walkthroughs until R5.

**Evidence chain (addendum §11).** Designator → Capability → Authority acceptance → Chord fixture → Runtime test → Documentation output. Where a link is unavailable, the designator identifies the missing dependency (marked `UNRECORDED`).

**Walkthrough structure requirements (addendum §8.2).** Every walkthrough designator specifies problem scenario, initial state, desired final state, required examples, ordered implementation stages, intermediate verification points, final execution evidence, troubleshooting scenarios and suggested extensions. Acceptance: a generated walkthrough must be reproducible from its stated prerequisites.

**WS5-B parallel-persona update (2026-12-16).** The WS5-B parallel-persona phase (AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01 and successors, through the P4 authored end-to-end commission) realised Chord-authored parallel persona participation — Level-I persona-row carriage, Level-S deferred persona-participant execution through the existing WS-4 coordinator and WS5-A persona pathway, flush-locus join-result recording through the existing WS3-B contract, and field-level participant-result references of the form `${joins.J.participants.<Name>.output}`. Runtime evidence: the `tests/fixtures/persona/ws5b_parallel_*.chord` fixture family and the WS5-B acceptance modules (`tests/unit/test_ws4_runtime_loop_parallel.py` WS5-B classes; `tests/unit/test_ws5b_p4_e2e.py`). WS5-B closure remains AUTHORITY-RESERVED. The "Level-S parallel persona execution is NOT authorised (WS5-B unopened)" learning-objective statement in DOC-WT-011 is superseded upon WS5-B acceptance and is to be updated additively at that acceptance. **DOC-WT-006 remains the EVIDENCE-PENDING multi-persona placeholder, unchanged by this note, with additive realisation at WS-5 acceptance only.** No new walkthrough designator is created by this note; no walkthrough generation is authorised.

**WS6-D language-evolution and collective-decision update (2026-12-18).** The WS6-D phase (AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01 through the expanded language-scope design commission and its ordinal-index and numeric-literals addenda, with implementation authorised by AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02) added DOC-WT-012 (acting on collective outcomes with `let`, typed expressions and `if`/`else`) and DOC-WT-013 (authoring governed collective decisions under the three-mode institutional contract). Realisation status is **parse-level only**: the D2-L1 milestone has NOT yet passed its Authority checkpoint; the runtime contracts for the new constructs are delivered by later D2 milestones (L2 predicate filtering, L3 expressions/`let`, L4 conditionals, L5 indexing) under COMMISSION-02 §6.3 fail-closed staged implementation, and collective-decision behavioural dispatch is deferred to D4b behind the `runtime.stage.collective_decision_not_active` interim gate. Both walkthrough designators are therefore EVIDENCE-PENDING with additive realisation at their respective D2/D4b milestone acceptances; the D2-L4 F-C01..F-C32 fixture package (COMMISSION-02 §10) will supply the runtime evidence for DOC-WT-012. Deferred constructs (`define`, `for each`, `on error`, computed indexing, general arithmetic) are scheduled to WS-LE (WS6D-WSLE-SCHEDULING-NOTE-01) and must not be presented as authorable. No walkthrough generation is authorised.

**WS-LE language-evolution reconciliation update (2026-12-21).** This matrix was reconciled against accepted WS-LE capability under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01 (recorded verbatim at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01.md`; reconciliation report `WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-REPORT-01.md`). **Historical attribution:** the last substantive capability update to this matrix was commit `6489fb99` (WS6-D D2-L1, 2026-12-18) — identical for all three sibling matrices; the preceding `1919440b` edit (2026-12-17) was note-only and added no designators. The reconciliation window is `6489fb99` → HEAD `f006f22b`. **Intervening accepted work inventoried:** WS6-D D2-L2..L5 and D3..D7 with WS6-D/WS-6 formal closure (`2d243862`, 2026-12-19); WS-7 D0..M7 (canonical governance/evidence, error taxonomy, error propagation/journal integrity, MVP-PROD audit, PB-2/FM-M9, MVP-R1 CLI recorded-replay remediation, MVP-R2 correction of ten existing example documents — content repair only, matrix rows not updated — and final closure `defcf06c`); RC-WS5A Option C provider-identity binding (`deb80d8d`); WS-LE LE-M0..M3 (pre-M1 preservation anchor `46c7172a`; LE-M1 computed indexing; LE-M2 immutable `define`; LE-M3 bounded `for each` plus persona-scoped `with`, `98595d68`/`f006f22b`). **Additive supersession:** the "runtime D2-L3/L4 pending" and "D4b dispatch pending" realisation statements in DOC-WT-012/013 (and their index cells) are superseded — D2-L3/L4/L5 were accepted and D4b retired the interim `runtime.stage.collective_decision_not_active` gate with three-mode dispatch live; WS6-D is formally closed. Original rows and cells preserved verbatim per the additive recording rule. **New family added:** DOC-WT-014–019, mapping the reconciliation commission's WALK-01..06 candidate journeys (typed collection processing; immutable publication; bounded collection iteration; persona-scoped fan-out; governance and failure handling; recorded evidence and replay), all EVIDENCE-PENDING: **no walkthrough generation is authorised (§9/D-9); these matrices are planning instruments, not implementation evidence (§10).** Deferred WS-LE constructs (`on error` Model A′ — LE-M4, final integration — LE-M5) and permanent exclusions (mutable variables, unbounded loops) remain NOT IMPLEMENTED.

---

## Designator index

| ID | Title | Realisation | Generation status |
|---|---|---|---|
| DOC-WT-001 | Building a governed System Probe composition | R5 | READY-FOR-GENERATION |
| DOC-WT-002 | Parallel system checks with QUORUM | UNRECORDED (≤R4) | READY-FOR-GENERATION |
| DOC-WT-003 | Passing tool outputs between stages | R4 | READY-FOR-GENERATION |
| DOC-WT-004 | Collecting and selecting parallel results | R4 | READY-FOR-GENERATION |
| DOC-WT-005 | Building a memory-backed workflow | R4 | READY-FOR-GENERATION |
| DOC-WT-006 | Building a multi-persona assessment (FUTURE PLACEHOLDER) | NOT REALISED | EVIDENCE-PENDING |
| DOC-WT-007 | Transforming resolved values across a composition | R4 | READY-FOR-GENERATION |
| DOC-WT-008 | Publishing declared composition outputs | R4 | READY-FOR-GENERATION |
| DOC-WT-009 | Building a memory persistence workflow | R4 | READY-FOR-GENERATION |
| DOC-WT-010 | Integrated memory-output journey across executions | R4 | READY-FOR-GENERATION |
| DOC-WT-011 | Single-persona execution journey | R4 | READY-FOR-GENERATION |
| DOC-WT-012 | Acting on collective outcomes: `let`, expressions and `if`/`else` | Grammar-realised (D2-L1); runtime D2-L3/L4 pending | EVIDENCE-PENDING |
| DOC-WT-013 | Authoring governed collective decisions (three-mode institutional contract) | Validated (D1); dispatch D4b pending | EVIDENCE-PENDING |
| DOC-WT-014 | Typed collection processing journey | Runtime-realised (LE-M1/LE-M3); documentation not generated | EVIDENCE-PENDING |
| DOC-WT-015 | Immutable publication journey | Runtime-realised (LE-M2); documentation not generated | EVIDENCE-PENDING |
| DOC-WT-016 | Bounded collection iteration journey | Runtime-realised (LE-M3); documentation not generated | EVIDENCE-PENDING |
| DOC-WT-017 | Persona-scoped fan-out journey | Runtime-realised (LE-M3); documentation not generated | EVIDENCE-PENDING |
| DOC-WT-018 | Governance and failure handling journey | Runtime-realised (WS-7/WS-LE); documentation not generated | EVIDENCE-PENDING |
| DOC-WT-019 | Recorded evidence and replay journey | Runtime-realised (WS-7 MVP-R1/LE-M2/LE-M3); documentation not generated | EVIDENCE-PENDING |

---

### DOC-WT-001 — Building a governed System Probe composition
- **ID:** DOC-WT-001
- **Title:** Building a governed System Probe composition
- **Type:** Walkthrough
- **Scenario:** Incrementally build a composition that invokes the canonical System Probe under governance: registry setup, probe invocation, permission gating, refusal observation, then permitted invocation.
- **Audience:** Developers new to Chorais seeking an end-to-end first composition.
- **Learning objective:** Build, govern, execute and inspect a complete System Probe composition; understand refusal as correct governed behaviour.
- **Capabilities:** Basic Chord composition; canonical plugin execution; System Probe (four operations); provider identity and arguments; governance refusal (permission-gated tool invocation, refusal diagnostics); provenance and replay.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-1 Execution Foundations.
- **Realisation:** R5 END-USER-REALISED (WS-1 CLOSED/ACCEPTED; System Probe is the only R5 end-user surface; recorded qualifications RC-I11-1 plugin identity collision, RC-P4-1 registry precedence).
- **Dependencies:** Installed Chorais CLI; registry configuration; System Probe plugin.
- **Required examples:** DOC-EX-001, DOC-EX-002, DOC-EX-003, DOC-EX-004, DOC-EX-006, DOC-EX-007.
- **Fixture references:** `tests/fixtures/scena/registry.chord`, `tests/fixtures/scena/safety.chord`, `tests/fixtures/scena/allow_deny.chord`, `tests/fixtures/scena/full.chord`, `tests/fixtures/scena/invalid/` (negative parser fixtures).
- **Runtime evidence:** WS-1 execution tests; `tests/unit/test_ws1_semantic_fidelity_x1a.py`; `chord-sanity-all` (118/118, 2026-12-14).
- **Ordered implementation stages:** (1) minimal composition; (2) registry configuration; (3) probe invocation; (4) governance/permission configuration; (5) refusal path observation; (6) permitted invocation; (7) provenance inspection and replay.
- **Intermediate verification points:** parse success at each stage; probe result observed after stage 3; refusal diagnostics observed after stage 5; provenance record available after stage 7.
- **Initial state:** No composition; empty working directory.
- **Desired final state:** Governed System Probe composition executing with provenance and replay demonstrated.
- **Final execution evidence:** Successful run of the built composition; `chord-sanity-all` green.
- **Troubleshooting scenarios:** Unregistered plugin identity (RC-P4-1/RC-I11-1 diagnostics); permission refusal misconfiguration; invalid composition structure (loud parse diagnostics).
- **Suggested extensions:** Parallel probe checks (see DOC-WT-002); stage chaining (see DOC-WT-003).
- **Expected outcome:** Reader independently builds and executes the governed composition.
- **Negative cases:** Governance refusal path (DOC-EX-006); invalid composition diagnostics (DOC-EX-007).
- **Generation status:** READY-FOR-GENERATION (complete end-user walkthrough permitted — R5).
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-governed-system-probe.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01 (future commissioning body; not yet opened).
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS1 closure dispositions.

### DOC-WT-002 — Parallel system checks with QUORUM
- **ID:** DOC-WT-002
- **Title:** Parallel system checks with QUORUM
- **Type:** Walkthrough
- **Scenario:** Build a composition running multiple system checks in parallel under a QUORUM threshold, consuming join results.
- **Audience:** Developers building resilient multi-check compositions.
- **Learning objective:** Combine parallel execution, QUORUM semantics and join-result consumption in a realistic system-checking composition.
- **Capabilities:** Sequential vs parallel execution; QUORUM; timeouts; participant attribution; `joins.` root; QUORUM-selected results (WS3-B); System Probe invocation.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-4 + WS3-B (WS-1 surface).
- **Realisation:** WS-4 realisation level UNRECORDED (WS-4 CLOSED/ACCEPTED with runtime test evidence; explicit R-level not stated in the verified capability facts); WS3-B components R4 RUNTIME-REALISED. Treat whole walkthrough as ≤R4 conceptual/labelled content — NOT a complete end-user walkthrough without limitation.
- **Dependencies:** DOC-WT-001; installed CLI.
- **Required examples:** DOC-EX-002, DOC-EX-017, DOC-EX-021, DOC-EX-024, DOC-EX-026, DOC-EX-028.
- **Fixture references:** UNRECORDED for pure WS-4 capability fixtures (no dedicated join-result fixtures existed before WS3-B — dependency identified per addendum §11); `tests/fixtures/runtime/ws3b/fb02_quorum_selected_results.chord` (QUORUM-selected consumption, WS3-B origin).
- **Runtime evidence:** WS-4 parallel/concurrency test families (`tests/unit/test_ws4_*.py`); `tests/unit/test_ws3b_join_result_binding.py` C8B-01..C8B-12; `chord-sanity-all`.
- **Ordered implementation stages:** (1) single sequential check; (2) parallelise checks; (3) apply QUORUM; (4) add timeout bounds; (5) consume selected join results; (6) observe below-quorum failure.
- **Intermediate verification points:** parallelism observable after stage 2; quorum gating observable after stage 3; join results addressable after stage 5.
- **Initial state:** A working sequential check composition (from DOC-WT-001).
- **Desired final state:** Parallel QUORUM-gated check suite consuming join results.
- **Final execution evidence:** Successful run of the quorum suite; WS-4 and WS3-B test families green.
- **Troubleshooting scenarios:** Below-quorum failure; timeout expiry excluding late participants; empty-scope refusal during construction.
- **Suggested extensions:** Aggregate strategy shaping (DOC-EX-023); participant-qualified result drill-down (DOC-EX-029).
- **Expected outcome:** Reader builds a quorum-gated parallel check suite and explains its failure behaviour.
- **Negative cases:** Below-quorum scope failure; empty-scope refusal (DOC-EX-025); late/failed participant exclusion (DOC-EX-031).
- **Generation status:** READY-FOR-GENERATION (conceptual/labelled content only; WS-4 fixture derivation required — dependency identified).
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-parallel-quorum-checks.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-* dispositions (incl. WS4-STRATEGY-SEMANTICS-DETERMINATION-01); AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01.

### DOC-WT-003 — Passing tool outputs between stages
- **ID:** DOC-WT-003
- **Title:** Passing tool outputs between stages
- **Type:** Walkthrough
- **Scenario:** Build a multi-stage composition where a tool stage's output feeds downstream stages through the `stages.` root.
- **Audience:** Developers building data-flow compositions.
- **Learning objective:** Master stage-output consumption and chained execution for tool outputs.
- **Capabilities:** Stage-output consumption (`stages.` root); chained execution; qualified references; tool stages.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-A.
- **Realisation:** R4 RUNTIME-REALISED (WS3-A accepted and complete; C-8a CLOSED). Labelled content — not a complete end-user walkthrough.
- **Dependencies:** DOC-WT-001.
- **Required examples:** DOC-EX-002, DOC-EX-008, DOC-EX-010, DOC-EX-011.
- **Fixture references:** `tests/fixtures/runtime/ws3a/fa02_stage_output_reference.chord`, `tests/fixtures/runtime/ws3a/fa04_chained_execution.chord`, `tests/fixtures/runtime/ws3a/fa03_probe_authored_input.chord`.
- **Runtime evidence:** `tests/unit/test_ws3a_binding_realisation.py` conformance C8A-01..C8A-10; System Probe SP-A1..SP-A4 (`tests/unit/test_ws3a_system_probe_sp_a.py`, independent subprocess); `chord-sanity-all`.
- **Ordered implementation stages:** (1) single tool stage; (2) second stage consuming the first's output; (3) extend the chain; (4) introduce composition inputs; (5) break a reference and observe loud failure.
- **Intermediate verification points:** stage output observable after stage 1; downstream consumption after stage 2; pre-execution refusal diagnostics after stage 5.
- **Initial state:** Single-stage probe composition.
- **Desired final state:** Three-stage chained composition with forward data flow.
- **Final execution evidence:** Successful chained run; C8A conformance green.
- **Troubleshooting scenarios:** Missing-reference diagnostics; referencing wrong stage identity; literal/reference confusion.
- **Suggested extensions:** Typed references (DOC-EX-012); join-to-tool hand-off (DOC-EX-030, see DOC-WT-004).
- **Expected outcome:** Reader builds and reasons about stage-to-stage data flow.
- **Negative cases:** Missing-reference loud failure (DOC-EX-016).
- **Generation status:** READY-FOR-GENERATION (conceptual/labelled content only).
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-stage-output-flow.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01; acceptance AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01.

### DOC-WT-004 — Collecting and selecting parallel results
- **ID:** DOC-WT-004
- **Title:** Collecting and selecting parallel results
- **Type:** Walkthrough
- **Scenario:** Build a parallel scope, then collect its results: participant-qualified access, selected sets, winner, and a join-to-tool hand-off.
- **Audience:** Developers consuming parallel results in pipelines.
- **Learning objective:** Master the full `joins.` consumption surface: participants, selected, winner, and downstream hand-off.
- **Capabilities:** Parallel strategies (ANY, QUORUM); `joins.` root; participant-qualified results; join-selected results and winner; join-to-tool hand-off; eligibility/exclusion from authoritative join_evidence; authored stage identity mapping.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-B (+ WS-4 execution basis).
- **Realisation:** R4 RUNTIME-REALISED (WS3-B accepted and complete; C-8b CLOSED). Labelled content — not a complete end-user walkthrough.
- **Dependencies:** DOC-WT-002; DOC-WT-003.
- **Required examples:** DOC-EX-020, DOC-EX-021, DOC-EX-027, DOC-EX-028, DOC-EX-029, DOC-EX-030, DOC-EX-031, DOC-EX-032.
- **Fixture references:** `tests/fixtures/runtime/ws3b/fb01_any_winner_reference.chord`, `tests/fixtures/runtime/ws3b/fb02_quorum_selected_results.chord`, `tests/fixtures/runtime/ws3b/fb03_participant_qualified_reference.chord`, `tests/fixtures/runtime/ws3b/fb04_join_to_tool_handoff.chord`, `tests/fixtures/runtime/plugins/system_probe_reference.chord`.
- **Runtime evidence:** `tests/unit/test_ws3b_join_result_binding.py` conformance C8B-01..C8B-12; negative-path NB-01..NB-10; System Probe SP-B1..SP-B5 (`tests/unit/test_ws3b_system_probe_sp_b.py`); `chord-sanity-all`.
- **Ordered implementation stages:** (1) parallel scope from DOC-WT-002; (2) consume selected results; (3) consume winner (ANY); (4) consume participant-qualified results; (5) hand join result to a downstream tool stage; (6) induce participant failure and observe exclusion.
- **Intermediate verification points:** selected set addressable after stage 2; winner observable after stage 3; per-participant results after stage 4; downstream tool receives join result after stage 5; failed participants absent from successful results after stage 6.
- **Initial state:** Working parallel QUORUM/ANY scope.
- **Desired final state:** Composition with full join-result consumption including tool hand-off and exclusion awareness.
- **Final execution evidence:** Successful run; C8B conformance and SP-B probes green.
- **Troubleshooting scenarios:** Undefined winner where semantics do not define one; failed/late participants never exposed as successful; reserved key `__ws3b_join_results__` binding refusal; silent-`stage_`-fallback misdiagnosis (authored identity governs).
- **Suggested extensions:** Aggregate strategy shaping (DOC-EX-023); binding governance deep-dive (DOC-EX-014).
- **Expected outcome:** Reader builds a complete result-collection and hand-off composition.
- **Negative cases:** Failed/refused/abandoned/late exclusion (NB-01..NB-10); reserved-key protection (DOC-EX-033).
- **Generation status:** READY-FOR-GENERATION (conceptual/labelled content only).
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-collecting-parallel-results.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01; acceptance AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-ACCEPTANCE-DISPOSITION-01 (D-2 C-8b CLOSED; D-3 R4 RUNTIME-REALISED).

### DOC-WT-005 — Building a memory-backed workflow
- **ID:** DOC-WT-005
- **Title:** Building a memory-backed workflow
- **Type:** Walkthrough
- **Scenario:** Build a composition that writes a value into an authored `memory{}` block, retrieves it in an independent execution through a `memory.` reference, transforms it, and passes it to a consuming tool.
- **Audience:** Developers comfortable with stages and outputs who want durable stateful compositions.
- **Learning objective:** Understand WS3-D memory end-to-end: authored slot-keyed `memory{}` normalising to scope-keyed governance, `memory.<scope>.<key>` reference resolution through the WS3-A resolver, opt-in SQLite persistence, transformation on retrieved values, and absence/refusal semantics (`default`/`exists`).
- **Capabilities:** Authored `memory{}` block (WS3-D D1); `memory.` root resolution (D2); cross-execution persistence (D3); `default`/`exists` absence semantics (D4); WS3-C transformation chains; governance before consumption (D-4).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D.
- **Realisation:** R4 RUNTIME-REALISED (labelled content; not end-user R5).
- **Dependencies:** DOC-WT-003, DOC-EX-041–045.
- **Required examples:** DOC-EX-041 (write/pairing), DOC-EX-042 (cross-execution retrieval), DOC-EX-043 (missing), DOC-EX-044 (`default`), DOC-EX-045 (`exists`).
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd06_memory_write_output_pairing.chord`, `fd07_memory_read_transformed.chord`, `fd08_memory_default_missing.chord`, `fd09_memory_exists_check.chord`. (`tests/fixtures/scena/memory.chord` still predates WS3-D realisation and must not be cited as capability evidence.)
- **Runtime evidence:** `tests/unit/test_ws3d_memory_absence_realisation.py` (ABS-01..12, MEM subset); `tests/unit/test_sqlite_scope_backend_d3.py` (23 passed, cross-execution MEM-03/MEM-12); `tests/unit/test_ws3d_fixture_corpus_fd.py` FD-AC-01..09; `chord-sanity-all` 138/138.
- **Ordered implementation stages:** 1) author the `memory{}` block with a declared output (slot-pairing); 2) execute and observe the write; 3) start an independent execution with the SQLite backend; 4) resolve `memory.session.<key> | upper` into a tool argument; 5) verify subprocess consumption and provenance; 6) introduce a missing key and observe the loud failure; 7) add `default` and re-run.
- **Intermediate verification points:** governance scope allowlist contains scope names; resolved metadata carries `root="memory"`; absence fails with `binding.interpolation.absent_value`.
- **Initial state:** a working staged composition with one tool stage (per DOC-WT-003).
- **Desired final state:** value persisted in execution one, retrieved and consumed in independent execution two.
- **Final execution evidence:** fd06–fd09 green in sanity and runtime tests; D3 cross-execution subprocess evidence.
- **Troubleshooting scenarios:** `binding.interpolation.absent_value` (missing); `runtime.policy.memory_scope_disallowed` (scope misconfiguration); fail-closed backend selection errors (`sqlite` without db path).
- **Suggested extensions:** declared-output publication of a retrieved memory value (DOC-WT-008, DOC-EX-046); join-selected memory publishing.
- **Expected outcome:** Durable, governed, typed memory round-trip across independent executions.
- **Negative cases:** MEM-06/MEM-09 (unauthorised write, read refusal); ABS-05/ABS-08 (refusal not converted to default/false); MEM-13 (no unintended writes on retrieval).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-memory-backed-workflow.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01 (§6–§8, §11–§12).

### DOC-WT-006 — Building a multi-persona assessment (FUTURE PLACEHOLDER)
- **ID:** DOC-WT-006
- **Title:** Building a multi-persona assessment (placeholder)
- **Type:** Walkthrough
- **Scenario:** UNRECORDED — WS-5 persona execution is NOT OPENED; no capability has been designed or realised.
- **Audience:** UNRECORDED.
- **Learning objective:** UNRECORDED.
- **Capabilities:** WS-5 persona execution — NOT OPENED.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-5 (not opened).
- **Realisation:** NOT REALISED (deferred). May not be presented as an end-user walkthrough until R5.
- **Dependencies:** None yet — workstream not opened.
- **Required examples:** UNRECORDED (to be designated when WS-5 capabilities are accepted).
- **Fixture references:** NONE (unrealised). (`docs/examples/chord-example-persona-compatibility.md` exists in the legacy examples directory but predates WS-5 realisation and must not be cited as capability evidence.)
- **Runtime evidence:** NONE (unrealised).
- **Ordered implementation stages:** UNRECORDED.
- **Intermediate verification points:** UNRECORDED.
- **Initial state:** UNRECORDED.
- **Desired final state:** UNRECORDED.
- **Final execution evidence:** NONE (unrealised).
- **Troubleshooting scenarios:** UNRECORDED.
- **Suggested extensions:** UNRECORDED.
- **Expected outcome:** UNRECORDED.
- **Negative cases:** UNRECORDED.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-multi-persona-assessment.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01 — ADDENDUM DOC-MATRIX-01 §9.

---

### DOC-WT-007 — Transforming resolved values across a composition
- **ID:** DOC-WT-007
- **Title:** Transforming resolved values across a composition
- **Type:** Walkthrough
- **Scenario:** Build a composition where an input, a stage output and a join-selected result each pass through an authored transformation chain before reaching a consuming tool — then break each deliberately and observe the diagnostics.
- **Audience:** Developers comfortable with stages and parallel execution who want to master data-flow transformation.
- **Learning objective:** Understand the WS3-C transformation model end-to-end: resolution before transformation, authored ordering, typed carriage, provenance, and explicit failure before dependent execution.
- **Capabilities:** Reference resolution (WS3-A contract); ordered filter chains; typed transformations; stage-output transformation; join-result transformation; failure semantics.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-C.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-WT-003, DOC-WT-004, DOC-EX-035–040.
- **Fixture references:** `tests/fixtures/runtime/ws3c/fc01_input_reference_transform.chord` through `fc06_runtime_negative_join_type.chord` (six-fixture corpus).
- **Runtime evidence:** `test_ws3c_interpolator_realisation.py` INT-01..16, SP-C1..C5; `test_ws3c_fixture_corpus_fc.py` FC-AC-01..08; `chord-sanity-all` 124/124.
- **Problem scenario:** A developer needs to normalise, count and format values flowing from inputs, stages and parallel joins before tool consumption.
- **Initial state:** A working composition with stages and a parallel join (per DOC-WT-003/004).
- **Desired final state:** The composition carries transformed, typed values through authored chains with attributable provenance.
- **Ordered implementation stages:** 1) transform an input; 2) chain two filters; 3) transform a stage output; 4) transform a join-selected result; 5) verify provenance; 6) introduce a type violation and observe the failure.
- **Intermediate verification points:** Each stage resolves one binding with the expected `authored_marker` and `transformation` provenance.
- **Final execution evidence:** All six fc fixtures green in sanity and runtime tests.
- **Troubleshooting scenarios:** `binding.interpolation.filter_not_found` (unknown filter); `binding.interpolation.invalid_input_type` (type violation); `binding.interpolation.failed` (contract failure).
- **Suggested extensions:** Interpolator filters on memory values (now realised — see DOC-WT-005, DOC-EX-042; historical note: recorded EVIDENCE-PENDING at WS3-C record date).
- **Expected outcome:** Transformed values reach tools with correct types and attributable provenance; failures are loud and pre-execution.
- **Negative cases:** fc06 runtime negative; INT-04/05/06/09/10/14 executable coverage.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-transforming-resolved-values.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01.

---

### DOC-WT-008 — Publishing declared composition outputs
- **ID:** DOC-WT-008
- **Title:** Publishing declared composition outputs
- **Type:** Walkthrough
- **Scenario:** Build a composition that publishes a deliberately selected result set — starting from a literal, then an `inputs.` value, a `stages.` result, a QUORUM-selected `joins.` population, and a transformed value — and observe each through the canonical runtime and the CLI OUTPUTS block.
- **Audience:** Developers who want compositions to return explicit, scriptable results.
- **Learning objective:** Understand declarative composition-level output (Option B) incrementally: output bindings ride the existing terminal-stage contract (no second resolver); resolution, transformation, publication and presentation stay separate; output does not persist and persistence does not publish (D-2/D-3); the CLI OUTPUTS block is always visible and refusal-safe.
- **Capabilities:** Scena-level `output`/`outputs` declarations; WS3-A/B/C binding stack in outputs; canonical composition output; CLI presentation (`chord run --output` text/json/yaml; `chorais run --output` text/json/yaml — ratified T2 text mode; per-command `--output` precedes global `--output-format` (Q2); unsupported formats fail explicitly (Q4)); OUT-BLOCK visibility rules.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D (D5).
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-WT-003, DOC-EX-041, DOC-EX-046–048.
- **Required examples:** DOC-EX-046 (literal/multiple/structured), DOC-EX-047 (transformed/join-selected), DOC-EX-048 (CLI OUTPUTS block).
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd01_scena_output_literal.chord` through `fd05_scena_output_transformed.chord` (fd04/fd05 for join-selected and transformed outputs).
- **Runtime evidence:** `tests/unit/test_ws3d_scena_output_realisation.py` OUT-B01..B18 + OB-01..OB-20 gates; `tests/unit/test_ws3d_fixture_corpus_fd.py` FD-AC-01..09; `chord-sanity-all` 138/138 (at the WS3-D gate; 141/141 at the hardening and H4 CLI-alignment gates); H4: `tests/unit/test_cli_output_parity_h3.py` CP-01..CP-12; `tests/unit/test_ws3d_h4_probe_output_evidence.py` SP-H4-01..05.
- **Ordered implementation stages:** 1) declare a literal output and execute; 2) publish an `inputs.*` value; 3) publish a `stages.*` result; 4) publish QUORUM-selected `joins.*` results; 5) publish a transformed value; 6) observe the OUTPUTS block in text and JSON modes; 7) break a reference and observe the explicit failure presentation.
- **Intermediate verification points:** names preserve authored order; structured values keep type/structure; no memory write side effect (OUT-14); no-declared-outputs execution is byte-identical to pre-D5 behaviour (OUT-B03).
- **Initial state:** a working composition with stages and a parallel join (per DOC-WT-003/004).
- **Desired final state:** the composition returns a deliberately selected, typed, ordered result set through the canonical runtime and CLI.
- **Final execution evidence:** fd01–fd05 green; OB/OUT-B gates passing; SP-OB probes recorded.
- **Troubleshooting scenarios:** missing output reference (OUT-08/OUT-B10); refused output shown as attributable refusal without disclosure (OUT-BLOCK-6); failed output never shown as successful (OUT-BLOCK-5).
- **Suggested extensions:** publish a retrieved memory value (DOC-WT-009); structured JSON automation consumers.
- **Expected outcome:** Declared outputs resolved, authorised and returned through the canonical runtime; observable via CLI and programmatic modes.
- **Negative cases:** fd10 missing-output-reference runtime negative; OUT-B10/OUT-B11 executable coverage.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-publishing-declared-outputs.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-OUTPUT-ARCHITECTURE-DETERMINATION-01 (§2–§7); ADDENDUM WS3-D-OUTPUT-01; AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01 (§9–§10, §13); AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01 (Q1–Q7) + ADDENDUM WS3-D-H4. Capabilities line updated additively at the H4 CLI-alignment gate (2026-12-15).

### DOC-WT-009 — Building a memory persistence workflow
- **ID:** DOC-WT-009
- **Title:** Building a memory persistence workflow
- **Type:** Walkthrough
- **Scenario:** Build and exercise a complete persistence workflow: write via declared-output slot-pairing, retrieve across independent executions, handle missing values with `default`/`exists`, and publish the retrieved value as a declared composition output — then refuse, fail and recover deliberately.
- **Audience:** Developers building stateful, resilient, governed applications.
- **Learning objective:** Combine all WS3-D capabilities (memory, persistence, absence semantics, composition output, CLI presentation) into one coherent workflow while preserving governance, provenance and replay evidence at every step.
- **Capabilities:** All WS3-D D1–D5 capabilities; MVP-GOV1-01 binding governance; absence semantics; CLI OUTPUTS block.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-WT-003, DOC-EX-041–049, DOC-WT-008.
- **Required examples:** DOC-EX-041–049 (the full WS3-D family).
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd06..fd10` (memory, persistence, absence, output, missing-reference); `tests/fixtures/runtime/ws3d/fd01..fd05` (output basics via DOC-WT-008).
- **Runtime evidence:** `tests/unit/test_ws3d_memory_absence_realisation.py` ABS-01..12 + MEM subset; `tests/unit/test_sqlite_scope_backend_d3.py`; `tests/unit/test_ws3d_scena_output_realisation.py` OUT-B/OB gates; `tests/unit/test_ws3d_fixture_corpus_fd.py` FD-AC-01..09; `chord-sanity-all` 138/138.
- **Ordered implementation stages:** 1) author memory block + declared output (write); 2) run execution one; 3) run independent execution two with the SQLite backend and retrieve with a filter; 4) apply `default` on a missing key; 5) apply `exists` for presence branching; 6) publish the retrieved value as composition output; 7) observe the CLI OUTPUTS block; 8) attempt a restricted retrieval and observe refusal end-to-end.
- **Intermediate verification points:** value identity and provenance across executions; refusal preserved at transformation and output; no unintended writes during retrieval (MEM-13).
- **Initial state:** a working composition with tool stages and declared outputs (per DOC-WT-008).
- **Desired final state:** a durable, governed, typed workflow that persists, retrieves, defaults and publishes correctly, with loud failure on every prohibited or missing path.
- **Final execution evidence:** fd06–fd10 green; MEM/ABS/OUT matrices passing.
- **Troubleshooting scenarios:** absent_value (missing); memory_scope_disallowed (scope misconfiguration); fail-closed backend errors; refusal-not-default (RC-WS3C-1 safety rule).
- **Suggested extensions:** join-selected publication of retrieved values; multi-scope memory layouts; structured JSON automation consumers; the full cross-execution journey is designed in DOC-WT-010.
- **Expected outcome:** Complete governed persistence workflow demonstrated end-to-end.
- **Negative cases:** fd10; MEM-06/09; ABS-05/08/09; OB-13/14.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-memory-persistence-workflow.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01 (§11–§14, §18).

### DOC-WT-010 — Integrated memory-output journey across executions
- **ID:** DOC-WT-010
- **Title:** Integrated memory-output journey across executions
- **Type:** Walkthrough
- **Scenario:** Execute one repeatable three-phase journey with real CLI processes and a real System Probe subprocess: Execution A produces a probe result and persists it through slot-paired declared output, then terminates; Execution B — a separate process against the same SQLite store — retrieves the stored value through `memory.`, applies an authored `upper` transformation, and publishes it as a declared composition output; Execution C attempts a governance-restricted retrieval and verifies refusal-before-disclosure with no default fallback.
- **Audience:** Developers who need proof that WS3-D memory, binding, transformation, output and CLI capabilities genuinely work together across independent executions.
- **Learning objective:** Observe the complete capability chain end-to-end — produce, persist, terminate, rehydrate, transform, publish, present, refuse — and understand the documented recovery limitations: a persisted value is not a resumable execution (REC-P1), replay is not recovery (REC-P2), and restart is not automatically idempotent (REC-P3); execution suspension/checkpointing remains a proposed ADR (CAND-0162) and future concern (RC-WS3D-1), not a realised capability.
- **Capabilities:** Governed memory write and read (MVP-GOV1-01); SQLite cross-execution persistence; declared-output slot-pairing (write) vs unpaired retrieval (read-only, MEM-13); `memory.` reference resolution through the WS3-A binding model; WS3-C transformation chains; canonical composition output; CLI OUTPUTS block (`chord run --output text|json`, `chorais --output-format json run`); governance refusal (`memory_scope_disallowed`) preserved at transformation and output; absence semantics (`default` never converts a refusal).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D Completion Hardening (Work Unit C §C.2, ADDENDUM WS3-D-H2 §3).
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-WT-005, DOC-WT-008, DOC-WT-009, DOC-EX-041–049.
- **Required examples:** DOC-EX-050 (integrated journey example); DOC-EX-041–049 as the capability family it integrates.
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd15_journey_write.chord`, `tests/fixtures/runtime/ws3d/fd16_journey_read.chord`, `tests/fixtures/runtime/ws3d/fd17_journey_refusal.chord`.
- **Runtime evidence:** `tests/unit/test_ws3d_integrated_journey_h2.py` (18 tests, IE-01..16); `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H2-D4-*` journey execution record and `H2-D6-*` evidence-classification matrix; `chord-sanity-all` 141/141; full unit regression 10,525 passed / 12 skipped / 0 failed (hardening gate, 2026-12-15).
- **Ordered implementation stages:** 1) configure an isolated SQLite memory backend for both CLI commands (both `CHORAIS_MEMORY_BACKEND=sqlite` and `CHORAIS_MEMORY_DB_PATH`, or neither — fail-closed); 2) run Execution A (`fd15`): probe `greet` result persisted via slot-paired output `note`; 3) verify the stored value directly in the store and confirm the write delta; 4) run Execution B (`fd16`) as a separate process: retrieve `memory.session.note`, apply authored `upper`, publish declared output `restored`; 5) verify the OUTPUTS block in text and JSON modes and confirm no additional memory write occurred during retrieval; 6) run Execution C (`fd17`): request a value in a scope the composition did not declare, observe the attributable refusal, confirm the `default` fallback is never disclosed; 7) revisit the failure cases and the recovery-limitation notes.
- **Intermediate verification points:** value identity and provenance across the process boundary (IE-04/05); retrieval is read-only (MEM-13/OB-19); refusal is attributable at memory-governance origin and never reaches a tool or output (IE-10/11); declared output names and ordering are stable across repeats (IE-16).
- **Initial state:** a working Chorais install with the System Probe plugin and either the default in-memory backend (same-execution only) or an explicitly configured SQLite backend (cross-execution); completion of DOC-WT-009.
- **Desired final state:** one directly observed end-to-end journey proving memory persistence, binding resolution, transformation, declared output, CLI presentation and governance refusal all work together across independent executions.
- **Final execution evidence:** fd15–fd17 green in sanity and the integrated journey suite; H2-G1..G8 gates SATISFIED (see H2-D6).
- **Troubleshooting scenarios:** fail-closed backend misconfiguration (partial env: backend without path or path without backend); `memory_scope_disallowed` (declared slot scope vs referenced scope mismatch — this is the designed refusal vehicle, not a bug); refusal displayed in `outputs_failures` with exit status preserved (refused compositions still exit cleanly per CLI-PARITY-07 — always inspect the JSON envelope, never assert on exit code alone); probe wheel not built (build into an isolated target; never rely on a machine-global wheel).
- **Suggested extensions:** multi-scope journeys (private/session); join-selected retrieval publication; structured automation consumers reading the JSON envelope; execution suspension and recovery (NOT realised — see CAND-0162, RC-WS3D-1, and the recovery-limitation principles REC-P1/P2/P3).
- **Expected outcome:** A developer can reproduce, from clean isolated state, the full produce→persist→retrieve→transform→publish→present→refuse journey with attributable provenance and loud failures.
- **Negative cases:** fd17 governance refusal; IE-10/11 refusal-without-disclosure; ABS-05 (refusal not defaulted); MEM-13 (no write on retrieval).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-integrated-memory-output-journey.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (Work Unit C, §C.2; ADDENDUM WS3-D-H2 §3–§6, §8).

### DOC-WT-011 — Single-persona execution journey
- **ID:** DOC-WT-011
- **Title:** Single-persona execution journey
- **Type:** Walkthrough
- **Scenario:** Execute the WS5-A single-persona journey through the canonical CLI: a Chord-authored persona dispatches through the existing `PersonaExecutor` with its authored identity, supported cognition configuration and resolved mock provider; its attributable result flows through the generic WS-3 binding model into a downstream sequential persona stage and declared composition outputs; a structured-vs-opaque materialisation differential is observed; and a governance-refused persona is shown to prevent all downstream consumption.
- **Audience:** Developers who need end-to-end proof that a Chord-authored persona genuinely executes through the canonical runtime — with attributable provenance, governed provider selection and loud failure semantics — not merely as a component test.
- **Learning objective:** Observe the complete authored-persona chain end-to-end — author, lower, dispatch, govern, resolve provider, materialise, bind, consume, publish, refuse — and understand the recorded limitations: general provider/model authorability is NOT established (SF-1 / RC-WS5A-P-1); governance narrowing is demonstrated at harness level via the authorised `persona_executor` injection seam; downstream TOOL-stage consumption is unreachable on the literal CLI path (frozen provider-binding layer; residual concern recorded for Authority adjudication); Level-S parallel persona execution is NOT authorised (WS5-B unopened).
- **Capabilities:** Persona stage-kind dispatch; authored persona carriage (identity/version); cognition/config carriage incl. accepted `io_schema` structured materialisation vs opaque-text fallback (PM-18); governed provider resolution and attribution (mock-first; PR-04/PR-10; PA-11 real transport default OFF); governance admission and X9.E002 refusal before provider execution (PA-12..PA-14); WS-3 field-keyed persona result binding (`output`/`persona`/`provider_metadata`) with the canonical marker resolver (no second resolver); declared composition outputs; CLI text/JSON presentation (`chorais --output-format json run`); provenance (`metadata.persona_provenance` on stage_end trace events); loud failure semantics.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS5-A (SF-3(b) corrective phase under AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-CORRECTIVE-DIRECTION-01).
- **Realisation:** R4 RUNTIME-REALISED (labelled content). R5 end-user operational content NOT claimed; WS5-A closure remains Authority-reserved.
- **Dependencies:** DOC-WT-003 (stage-output consumption journey shape), DOC-EX-051, DOC-EX-052, DOC-EX-053, DOC-EX-054, DOC-EX-055.
- **Required examples:** DOC-EX-051–055 (the WS5-A single-persona family this walkthrough integrates).
- **Fixture references:** `tests/fixtures/persona/ws5a_persona_cli_downstream.chord` (positive literal-CLI journey), `tests/fixtures/persona/ws5a_persona_cli_missing_field.chord` (negative literal-CLI), `tests/fixtures/persona/ws5a_persona_identity_cognition.chord`, `tests/fixtures/persona/ws5a_persona_provider_selection.chord`, `tests/fixtures/persona/ws5a_persona_governance_refusal.chord` (refusal, mirror harness), `tests/fixtures/persona/ws5a_persona_result_binding_downstream.chord` (structured, pipeline), `tests/fixtures/persona/ws5a_persona_wrong_form_reference.chord` (wrong-form, pipeline).
- **Runtime evidence:** `tests/unit/test_ws5a_sf3b_cli_conformance.py` (11 tests: COR-04/05/06/08/09/10/11/12/13/15 + SF4-T1..T8 — actual canonical CLI execution; component-only tests are NOT the evidence for the literal-CLI portions); `tests/unit/test_ws5a_persona_e2e.py` E2E-P1..P10 (canonical-pipeline mirror, incl. E2E-P7 governance refusal); `tests/unit/test_ws5a_persona_dispatch.py` PA-01..PA-04; `chord-sanity` 149/149; full unit regression 10,590 passed / 12 skipped / 0 failed (WS5-A SF-3(b) corrective gate, 2026-12-15).
- **Ordered implementation stages:** 1) run `tests/fixtures/persona/ws5a_persona_cli_downstream.chord` via the canonical CLI in JSON mode and confirm both sequential persona stages execute with cumulative provider invocation counts 1 and 2; 2) inspect `accumulated_outputs` and `outputs` for the persona stage results under the plain stage keys, and inspect the `trace` stage_end events for `metadata.persona_provenance` (authored name/version, resolved provider id, `source: authored_chord_persona`, materialisation); 3) observe the structured-vs-opaque differential (COR-10): a schema-less persona materialises opaque_text, while an `io_schema`-declared persona drives structured materialisation — and note that the bootstrap mock provider's non-JSON output makes the structured CLI run fail loud `runtime.stage.persona_output_parse_failed` by design (the differential, not a defect); 4) execute the refusal journey through the mirror harness (E2E-P7/COR-08/SF4-T8): narrow the provider allowlist, observe X9.E002 refusal before provider execution with provenance status `refused`, and confirm the downstream stage never receives a successful value; 5) replay the run and confirm determinism; 6) work the negative paths — missing field and wrong-form reference both fail loud before persona dispatch; 7) review the recorded limitations (SF-1 authorability, tool-stage unreachability, WS5-B boundary).
- **Intermediate verification points:** authored identity byte-faithful in outputs and provenance (COR-09/SF4-T2); resolved provider id recorded, never the literal "default" (PR-04/PR-10, COR-06); refusal occurs before provider execution and prevents publication (PA-14/SF4-T8); unresolvable references fail loud before dispatch (SF4-T7); no persona-specific binding namespace appears (SF4-T6).
- **Initial state:** a working Chorais install with the canonical CLI; no registry or plugin configuration required (persona stages use the mock provider path).
- **Desired final state:** one directly observed end-to-end journey proving that a Chord-authored persona executes through the canonical runtime with authored identity, governed provider selection, attributable provenance, WS-3 binding, declared outputs and loud failure semantics.
- **Final execution evidence:** `ws5a_persona_cli_downstream.chord` green through the literal CLI in the conformance module; `chord-sanity` 149/149; corrective-gate unit regression 10,590/12/0.
- **Troubleshooting scenarios:** missing field in a downstream persona argument (`binding.reference.unresolved_path` — loud, pre-dispatch); wrong-form persona-name-keyed reference `${stages.stage_Invoke.Analyst.output}` (loud; the authorable form is `${stages.<AuthoredStageName>.<field>}`); unresolved provider (`runtime.policy.provider_missing`); declared `io_schema` against non-JSON provider output (`runtime.stage.persona_output_parse_failed` — PM-03, no successful publish); refused persona (X9.E002, provenance status `refused`, no publication); CLI run terminated with errors still exits cleanly — always inspect the JSON envelope (`status`, `canonical_errors`, `outputs_failures`), never assert on exit code alone.
- **Suggested extensions:** multi-persona sequential chains with different authored `io_schema` content shapes (E2E-P4 pattern — separate single-persona dispatches, does NOT authorise WS5-B); structured automation consumers reading the canonical JSON envelope; parallel persona participation and cluster cognition remain EXCLUDED (WS5-B / WS-6 unopened; DOC-WT-006 remains the EVIDENCE-PENDING multi-persona placeholder and is unchanged by this designator).
- **Expected outcome:** A developer can reproduce, from clean state, the full author→dispatch→govern→materialise→bind→consume→publish→refuse single-persona journey with attributable provenance and loud failures, and can articulate the recorded authorability and tool-stage limitations verbatim.
- **Negative cases:** `ws5a_persona_cli_missing_field.chord` loud pre-dispatch failure (SF4-T7); wrong-form reference loud failure (SF4-T6); governance refusal preventing downstream consumption (SF4-T8/COR-08); unsupported parallel persona rows fail loudly (PA-21).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-single-persona-execution-journey.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-CORRECTIVE-DIRECTION-01 (§5.2 SF-3(b), §6 SF-4, §8 COR-01..COR-18, §10 documentation acceptance); parent instruments AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01 and AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01.

### DOC-WT-012 — Acting on collective outcomes: `let`, expressions and `if`/`else`
- **ID:** DOC-WT-012
- **Title:** Acting on collective outcomes: `let`, expressions and `if`/`else`
- **Type:** Walkthrough
- **Scenario:** Incrementally build a stage that binds a collective outcome (`let decision = stages.Deliberate.collective_outcome.decision`), compares it with typed expressions and branches on it with `if`/`else` — giving Chord the expressiveness to act on collective outcomes rather than merely expose them.
- **Audience:** Developers who have completed the WS3-B join-consumption walkthroughs (DOC-WT-002/004) and now need conditional logic over results.
- **Learning objective:** Compose immutable `let` bindings, typed scalar comparisons and deterministic `if`/`else` branches over WS-3 references; understand Boolean-only condition admissibility, branch isolation and zero-provider-call unselected branches.
- **Capabilities:** Immutable `let` lexical bindings; typed scalar expression evaluation (integer/float/string/Boolean/nil); comparison and Boolean operators; numeric integer/float comparison semantics; finite-number validation; deterministic conditional execution; branch-local lexical scope.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS6-D D2 (LANG-04/06/07; the accepted D2 design package LANG-D04/D06/D07).
- **Realisation:** Grammar-realised (D2-L1, pending Authority checkpoint acceptance). Runtime contracts for `let`/expressions are D2-L3 and for conditionals D2-L4 — NOT YET IMPLEMENTED; executable validation currently fails closed.
- **Dependencies:** DOC-WT-004 (join-result consumption); installed CLI.
- **Required examples:** DOC-EX-058, DOC-EX-059, DOC-EX-060, DOC-EX-061.
- **Fixture references:** `tests/fixtures/ws6d/d2l1_smoke.chord`; inline authored sources in the D2-L1 grammar suite. WS6-D runtime fixture derivation required at D2-L4 (dependency identified per addendum §11).
- **Runtime evidence:** `tests/unit/test_ws6d_d2l1_grammar.py` L1-AC01..AC10 (parse and fail-closed evidence); runtime evidence will be supplied by the mandatory D2-L4 fixture package F-C01..F-C32 (COMMISSION-02 §10) at the D2-L4 checkpoint — UNRECORDED until then.
- **Ordered implementation stages:** (1) read the collective outcome into a `let` binding; (2) compare it with a typed expression (`${temperature} >= 0.75`); (3) index into a sequence (`outputs[0].statement`); (4) branch with `if`/`else` on a Boolean reference; (5) observe the negative admissibility contract (integer/float/string/nil conditions fail typed); (6) observe branch isolation and replay determinism.
- **Intermediate verification points:** parse success at each stage; typed error at stage 5; journalled branch selection and zero-provider-call unselected branch at stage 6 (D2-L4).
- **Initial state:** A composition that already consumes join results (from DOC-WT-004).
- **Desired final state:** A conditionally executing composition that acts on collective outcomes with attributable branch provenance.
- **Final execution evidence:** D2-L4/L5 acceptance runs plus final D2 full unit regression — UNRECORDED until the milestones are accepted.
- **Troubleshooting scenarios:** Non-Boolean condition typed errors; unresolved reference failures; duplicate `let` definitions; out-of-range index access.
- **Suggested extensions:** Predicate-filtered `uses` discovery (DOC-EX-057, D2-L2); governed collective decisions (DOC-WT-013); WS-LE scheduled constructs (`define`, `for each`, `on error`, computed indexing) remain out of scope until their separate WS-LE authority.
- **Expected outcome:** Reader builds a conditionally executing composition over collective outcomes and can articulate why parse success does not imply execution authorisation.
- **Negative cases:** Non-Boolean condition fails typed (no implicit truthiness, including `0`, `0.0`, `""`, nil); invalid comparison types fail with explicit expression-type errors; unselected branches make zero provider calls.
- **Generation status:** EVIDENCE-PENDING (additive realisation at D2-L3/L4 acceptance).
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-collective-outcome-conditionals.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-EXPANDED-LANGUAGE-SCOPE-AND-ARCHITECTURAL-DESIGN-COMMISSION-01 (§§7–10); AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 (§§8–11, L3/L4 acceptance).

### DOC-WT-013 — Authoring governed collective decisions (three-mode institutional contract)
- **ID:** DOC-WT-013
- **Title:** Authoring governed collective decisions (three-mode institutional contract)
- **Type:** Walkthrough
- **Scenario:** Incrementally author a cluster stage institutional contract: a `collective_decision` block with mode selection (`equal_voice` / `cce_only` / `both`), chairman and arbiter member-alias appointments, `decision_projection` (`typed_exact`) and bounded `conflict_resolution` (`strategy`, `max_rounds`); observe validation and the pre-dispatch gate.
- **Audience:** Developers authoring cluster cognition stages with explicit institutional governance.
- **Learning objective:** Understand the authored institutional-identity contract: closed vocabularies; mode-required/forbidden sub-blocks; the Arbiter identified by exactly one declared member alias (never a persona name, never implicit); missing/refused authority failing explicitly before any member dispatch; valid collective non-convergence as an ordinary value, not an exception.
- **Capabilities:** `collective_decision` configuration carriage (programmatic and authored routes, never merged); Equal-Voice procedure vocabulary (no auxiliaries; `first_non_empty` excluded); `cce` and `decision_projection` carriage; `conflict_resolution` strategy/arbiter/max_rounds constraints; authority-alias resolution; legacy-path byte-identity when the block is absent.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS6-D D0/D1 (three-mode collective decision, decision-outcome schema and institutional contract; D1 authored institutional identity implementation).
- **Realisation:** Validation-realised (D1 Authority checkpoint accepted). Behavioural mode dispatch is D4b — validated contracts currently fail closed behind `runtime.stage.collective_decision_not_active` with zero member dispatches; the authored `strategy` key is authorable only from D2-L1 (DOC-EX-056, itself pending the D2-L1 checkpoint).
- **Dependencies:** DOC-WT-002 (parallel cluster execution); installed CLI.
- **Required examples:** DOC-EX-062, DOC-EX-056, DOC-EX-057.
- **Fixture references:** `tests/fixtures/ws6d/d2l1_smoke.chord`; inline authored sources in the D1 and D2-L1 suites. Runtime fixture derivation required at D4b (dependency identified per addendum §11).
- **Runtime evidence:** `tests/unit/test_ws6d_d1_institutional_identity.py` (41 conformance tests: validation, alias resolution, zero-dispatch gates, legacy byte-identity); `tests/unit/test_ws6d_d2l1_grammar.py` (authored-route parse evidence). D4b dispatch evidence UNRECORDED.
- **Ordered implementation stages:** (1) author a plain cluster stage (legacy path); (2) add a minimal `collective_decision` mode; (3) appoint chairman and arbiter by member alias; (4) add `conflict_resolution` with the authored `strategy` key; (5) add bounded `max_rounds`; (6) observe validation failures for each negative form; (7) observe the pre-dispatch gate metadata and zero dispatches (D4b will replace the gate with dispatch).
- **Intermediate verification points:** parse success at each stage; typed validation failure per negative form at stage 6; gate metadata (`stage_id`, `decision_mode`, `chairman`, `arbiter`) at stage 7.
- **Initial state:** A working parallel cluster composition (from DOC-WT-002).
- **Desired final state:** A cluster stage carrying a fully validated three-mode institutional contract.
- **Final execution evidence:** D1 checkpoint suite green; D4b dispatch acceptance runs — UNRECORDED until D4b.
- **Troubleshooting scenarios:** Unknown top-level keys; missing/unsupported mode; required sub-block missing or forbidden sub-block present; zero/ambiguous authority aliases; canonical persona name substituted for an authored alias (rejected).
- **Suggested extensions:** Conditional logic over the collective outcome (DOC-WT-012); predicate-filtered member discovery (DOC-EX-057); multi-round deliberation remains D4b+.
- **Expected outcome:** Reader authors a governed collective-decision contract that validates fail-closed and can explain every negative form.
- **Negative cases:** All D1 negative paths (unsupported mode/strategy, Equal-Voice auxiliary exclusion, authority-alias failures); legacy clusters byte-identical when the block is absent.
- **Generation status:** EVIDENCE-PENDING (additive realisation at D4b dispatch acceptance).
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-collective-decision-authoring.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01 (Milestone D1); AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-THREE-MODE-COLLECTIVE-DECISION-AND-INSTITUTIONAL-CONTRACT-DESIGN-COMMISSION-01 + acceptance addendum; WS6-D D1 Authority checkpoint disposition.

---

## WS-LE language-evolution walkthroughs (runtime-realised planning records)

Added at the WS-LE pre-LE-M4 documentation-matrix reconciliation gate (2026-12-21), mapping the reconciliation commission's WALK-01..06 candidate journeys (§6). Each designator is a documentation requirement, not an authorisation to implement new runtime capability. **No walkthrough content has been generated** and none is authorised by the reconciliation commission.

### DOC-WT-014 — Typed collection processing journey
- **ID:** DOC-WT-014
- **Title:** Typed collection processing journey (WALK-01)
- **Type:** Walkthrough
- **Scenario:** Stage output → computed index → typed downstream result: obtain a collection from an earlier stage, address elements by literal and computed bracket indexing, and consume typed selections downstream.
- **Audience:** Developers processing typed collections end to end.
- **Learning objective:** Combine the WS-3 stage-output root with LE-M1 computed indexing in the authorised evaluated operand positions, preserving typed values and deterministic evaluation.
- **Capabilities:** `stages.*` consumption; literal versus computed indexing; nested indexing; typed downstream binding.
- **Origin:** WS-LE LE-M1 (reconciliation commission §6 WALK-01).
- **Realisation:** Runtime-realised (LE-M1 ACCEPTED GREEN). Documentation NOT generated.
- **Initial state:** A composition producing a collection output. **Desired final state:** a typed downstream result addressed through computed indexing.
- **Dependencies:** DOC-WT-003 (passing tool outputs between stages).
- **Required examples:** DOC-EX-010, DOC-EX-063, DOC-EX-064.
- **Runtime evidence:** `tests/unit/test_wsle_m1_computed_indexing.py`.
- **Ordered implementation stages:** (1) emit a collection; (2) address elements by literal index; (3) bind a `let` ordinal; (4) address by computed index; (5) consume the typed result downstream; (6) observe typed failure for an invalid index (DOC-EX-064).
- **Troubleshooting scenarios:** Float/String/nil/Boolean/negative index rejections; missing collection element.
- **Expected outcome:** Reader completes a typed collection-processing composition and can explain every rejection form.
- **Negative cases:** See DOC-EX-064.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-typed-collection-processing.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01 (§6); AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-FINAL-ACCEPTANCE-AND-M2-PROGRESSION-DISPOSITION-01.

### DOC-WT-015 — Immutable publication journey
- **ID:** DOC-WT-015
- **Title:** Immutable publication journey (WALK-02)
- **Type:** Walkthrough
- **Scenario:** Stage output → `define` → downstream `${definitions.name}` consumption: publish a computed value once and consume it in a later stage.
- **Audience:** Developers who need values to survive their originating lexical scope.
- **Learning objective:** Distinguish immutable lexical `let` from immutable execution-scoped `define`; understand single assignment, provenance, journal carriage (`wsle-publication:1.0`) and replay-safe identity.
- **Capabilities:** LE-M2 publication; `${definitions.name}` consumption; duplicate-publication rejection; no mutable global state.
- **Origin:** WS-LE LE-M2 (reconciliation commission §6 WALK-02).
- **Realisation:** Runtime-realised (LE-M2 ACCEPTED GREEN). Documentation NOT generated.
- **Dependencies:** DOC-WT-003.
- **Required examples:** DOC-EX-010, DOC-EX-065, DOC-EX-066.
- **Runtime evidence:** `tests/unit/test_wsle_m2_define_publication.py`.
- **Ordered implementation stages:** (1) compute a stage result; (2) `define` it; (3) consume `${definitions.*}` downstream; (4) attempt a duplicate publication and observe the typed failure; (5) attempt a forward reference and observe the typed failure.
- **Troubleshooting scenarios:** duplicate publication; overwrite attempt; reserved names; forward reference.
- **Expected outcome:** Reader completes a publication-and-consumption composition and can explain why it is not a mutable global.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-immutable-publication.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01 (§6); AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-IMMUTABLE-DEFINE-PUBLICATION-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01.

### DOC-WT-016 — Bounded collection iteration journey
- **ID:** DOC-WT-016
- **Title:** Bounded collection iteration journey (WALK-03)
- **Type:** Walkthrough
- **Scenario:** Returned collection → `for each` → immutable current-item binding → governed tool invocation → evidence.
- **Audience:** Developers iterating collections under governance.
- **Learning objective:** Author bounded deterministic iteration with lexical-first `${item.field}` resolution, per-invocation governance admission, per-iteration evidence and per-item failure attribution; understand the ceiling and the absence of mutable loop-carried state.
- **Capabilities:** LE-M3 `for each` (BOUND01..BOUND12); immutable item binding; optional ordinal; nested scope isolation.
- **Origin:** WS-LE LE-M3 (reconciliation commission §6 WALK-03).
- **Realisation:** Runtime-realised (LE-M3 ACCEPTED). Documentation NOT generated.
- **Dependencies:** DOC-WT-003, DOC-WT-014.
- **Required examples:** DOC-EX-067, DOC-EX-068.
- **Runtime evidence:** `tests/unit/test_wsle_m3_iteration_and_with.py` (BOUND/GOLD/DARK populations).
- **Ordered implementation stages:** (1) emit a collection; (2) iterate single-item; (3) iterate multi-item with `${item.*}` consumption; (4) invoke a governed tool per iteration; (5) inspect per-iteration evidence; (6) exceed the ceiling / iterate a non-iterable input and observe the typed failures.
- **Troubleshooting scenarios:** non-iterable/missing collection; ceiling exceeded; duplicate publication from iterations (DOC-EX-066/068 interplay).
- **Expected outcome:** Reader completes a governed bounded iteration with evidence inspection.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-bounded-iteration.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01 (§6); AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-ACCEPTANCE-FIXTURE-AND-MILESTONE-CHECKLIST-01.

### DOC-WT-017 — Persona-scoped fan-out journey
- **ID:** DOC-WT-017
- **Title:** Persona-scoped fan-out journey (WALK-04)
- **Type:** Walkthrough
- **Scenario:** Declared persona roster → `with` → deterministic invocation ordering → typed outputs.
- **Audience:** Developers orchestrating persona-scoped invocations.
- **Learning objective:** Resolve explicit persona targets and `with all` consistently; preserve persona identity and authored ordering; apply governance per invocation; attribute errors per target; journal per-target evidence.
- **Capabilities:** LE-M3 persona-scoped `with`; `with all` normalisation; persona identity preservation; typed output materialisation.
- **Origin:** WS-LE LE-M3 (reconciliation commission §6 WALK-04).
- **Realisation:** Runtime-realised (LE-M3 ACCEPTED). Documentation NOT generated.
- **Dependencies:** DOC-WT-011 (single-persona journey).
- **Required examples:** DOC-EX-051–055, DOC-EX-069, DOC-EX-070.
- **Runtime evidence:** `tests/unit/test_wsle_m3_iteration_and_with.py` GOLD13–GOLD18/DARK populations.
- **Ordered implementation stages:** (1) declare a persona roster; (2) `with` an explicit target; (3) `with all`; (4) inspect per-target evidence and ordering; (5) attempt an unknown persona target and observe the refusal.
- **Troubleshooting scenarios:** unknown/unauthorised/empty persona targets; unsupported `with` forms (REJECTED-LOUD).
- **Expected outcome:** Reader completes a deterministic persona fan-out and can enumerate its refusal forms.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-persona-fan-out.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01 (§6); AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-COMMISSION-01.

### DOC-WT-018 — Governance and failure handling journey
- **ID:** DOC-WT-018
- **Title:** Governance and failure handling journey (WALK-05)
- **Type:** Walkthrough
- **Scenario:** Invalid binding or unauthorised invocation → canonical error/refusal → observable production result: a tour of the accepted canonical error taxonomy and governance admission across the language surface.
- **Audience:** Developers building reliable compositions.
- **Learning objective:** Recognise canonical error codes and refusal classes across binding, indexing, publication, iteration and persona targeting; understand that every rejection is fail-closed and observable, with zero silent result loss.
- **Capabilities:** WS-7 canonical error taxonomy; governance admission; WS-LE dark-mode rejection families (DOC-EX-064/066/068/070).
- **Origin:** WS-7 + WS-LE (reconciliation commission §6 WALK-05).
- **Realisation:** Runtime-realised (WS-7 closed `defcf06c`; WS-LE LE-M1..M3 accepted). Documentation NOT generated.
- **Dependencies:** DOC-WT-001 (governed System Probe composition), DOC-WT-014..017.
- **Required examples:** DOC-EX-006, DOC-EX-014, DOC-EX-016, DOC-EX-049, DOC-EX-064, DOC-EX-066, DOC-EX-068, DOC-EX-070.
- **Runtime evidence:** WS-7 error-taxonomy suites; `tests/unit/test_wsle_m1_computed_indexing.py`, `test_wsle_m2_define_publication.py`, `test_wsle_m3_iteration_and_with.py` DARK populations.
- **Ordered implementation stages:** (1) trigger a governance refusal; (2) trigger a binding failure; (3) trigger an indexing/publication/iteration/persona failure each; (4) observe canonical error codes and journal dispositions throughout.
- **Troubleshooting scenarios:** distinguishing governance refusals from typed evaluation failures.
- **Expected outcome:** Reader can classify any observed failure into the canonical taxonomy.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-governance-and-failures.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01 (§6); WS-7 final closure `defcf06c` successor obligations.

### DOC-WT-019 — Recorded evidence and replay journey
- **ID:** DOC-WT-019
- **Title:** Recorded evidence and replay journey (WALK-06)
- **Type:** Walkthrough
- **Scenario:** Execution → journal evidence → supported recorded replay, with limitations identified.
- **Audience:** Developers validating determinism and auditability.
- **Learning objective:** Locate accepted publication/iteration/fan-out evidence records, verify journal integrity, and replay recorded executions with zero provider/tool reinvocation and zero Registry/CSP rediscovery; understand the accepted replay limitations (WS-7 MVP-R1 CLI remediation scope and replay boundaries).
- **Capabilities:** Journal integrity; recorded replay; `wsle-publication:1.0` publication records; per-iteration/per-target evidence; CLI replay pathway (MVP-R1).
- **Origin:** WS-7 (MVP-R1, W7-M6) + WS-LE LE-M2/LE-M3 (reconciliation commission §6 WALK-06).
- **Realisation:** Runtime-realised (WS-7 closed; LE-M2/LE-M3 replay populations EVID01..EVID12 passed). Documentation NOT generated.
- **Dependencies:** DOC-WT-015, DOC-WT-016, DOC-WT-017.
- **Required examples:** DOC-EX-005, DOC-EX-065, DOC-EX-067, DOC-EX-069.
- **Runtime evidence:** WS-7 MVP-R1/W7-M6 suites; `tests/unit/test_wsle_m2_define_publication.py`, `test_wsle_m3_iteration_and_with.py` EVID populations.
- **Ordered implementation stages:** (1) execute a composition recording evidence; (2) inspect journal records; (3) replay via the CLI recorded-replay pathway; (4) verify zero reinvocation; (5) attempt tamper/conflict replay records and observe rejection (DARK13/14-class).
- **Troubleshooting scenarios:** tampered records; conflicting records; cross-execution substitution.
- **Expected outcome:** Reader can audit and replay an execution end to end and state its boundaries.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/walkthroughs/chord-walkthrough-recorded-evidence-replay.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01 (§6); WS-7 MVP-R1 acceptance; WS-LE LE-M2/LE-M3 acceptances.

---

## Cross-references (addendum §11, DM-AC-10)

| Walkthrough | Depends on / relates to |
|---|---|
| DOC-WT-001 | consumes DOC-EX-001..DOC-EX-007; extended by DOC-WT-002, DOC-WT-003 |
| DOC-WT-002 | requires DOC-WT-001, DOC-EX-002/017/021/024/026/028; extended by DOC-WT-004 |
| DOC-WT-003 | requires DOC-WT-001, DOC-EX-002/008/010/011; extended by DOC-WT-004 |
| DOC-WT-004 | requires DOC-WT-002, DOC-WT-003, DOC-EX-020/021/027–032 |
| DOC-WT-007 | requires DOC-WT-003, DOC-WT-004, DOC-EX-035–040 |
| DOC-WT-008 | requires DOC-WT-003, DOC-EX-041, DOC-EX-046–048 |
| DOC-WT-009 | requires DOC-WT-003, DOC-EX-041–049, DOC-WT-008 |
| DOC-WT-010 | requires DOC-WT-005, DOC-WT-008, DOC-WT-009, DOC-EX-041–049; required by TUT-006 (see `docs/tutorials-matrix.md`)
| DOC-WT-011 | consumes DOC-EX-051–055 (the WS5-A single-persona family); relates to DOC-WT-003 (stage-output consumption shape) and DOC-WT-006 (the EVIDENCE-PENDING multi-persona placeholder, explicitly unchanged); no tutorial consumes it yet (DOC-TUT-009 remains EVIDENCE-PENDING)
| DOC-WT-012 | EVIDENCE-PENDING (WS6-D D2-L3/L4): requires DOC-WT-004, consumes DOC-EX-058–061; consumed by DOC-TUT-012 (see `docs/tutorials-matrix.md`); runtime evidence awaits the D2-L4 F-C01..F-C32 fixture package
| DOC-WT-013 | EVIDENCE-PENDING (WS6-D D1 validation realised / D4b dispatch pending): requires DOC-WT-002, consumes DOC-EX-062, DOC-EX-056, DOC-EX-057; consumed by DOC-TUT-012 (see `docs/tutorials-matrix.md`)
| DOC-WT-014 | requires DOC-WT-003; consumes DOC-EX-010, DOC-EX-063, DOC-EX-064
| DOC-WT-015 | requires DOC-WT-003; consumes DOC-EX-010, DOC-EX-065, DOC-EX-066
| DOC-WT-016 | requires DOC-WT-003, DOC-WT-014; consumes DOC-EX-067, DOC-EX-068
| DOC-WT-017 | requires DOC-WT-011; consumes DOC-EX-051–055, DOC-EX-069, DOC-EX-070
| DOC-WT-018 | requires DOC-WT-001, DOC-WT-014–017; consumes DOC-EX-006, DOC-EX-014, DOC-EX-016, DOC-EX-049, DOC-EX-064, DOC-EX-066, DOC-EX-068, DOC-EX-070
| DOC-WT-019 | requires DOC-WT-015, DOC-WT-016, DOC-WT-017; consumes DOC-EX-005, DOC-EX-065, DOC-EX-067, DOC-EX-069
| DOC-WT-006 | EVIDENCE-PENDING placeholder (WS-5); no realised cross-references yet |
| Tutorials consuming walkthroughs | TUT-001 (WT-001, WT-002), TUT-002 (WT-001), TUT-003 (WT-002, WT-004), TUT-004 (WT-004), TUT-006 (WT-005, WT-009), TUT-011 (WT-008, WT-009) — see `docs/tutorials-matrix.md` |

---

## Summary

| Generation status | Count |
|---|---|
| READY-FOR-GENERATION | 10 |
| EVIDENCE-PENDING | 9 |
| DESIGNATED | 0 |
| GENERATED | 0 |
| VALIDATED | 0 |
| PUBLISHED | 0 |
| **Total designators** | **19 |

Attributable count reconciliation (2026-12-15, WS5-A SF-3(b) corrective documentation gate): the previous summary (7 READY-FOR-GENERATION / 9 total) was stale against the index — the DOC-WT-009 and DOC-WT-010 additions had not been reflected. With DOC-WT-011 added the reconciled counts are 10 READY-FOR-GENERATION / 1 EVIDENCE-PENDING (DOC-WT-006, unchanged) / 11 total. No designator identifier changed.

Corpus status at WS5-A SF-3(b) corrective gate: `chord-sanity tests` 149/149 (2026-12-15; the two additive `ws5a_persona_cli_*.chord` fixtures included); full unit suite 10,590 passed / 12 skipped / 0 failed (corrective gate, 2026-12-15). DOC-WT-006 and DOC-TUT-009 remain EVIDENCE-PENDING; the WS5-A single-persona family (DOC-EX-051–055, DOC-WT-011) is R4-labelled runtime-realised content, NOT R5 end-user content.

Attributable count reconciliation (2026-12-21, WS-LE pre-LE-M4 documentation-matrix reconciliation gate): with DOC-WT-014–019 added the reconciled counts are 10 READY-FOR-GENERATION / 9 EVIDENCE-PENDING (DOC-WT-006 WS-5 placeholder, DOC-WT-012/013 WS6-D family, DOC-WT-014–019 WS-LE family) / 19 total. The WS-LE walkthrough rows are runtime-realised planning records whose realisation is established by the accepted WS-7/WS-LE evidence; their Generation status remains EVIDENCE-PENDING because no documentation generation is authorised. No designator identifier changed; no walkthrough generation is authorised.

End of walkthrough-matrix.
