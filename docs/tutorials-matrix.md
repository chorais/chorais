# Tutorials Matrix — Documentation Designator Catalogue (DOC-TUT)

**Purpose.** Catalogue of structured learning-journey designators for developers. Each designator is a structured planning record — NOT generated documentation. This file is a catalogue and generation instruction source only.

**Not generated content.** No tutorial in this matrix has been written. A future `docs-examples` skill (NOT YET IMPLEMENTED — its implementation is NOT commissioned by this addendum) will consume these records to produce the actual tutorials. No full tutorial production is claimed or authorised.

**Parent authority.**
- Parent commission: `AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01`
- Addendum: `DOC-MATRIX-01` (Additive Documentation Designator Matrices and Future Documentation-Skill Consumption), recorded 2026-12-14
- Owning future concern: `ECOS-J-DEVELOPER-DOCUMENTATION-01` (future commissioning destination ECOS-J, Plugin Formalisation; NOT YET OPENED)
- Executor: Zed · Date of record: 2026-12-14

**Additive recording rule (addendum §6).** Future workstreams, tranches and programmes SHALL add or update designators here as capabilities are accepted. Identifiers are stable after assignment: never renumbered, never removed, never silently replaced. Corrections must be attributable. Deferred requirements are preserved, not dropped.

**Identifier verification (addendum §3).** The repository (`docs/` and `.fugue/`) was searched for `DOC-EX` / `DOC-WT` / `DOC-TUT` before adoption. No pre-existing assigned identifiers were found — the only occurrences were the addendum's own proposed-convention text. No collision; conventions adopted as proposed.

**Field contract (addendum §4).** Every designator below carries all mandatory fields, plus the tutorial-specific requirements of addendum §8.3 (prior knowledge, concept progression, exercises, verification questions, common mistakes, completion criteria, suggested next tutorial). Unknown values are explicitly marked `UNRECORDED` — never fabricated.

**Readiness policy (addendum §5).** Realisation-appropriate readiness applies:
- R5 capabilities (WS-1 Execution Foundations; System Probe is the only R5 end-user surface) may support complete tutorials without limitation.
- R4 capabilities (WS3-A, WS3-B) support conceptual/labelled content; generated tutorials must clearly label those sections as runtime-realised, not end-user operational.
- `UNRECORDED` realisation (WS-4, CLOSED/ACCEPTED with test evidence) is treated as ≤R4: conceptual/labelled content only.
- EVIDENCE-PENDING placeholders (not realised / not authorised) must never be presented as complete tutorials until R5.

**Evidence chain (addendum §11).** Designator → Capability → Authority acceptance → Chord fixture → Runtime test → Documentation output. Where a link is unavailable, the designator identifies the missing dependency (marked `UNRECORDED`).

**Tutorial structure requirements (addendum §8.3).** Acceptance: a generated tutorial must demonstrate a coherent learning progression rather than merely concatenate examples.

**Future placeholders (DM-D6).** WS3-D memory, WS-5 persona execution, WS-6 cluster cognition, and Lattice knowledge and understanding (plus MCP integration, held as DOC-EX-034 in `docs/examples-matrix.md`) appear here as clearly marked EVIDENCE-PENDING designators. The former WS3-C placeholder (DOC-TUT-005) was updated additively at WS3-C acceptance — the placeholder identifier was preserved, not renumbered.

---

## Designator index

