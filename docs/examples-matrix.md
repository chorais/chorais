# Examples Matrix — Documentation Designator Catalogue (DOC-EX)

**Purpose.** Catalogue of focused, executable Chord/Chorais examples designators. Each designator is a structured planning record — NOT generated documentation. This file is a catalogue and generation instruction source only.

**Not generated content.** No example in this matrix has been written. A future `docs-examples` skill (NOT YET IMPLEMENTED — its implementation is NOT commissioned by this addendum) will consume these records to produce the actual examples.

**Parent authority.**
- Parent commission: `AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01`
- Addendum: `DOC-MATRIX-01` (Additive Documentation Designator Matrices and Future Documentation-Skill Consumption), recorded 2026-12-14
- Owning future concern: `ECOS-J-DEVELOPER-DOCUMENTATION-01` (future commissioning destination ECOS-J, Plugin Formalisation; NOT YET OPENED)
- Executor: Zed · Date of record: 2026-12-14

**Additive recording rule (addendum §6).** Future workstreams, tranches and programmes SHALL add or update designators here as capabilities are accepted. Identifiers are stable after assignment: never renumbered, never removed, never silently replaced. Corrections must be attributable. Deferred requirements are preserved, not dropped.

**Identifier verification (addendum §3).** The repository (`docs/` and `.fugue/`) was searched for `DOC-EX` / `DOC-WT` / `DOC-TUT` before adoption. No pre-existing assigned identifiers were found — the only occurrences were the addendum's own proposed-convention text. No collision; conventions adopted as proposed.

**Field contract (addendum §4).** Every designator below carries all mandatory fields. Unknown values are explicitly marked `UNRECORDED` — never fabricated.

**Readiness policy (addendum §5).** Realisation-appropriate readiness applies:
- R5 capabilities (WS-1 Execution Foundations; System Probe is the only R5 end-user surface) may support complete executable examples without limitation.
- R4 capabilities (WS3-A, WS3-B) support conceptual/labelled content; generated examples must be clearly labelled as runtime-realised, not end-user operational content.
- `UNRECORDED` realisation (WS-4, CLOSED/ACCEPTED with test evidence) is treated as ≤R4: conceptual/labelled content only.
- EVIDENCE-PENDING placeholders (not realised / not authorised) must never be presented as end-user walkthroughs or examples until R5.

**Evidence chain (addendum §11).** Designator → Capability → Authority acceptance → Chord fixture → Runtime test → Documentation output. Where a link is unavailable, the designator identifies the missing dependency (marked `UNRECORDED`).

---

## Designator index

| ID | Title | Realisation | Generation status |
|---|---|---|---|
| DOC-EX-001 | Basic Scena execution | R5 | READY-FOR-GENERATION |
| DOC-EX-002 | System Probe greet | R5 | READY-FOR-GENERATION |
| DOC-EX-003 | Provider selection | R5 | READY-FOR-GENERATION |
| DOC-EX-004 | Authored invocation arguments | R5 | READY-FOR-GENERATION |
| DOC-EX-005 | Provenance and replay | R5 | READY-FOR-GENERATION |
| DOC-EX-006 | Governance refusal — permission-gated tool invocation | R5 | READY-FOR-GENERATION |
| DOC-EX-007 | Invalid composition — loud parse diagnostics | R5 | READY-FOR-GENERATION |
| DOC-EX-008 | Composition inputs (`inputs.` root) | R4 | READY-FOR-GENERATION |
| DOC-EX-009 | Qualified references (roots vocabulary) | R4 | READY-FOR-GENERATION |
| DOC-EX-010 | Stage-output consumption (`stages.` root) | R4 | READY-FOR-GENERATION |
| DOC-EX-011 | Chained execution | R4 | READY-FOR-GENERATION |
| DOC-EX-012 | Typed references | R4 | READY-FOR-GENERATION |
| DOC-EX-013 | Literal preservation | R4 | READY-FOR-GENERATION |
| DOC-EX-014 | Binding governance — permissions and refusal before execution | R4 | READY-FOR-GENERATION |
| DOC-EX-015 | Error reference (`error.` root) | R4 | READY-FOR-GENERATION |
| DOC-EX-016 | Missing-reference loud failure | R4 | READY-FOR-GENERATION |
| DOC-EX-017 | Sequential versus parallel execution | UNRECORDED | READY-FOR-GENERATION |
| DOC-EX-018 | Parallel ALL | UNRECORDED | READY-FOR-GENERATION |
| DOC-EX-019 | Parallel FIRST | UNRECORDED | READY-FOR-GENERATION |
| DOC-EX-020 | Parallel ANY | UNRECORDED | READY-FOR-GENERATION |
| DOC-EX-021 | Parallel QUORUM | UNRECORDED | READY-FOR-GENERATION |
| DOC-EX-022 | NAMED wait | UNRECORDED | READY-FOR-GENERATION |
| DOC-EX-023 | Aggregate strategy | UNRECORDED | READY-FOR-GENERATION |
| DOC-EX-024 | Timeouts | UNRECORDED | READY-FOR-GENERATION |
| DOC-EX-025 | Empty-scope refusal | UNRECORDED | READY-FOR-GENERATION |
| DOC-EX-026 | Participant attribution | UNRECORDED | READY-FOR-GENERATION |
| DOC-EX-027 | Join-selected results and ANY winner | R4 | READY-FOR-GENERATION |
| DOC-EX-028 | QUORUM-selected results | R4 | READY-FOR-GENERATION |
| DOC-EX-029 | Participant-qualified join results | R4 | READY-FOR-GENERATION |
| DOC-EX-030 | Join-to-tool hand-off | R4 | READY-FOR-GENERATION |
| DOC-EX-031 | Failed and late-participant exclusion | R4 | READY-FOR-GENERATION |
| DOC-EX-032 | Authored stage identity mapping | R4 | READY-FOR-GENERATION |
| DOC-EX-033 | Reserved key protection (`__ws3b_join_results__`) | R4 | READY-FOR-GENERATION |
| DOC-EX-034 | MCP integration (FUTURE PLACEHOLDER) | NOT REALISED | EVIDENCE-PENDING |
| DOC-EX-035 | Basic interpolation (reference → transformation → tool) | R4 | READY-FOR-GENERATION |
| DOC-EX-036 | Chained transformations (authored order) | R4 | READY-FOR-GENERATION |
| DOC-EX-037 | Typed transformations (type-changing filters) | R4 | READY-FOR-GENERATION |
| DOC-EX-038 | Stage-output transformation | R4 | READY-FOR-GENERATION |
| DOC-EX-039 | Join-result transformation | R4 | READY-FOR-GENERATION |
| DOC-EX-040 | Transformation failure (negative) | R4 | READY-FOR-GENERATION |

---

