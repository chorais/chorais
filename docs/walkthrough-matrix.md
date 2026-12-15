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
| DOC-WT-010 | requires DOC-WT-005, DOC-WT-008, DOC-WT-009, DOC-EX-041–049; required by TUT-006 (see `docs/tutorials-matrix.md`) |
| DOC-WT-006 | EVIDENCE-PENDING placeholder (WS-5); no realised cross-references yet |
| Tutorials consuming walkthroughs | TUT-001 (WT-001, WT-002), TUT-002 (WT-001), TUT-003 (WT-002, WT-004), TUT-004 (WT-004), TUT-006 (WT-005, WT-009), TUT-011 (WT-008, WT-009) — see `docs/tutorials-matrix.md` |

---

## Summary

| Generation status | Count |
|---|---|
| READY-FOR-GENERATION | 7 |
| EVIDENCE-PENDING | 1 |
| DESIGNATED | 0 |
| GENERATED | 0 |
| VALIDATED | 0 |
| PUBLISHED | 0 |
| **Total designators** | **9** |

Corpus status at record date: `chord-sanity-all` 138/138 (2026-12-15, WS3-D gate; 124 + 14 WS3-D fd fixtures); full unit suite 10,499 passed / 12 skipped / 0 failed (WS3-D gate).

End of walkthrough-matrix.