| ID | Title | Realisation | Generation status |
|---|---|---|---|
| DOC-TUT-001 | System-information collection | R5 core (WS-4 UNRECORDED ≤R4) | READY-FOR-GENERATION |
| DOC-TUT-002 | Personalised greeting | R5 | READY-FOR-GENERATION |
| DOC-TUT-003 | Parallel engineering checks | R4 (WS-4 UNRECORDED ≤R4) | READY-FOR-GENERATION |
| DOC-TUT-004 | Release-readiness assessment | R4 (WS-4 UNRECORDED ≤R4) | READY-FOR-GENERATION |
| DOC-TUT-005 | Data transformation | R4 | READY-FOR-GENERATION |
| DOC-TUT-006 | Memory-backed workflow (FUTURE PLACEHOLDER — WS3-D) | NOT REALISED | EVIDENCE-PENDING |
| DOC-TUT-007 | Governed tool execution | R5 core (WS3-A/B R4) | READY-FOR-GENERATION |
| DOC-TUT-008 | Custom plugin development | R5 | READY-FOR-GENERATION |
| DOC-TUT-009 | Multi-persona analysis (FUTURE PLACEHOLDER — WS-5) | NOT REALISED | EVIDENCE-PENDING |
| DOC-TUT-010 | Knowledge-enriched orchestration (FUTURE PLACEHOLDER — WS-6/Lattice) | NOT REALISED | EVIDENCE-PENDING |

---