## WS-1 Execution Foundations examples (R5)

### DOC-EX-001 — Basic Scena execution
- **ID:** DOC-EX-001
- **Title:** Basic Scena execution
- **Type:** Example
- **Scenario:** Run the smallest possible valid Scena composition through the CLI and observe execution.
- **Audience:** Developers new to Chord/Chorais.
- **Learning objective:** Author and execute a minimal Scena composition; understand profile/assembly/chorus/scena structure.
- **Capabilities:** Basic Chord composition; canonical execution entry.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-1 Execution Foundations.
- **Realisation:** R5 END-USER-REALISED (WS-1 CLOSED/ACCEPTED).
- **Dependencies:** Installed Chorais CLI; chord-sanity tooling.
- **Fixture references:** `tests/fixtures/scena/minimal.chord`.
- **Runtime evidence:** WS-1 execution tests; `chord-sanity-all` (118/118, 2026-12-14).
- **Expected outcome:** Composition parses and executes; observable run output.
- **Negative cases:** Malformed profile/assembly/chorus structure fails loudly (see DOC-EX-007).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-basic-scena-execution.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01 (future commissioning body; not yet opened).
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS1 closure dispositions.

### DOC-EX-002 — System Probe greet
- **ID:** DOC-EX-002
- **Title:** System Probe greet
- **Type:** Example
- **Scenario:** Invoke the canonical System Probe plugin's greet operation from a Chord composition.
- **Audience:** Developers new to Chorais.
- **Learning objective:** Execute the canonical plugin; observe plugin identity, registry behaviour and observable result.
- **Capabilities:** Canonical plugin execution; System Probe (four operations; greet in focus).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-1.
- **Realisation:** R5 END-USER-REALISED (recorded qualifications: RC-I11-1 plugin identity collision; RC-P4-1 registry precedence).
- **Dependencies:** Registry configuration; System Probe plugin available.
- **Fixture references:** `tests/fixtures/scena/registry.chord`; `tests/fixtures/runtime/ws3a/fa03_probe_authored_input.chord` (probe execution through authored input; WS3-A origin).
- **Runtime evidence:** WS-1 execution tests; `chord-sanity-all`.
- **Expected outcome:** Probe greet returns its expected greeting result.
- **Negative cases:** Unregistered/unknown plugin identity fails with registry diagnostics (RC-P4-1 precedence; RC-I11-1 collision).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-system-probe-greet.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS1 closure dispositions.

### DOC-EX-003 — Provider selection
- **ID:** DOC-EX-003
- **Title:** Provider selection
- **Type:** Example
- **Scenario:** Author provider configuration in Scena and observe provider identity being honoured at execution.
- **Audience:** Developers configuring providers.
- **Learning objective:** Configure provider identity and understand provider resolution.
- **Capabilities:** Provider identity and arguments; Scena providers block.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-1.
- **Realisation:** R5 END-USER-REALISED.
- **Dependencies:** Provider configuration available.
- **Fixture references:** `tests/fixtures/scena/providers.chord`.
- **Runtime evidence:** WS-1 execution tests; `chord-sanity-all`.
- **Expected outcome:** Execution honours the configured provider identity.
- **Negative cases:** Invalid provider configuration fails validation.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-provider-selection.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS1 closure dispositions.

### DOC-EX-004 — Authored invocation arguments
- **ID:** DOC-EX-004
- **Title:** Authored invocation arguments
- **Type:** Example
- **Scenario:** Author arguments on a tool invocation and observe them carried through to the plugin.
- **Audience:** Developers writing Chord compositions.
- **Learning objective:** Author invocation arguments; understand argument carriage and provider-argument interaction.
- **Capabilities:** Provider identity and arguments; tool-stage invocation.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-1.
- **Realisation:** R5 END-USER-REALISED.
- **Dependencies:** DOC-EX-002 (System Probe surface).
- **Fixture references:** `tests/fixtures/runtime/ws3a/fa03_probe_authored_input.chord`.
- **Runtime evidence:** WS-1 execution tests; System Probe end-to-end SP-A1..SP-A4 (independent subprocess, `tests/unit/test_ws3a_system_probe_sp_a.py`).
- **Expected outcome:** Authored arguments reach the probe and shape its result.
- **Negative cases:** Invalid arguments fail with typed diagnostics.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-authored-invocation-arguments.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS1 closure dispositions.

