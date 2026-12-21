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

**Future placeholders (DM-D6).** WS3-D memory, WS-5 persona execution, WS-6 cluster cognition, and Lattice knowledge and understanding (plus MCP integration, held as DOC-EX-034 in `docs/examples-matrix.md`) appear here as clearly marked EVIDENCE-PENDING designators. The former WS3-C placeholder (DOC-TUT-005) was updated additively at WS3-C acceptance, and the former WS3-D placeholder (DOC-TUT-006, with DOC-WT-005) was updated additively at the WS3-D gate — placeholder identifiers were preserved, not renumbered. Remaining EVIDENCE-PENDING placeholders: WS-5 (DOC-WT-006, DOC-TUT-009), WS-6/Lattice (DOC-TUT-010), MCP (DOC-EX-034).

**H4 CLI-alignment update (2026-12-15).** DOC-TUT-011 was updated additively at the WS3-D-H4 CLI-alignment gate (ADDENDUM WS3-D-H4 under AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01): the ratified `--output text|json|yaml` vocabulary on both canonical run commands (Q1/Q2), per-command/global precedence, fail-explicit format handling (Q4), the T2 text presentation (Q3), the Q7 exit-code qualification (exit 0 does not prove every declared output resolved) and the Q5 env-var correction (no `CHORAIS_OUTPUT_FORMAT` precedence exists) are now represented. No designator identifier was renumbered; no tutorial generation is authorised.

**WS5-A single-persona update (2026-12-15).** The WS5-A SF-3(b) corrective phase (AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-CORRECTIVE-DIRECTION-01, §10/D-6) added the WS5-A single-persona family as R4 RUNTIME-REALISED designators in the sibling matrices: DOC-EX-051–055 in `docs/examples-matrix.md` and DOC-WT-011 in `docs/walkthrough-matrix.md`. No tutorial designator was created, renumbered or updated: **DOC-TUT-009 and DOC-WT-006 remain EVIDENCE-PENDING** — WS5-A realises single-persona execution only (R4-labelled content, WS5-A closure Authority-reserved); multi-persona tutorial content remains blocked on WS5-B (UNOPENED) and cluster cognition remains excluded (WS-6 UNOPENED). No tutorial generation is authorised.

**WS5-B parallel-persona update (2026-12-16).** The WS5-B parallel-persona phase (AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01 and successors, through the P4 authored end-to-end commission) realised Chord-authored parallel persona participation: Level-I persona-row carriage, Level-S deferred persona-participant execution through the existing WS-4 coordinator and WS5-A persona pathway, flush-locus join-result recording through the existing WS3-B contract, and field-level participant-result references of the form `${joins.J.participants.<Name>.output}`. Runtime evidence: the `tests/fixtures/persona/ws5b_parallel_*.chord` fixture family and the WS5-B acceptance modules (`tests/unit/test_ws4_runtime_loop_parallel.py` WS5-B classes; `tests/unit/test_ws5b_p4_e2e.py`). WS5-B closure remains AUTHORITY-RESERVED (closure readiness assessment returned, not self-certified); cluster cognition and consensus remain EXCLUDED (WS-6 UNOPENED). The "Level-S parallel persona execution is NOT authorised (WS5-B remains unopened)" statements in the sibling WS5-A designators (DOC-EX-051–055, DOC-WT-011) are superseded upon WS5-B acceptance and are to be updated additively at that acceptance; **DOC-TUT-009 and DOC-WT-006 remain EVIDENCE-PENDING with additive realisation at WS-5 acceptance only**. No tutorial generation is authorised.