### DOC-TUT-001 — System-information collection
- **ID:** DOC-TUT-001
- **Title:** System-information collection
- **Type:** Tutorial
- **Scenario:** Learn to build a Chorais application that collects system information by invoking System Probe operations, then scale it to parallel collection.
- **Audience:** Developers new to Chorais; basic CLI familiarity assumed.
- **Learning objective:** Design, implement, execute and extend a probe-based information-collection composition.
- **Capabilities:** Basic Chord composition; canonical plugin execution; System Probe (four operations); provider identity and arguments; parallel execution; QUORUM/ALL; timeouts; `joins.` consumption.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-1 (+ WS-4, WS3-B).
- **Realisation:** Core (probe execution) R5 END-USER-REALISED; parallel/join sections WS-4 realisation UNRECORDED (≤R4) and WS3-B R4 RUNTIME-REALISED — those sections must be labelled conceptual/operational.
- **Prior knowledge:** Shell basics; JSON familiarity.
- **Learning objectives:** Understand profile/assembly/chorus/scena structure; execute the canonical plugin; parallelise collection; consume results.
- **Concept progression:** single probe invocation → governed invocation → parallel checks → quorum-gated collection → result consumption.
- **Required examples:** DOC-EX-002, DOC-EX-018, DOC-EX-021. Required walkthroughs: DOC-WT-001, DOC-WT-002.
- **Fixture references:** `tests/fixtures/scena/registry.chord`, `tests/fixtures/scena/full.chord`; `tests/fixtures/runtime/ws3b/fb02_quorum_selected_results.chord` (WS3-B origin). Pure WS-4 fixture paths UNRECORDED — dependency identified per addendum §11.
- **Runtime evidence:** WS-1 execution tests; WS-4 parallel test families (`tests/unit/test_ws4_*.py`); `tests/unit/test_ws3b_join_result_binding.py` C8B-01..C8B-12; `chord-sanity-all` (118/118, 2026-12-14).
- **Exercises:** UNRECORDED (to be designed at generation time from the required examples).
- **Verification questions:** UNRECORDED (to be designed at generation time).
- **Common mistakes:** UNRECORDED (expected: wrong registry paths, misread quorum thresholds).
- **Completion criteria:** Reader independently builds and runs a parallel quorum-gated collection composition.
- **Suggested next tutorial:** DOC-TUT-003 (parallel engineering checks).
- **Expected outcome:** Working collection composition with observable parallel results.
- **Negative cases:** Governance refusal (DOC-EX-006); empty-scope refusal (DOC-EX-025); below-quorum failure.
- **Generation status:** READY-FOR-GENERATION (probe sections complete; parallel/join sections labelled).
- **Destination:** `docs/examples/tutorials/chord-tutorial-system-information-collection.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01 (future commissioning body; not yet opened).
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS1 closure dispositions; AUTHORITY-CHORAIS-MVP-ER-01-WS4-* dispositions; AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01.

### DOC-TUT-002 — Personalised greeting
- **ID:** DOC-TUT-002
- **Title:** Personalised greeting
- **Type:** Tutorial
- **Scenario:** Learn authoring basics by building a personalised greeting composition through System Probe greet with authored arguments.
- **Audience:** First-time Chorais developers.
- **Learning objective:** Author a complete composition from scratch — provider, arguments, invocation, observation.
- **Capabilities:** Basic Chord composition; System Probe greet; provider identity and arguments; authored invocation arguments.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-1.
- **Realisation:** R5 END-USER-REALISED (complete tutorial permitted without limitation).
- **Prior knowledge:** None beyond CLI installation.
- **Learning objectives:** Understand composition structure; author arguments; execute and verify.
- **Concept progression:** minimal composition → provider selection → authored arguments → personalised greet → replay.
- **Required examples:** DOC-EX-001, DOC-EX-002, DOC-EX-003, DOC-EX-004. Required walkthroughs: DOC-WT-001.
- **Fixture references:** `tests/fixtures/scena/minimal.chord`, `tests/fixtures/scena/registry.chord`, `tests/fixtures/scena/providers.chord`, `tests/fixtures/runtime/ws3a/fa03_probe_authored_input.chord` (WS3-A origin).
- **Runtime evidence:** WS-1 execution tests; System Probe SP-A1..SP-A4 (`tests/unit/test_ws3a_system_probe_sp_a.py`); `chord-sanity-all`.
- **Exercises:** UNRECORDED (to be designed at generation time).
- **Verification questions:** UNRECORDED.
- **Common mistakes:** UNRECORDED (expected: arguments misplacement, registry misconfiguration).
- **Completion criteria:** Reader produces a working personalised greeting and can explain each composition section.
- **Suggested next tutorial:** DOC-TUT-001 (system-information collection).
- **Expected outcome:** Working personalised greeting composition.
- **Negative cases:** Invalid composition diagnostics (DOC-EX-007); unregistered plugin identity (RC-P4-1/RC-I11-1).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/tutorials/chord-tutorial-personalised-greeting.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS1 closure dispositions.

### DOC-TUT-003 — Parallel engineering checks
- **ID:** DOC-TUT-003
- **Title:** Parallel engineering checks
- **Type:** Tutorial
- **Scenario:** Learn coordination semantics by building a suite of parallel engineering checks (system/environment checks) with strategy-gated completion and result selection.
- **Audience:** Developers comfortable with basic compositions.
- **Learning objective:** Choose and apply parallel strategies (ALL/ANY/QUORUM) and consume join results correctly.
- **Capabilities:** Sequential vs parallel execution; ALL; ANY; QUORUM; timeouts; participant attribution; `joins.` root; join-selected results; eligibility/exclusion.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-4 + WS3-B.
- **Realisation:** WS3-B sections R4 RUNTIME-REALISED; WS-4 realisation UNRECORDED (≤R4). Whole tutorial is conceptual/labelled content — not a complete end-user tutorial without limitation.
- **Prior knowledge:** DOC-TUT-001 or equivalent; basic parallel concepts.
- **Learning objectives:** Distinguish ALL/FIRST/ANY/QUORUM; apply timeouts; attribute participants; exclude failed/late results.
- **Concept progression:** sequential checks → parallel ALL → strategy selection → quorum gating → join-result consumption → failure exclusion.
- **Required examples:** DOC-EX-017, DOC-EX-018, DOC-EX-020, DOC-EX-021, DOC-EX-024, DOC-EX-026, DOC-EX-027, DOC-EX-028, DOC-EX-031. Required walkthroughs: DOC-WT-002, DOC-WT-004.
- **Fixture references:** Pure WS-4 fixture paths UNRECORDED — dependency identified per addendum §11; `tests/fixtures/runtime/ws3b/fb01_any_winner_reference.chord`, `tests/fixtures/runtime/ws3b/fb02_quorum_selected_results.chord`.
- **Runtime evidence:** WS-4 parallel test families (`tests/unit/test_ws4_*.py`, `tests/unit/test_aggregate_strategy.py`); `tests/unit/test_ws3b_join_result_binding.py` C8B-01..C8B-12, NB-01..NB-10; `chord-sanity-all`.
- **Exercises:** UNRECORDED.
- **Verification questions:** UNRECORDED.
- **Common mistakes:** UNRECORDED (expected: conflating ANY and FIRST; exposing failed participants as results).
- **Completion criteria:** Reader builds a strategy-gated check suite and explains exclusion behaviour.
- **Suggested next tutorial:** DOC-TUT-004 (release-readiness assessment).
- **Expected outcome:** Working parallel check suite with correct result selection.
- **Negative cases:** Below-quorum failure; late/failed participant exclusion (NB-01..NB-10); empty-scope refusal.
- **Generation status:** READY-FOR-GENERATION (conceptual/labelled content only).
- **Destination:** `docs/examples/tutorials/chord-tutorial-parallel-engineering-checks.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-* dispositions (incl. WS4-STRATEGY-SEMANTICS-DETERMINATION-01); AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01.