### DOC-EX-005 — Provenance and replay
- **ID:** DOC-EX-005
- **Title:** Provenance and replay
- **Type:** Example
- **Scenario:** Execute a composition, inspect its provenance record, and replay the execution.
- **Audience:** Developers and operators verifying reproducibility.
- **Learning objective:** Understand provenance capture and deterministic replay.
- **Capabilities:** Provenance and replay.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-1.
- **Realisation:** R5 END-USER-REALISED.
- **Dependencies:** DOC-EX-001 (a runnable composition).
- **Fixture references:** UNRECORDED (no dedicated provenance fixture path known; use any executable fixture, e.g. `tests/fixtures/scena/minimal.chord`).
- **Runtime evidence:** WS-1 execution tests; `chord-sanity-all`.
- **Expected outcome:** Provenance record available post-run; replay reproduces the execution.
- **Negative cases:** UNRECORDED (provenance-corruption diagnostics not evidenced in verified facts).
- **Generation status:** READY-FOR-GENERATION (fixture-specific replay demonstration to be derived by the future skill).
- **Destination:** `docs/examples/chord-example-provenance-and-replay.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS1 closure dispositions.

### DOC-EX-006 — Governance refusal — permission-gated tool invocation
- **ID:** DOC-EX-006
- **Title:** Governance refusal — permission-gated tool invocation
- **Type:** Example
- **Scenario:** Author a permission-gated tool invocation outside its permitted envelope and observe the governance refusal with refusal diagnostics.
- **Audience:** Developers learning Chorais governance.
- **Learning objective:** Understand permission gating and refusal diagnostics; recognise that refusal is the correct governed behaviour.
- **Capabilities:** Governance refusal (permission-gated tool invocation, refusal diagnostics).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-1.
- **Realisation:** R5 END-USER-REALISED.
- **Dependencies:** Governance/permission configuration.
- **Fixture references:** `tests/fixtures/scena/safety.chord`; `tests/fixtures/scena/allow_deny.chord`.
- **Runtime evidence:** WS-1 execution tests; `chord-sanity-all`.
- **Expected outcome:** Invocation refused with explicit refusal diagnostics.
- **Negative cases:** This is the negative case; permitted invocations proceed (contrast with DOC-EX-030).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-governance-refusal.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS1 closure dispositions.

### DOC-EX-007 — Invalid composition — loud parse diagnostics
- **ID:** DOC-EX-007
- **Title:** Invalid composition — loud parse diagnostics
- **Type:** Example (negative-path)
- **Scenario:** Feed deliberately invalid Chord/Scena source and observe loud, typed parser diagnostics.
- **Audience:** All developers; establishes the loud-failure norm early.
- **Learning objective:** Recognise that invalid input never silently passes; learn the diagnostic style.
- **Capabilities:** Loud parser diagnostics; conformance posture.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-1.
- **Realisation:** R5 END-USER-REALISED.
- **Dependencies:** None beyond CLI.
- **Fixture references:** `tests/fixtures/scena/invalid/` (negative parser fixtures: `allow_deny_conflict.chord`, `allow_deny_invalid_pattern.chord`, `allow_duplicate_pattern.chord`, `ingress_invalid_exposure.chord`, `ingress_missing_exposure.chord`, `ingress_non_scalar_field.chord`, `registry_invalid_overlay_path.chord`, `resources_compute_cores_zero.chord`, `resources_memory_limit_invalid.chord`, `run_invalid_version.chord`, `run_unknown_chorus.chord`).
- **Runtime evidence:** WS-1 execution tests; `tests/unit/test_chord_sanity_negative_conformance.py`; `chord-sanity-all`.
- **Expected outcome:** Each invalid fixture fails with a typed diagnostic; nothing executes.
- **Negative cases:** Entire designator is negative-path content.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-invalid-composition-diagnostics.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS1 closure dispositions.

---

## WS3-A Reference Resolution examples (R4)

### DOC-EX-008 — Composition inputs (`inputs.` root)
- **ID:** DOC-EX-008
- **Title:** Composition inputs (inputs. root)
- **Type:** Example
- **Scenario:** Author composition inputs and consume them via the `inputs.` root.
- **Audience:** Developers writing parameterised compositions.
- **Learning objective:** Understand composition inputs and reference resolution.
- **Capabilities:** Composition inputs (`inputs.` root); qualified references.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-A Reference Resolution.
- **Realisation:** R4 RUNTIME-REALISED (WS3-A accepted and complete; C-8a CLOSED). Not an R5 end-user surface — generated example must be labelled runtime-realised, conceptual/operational.
- **Dependencies:** CLI; WS-1 execution foundation.
- **Fixture references:** `tests/fixtures/runtime/ws3a/fa01_inputs_reference.chord`.
- **Runtime evidence:** `tests/unit/test_ws3a_binding_realisation.py` conformance C8A-01..C8A-10; System Probe SP-A1..SP-A4 (`tests/unit/test_ws3a_system_probe_sp_a.py`, independent subprocess); `chord-sanity-all`.
- **Expected outcome:** Authored input resolved and consumed at runtime.
- **Negative cases:** Missing input fails loudly pre-execution (see DOC-EX-016).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-composition-inputs.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01; acceptance AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01.

### DOC-EX-009 — Qualified references (roots vocabulary)
- **ID:** DOC-EX-009
- **Title:** Qualified references (roots vocabulary)
- **Type:** Example
- **Scenario:** Use qualified references across the roots vocabulary (`inputs.`, `stages.`, `joins.`, `memory.`, `error.`).
- **Audience:** Developers writing multi-part compositions.
- **Learning objective:** Understand the qualified-reference roots vocabulary and its scope.
- **Capabilities:** Qualified references (`inputs.`/`stages.`/`joins.`/`memory.`/`error.`). Note: `joins.` consumption realises in WS3-B; `memory.` consumption is deferred to WS3-D (NOT OPENED).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-A.
- **Realisation:** R4 RUNTIME-REALISED (labelled conceptual/operational content; `memory.` portion must be marked deferred).
- **Dependencies:** DOC-EX-008.
- **Fixture references:** `tests/fixtures/runtime/ws3a/fa01_inputs_reference.chord`; `tests/fixtures/runtime/ws3a/fa02_stage_output_reference.chord`.
- **Runtime evidence:** `test_ws3a_binding_realisation.py` C8A-01..C8A-10; `chord-sanity-all`.
- **Expected outcome:** Qualified references resolve per root.
- **Negative cases:** Unknown root or unresolvable reference fails loudly pre-execution.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-qualified-references.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01.

### DOC-EX-010 — Stage-output consumption (`stages.` root)
- **ID:** DOC-EX-010
- **Title:** Stage-output consumption (stages. root)
- **Type:** Example
- **Scenario:** Consume a prior stage's output via the `stages.` root.
- **Audience:** Developers building multi-stage compositions.
- **Learning objective:** Pass data forward between stages.
- **Capabilities:** Stage-output consumption (`stages.` root).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-A.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-001.
- **Fixture references:** `tests/fixtures/runtime/ws3a/fa02_stage_output_reference.chord`; `tests/fixtures/runtime/ws3a/fa04_chained_execution.chord`.
- **Runtime evidence:** `test_ws3a_binding_realisation.py` C8A-01..C8A-10; `chord-sanity-all`.
- **Expected outcome:** Downstream stage consumes upstream stage output.
- **Negative cases:** Referencing a non-existent stage output fails loudly pre-execution.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-stage-output-references.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01.

### DOC-EX-011 — Chained execution
- **ID:** DOC-EX-011
- **Title:** Chained execution
- **Type:** Example
- **Scenario:** Build a multi-stage chain where each stage consumes the previous stage's output.
- **Audience:** Developers building pipelines.
- **Learning objective:** Compose chained stage execution end to end.
- **Capabilities:** Stage-output consumption; chained execution.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-A.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-010.
- **Fixture references:** `tests/fixtures/runtime/ws3a/fa04_chained_execution.chord`.
- **Runtime evidence:** `test_ws3a_binding_realisation.py` C8A-01..C8A-10; `chord-sanity-all`.
- **Expected outcome:** Whole chain executes with data flowing forward.
- **Negative cases:** Any broken link in the chain fails loudly pre-execution.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-chained-execution.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01.

### DOC-EX-012 — Typed references
- **ID:** DOC-EX-012
- **Title:** Typed references
- **Type:** Example
- **Scenario:** Author a typed reference and observe type-aware resolution.
- **Audience:** Developers needing typed composition data.
- **Learning objective:** Understand typed reference resolution.
- **Capabilities:** Typed references.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-A.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-008.
- **Fixture references:** `tests/fixtures/runtime/ws3a/fa05_typed_reference.chord`.
- **Runtime evidence:** `test_ws3a_binding_realisation.py` C8A-01..C8A-10; `chord-sanity-all`.
- **Expected outcome:** Typed reference resolves with its declared type respected.
- **Negative cases:** Type-mismatched resolution fails loudly (diagnostic detail UNRECORDED).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-typed-references.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01.

### DOC-EX-013 — Literal preservation
- **ID:** DOC-EX-013
- **Title:** Literal preservation
- **Type:** Example
- **Scenario:** Author literal values that resemble reference syntax and observe them preserved as literals.
- **Audience:** All developers.
- **Learning objective:** Distinguish literals from references; trust literal fidelity.
- **Capabilities:** Literal preservation.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-A.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-008.
- **Fixture references:** `tests/fixtures/runtime/ws3a/fa06_literal_preservation.chord`.
- **Runtime evidence:** `test_ws3a_binding_realisation.py` C8A-01..C8A-10; `chord-sanity-all`.
- **Expected outcome:** Literals pass through unmodified.
- **Negative cases:** UNRECORDED (no dedicated negative fixture known).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-literal-preservation.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01.

### DOC-EX-014 — Binding governance — permissions and refusal before execution
- **ID:** DOC-EX-014
- **Title:** Binding governance — permissions and refusal before execution
- **Type:** Example
- **Scenario:** Author binding-root permission metadata; attempt an unauthorised binding and observe refusal before any execution.
- **Audience:** Developers learning binding governance.
- **Learning objective:** Understand binding-root permissions, pre-execution refusal and reserved-key protection.
- **Capabilities:** Binding governance (binding-root permissions; refusal before execution; reserved-key protection).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-A.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-008; DOC-EX-006 for the WS-1 refusal contrast.
- **Fixture references:** `tests/fixtures/runtime/ws3a/fa07_governance_metadata.chord`.
- **Runtime evidence:** `test_ws3a_binding_realisation.py` C8A-01..C8A-10; `chord-sanity-all`.
- **Expected outcome:** Authorised binding proceeds; unauthorised binding refused before execution with diagnostics.
- **Negative cases:** This designator's core content is the refusal path; also reserved-key binding attempts are refused.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-binding-governance.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01.

### DOC-EX-015 — Error reference (`error.` root)
- **ID:** DOC-EX-015
- **Title:** Error reference (error. root)
- **Type:** Example
- **Scenario:** Consume error information via the `error.` root in a composition that handles a failure.
- **Audience:** Developers building failure-aware compositions.
- **Learning objective:** Understand error-root references and explicit failure surfacing.
- **Capabilities:** Error references (`error.` root).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-A.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-008.
- **Fixture references:** `tests/fixtures/runtime/ws3a/fa08_error_reference.chord`.
- **Runtime evidence:** `test_ws3a_binding_realisation.py` C8A-01..C8A-10; `chord-sanity-all`.
- **Expected outcome:** Error information explicitly surfaced via `error.`; never silently serialised.
- **Negative cases:** UNRECORDED (dedicated negative diagnostic detail not evidenced in verified facts).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-error-reference.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01.

### DOC-EX-016 — Missing-reference loud failure
- **ID:** DOC-EX-016
- **Title:** Missing-reference loud failure
- **Type:** Example (negative-path)
- **Scenario:** Reference a nonexistent input/stage/join and observe explicit pre-execution diagnostics.
- **Audience:** All developers.
- **Learning objective:** Internalise that unresolved references never silently serialise.
- **Capabilities:** Missing-reference loud failure (explicit pre-execution diagnostics).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-A.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-008.
- **Fixture references:** UNRECORDED (no dedicated negative fixture path known; derive a broken variant of `tests/fixtures/runtime/ws3a/fa01_inputs_reference.chord` at generation time).
- **Runtime evidence:** `test_ws3a_binding_realisation.py` C8A-01..C8A-10.
- **Expected outcome:** Execution refuses pre-run with explicit unresolved-reference diagnostics.
- **Negative cases:** Entire designator is negative-path content.
- **Generation status:** READY-FOR-GENERATION (negative fixture must be derived; dependency identified per addendum §11).
- **Destination:** `docs/examples/chord-example-missing-reference-failure.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01.