**WS6-D D2 language-evolution update (2026-12-18).** The WS6-D D2 consolidated language-design package (AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-EXPANDED-LANGUAGE-SCOPE-AND-ARCHITECTURAL-DESIGN-COMMISSION-01 + Addenda 01/02; LANG-AP01..AP44 PASS) and COMMISSION-02 (AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02) added DOC-TUT-012 as an EVIDENCE-PENDING designator covering the ratified D2 language subset: `strategy` map-key correction, predicate-filtered `uses`, versioned selection-policy references, immutable `let` lexical bindings, typed scalar expressions and comparisons, `if` / `else` conditional execution and literal bracket ordinal indexing. The D2-L1 checkpoint has NOT been accepted; runtime contracts for L2–L5 remain pending and the D2-L4 F-C01..F-C32 fixture package is not yet executed. Sibling designators: DOC-EX-056–062 (`docs/examples-matrix.md`), DOC-WT-012/013 (`docs/walkthrough-matrix.md`). WS-LE deferred constructs (`define`, `for each`, `on error`, computed indexing, general arithmetic) are scheduled post-WS-7 and must not be presented as authorable. No tutorial generation is authorised.

**WS-LE language-evolution reconciliation update (2026-12-21).** This matrix was reconciled against accepted WS-LE capability under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01 (recorded verbatim at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01.md`; reconciliation report `WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-REPORT-01.md`). **Historical attribution:** the last substantive capability update to this matrix was commit `6489fb99` (WS6-D D2-L1, 2026-12-18) — identical for all three sibling matrices; the preceding `1919440b` edit (2026-12-17) was note-only. The reconciliation window is `6489fb99` → HEAD `f006f22b`. **Intervening accepted work inventoried:** WS6-D D2-L2..L5 and D3..D7 with WS6-D/WS-6 formal closure (`2d243862`, 2026-12-19); WS-7 D0..M7 (including MVP-R1 CLI recorded-replay remediation and final closure `defcf06c`); RC-WS5A Option C provider-identity binding (`deb80d8d`); WS-LE LE-M0..M3 (LE-M1 computed indexing; LE-M2 immutable `define`; LE-M3 bounded `for each` plus persona-scoped `with`). **T1–T10 progression reconciliation (commission §7):** T1 basic execution/stage outputs — COVERED (DOC-TUT-001/002); T2 WS-3 references and typed values — COVERED at R4-labelled depth (DOC-TUT-005/007, DOC-WT-003/007); T3 immutable `let` — previously EVIDENCE-PENDING via DOC-TUT-012, now runtime-realised through WS6-D D2-L3 acceptance (superseded additively — see sibling-matrix notes); T4 conditional execution — previously EVIDENCE-PENDING via DOC-TUT-012, now runtime-realised through D2-L4 acceptance; T5 computed indexing — MISSING (added as DOC-TUT-013); T6 immutable `define` publication — MISSING (DOC-TUT-013); T7 bounded `for each` — MISSING (DOC-TUT-013); T8 persona-scoped `with` — MISSING (DOC-TUT-013); T9 governance, errors and evidence — PARTIAL (DOC-TUT-007 covers governed execution at R4 depth; the WS-7 canonical error taxonomy and evidence surfaces are covered by the DOC-WT-018/019 walkthrough requirements, not by a tutorial — recorded as an outstanding gap with DOC-TUT-014); T10 production CLI execution and replay boundaries — PARTIAL (CLI basics covered by DOC-TUT-001/004-class content; MVP-R1 recorded replay is covered by DOC-WT-019, not by a tutorial — DOC-TUT-014). **Additive supersession:** the "L2–L5 runtime contracts pending" statement in DOC-TUT-012 is superseded — D2-L2..L5 were accepted and the D2-L4 F-C01..F-C32-style conditional/indexing evidence exists in the accepted WS6-D suites; the original designator row is preserved verbatim. **New designators added:** DOC-TUT-013 (WS-LE language progression, T5–T8) and DOC-TUT-014 (governance, evidence and production execution, T9–T10), both EVIDENCE-PENDING: **no tutorial generation is authorised (§9/D-9); these matrices are planning instruments, not implementation evidence (§10).** Deferred WS-LE constructs (`on error` Model A′ — LE-M4, final integration — LE-M5) and permanent exclusions (mutable variables, unbounded loops) remain NOT IMPLEMENTED.

---

---

## Designator index

| ID | Title | Realisation | Generation status |
|---|---|---|---|
| DOC-TUT-001 | System-information collection | R5 core (WS-4 UNRECORDED ≤R4) | READY-FOR-GENERATION |
| DOC-TUT-002 | Personalised greeting | R5 | READY-FOR-GENERATION |
| DOC-TUT-003 | Parallel engineering checks | R4 (WS-4 UNRECORDED ≤R4) | READY-FOR-GENERATION |
| DOC-TUT-004 | Release-readiness assessment | R4 (WS-4 UNRECORDED ≤R4) | READY-FOR-GENERATION |
| DOC-TUT-005 | Data transformation | R4 | READY-FOR-GENERATION |
| DOC-TUT-006 | Memory-backed workflow | R4 | READY-FOR-GENERATION |
| DOC-TUT-007 | Governed tool execution | R5 core (WS3-A/B R4) | READY-FOR-GENERATION |
| DOC-TUT-008 | Custom plugin development | R5 | READY-FOR-GENERATION |
| DOC-TUT-009 | Multi-persona analysis (FUTURE PLACEHOLDER — WS-5) | NOT REALISED | EVIDENCE-PENDING |
| DOC-TUT-010 | Knowledge-enriched orchestration (FUTURE PLACEHOLDER — WS-6/Lattice) | NOT REALISED | EVIDENCE-PENDING |
| DOC-TUT-011 | Memory, persistence and composition output developer journey | R4 | READY-FOR-GENERATION |
| DOC-TUT-012 | Chord language evolution journey (FUTURE PLACEHOLDER — WS6-D D2 language subset) | NOT REALISED (parse-level partial) | EVIDENCE-PENDING |
| DOC-TUT-013 | WS-LE language progression: computed indexing, define publication, for each, with (FUTURE PLACEHOLDER — WS-LE) | NOT REALISED (runtime-realised planning record) | EVIDENCE-PENDING |
| DOC-TUT-014 | Governance, evidence and production execution journey (FUTURE PLACEHOLDER — WS-7/WS-LE) | NOT REALISED (runtime-realised planning record) | EVIDENCE-PENDING |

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

### DOC-TUT-006 — Memory-backed workflow
- **ID:** DOC-TUT-006
- **Title:** Memory-backed workflow
- **Type:** Tutorial
- **Scenario:** Learn durable state in Chorais: author an `memory{}` block, persist a value, retrieve it in an independent execution, transform it, and handle missing and refused values with `default`/`exists`.
- **Audience:** Developers building stateful compositions.
- **Learning objective:** Understand WS3-D memory and persistence end-to-end, including governance, absence semantics and cross-execution evidence.
- **Capabilities:** WS3-D memory (D1 governance; D2 `memory.` resolution; D3 SQLite persistence; D4 `default`/`exists`); WS3-C transformation chains; governance before consumption.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D.
- **Realisation:** R4 RUNTIME-REALISED (labelled content; not end-user R5 — must be labelled runtime-realised, not end-user operational).
- **Prior knowledge:** DOC-TUT-002 or DOC-WT-001 or equivalent.
- **Learning objectives:** Author memory declarations; explain scope-keyed governance; demonstrate cross-execution persistence; apply absence semantics correctly; distinguish missing/null/empty/refused/failed.
- **Concept progression:** memory authoring → write and slot-pairing → cross-execution retrieval → transformation → absence handling (`default`, `exists`) → refusal boundaries.
- **Required examples:** DOC-EX-041, DOC-EX-042, DOC-EX-043, DOC-EX-044, DOC-EX-045. Required walkthroughs: DOC-WT-005, DOC-WT-009.
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd06_memory_write_output_pairing.chord`, `fd07_memory_read_transformed.chord`, `fd08_memory_default_missing.chord`, `fd09_memory_exists_check.chord`. (`tests/fixtures/scena/memory.chord` still predates WS3-D realisation and must not be cited as capability evidence.)
- **Runtime evidence:** `tests/unit/test_ws3d_memory_absence_realisation.py` (ABS-01..12, MEM subset); `tests/unit/test_sqlite_scope_backend_d3.py` (cross-execution MEM-03/MEM-12); `tests/unit/test_ws3d_fixture_corpus_fd.py` FD-AC-01..09; `chord-sanity-all` 138/138.
- **Exercises:** UNRECORDED.
- **Verification questions:** UNRECORDED.
- **Common mistakes:** UNRECORDED (expected: confusing memory write with output publication (D-2/D-3); treating a governance refusal as a missing value; expecting a same-runtime second stage to prove persistence).
- **Completion criteria:** Reader demonstrates a durable value round-trip across independent executions with correct absence and refusal behaviour.
- **Suggested next tutorial:** DOC-TUT-011 (memory, persistence and composition output journey).
- **Expected outcome:** Reader can build governed, persistent, absence-aware compositions.
- **Negative cases:** MEM-06/07/09/13; ABS-05/08/09; RC-WS3C-1 binding-safety rule (refusal never becomes a default).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/tutorials/chord-tutorial-memory-backed-workflow.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01 (§6–§8, §11–§12).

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

### DOC-TUT-011 — Memory, persistence and composition output developer journey
- **ID:** DOC-TUT-011
- **Title:** Memory, persistence and composition output developer journey
- **Type:** Tutorial
- **Scenario:** A complete learning journey: design, build, execute, test and extend a stateful Chorais application that persists values across executions, handles absence deliberately, and returns explicit, scriptable composition outputs.
- **Audience:** Developers who have completed an introductory tutorial and want the full WS3-D capability set.
- **Learning objective:** Master the WS3-D developer journey from problem to verified extension: memory authoring and governance, cross-execution persistence, `default`/`exists` absence semantics, declarative composition output, CLI observation, and repeatable verification.
- **Capabilities:** All WS3-D capabilities (D1 memory governance, D2 `memory.` resolution, D3 persistence, D4 absence semantics, D5 composition output); CLI OUTPUTS block; CLI output-option vocabulary `--output text|json|yaml` on both `chord run` and `chorais run` (ratified Q1/Q2: per-command `--output` precedes global `--output-format`; T2 text mode = OUTPUTS block + envelope summary; Q4 unsupported formats fail explicitly); WS3-C transformation chains; MVP-GOV1-01 governance.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D.
- **Realisation:** R4 RUNTIME-REALISED (labelled content; sections must be labelled runtime-realised, not end-user operational — no R5 claims).
- **Prior knowledge:** DOC-TUT-006 (memory-backed workflow) or DOC-WT-005/009 or equivalent; DOC-TUT-002 for basics.
- **Learning objectives:** Design a stateful composition; persist and retrieve across executions; apply absence semantics with the refusal-safety rule; publish declared outputs; observe results through human and structured CLI modes; verify with repeatable tests.
- **Concept progression:** stateful design → memory authoring → persistence → retrieval and transformation → absence handling → output publication → CLI observation → negative paths → extension and verification.
- **Required examples:** DOC-EX-041–050. Required walkthroughs: DOC-WT-005, DOC-WT-008, DOC-WT-009, DOC-WT-010.
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd01..fd10` (positives and the fd10 runtime negative); `tests/fixtures/runtime/ws3d/fd11..fd14` (lowering negatives, for the design-level discussion of what is rejected before runtime); `tests/fixtures/runtime/ws3d/fd15..fd17` (integrated journey — added at the WS3-D Completion Hardening gate; see DOC-WT-010 / DOC-EX-050).
- **Runtime evidence:** `tests/unit/test_ws3d_memory_absence_realisation.py`; `tests/unit/test_sqlite_scope_backend_d3.py`; `tests/unit/test_ws3d_scena_output_realisation.py` (OUT-B + OB gates); `tests/unit/test_ws3d_fixture_corpus_fd.py` FD-AC-01..09; `tests/unit/test_ws3d_integrated_journey_h2.py` IE-01..16 (added at the hardening gate); H4 CLI alignment: `tests/unit/test_cli_output_parity_h3.py` CP-01..CP-12, `tests/unit/test_ws3d_h4_probe_output_evidence.py` SP-H4-01..05 (added at the H4 CLI-alignment gate); `chord-sanity-all` 138/138 at the WS3-D gate, 141/141 at the hardening gate, 141/141 at the H4 CLI-alignment gate.
- **Exercises:** UNRECORDED.
- **Verification questions:** UNRECORDED.
- **Common mistakes:** UNRECORDED (expected: conflating output with persistence (D-2/D-3); expecting transformation to rescue ineligible join participants; treating refusal as absence; treating a zero exit code as proof that every declared output resolved — Q7 qualification: output-resolution failures remain attributable in the result payload even when the process exits 0; assuming environment variables such as `CHORAIS_OUTPUT_FORMAT` carry precedence that the implementation does not provide (Q5: no env-var behaviour is authorised)).
- **Completion criteria:** Reader builds and verifies a complete stateful composition with declared outputs, absence handling and governance boundaries, extending the fd fixture family with their own validated example.
- **Suggested next tutorial:** UNRECORDED (governance authoring awaits RC-WS3A-2; plugin formalisation awaits ECOS-J).
- **Expected outcome:** Reader can independently design, implement, test and extend WS3-D-class Chorais applications.
- **Negative cases:** fd10 + fd11–fd14 (lowering negatives) + fd17 (governance-refusal journey negative); MEM-06/07/09/13; ABS-05/08/09; OUT-08/09/10; OB-13/14.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/tutorials/chord-tutorial-memory-persistence-output-journey.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01; AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-OUTPUT-ARCHITECTURE-DETERMINATION-01 + ADDENDUM WS3-D-OUTPUT-01.

---

### DOC-TUT-012 — Chord language evolution journey (FUTURE PLACEHOLDER — WS6-D D2 language subset)
- **ID:** DOC-TUT-012
- **Title:** Chord language evolution journey (FUTURE PLACEHOLDER — WS6-D D2 language subset)
- **Type:** Tutorial
- **Scenario:** A progressive learning journey through the ratified WS6-D D2 Chord language subset: authoring explicit `strategy` map keys, declaring personas with predicate-filtered `uses` and versioned selection policies, binding immutable `let` values, writing typed scalar comparisons, branching with `if` / `else` on collective outcomes, and addressing sequences with literal bracket indexing — all acting on collective decision outcomes rather than merely exposing them.
- **Audience:** Developers who have completed the memory/persistence journey and want to author expressive control flow over cluster and collective-cognition results.
- **Learning objective:** Master the ratified D2 language constructs end to end: reserved map-key correction, predicate-filtered Registry candidate selection, immutable lexical scoping, typed scalar evaluation (Integer / Number / String / Boolean / nil) with Boolean-only conditional admissibility, deterministic `if` / `else` branch execution with branch isolation, and zero-based literal bracket indexing compatible with existing WS-3 numeric-segment references.
- **Capabilities:** D2 ratified subset per COMMISSION-02 §4 (IMP-01 `strategy` map-key parsing; IMP-02 predicate-filtered `uses`; IMP-03 versioned selection-policy carriage; IMP-04 immutable `let`; IMP-05 typed scalar expressions; IMP-06 integer/float numeric comparison semantics with finite-number validation; IMP-07 `if` / `else`; IMP-08 literal bracket indexing; IMP-10 replay evidence). Explicitly excluded from D2 and not authorable in any tutorial content: `define`, `for each`, `on error`, computed indexing, general arithmetic, mutable variables, unbounded loops (WS-LE scheduled; permanent exclusions per COMMISSION-02 §13.4).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-6 / WS6-D D2.
- **Realisation:** UNRECORDED (D2-L1 grammar/parser regeneration implemented but checkpoint NOT accepted; L2–L5 runtime contracts pending; F-C01..F-C32 fixture package not executed).
- **Prior knowledge:** UNRECORDED (expected: DOC-TUT-006/011 or equivalent; WS6-D D1 collective-decision authoring via DOC-WT-013).
- **Learning objectives:** UNRECORDED.
- **Concept progression:** UNRECORDED (expected: strategy keys → predicate-filtered uses → let bindings → typed expressions → conditionals → ordinal indexing → branch isolation and replay).
- **Required examples:** DOC-EX-056–062. Required walkthroughs: DOC-WT-012, DOC-WT-013.
- **Fixture references:** UNRECORDED (D2-L4 F-C01..F-C32 fixture package specified at COMMISSION-02 §10 but not yet implemented/executed).
- **Runtime evidence:** UNRECORDED (D2-L1..L5 acceptance gates L1-AC01..AC10 through L5-AC01..AC10 pending; COMM02-AC01..AC24 pending).
- **Exercises:** UNRECORDED.
- **Verification questions:** UNRECORDED.
- **Common mistakes:** UNRECORDED (expected: assuming `nil`/`0`/`""` acquire implicit false semantics — Boolean-only conditional admissibility is mandatory; treating parser acceptance as executable authorisation before each milestone's fail-closed boundary is lifted; conflating lexical `let` bindings with PPRST Registry symbols; reinterpreting numeric mapping keys as sequence indices).
- **Completion criteria:** UNRECORDED.
- **Suggested next tutorial:** UNRECORDED.
- **Expected outcome:** UNRECORDED (contingent on D2-L2..L5 acceptance and the D2-L4 fixture matrix).
- **Negative cases:** UNRECORDED (expected: non-Boolean condition scalars produce typed errors (F-C11..F-C18); invalid comparison types; non-finite numeric literals; out-of-range and wrong-container bracket indexing; unselected branches make zero provider calls).
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/tutorials/chord-tutorial-language-evolution-journey.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-EXPANDED-LANGUAGE-SCOPE-AND-ARCHITECTURAL-DESIGN-COMMISSION-01 + ORDINAL-INDEX ADDENDUM-01 + NUMERIC-LITERALS ADDENDUM-02; AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02; WS6D-WSLE-SCHEDULING-NOTE-01.

### DOC-TUT-013 — WS-LE language progression: computed indexing, define publication, for each, with (FUTURE PLACEHOLDER — WS-LE)
- **ID:** DOC-TUT-013
- **Title:** WS-LE language progression: computed indexing, define publication, for each, with (FUTURE PLACEHOLDER — WS-LE)
- **Type:** Tutorial
- **Scenario:** A progressive learning journey through the accepted WS-LE language constructs: addressing collections with literal and computed bracket indexing (T5), publishing immutable execution-scoped values with `define` and consuming them through `${definitions.name}` (T6), iterating finite collections with bounded `for each` and immutable current-item binding (T7), and fanning out invocations with persona-scoped `with` (T8) — each step building on the previous with typed values, governance admission and evidence throughout.
- **Audience:** Developers who have completed the D2 language journey (DOC-TUT-012) and want the WS-LE constructs end to end.
- **Learning objective:** Master the accepted WS-LE surface: typed index requirements (non-negative Integer; Boolean rejection independent of Python int-subtype behaviour); let-versus-define scoping with single assignment and duplicate-publication rejection; bounded deterministic iteration with lexical-first `${item.field}` resolution and the iteration ceiling; persona-target validation, `with all` normalisation and per-target evidence; immutable lexical binding and immutable publication remain binding throughout; no mutable variables, no unbounded loops (permanent exclusions).
- **Capabilities:** LE-M1 computed indexing (authorised evaluated operand positions: binding values, conditional expressions, `where` predicates, supported runtime marker resolution); LE-M2 immutable publication (`__definitions__` namespace, `wsle-publication:1.0` records, provenance, replay-safe identity); LE-M3 bounded `for each` (BOUND01..BOUND12 contract) and persona-scoped `with`. Explicitly NOT covered and not authorable: `on error` Model A′ (LE-M4, NOT RELEASED), final integration (LE-M5, NOT RELEASED), general arithmetic, block-scoped handlers, try/catch/finally, mutable variables, unbounded loops.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-LE LE-M1..M3.
- **Realisation:** UNRECORDED (runtime-realised planning record: LE-M1/M2/M3 are ACCEPTED GREEN with production CLI evidence, but no tutorial content exists or is authorised).
- **Prior knowledge:** UNRECORDED (expected: DOC-TUT-006/011 or equivalent; DOC-TUT-012 once realised).
- **Learning objectives:** UNRECORDED.
- **Concept progression:** UNRECORDED (expected: literal → computed indexing → define publication → bounded iteration → persona fan-out → evidence inspection).
- **Required examples:** DOC-EX-063–070. Required walkthroughs: DOC-WT-014–017.
- **Fixture references:** UNRECORDED (LE-M1/M2/M3 fixture sources are unit-test fixtures, not end-user tutorials).
- **Runtime evidence:** `tests/unit/test_wsle_m1_computed_indexing.py`; `tests/unit/test_wsle_m2_define_publication.py`; `tests/unit/test_wsle_m3_iteration_and_with.py` (LE-M1..M3 acceptance populations).
- **Exercises:** UNRECORDED.
- **Verification questions:** UNRECORDED.
- **Common mistakes:** UNRECORDED (expected: treating parser acceptance as end-user authorisation; assuming `define` mutates global state; assuming iteration order or parallel publication winners are nondeterministic; assuming Boolean indices coerce to integers).
- **Completion criteria:** UNRECORDED.
- **Suggested next tutorial:** UNRECORDED (expected: DOC-TUT-014).
- **Expected outcome:** UNRECORDED (contingent on tutorial generation authorisation, NOT granted).
- **Negative cases:** UNRECORDED (expected: invalid index forms; duplicate publication; forward references; ceiling exceeded; non-iterable inputs; unknown persona targets).
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/tutorials/chord-tutorial-wsle-language-progression.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01 (§7); AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-FINAL-ACCEPTANCE-AND-M2-PROGRESSION-DISPOSITION-01; AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-FINAL-ACCEPTANCE-AND-M3-PROGRESSION-DISPOSITION-01; AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-COMMISSION-01.

### DOC-TUT-014 — Governance, evidence and production execution journey (FUTURE PLACEHOLDER — WS-7/WS-LE)
- **ID:** DOC-TUT-014
- **Title:** Governance, evidence and production execution journey (FUTURE PLACEHOLDER — WS-7/WS-LE)
- **Type:** Tutorial
- **Scenario:** A progressive journey through governance admission, the canonical error taxonomy, journal evidence inspection and production CLI execution with recorded replay (T9–T10): from a governed tool invocation through canonical refusal and typed-failure observation to evidence audit and zero-reinvocation replay via the CLI.
- **Audience:** Developers validating that their compositions behave correctly under governance and can be audited.
- **Learning objective:** Understand governance admission before execution, the WS-7 canonical error taxonomy, journal evidence integrity, the MVP-R1 CLI recorded-replay pathway and its boundaries (zero provider/tool reinvocation, zero Registry/CSP rediscovery), and the FM-M9 production-conformance distinction between test-only and production-executable behaviour.
- **Capabilities:** WS-7 canonical governance/evidence; WS-7 canonical error taxonomy; journal integrity; MVP-R1 CLI replay; WS-LE evidence surfaces (publication, iteration, fan-out records). NOT covered: general provider/model defaults, GOV profile/posture enforcement, model-level authorisation, general tool-stage journalling/replay completion (deferred architecture, NOT IMPLEMENTED).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-7 D0..M7 + WS-LE LE-M2/M3.
- **Realisation:** UNRECORDED (runtime-realised planning record: WS-7 CLOSED `defcf06c`, MVP-R1 accepted; no tutorial content exists or is authorised).
- **Prior knowledge:** UNRECORDED (expected: DOC-TUT-007 or equivalent; DOC-TUT-013 once realised).
- **Learning objectives:** UNRECORDED.
- **Concept progression:** UNRECORDED (expected: governed invocation → canonical errors → evidence inspection → CLI replay → boundaries).
- **Required examples:** DOC-EX-005, DOC-EX-006, DOC-EX-014, DOC-EX-065, DOC-EX-067, DOC-EX-069. Required walkthroughs: DOC-WT-018, DOC-WT-019.
- **Fixture references:** UNRECORDED.
- **Runtime evidence:** WS-7 MVP-R1/W7-M6 suites; `tests/unit/test_wsle_m2_define_publication.py`, `test_wsle_m3_iteration_and_with.py` EVID populations.
- **Exercises:** UNRECORDED.
- **Verification questions:** UNRECORDED.
- **Common mistakes:** UNRECORDED (expected: assuming exit 0 proves every declared output resolved; assuming replay re-executes tools; conflating test-harness evidence with production conformance).
- **Completion criteria:** UNRECORDED.
- **Suggested next tutorial:** UNRECORDED.
- **Expected outcome:** UNRECORDED (contingent on tutorial generation authorisation, NOT granted).
- **Negative cases:** UNRECORDED (expected: governance refusals; tampered journal records; conflicting replay records).
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/tutorials/chord-tutorial-governance-evidence-production.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01 (§7, §9); WS-7 final closure `defcf06c`; MVP-R1 acceptance.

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
| DOC-TUT-006 | requires DOC-TUT-002 (or equivalent), DOC-WT-005, DOC-WT-009, DOC-EX-041–045; next: DOC-TUT-011 |
| DOC-TUT-011 | requires DOC-TUT-006 (or equivalent), DOC-WT-008, DOC-WT-009, DOC-WT-010, DOC-EX-041–049 |
| DOC-TUT-012 | EVIDENCE-PENDING placeholder (WS6-D D2 language subset); requires (once realised) DOC-EX-056–062, DOC-WT-012, DOC-WT-013 and prior completion of DOC-TUT-006/011-class content; blocked on D2-L2..L5 acceptance and F-C01..F-C32 execution |
| DOC-TUT-013 | EVIDENCE-PENDING placeholder (WS-LE language progression); requires (once realised) DOC-EX-063–070, DOC-WT-014–017 and prior completion of DOC-TUT-012-class content; runtime-realised at WS-LE LE-M1..M3, tutorial generation NOT authorised |
| DOC-TUT-014 | EVIDENCE-PENDING placeholder (governance/evidence/production journey); requires (once realised) DOC-WT-018, DOC-WT-019, DOC-EX-005/006/014 and prior completion of DOC-TUT-007-class content; runtime-realised at WS-7 closure + MVP-R1, tutorial generation NOT authorised |
| Placeholder coverage (DM-D6) | WS3-C → DOC-TUT-005 · WS3-D → DOC-WT-005 + DOC-WT-008 + DOC-WT-009 + DOC-WT-010 + DOC-TUT-006 + DOC-TUT-011 (realised R4 at WS3-D; DOC-WT-010 added at the WS3-D Completion Hardening gate; placeholders promoted additively) · WS-5 → DOC-WT-006 + DOC-TUT-009 · WS-6/Lattice → DOC-TUT-010 · WS6-D D2 language subset → DOC-EX-056–062 + DOC-WT-012 + DOC-WT-013 + DOC-TUT-012 · MCP → DOC-EX-034 (`docs/examples-matrix.md`) |

---

## Summary

| Generation status | Count |
|---|---|
| READY-FOR-GENERATION | 9 |
| EVIDENCE-PENDING | 5 |
| DESIGNATED | 0 |
| GENERATED | 0 |
| VALIDATED | 0 |
| PUBLISHED | 0 |
| **Total designators** | **14 |

Corpus status at record date: `chord-sanity-all` 138/138 (2026-12-15, WS3-D gate; 124 + 14 WS3-D fd fixtures); full unit suite 10,499 passed / 12 skipped / 0 failed (WS3-D gate).

Attributable count reconciliation (2026-12-21, WS-LE pre-LE-M4 documentation-matrix reconciliation gate): with DOC-TUT-013 and DOC-TUT-014 added the reconciled counts are 9 READY-FOR-GENERATION / 5 EVIDENCE-PENDING (DOC-TUT-009 WS-5 placeholder, DOC-TUT-010 WS-6/Lattice placeholder, DOC-TUT-012 WS6-D language journey, DOC-TUT-013 WS-LE language progression, DOC-TUT-014 governance/evidence/production journey) / 14 total. The two new rows are runtime-realised planning records (WS-LE LE-M1..M3 and WS-7/MVP-R1 are accepted); their Generation status remains EVIDENCE-PENDING because no tutorial generation is authorised. No designator identifier changed; no tutorial generation is authorised.

End of tutorials-matrix.