### DOC-TUT-004 — Release-readiness assessment
- **ID:** DOC-TUT-004
- **Title:** Release-readiness assessment
- **Type:** Tutorial
- **Scenario:** Build a realistic release-readiness composition: parameterised inputs, parallel assessment stages, aggregated/quorum results, join-to-tool hand-off for reporting.
- **Audience:** Developers building operational Chorais applications.
- **Learning objective:** Combine inputs, parallel coordination, aggregation and join-result hand-off into a single realistic application.
- **Capabilities:** Composition inputs (`inputs.`); qualified references; stage-output consumption; aggregate strategy; QUORUM; `joins.` root; join-selected results; join-to-tool hand-off; binding governance.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-A + WS-4 + WS3-B.
- **Realisation:** WS3-A and WS3-B sections R4 RUNTIME-REALISED; WS-4 realisation UNRECORDED (≤R4). Conceptual/labelled content — not a complete end-user tutorial without limitation.
- **Prior knowledge:** DOC-TUT-003 or equivalent.
- **Learning objectives:** Parameterise compositions with inputs; orchestrate multi-stage assessment; hand results to downstream tools.
- **Concept progression:** inputs → parallel stages → aggregation → result selection → tool hand-off → governance enforcement.
- **Required examples:** DOC-EX-008, DOC-EX-010, DOC-EX-023, DOC-EX-027, DOC-EX-028, DOC-EX-029, DOC-EX-030. Required walkthroughs: DOC-WT-003, DOC-WT-004.
- **Fixture references:** `tests/fixtures/runtime/ws3a/fa01_inputs_reference.chord`, `tests/fixtures/runtime/ws3a/fa04_chained_execution.chord`; `tests/fixtures/runtime/ws3b/fb04_join_to_tool_handoff.chord`, `tests/fixtures/runtime/plugins/system_probe_reference.chord`. Pure WS-4 fixture paths UNRECORDED — dependency identified per addendum §11.
- **Runtime evidence:** `tests/unit/test_ws3a_binding_realisation.py` C8A-01..C8A-10; WS-4 test families; `tests/unit/test_ws3b_join_result_binding.py` C8B-01..C8B-12; System Probe SP-A1..SP-A4, SP-B1..SP-B5; `chord-sanity-all`.
- **Exercises:** UNRECORDED.
- **Verification questions:** UNRECORDED.
- **Common mistakes:** UNRECORDED (expected: unresolved-input surprises, mis-authorised stage identity).
- **Completion criteria:** Reader builds and runs the full assessment composition end to end.
- **Suggested next tutorial:** DOC-TUT-007 (governed tool execution).
- **Expected outcome:** Working release-readiness composition with tool hand-off.
- **Negative cases:** Missing-reference loud failure (DOC-EX-016); failed/late exclusion (DOC-EX-031); binding refusal (DOC-EX-014).
- **Generation status:** READY-FOR-GENERATION (conceptual/labelled content only).
- **Destination:** `docs/examples/tutorials/chord-tutorial-release-readiness-assessment.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01; AUTHORITY-CHORAIS-MVP-ER-01-WS4-* dispositions; AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01.

### DOC-TUT-005 — Data transformation
- **ID:** DOC-TUT-005
- **Title:** Data transformation
- **Type:** Tutorial
- **Scenario:** Learn to design, implement and debug Chord-authored transformation chains over composition inputs, stage outputs and join-selected results — from first filter to typed multi-stage data flow with loud failure diagnostics.
- **Audience:** Developers who have completed an introductory tutorial and want to master Chord data-flow transformation.
- **Learning objective:** Design transformation chains that resolve, transform and deliver correctly-typed values; read transformation provenance; diagnose `binding.interpolation.*` failures.
- **Capabilities:** WS3-C interpolator consumption and typed transformation (reference resolution before transformation; ordered chains; typed carriage; explicit failure) on the WS3-A/WS3-B reference vocabulary.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-C (placeholder updated additively at WS3-C acceptance — original placeholder identifier preserved).
- **Realisation:** R4 RUNTIME-REALISED (labelled content; not a complete end-user walkthrough until R5).
- **Prior knowledge:** Chord basics (DOC-TUT-002); stages and parallel execution (DOC-TUT-003 or equivalent).
- **Learning objectives:** Resolution-before-transformation ordering; authored chain order; type preservation and conversion contracts; provenance reading; failure semantics.
- **Concept progression:** single filter → chained filters → typed filters → stage-output transformation → join-result transformation → failure paths.
- **Required examples:** DOC-EX-035, DOC-EX-036, DOC-EX-037, DOC-EX-038, DOC-EX-039, DOC-EX-040.
- **Required walkthroughs:** DOC-WT-007.
- **Fixture references:** `tests/fixtures/runtime/ws3c/fc01_input_reference_transform.chord` – `fc06_runtime_negative_join_type.chord`.
- **Runtime evidence:** `test_ws3c_interpolator_realisation.py` INT-01..16, SP-C1..C5; `test_ws3c_fixture_corpus_fc.py` FC-AC-01..08; `chord-sanity-all` 124/124; full unit suite 10,398 passed / 12 skipped / 0 failed (WS3-C gate).
- **Exercises:** transform each reference root; build a three-filter chain; convert a type and verify provenance; deliberately violate a filter contract.
- **Verification questions:** Why does a filter never rescue an ineligible join participant? What does `output_type` record? Why does failure precede dependent execution?
- **Common mistakes:** assuming transformation happens before resolution; expecting silent fallback on failure; assuming quoted filter arguments are authorable in Chord source string literals (they are not — RC-WS3C-2).
- **Completion criteria:** learner can author, verify and debug an ordered transformation chain across all realised reference roots.
- **Suggested next tutorial:** DOC-TUT-007 (governed tool execution) or DOC-TUT-006 once WS3-D memory realises.
- **Expected outcome:** correctly transformed, typed values reach consuming tools with attributable provenance.
- **Negative cases:** INT-04/05/06/09/10/14 and fc06 runtime negative.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/tutorials/chord-tutorial-data-transformation.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01 (identifier DOC-TUT-005 originally assigned by AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01 — ADDENDUM DOC-MATRIX-01 §9; additive update, not renumbered).

### DOC-TUT-006 — Memory-backed workflow (FUTURE PLACEHOLDER — WS3-D)
- **ID:** DOC-TUT-006
- **Title:** Memory-backed workflow (placeholder)
- **Type:** Tutorial
- **Scenario:** UNRECORDED — WS3-D memory (execution memory, durable persistence) is NOT OPENED; no capability has been designed or realised.
- **Audience:** UNRECORDED.
- **Learning objective:** UNRECORDED.
- **Capabilities:** WS3-D memory (execution memory, durable persistence) — NOT OPENED. Note: `memory.` root vocabulary established in WS3-A; consumption deferred to WS3-D. Related walkthrough placeholder: DOC-WT-005.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D (not opened).
- **Realisation:** NOT REALISED (deferred). May not be presented as a complete tutorial until R5.
- **Prior knowledge:** UNRECORDED.
- **Learning objectives:** UNRECORDED.
- **Concept progression:** UNRECORDED.
- **Required examples:** UNRECORDED.
- **Fixture references:** NONE (unrealised). (`tests/fixtures/scena/memory.chord` exists in the fixture corpus but predates WS3-D realisation and must not be cited as capability evidence.)
- **Runtime evidence:** NONE (unrealised).
- **Exercises:** UNRECORDED.
- **Verification questions:** UNRECORDED.
- **Common mistakes:** UNRECORDED.
- **Completion criteria:** UNRECORDED.
- **Suggested next tutorial:** UNRECORDED.
- **Expected outcome:** UNRECORDED.
- **Negative cases:** UNRECORDED.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/tutorials/chord-tutorial-memory-backed-workflow.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01 — ADDENDUM DOC-MATRIX-01 §9.

### DOC-TUT-007 — Governed tool execution
- **ID:** DOC-TUT-007
- **Title:** Governed tool execution
- **Type:** Tutorial
- **Scenario:** Learn Chorais governance end to end: permission-gated tool invocation, refusal diagnostics, binding governance with pre-execution refusal, and governed join-to-tool hand-off.
- **Audience:** Developers building governed applications.
- **Learning objective:** Design compositions where governance is an explicit, observable property rather than an afterthought.
- **Capabilities:** Governance refusal (permission-gated tool invocation, refusal diagnostics); binding governance (binding-root permissions, refusal before execution, reserved-key protection); `joins.` root; join-to-tool hand-off.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-1 + WS3-A + WS3-B.
- **Realisation:** WS-1 governance sections R5 END-USER-REALISED; WS3-A/WS3-B governance sections R4 RUNTIME-REALISED — those sections must be labelled conceptual/operational.
- **Prior knowledge:** DOC-TUT-001 or DOC-WT-001 or equivalent.
- **Learning objectives:** Configure permissions; interpret refusal diagnostics; enforce binding governance; keep hand-offs governed.
- **Concept progression:** permission-gated invocation → refusal observation → binding permissions → pre-execution refusal → governed hand-off.
- **Required examples:** DOC-EX-006, DOC-EX-014, DOC-EX-030, DOC-EX-033. Required walkthroughs: DOC-WT-001, DOC-WT-004.
- **Fixture references:** `tests/fixtures/scena/safety.chord`, `tests/fixtures/scena/allow_deny.chord`; `tests/fixtures/runtime/ws3a/fa07_governance_metadata.chord`; `tests/fixtures/runtime/ws3b/fb04_join_to_tool_handoff.chord`.
- **Runtime evidence:** WS-1 execution tests; `tests/unit/test_ws3a_binding_realisation.py` C8A-01..C8A-10; `tests/unit/test_ws3b_join_result_binding.py` C8B-01..C8B-12, NB-01..NB-10; `chord-sanity-all`.
- **Exercises:** UNRECORDED.
- **Verification questions:** UNRECORDED.
- **Common mistakes:** UNRECORDED (expected: confusing WS-1 tool refusal with WS3-A binding refusal).
- **Completion criteria:** Reader demonstrates both refusal paths and a governed hand-off.
- **Suggested next tutorial:** DOC-TUT-008 (custom plugin development).
- **Expected outcome:** Reader can build and reason about fully governed tool execution.
- **Negative cases:** Governance refusal (DOC-EX-006); binding refusal (DOC-EX-014); reserved-key refusal (DOC-EX-033).
- **Generation status:** READY-FOR-GENERATION (WS-1 sections complete; WS3-A/B sections labelled).
- **Destination:** `docs/examples/tutorials/chord-tutorial-governed-tool-execution.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS1 closure dispositions; AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01; AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01.