---

## WS-4 Parallelism and Coordination examples (realisation UNRECORDED — treat as ≤R4)

> Fixture note: no dedicated join-result fixtures existed before WS3-B. No fixture paths are guessed; the fixture dependency is identified per addendum §11. Runtime evidence is the WS-4 test families.

### DOC-EX-017 — Sequential versus parallel execution
- **ID:** DOC-EX-017
- **Title:** Sequential versus parallel execution
- **Type:** Example
- **Scenario:** Contrast sequential stage execution with parallel execution of the same work.
- **Audience:** Developers learning coordination semantics.
- **Learning objective:** Recognise when work runs sequentially versus in parallel.
- **Capabilities:** Sequential vs parallel execution.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-4 Parallelism and Coordination.
- **Realisation:** UNRECORDED (WS-4 CLOSED/ACCEPTED with runtime test evidence; explicit R-level not stated in the verified capability facts). Treat as ≤R4 conceptual/labelled content — no complete end-user walkthrough claims.
- **Dependencies:** DOC-EX-001; WS-1 execution foundation.
- **Fixture references:** UNRECORDED (no dedicated WS-4 fixture path known).
- **Runtime evidence:** WS-4 parallel/concurrency test families (`tests/unit/test_ws4_runtime_loop_parallel.py`, `tests/unit/test_ws4_stage_executor_parallel.py`); `chord-sanity-all`.
- **Expected outcome:** Same composition shape demonstrates both execution modes with observable ordering.
- **Negative cases:** UNRECORDED.
- **Generation status:** READY-FOR-GENERATION (fixture derivation required — dependency identified).
- **Destination:** `docs/examples/chord-example-sequential-vs-parallel.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-* dispositions (incl. WS4-STRATEGY-SEMANTICS-DETERMINATION-01).

### DOC-EX-018 — Parallel ALL
- **ID:** DOC-EX-018
- **Title:** Parallel ALL
- **Type:** Example
- **Scenario:** Run a parallel scope under the ALL strategy and observe all participants completing.
- **Audience:** Developers learning coordination semantics.
- **Learning objective:** Use ALL and predict its completion semantics.
- **Capabilities:** Parallel execution; ALL strategy.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-4.
- **Realisation:** UNRECORDED (as DOC-EX-017; ≤R4 labelled content).
- **Dependencies:** DOC-EX-017.
- **Fixture references:** UNRECORDED.
- **Runtime evidence:** WS-4 parallel test families (`tests/unit/test_ws4_*.py`); `chord-sanity-all`.
- **Expected outcome:** All participants complete; combined results available.
- **Negative cases:** A failed participant fails the ALL scope.
- **Generation status:** READY-FOR-GENERATION (fixture derivation required — dependency identified).
- **Destination:** `docs/examples/chord-example-parallel-all.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-* dispositions.

### DOC-EX-019 — Parallel FIRST
- **ID:** DOC-EX-019
- **Title:** Parallel FIRST
- **Type:** Example
- **Scenario:** Run a parallel scope under the FIRST strategy and observe the first completing participant winning.
- **Audience:** Developers learning coordination semantics.
- **Learning objective:** Use FIRST and predict winner semantics.
- **Capabilities:** Parallel execution; FIRST strategy.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-4.
- **Realisation:** UNRECORDED (≤R4 labelled content).
- **Dependencies:** DOC-EX-017.
- **Fixture references:** UNRECORDED.
- **Runtime evidence:** WS-4 parallel test families (`tests/unit/test_ws4_*.py`); `chord-sanity-all`.
- **Expected outcome:** First successful participant's result is the scope result.
- **Negative cases:** UNRECORDED.
- **Generation status:** READY-FOR-GENERATION (fixture derivation required — dependency identified).
- **Destination:** `docs/examples/chord-example-parallel-first.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-* dispositions.

### DOC-EX-020 — Parallel ANY
- **ID:** DOC-EX-020
- **Title:** Parallel ANY
- **Type:** Example
- **Scenario:** Run a parallel scope under the ANY strategy and observe success on first successful participant.
- **Audience:** Developers learning coordination semantics.
- **Learning objective:** Use ANY; distinguish it from FIRST.
- **Capabilities:** Parallel execution; ANY strategy.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-4.
- **Realisation:** UNRECORDED (≤R4 labelled content).
- **Dependencies:** DOC-EX-019.
- **Fixture references:** UNRECORDED (WS3-B reference fixture `tests/fixtures/runtime/ws3b/fb01_any_winner_reference.chord` exercises ANY winner consumption downstream — WS3-B origin).
- **Runtime evidence:** WS-4 parallel test families (`tests/unit/test_ws4_*.py`); `chord-sanity-all`.
- **Expected outcome:** Scope succeeds once any participant succeeds.
- **Negative cases:** All participants failing fails the scope.
- **Generation status:** READY-FOR-GENERATION (fixture derivation required — dependency identified).
- **Destination:** `docs/examples/chord-example-parallel-any.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-* dispositions.

### DOC-EX-021 — Parallel QUORUM
- **ID:** DOC-EX-021
- **Title:** Parallel QUORUM
- **Type:** Example
- **Scenario:** Run a parallel scope under a QUORUM threshold and observe threshold-gated success.
- **Audience:** Developers building resilient scopes.
- **Learning objective:** Use QUORUM; predict pass/fail at threshold boundaries.
- **Capabilities:** Parallel execution; QUORUM strategy.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-4.
- **Realisation:** UNRECORDED (≤R4 labelled content).
- **Dependencies:** DOC-EX-020.
- **Fixture references:** UNRECORDED (WS3-B reference fixture `tests/fixtures/runtime/ws3b/fb02_quorum_selected_results.chord` exercises QUORUM-selected consumption downstream — WS3-B origin).
- **Runtime evidence:** WS-4 parallel test families (`tests/unit/test_ws4_*.py`); `chord-sanity-all`.
- **Expected outcome:** Scope succeeds when the quorum threshold is met; fails otherwise.
- **Negative cases:** Below-threshold completion fails the scope.
- **Generation status:** READY-FOR-GENERATION (fixture derivation required — dependency identified).
- **Destination:** `docs/examples/chord-example-parallel-quorum.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-* dispositions (incl. WS4-STRATEGY-SEMANTICS-DETERMINATION-01).

### DOC-EX-022 — NAMED wait
- **ID:** DOC-EX-022
- **Title:** NAMED wait
- **Type:** Example
- **Scenario:** Coordinate stages by waiting on a named participant.
- **Audience:** Developers building coordinated scopes.
- **Learning objective:** Use NAMED wait for targeted synchronisation.
- **Capabilities:** NAMED wait.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-4.
- **Realisation:** UNRECORDED (≤R4 labelled content).
- **Dependencies:** DOC-EX-017.
- **Fixture references:** UNRECORDED (named-aggregate behaviour exercised in `tests/unit/test_c7a_named_aggregate.py`).
- **Runtime evidence:** WS-4 wait-semantics tests (`tests/unit/test_ws4_wait_semantics_w2.py`, `tests/unit/test_c7a_named_aggregate.py`); `chord-sanity-all`.
- **Expected outcome:** Execution proceeds once the named participant completes.
- **Negative cases:** Waiting on an unknown/unreachable name fails loudly.
- **Generation status:** READY-FOR-GENERATION (fixture derivation required — dependency identified).
- **Destination:** `docs/examples/chord-example-named-wait.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-* dispositions.

### DOC-EX-023 — Aggregate strategy
- **ID:** DOC-EX-023
- **Title:** Aggregate strategy
- **Type:** Example
- **Scenario:** Apply an aggregate strategy to a parallel scope and observe the aggregated result.
- **Audience:** Developers building result-combining scopes.
- **Learning objective:** Understand aggregate result shaping (WS4-STRATEGY-SEMANTICS-DETERMINATION-01).
- **Capabilities:** Aggregate strategy.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-4.
- **Realisation:** UNRECORDED (≤R4 labelled content).
- **Dependencies:** DOC-EX-018.
- **Fixture references:** UNRECORDED.
- **Runtime evidence:** `tests/unit/test_aggregate_strategy.py`; `tests/unit/test_g3_parallel_aggregate.py`; `chord-sanity-all`.
- **Expected outcome:** Aggregated result reflects the declared strategy.
- **Negative cases:** Invalid aggregate configuration fails loudly.
- **Generation status:** READY-FOR-GENERATION (fixture derivation required — dependency identified).
- **Destination:** `docs/examples/chord-example-aggregate-strategy.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01.

### DOC-EX-024 — Timeouts
- **ID:** DOC-EX-024
- **Title:** Timeouts
- **Type:** Example
- **Scenario:** Author timeout behaviour on a parallel scope and observe timeout enforcement.
- **Audience:** Developers building bounded scopes.
- **Learning objective:** Configure and predict timeout behaviour.
- **Capabilities:** Timeouts.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-4.
- **Realisation:** UNRECORDED (≤R4 labelled content).
- **Dependencies:** DOC-EX-018.
- **Fixture references:** UNRECORDED (timeout modes exercised in `tests/unit/test_ws4_timeout_modes_t3.py`; `tests/unit/test_lst_level_s_timeout.py`).
- **Runtime evidence:** `tests/unit/test_ws4_timeout_modes_t3.py`; `chord-sanity-all`.
- **Expected outcome:** Overrunning participants are bounded by the declared timeout.
- **Negative cases:** Timeout expiry yields the declared timeout outcome; late participants never presented as successful results (see DOC-EX-031).
- **Generation status:** READY-FOR-GENERATION (fixture derivation required — dependency identified).
- **Destination:** `docs/examples/chord-example-timeouts.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-* dispositions.