### DOC-TUT-008 — Custom plugin development
- **ID:** DOC-TUT-008
- **Title:** Custom plugin development
- **Type:** Tutorial
- **Scenario:** Learn the plugin substrate: registry configuration, plugin identity, canonical plugin execution, and how a custom plugin would slot into the accepted execution path.
- **Audience:** Developers extending Chorais with their own tools.
- **Learning objective:** Understand the plugin execution contract well enough to prepare for custom plugin development.
- **Capabilities:** Canonical plugin execution; provider identity and arguments; registry configuration (plugin identity, precedence).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-1. Plugin Formalisation is the future ECOS-J commissioning destination (NOT YET OPENED).
- **Realisation:** R5 END-USER-REALISED for the accepted WS-1 plugin-execution capabilities. Tutorial scope is limited to those accepted capabilities; plugin-authoring mechanics beyond WS-1 are UNRECORDED and must not be taught as realised.
- **Prior knowledge:** DOC-TUT-002 or equivalent.
- **Learning objectives:** Configure a registry; explain plugin identity and precedence; execute the canonical plugin; describe where custom plugins fit.
- **Concept progression:** registry configuration → plugin identity → canonical execution → identity collision and precedence qualifications → custom-plugin positioning.
- **Required examples:** DOC-EX-001, DOC-EX-002, DOC-EX-003, DOC-EX-004. Required walkthroughs: DOC-WT-001.
- **Fixture references:** `tests/fixtures/scena/registry.chord`, `tests/fixtures/scena/minimal.chord`.
- **Runtime evidence:** WS-1 execution tests; `tests/unit/test_ws1_semantic_fidelity_x1a.py`; `chord-sanity-all`.
- **Exercises:** UNRECORDED.
- **Verification questions:** UNRECORDED.
- **Common mistakes:** UNRECORDED (expected: identity collision misdiagnosis; registry overlay path errors — see `tests/fixtures/scena/invalid/registry_invalid_overlay_path.chord`).
- **Completion criteria:** Reader explains and demonstrates the accepted plugin execution path end to end.
- **Suggested next tutorial:** UNRECORDED (custom plugin authoring awaits ECOS-J Plugin Formalisation).
- **Expected outcome:** Reader can position custom plugin work against the accepted substrate.
- **Negative cases:** Invalid registry overlay path (loud diagnostic); plugin identity collision (RC-I11-1); registry precedence (RC-P4-1).
- **Generation status:** READY-FOR-GENERATION (limited to accepted WS-1 capabilities).
- **Destination:** `docs/examples/tutorials/chord-tutorial-custom-plugin-development.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS1 closure dispositions (incl. RC-I11-1, RC-P4-1 qualifications).

### DOC-TUT-009 — Multi-persona analysis (FUTURE PLACEHOLDER — WS-5)
- **ID:** DOC-TUT-009
- **Title:** Multi-persona analysis (placeholder)
- **Type:** Tutorial
- **Scenario:** UNRECORDED — WS-5 persona execution is NOT OPENED; no capability has been designed or realised.
- **Audience:** UNRECORDED.
- **Learning objective:** UNRECORDED.
- **Capabilities:** WS-5 persona execution — NOT OPENED.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-5 (not opened).
- **Realisation:** NOT REALISED (deferred). May not be presented as a complete tutorial until R5. Related walkthrough placeholder: DOC-WT-006.
- **Prior knowledge:** UNRECORDED.
- **Learning objectives:** UNRECORDED.
- **Concept progression:** UNRECORDED.
- **Required examples:** UNRECORDED.
- **Fixture references:** NONE (unrealised). (`docs/examples/chord-example-persona-compatibility.md` exists in the legacy examples directory but predates WS-5 realisation and must not be cited as capability evidence.)
- **Runtime evidence:** NONE (unrealised).
- **Exercises:** UNRECORDED.
- **Verification questions:** UNRECORDED.
- **Common mistakes:** UNRECORDED.
- **Completion criteria:** UNRECORDED.
- **Suggested next tutorial:** UNRECORDED.
- **Expected outcome:** UNRECORDED.
- **Negative cases:** UNRECORDED.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/tutorials/chord-tutorial-multi-persona-analysis.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01 — ADDENDUM DOC-MATRIX-01 §9.

### DOC-TUT-010 — Knowledge-enriched orchestration (FUTURE PLACEHOLDER — WS-6 / Lattice)
- **ID:** DOC-TUT-010
- **Title:** Knowledge-enriched orchestration (placeholder)
- **Type:** Tutorial
- **Scenario:** UNRECORDED — WS-6 cluster cognition is NOT OPENED, and Lattice knowledge and understanding is NOT AUTHORISED; no capability has been designed or realised.
- **Audience:** UNRECORDED.
- **Learning objective:** UNRECORDED.
- **Capabilities:** WS-6 cluster cognition — NOT OPENED; Lattice knowledge and understanding — NOT AUTHORISED. (MCP integration is separately held as DOC-EX-034 in `docs/examples-matrix.md` — NOT AUTHORISED.)
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-6 (not opened); Lattice (not authorised).
- **Realisation:** NOT REALISED (deferred). May not be presented as a complete tutorial until R5.
- **Prior knowledge:** UNRECORDED.
- **Learning objectives:** UNRECORDED.
- **Concept progression:** UNRECORDED.
- **Required examples:** UNRECORDED.
- **Fixture references:** NONE (unrealised).
- **Runtime evidence:** NONE (unrealised).
- **Exercises:** UNRECORDED.
- **Verification questions:** UNRECORDED.
- **Common mistakes:** UNRECORDED.
- **Completion criteria:** UNRECORDED.
- **Suggested next tutorial:** UNRECORDED.
- **Expected outcome:** UNRECORDED.
- **Negative cases:** UNRECORDED.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/tutorials/chord-tutorial-knowledge-enriched-orchestration.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01 — ADDENDUM DOC-MATRIX-01 §9.

---

## Cross-references (addendum §11, DM-AC-10)

| Tutorial | Depends on / relates to |
|---|---|
| DOC-TUT-001 | requires DOC-WT-001, DOC-WT-002, DOC-EX-002/018/021; next: DOC-TUT-003 |
| DOC-TUT-002 | requires DOC-WT-001, DOC-EX-001–004; next: DOC-TUT-001 |
| DOC-TUT-003 | requires DOC-TUT-001 (or equivalent), DOC-WT-002, DOC-WT-004, DOC-EX-017–031; next: DOC-TUT-004 |
| DOC-TUT-004 | requires DOC-TUT-003 (or equivalent), DOC-WT-003, DOC-WT-004, DOC-EX-008/010/023/027–030; next: DOC-TUT-007 |
| DOC-TUT-007 | requires DOC-WT-001, DOC-WT-004, DOC-EX-006/014/030/033; next: DOC-TUT-008 |
| DOC-TUT-008 | requires DOC-TUT-002 (or equivalent), DOC-WT-001, DOC-EX-001–004 |
| DOC-TUT-006, DOC-TUT-009, DOC-TUT-010 | EVIDENCE-PENDING placeholders; no realised prerequisites yet; DOC-TUT-006 pairs with DOC-WT-005, DOC-TUT-009 pairs with DOC-WT-006 |
| DOC-TUT-005 | requires DOC-TUT-002/003 (or equivalent), DOC-WT-007, DOC-EX-035–040; next: DOC-TUT-007 |
| Placeholder coverage (DM-D6) | WS3-C → DOC-TUT-005 · WS3-D → DOC-WT-005 + DOC-TUT-006 · WS-5 → DOC-WT-006 + DOC-TUT-009 · WS-6/Lattice → DOC-TUT-010 · MCP → DOC-EX-034 (`docs/examples-matrix.md`) |

---

## Summary

| Generation status | Count |
|---|---|
| READY-FOR-GENERATION | 7 |
| EVIDENCE-PENDING | 3 |
| DESIGNATED | 0 |
| GENERATED | 0 |
| VALIDATED | 0 |
| PUBLISHED | 0 |
| **Total designators** | **10** |

Corpus status at record date: `chord-sanity-all` 124/124 (2026-12-14, WS3-C gate); full unit suite 10,398 passed / 12 skipped / 0 failed (WS3-C gate).

End of tutorials-matrix.