### DOC-EX-025 — Empty-scope refusal
- **ID:** DOC-EX-025
- **Title:** Empty-scope refusal
- **Type:** Example (negative-path)
- **Scenario:** Author a parallel scope with no participants and observe the loud refusal.
- **Audience:** All developers.
- **Learning objective:** Learn that empty scopes are refused, never silently executed.
- **Capabilities:** Empty-scope refusal.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-4.
- **Realisation:** UNRECORDED (≤R4 labelled content).
- **Dependencies:** DOC-EX-017.
- **Fixture references:** UNRECORDED.
- **Runtime evidence:** WS-4 parallel/concurrency test families; `chord-sanity-all`.
- **Expected outcome:** Empty scope refused with explicit diagnostics.
- **Negative cases:** Entire designator is negative-path content.
- **Generation status:** READY-FOR-GENERATION (fixture derivation required — dependency identified).
- **Destination:** `docs/examples/chord-example-empty-scope-refusal.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-* dispositions.

### DOC-EX-026 — Participant attribution
- **ID:** DOC-EX-026
- **Title:** Participant attribution
- **Type:** Example
- **Scenario:** Observe per-participant attribution in a parallel scope's outcome.
- **Audience:** Developers building observable scopes.
- **Learning objective:** Attribute results and failures to specific participants.
- **Capabilities:** Participant attribution.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-4.
- **Realisation:** UNRECORDED (≤R4 labelled content).
- **Dependencies:** DOC-EX-018.
- **Fixture references:** UNRECORDED (participant-qualified consumption downstream in `tests/fixtures/runtime/ws3b/fb03_participant_qualified_reference.chord` — WS3-B origin).
- **Runtime evidence:** WS-4 parallel/concurrency test families; `chord-sanity-all`.
- **Expected outcome:** Each participant's outcome is individually attributable.
- **Negative cases:** Failed/abandoned participants are attributed as such, never as successful.
- **Generation status:** READY-FOR-GENERATION (fixture derivation required — dependency identified).
- **Destination:** `docs/examples/chord-example-participant-attribution.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-* dispositions.

---

## WS3-B Join Results examples (R4)

### DOC-EX-027 — Join-selected results and ANY winner
- **ID:** DOC-EX-027
- **Title:** Join-selected results and ANY winner
- **Type:** Example
- **Scenario:** Consume `joins.<join_id>.selected` and `joins.<join_id>.winner` from an ANY join.
- **Audience:** Developers consuming parallel results.
- **Learning objective:** Understand join-selected results and winner semantics where defined.
- **Capabilities:** `joins.` root; join-selected results; winner.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-B Join Results.
- **Realisation:** R4 RUNTIME-REALISED (WS3-B accepted and complete; C-8b CLOSED). Labelled content — not an R5 end-user surface.
- **Dependencies:** DOC-EX-020 (ANY strategy); DOC-EX-009 (roots vocabulary).
- **Fixture references:** `tests/fixtures/runtime/ws3b/fb01_any_winner_reference.chord`.
- **Runtime evidence:** `tests/unit/test_ws3b_join_result_binding.py` conformance C8B-01..C8B-12; System Probe SP-B1..SP-B5 (`tests/unit/test_ws3b_system_probe_sp_b.py`); `chord-sanity-all`.
- **Expected outcome:** Selected result and winner resolve as defined by the join.
- **Negative cases:** Winner undefined where the join semantics do not define one (NB-family diagnostics).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-join-selected-results.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01; acceptance AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-ACCEPTANCE-DISPOSITION-01 (D-2 C-8b CLOSED; D-3 R4 RUNTIME-REALISED).

### DOC-EX-028 — QUORUM-selected results
- **ID:** DOC-EX-028
- **Title:** QUORUM-selected results
- **Type:** Example
- **Scenario:** Consume `joins.<join_id>.selected` from a QUORUM join.
- **Audience:** Developers consuming quorum results.
- **Learning objective:** Understand selected-result sets under QUORUM.
- **Capabilities:** `joins.` root; QUORUM-selected results.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-B.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-021; DOC-EX-027.
- **Fixture references:** `tests/fixtures/runtime/ws3b/fb02_quorum_selected_results.chord`.
- **Runtime evidence:** `test_ws3b_join_result_binding.py` C8B-01..C8B-12; `chord-sanity-all`.
- **Expected outcome:** The quorum-eligible selected set is exposed.
- **Negative cases:** Below-quorum scope never exposes results (see DOC-EX-031).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-quorum-selected-results.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01.

### DOC-EX-029 — Participant-qualified join results
- **ID:** DOC-EX-029
- **Title:** Participant-qualified join results
- **Type:** Example
- **Scenario:** Consume `joins.<join_id>.participants.<participant_id>` for individual participants.
- **Audience:** Developers needing per-participant results.
- **Learning objective:** Address individual participant results through the joins root.
- **Capabilities:** Participant-qualified results (`joins.<join_id>.participants.<participant_id>`).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-B.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-026; DOC-EX-027.
- **Fixture references:** `tests/fixtures/runtime/ws3b/fb03_participant_qualified_reference.chord`.
- **Runtime evidence:** `test_ws3b_join_result_binding.py` C8B-01..C8B-12; `chord-sanity-all`.
- **Expected outcome:** Each successful participant's result individually addressable.
- **Negative cases:** Failed/refused/abandoned/late participants never exposed as successful results (NB-01..NB-10).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-participant-qualified-results.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01.

### DOC-EX-030 — Join-to-tool hand-off
- **ID:** DOC-EX-030
- **Title:** Join-to-tool hand-off
- **Type:** Example
- **Scenario:** Feed a join's selected result into a downstream tool stage.
- **Audience:** Developers building tool pipelines.
- **Learning objective:** Wire join results into tool invocations.
- **Capabilities:** Join-to-tool hand-off; `joins.` root; tool stages.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-B.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-027; DOC-EX-002.
- **Fixture references:** `tests/fixtures/runtime/ws3b/fb04_join_to_tool_handoff.chord`; `tests/fixtures/runtime/plugins/system_probe_reference.chord`.
- **Runtime evidence:** `test_ws3b_join_result_binding.py` C8B-01..C8B-12; System Probe SP-B1..SP-B5; `chord-sanity-all`.
- **Expected outcome:** Join result flows into the downstream tool invocation.
- **Negative cases:** Hand-off to an ungoverned tool is refused (governance path, see DOC-EX-006/DOC-EX-014).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-join-to-tool-handoff.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01.

### DOC-EX-031 — Failed and late-participant exclusion
- **ID:** DOC-EX-031
- **Title:** Failed and late-participant exclusion
- **Type:** Example (negative-path)
- **Scenario:** Run a join where some participants fail, are refused, are abandoned or finish late; observe that none are exposed as successful results.
- **Audience:** Developers reasoning about join trustworthiness.
- **Learning objective:** Understand eligibility derived from authoritative join_evidence.
- **Capabilities:** Eligibility from authoritative join_evidence; failed/refused/abandoned/late exclusion.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-B.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-027; DOC-EX-024.
- **Fixture references:** UNRECORDED (negative-path coverage via `tests/unit/test_ws3b_join_result_binding.py` negative-path NB-01..NB-10 against fixtures `fb01`–`fb04`; no dedicated negative fixture file known).
- **Runtime evidence:** Negative-path NB-01..NB-10 (`tests/unit/test_ws3b_join_result_binding.py`); `chord-sanity-all`.
- **Expected outcome:** Only eligible participants appear as successful results.
- **Negative cases:** Entire designator is negative-path content.
- **Generation status:** READY-FOR-GENERATION (negative fixture derivation required — dependency identified).
- **Destination:** `docs/examples/chord-example-failed-participant-exclusion.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01.

### DOC-EX-032 — Authored stage identity mapping
- **ID:** DOC-EX-032
- **Title:** Authored stage identity mapping
- **Type:** Example
- **Scenario:** Author explicit stage identity and observe joins attribute results to authored identity — never a silent `stage_` fallback.
- **Audience:** Developers authoring named stages.
- **Learning objective:** Understand authored stage identity in join attribution.
- **Capabilities:** Authored stage identity mapping (no silent `stage_` fallback).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-B.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-029.
- **Fixture references:** `tests/fixtures/runtime/ws3b/fb03_participant_qualified_reference.chord`; `tests/fixtures/runtime/ws3b/fb04_join_to_tool_handoff.chord` (specific mapping fixture UNRECORDED).
- **Runtime evidence:** `test_ws3b_join_result_binding.py` C8B-01..C8B-12; `chord-sanity-all`.
- **Expected outcome:** Results attributed under authored stage identity.
- **Negative cases:** UNRECORDED (fallback-prevention diagnostics detail not evidenced in verified facts).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-stage-identity-mapping.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01.

### DOC-EX-033 — Reserved key protection (`__ws3b_join_results__`)
- **ID:** DOC-EX-033
- **Title:** Reserved key protection (`__ws3b_join_results__`)
- **Type:** Example (negative-path)
- **Scenario:** Attempt to author a binding against the reserved key `__ws3b_join_results__` and observe the loud refusal.
- **Audience:** Developers learning reserved vocabulary.
- **Learning objective:** Recognise reserved runtime keys and their protection.
- **Capabilities:** Reserved key `__ws3b_join_results__` protection.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-B.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-014 (binding governance contrast).
- **Fixture references:** UNRECORDED (protected-key refusal exercised in `test_ws3b_join_result_binding.py` NB-family; no dedicated negative fixture file known).
- **Runtime evidence:** Negative-path NB-01..NB-10 (`tests/unit/test_ws3b_join_result_binding.py`); `chord-sanity-all`.
- **Expected outcome:** Reserved-key binding refused before execution.
- **Negative cases:** Entire designator is negative-path content.
- **Generation status:** READY-FOR-GENERATION (negative fixture derivation required — dependency identified).
- **Destination:** `docs/examples/chord-example-reserved-key-protection.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01.

---

## Future placeholder (DM-D6)

### DOC-EX-034 — MCP integration (FUTURE PLACEHOLDER)
- **ID:** DOC-EX-034
- **Title:** MCP integration (placeholder)
- **Type:** Example
- **Scenario:** UNRECORDED (MCP integration is NOT AUTHORISED; no capability has been designed or realised).
- **Audience:** UNRECORDED.
- **Learning objective:** UNRECORDED.
- **Capabilities:** MCP integration — NOT AUTHORISED.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / future MCP integration work (not opened).
- **Realisation:** NOT REALISED (deferred — not authorised). May not be presented as end-user content until R5.
- **Dependencies:** None yet — capability not authorised.
- **Fixture references:** NONE (unrealised).
- **Runtime evidence:** NONE (unrealised).
- **Expected outcome:** UNRECORDED.
- **Negative cases:** UNRECORDED.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/chord-example-mcp-integration.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01 — ADDENDUM DOC-MATRIX-01 §9.

### DOC-EX-035 — Basic interpolation (reference → transformation → tool)
- **ID:** DOC-EX-035
- **Title:** Basic interpolation (reference → transformation → tool)
- **Type:** Example
- **Scenario:** Author `${inputs.query | upper}` as a tool argument and observe the transformed value — not the raw input — reach the invocation.
- **Audience:** Developers authoring first transformations.
- **Learning objective:** Understand that references resolve through the WS3-A contract before the declared filter applies, and the transformed value is what the consuming tool receives.
- **Capabilities:** Reference resolution (WS3-A contract); FilterRegistry builtins; transformation-before-consumption ordering.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-C.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-008, DOC-EX-009.
- **Fixture references:** `tests/fixtures/runtime/ws3c/fc01_input_reference_transform.chord`.
- **Runtime evidence:** `test_ws3c_interpolator_realisation.py` INT-01, SP-C1; `test_ws3c_fixture_corpus_fc.py` FC-AC-01..08; `chord-sanity-all` 124/124.
- **Expected outcome:** Transformed value delivered to the tool invocation; `authored_marker` + `transformation` provenance recorded on the resolved binding.
- **Negative cases:** Missing reference fails before transformation (DOC-EX-016, INT-05).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-basic-interpolation.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01.

### DOC-EX-036 — Chained transformations (authored order)
- **ID:** DOC-EX-036
- **Title:** Chained transformations (authored order)
- **Type:** Example
- **Scenario:** Author `${inputs.query | trim | upper}` and observe both filters apply left-to-right in declared order.
- **Audience:** Developers composing transformation chains.
- **Learning objective:** Understand ordered application — no implicit reordering; provenance records the authored chain.
- **Capabilities:** Ordered filter chains; transformation provenance (`authored_marker`, `transformation.filters`).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-C.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-035.
- **Fixture references:** `tests/fixtures/runtime/ws3c/fc02_chained_transformations.chord`.
- **Runtime evidence:** `test_ws3c_interpolator_realisation.py` INT-03, SP-C4; `test_ws3c_fixture_corpus_fc.py` fc02 runtime test; `chord-sanity-all`.
- **Expected outcome:** Value passes through the authored chain in order; chain recorded in provenance.
- **Negative cases:** Malformed chain expression refused loudly (INT-09).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-chained-transformations.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01.

### DOC-EX-037 — Typed transformations (type-changing filters)
- **ID:** DOC-EX-037
- **Title:** Typed transformations (type-changing filters)
- **Type:** Example
- **Scenario:** Author `${inputs.query | length}` and observe the int result carried to the tool argument with its type recorded.
- **Audience:** Developers reasoning about typed value carriage.
- **Learning objective:** Understand type preservation — a filter may change type only where its contract permits, and the resulting type is recorded in provenance.
- **Capabilities:** Type-changing filters (`length`, `split`); typed carriage; `transformation.output_type` provenance.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-C.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-035; DOC-EX-012 (typed references).
- **Fixture references:** `tests/fixtures/runtime/ws3c/fc03_typed_transformation.chord`.
- **Runtime evidence:** `test_ws3c_interpolator_realisation.py` INT-02, INT-15; `test_ws3c_fixture_corpus_fc.py` fc03 runtime test; `chord-sanity-all`.
- **Expected outcome:** Typed value delivered with correct type; `output_type` recorded.
- **Negative cases:** Invalid input type for the declared filter fails explicitly (INT-04).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-typed-transformation.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01.

### DOC-EX-038 — Stage-output transformation
- **ID:** DOC-EX-038
- **Title:** Stage-output transformation
- **Type:** Example
- **Scenario:** Author `${stages.Echo.delayed_echo.output_text | upper}` and observe the producing stage's recorded output transformed and consumed downstream.
- **Audience:** Developers chaining stages with transformation.
- **Learning objective:** Understand stage-output consumption combined with authored-identity mapping (RC-WS3A-1) — authored `Echo` maps to runtime `stage_Echo`.
- **Capabilities:** `stages.` root; authored stage identity mapping (`identity_source: authored_stage_mapping`); transformation chains.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-C.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-010, DOC-EX-032, DOC-EX-035.
- **Fixture references:** `tests/fixtures/runtime/ws3c/fc04_stage_output_transform.chord`.
- **Runtime evidence:** `test_ws3c_interpolator_realisation.py` INT-12, SP-C2; `test_ws3c_fixture_corpus_fc.py` fc04 runtime test; `chord-sanity-all`.
- **Expected outcome:** Transformed stage output reaches the downstream invocation; identity mapping recorded in provenance.
- **Negative cases:** Unknown stage identity fails explicitly (WS3-A/B established behaviour).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-stage-output-transformation.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01.

### DOC-EX-039 — Join-result transformation
- **ID:** DOC-EX-039
- **Title:** Join-result transformation
- **Type:** Example
- **Scenario:** Author a `joins.` reference with a filter chain and observe the eligible selected participant result transformed and consumed downstream.
- **Audience:** Developers consuming parallel join results.
- **Learning objective:** Understand that eligibility derives from authoritative join evidence before any filter executes — transformation never rescues an ineligible participant.
- **Capabilities:** `joins.` root (WS3-B contract, unchanged); participant-qualified references; transformation on resolved join results.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-C.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-027, DOC-EX-029, DOC-EX-035.
- **Fixture references:** `tests/fixtures/runtime/ws3c/fc05_join_result_transform.chord`.
- **Runtime evidence:** `test_ws3c_interpolator_realisation.py` INT-13, SP-C3; `test_ws3c_fixture_corpus_fc.py` fc05 runtime test; `chord-sanity-all`.
- **Expected outcome:** Eligible selected result transformed and consumed; join provenance preserved.
- **Negative cases:** Ineligible participant not rescued by transformation (INT-13 negative; SP-C/C8B exclusion family).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-join-result-transformation.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01.

### DOC-EX-040 — Transformation failure (negative)
- **ID:** DOC-EX-040
- **Title:** Transformation failure (negative)
- **Type:** Example (negative-path)
- **Scenario:** Author a filter whose input contract is violated (e.g. `join` on a string) and observe explicit failure before the dependent tool executes.
- **Audience:** Developers learning failure semantics.
- **Learning objective:** Understand explicit failure — no silent fallback to the original value; canonical `binding.interpolation.*` diagnostics; refusal before dependent execution.
- **Capabilities:** Failure behaviour (unknown filter, invalid input type, transformation failure); reserved-key protection through chains.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-C.
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-035; contrasts DOC-EX-016 (missing reference).
- **Fixture references:** `tests/fixtures/runtime/ws3c/fc06_runtime_negative_join_type.chord` (runtime negative — parses and lowers; NOT a parser negative).
- **Runtime evidence:** `test_ws3c_interpolator_realisation.py` INT-04, INT-05, INT-06, INT-09, INT-10, INT-14, SP-C5; `test_ws3c_fixture_corpus_fc.py` fc06 runtime test; `chord-sanity-all`.
- **Expected outcome:** Explicit `binding.interpolation.failed` (or canonical equivalent) before dependent execution; no synthetic success.
- **Negative cases:** Entire designator is negative-path content.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-transformation-failure.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01.

---

## Cross-references (addendum §11, DM-AC-10)

| Example | Depends on / relates to |
|---|---|
| DOC-EX-004 | extends DOC-EX-002 |
| DOC-EX-005 | requires DOC-EX-001 |
| DOC-EX-006 | contrasted by DOC-EX-030 (permitted hand-off) |
| DOC-EX-008–DOC-EX-016 | build on DOC-EX-001; WS3-A family chain: 008 → 009 → 010 → 011; 014 contrasts DOC-EX-006; 016 is the negative of 008 |
| DOC-EX-017–DOC-EX-026 | WS-4 family; 018–026 build on 017; 031 is the WS3-B negative of 018/024 |
| DOC-EX-027–DOC-EX-033 | WS3-B family; 027 depends on DOC-EX-020; 028 on 021 + 027; 029 on 026 + 027; 030 on 027 + DOC-EX-002; 033 contrasts DOC-EX-014 |
| DOC-EX-035–DOC-EX-040 | WS3-C family; 035 builds on 008 + 009; 036 on 035; 037 on 035 + 012; 038 on 010 + 032 + 035; 039 on 027 + 029 + 035; 040 contrasts 035 and pairs with 016 |
| Walkthroughs consuming examples | WT-001 (001–007), WT-002 (002, 021), WT-003 (010, 011), WT-004 (020, 021, 027–029) — see `docs/walkthrough-matrix.md` |
| Tutorials consuming examples | TUT-001 (002, 018, 021, WT-001, WT-002), TUT-002 (002–004), TUT-003 (018, 021, 027, 028), TUT-004 (008, 010, 023, 027–030), TUT-007 (006, 014, 030), TUT-008 (001, 003) — see `docs/tutorials-matrix.md` |

---

## Summary

| Generation status | Count |
|---|---|
| READY-FOR-GENERATION | 39 |
| EVIDENCE-PENDING | 1 |
| DESIGNATED | 0 |
| GENERATED | 0 |
| VALIDATED | 0 |
| PUBLISHED | 0 |
| **Total designators** | **40** |

Corpus status at record date: `chord-sanity-all` 124/124 (2026-12-14, WS3-C gate); full unit suite 10,398 passed / 12 skipped / 0 failed (WS3-C gate).

End of examples-matrix.
