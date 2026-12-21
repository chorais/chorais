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

**WS5-B parallel-persona update (2026-12-16).** The WS5-B parallel-persona phase (AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01 and successors, through the P4 authored end-to-end commission) realised Chord-authored parallel persona participation — Level-I persona-row carriage, Level-S deferred persona-participant execution through the existing WS-4 coordinator and WS5-A persona pathway, flush-locus join-result recording through the existing WS3-B contract, and field-level participant-result references of the form `${joins.J.participants.<Name>.output}`. Runtime evidence: the `tests/fixtures/persona/ws5b_parallel_*.chord` fixture family and the WS5-B acceptance modules (`tests/unit/test_ws4_runtime_loop_parallel.py` WS5-B classes; `tests/unit/test_ws5b_p4_e2e.py`). WS5-B closure remains AUTHORITY-RESERVED. The "Level-S parallel persona execution is NOT authorised (WS5-B remains unopened)" learning-objective statement in DOC-EX-051 (and the equivalent statements in DOC-EX-052–055 and DOC-WT-011) is superseded upon WS5-B acceptance and is to be updated additively at that acceptance. No new example designator is created by this note; no example generation is authorised.

**WS6-D language-evolution and collective-decision update (2026-12-18).** The WS6-D phase (AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01 through the expanded language-scope design commission and its ordinal-index and numeric-literals addenda, with implementation authorised by AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02) added the DOC-EX-056–062 family: the D2-L1 consolidated grammar (strategy map key, predicate-filtered uses, selection-policy references, `let`, typed expressions, `if`/`else`, literal bracket indexing) and the D1 authored collective-decision configuration. Realisation status is **parse-level only**: the D2-L1 milestone has NOT yet passed its Authority checkpoint, and the runtime contracts for the new constructs are delivered by later D2 milestones (L2 predicate filtering, L3 expressions/`let`, L4 conditionals, L5 indexing) under COMMISSION-02 §6.3 fail-closed staged implementation — a successful parse does NOT imply execution authorisation. D1 collective-decision validation is checkpoint-accepted but behavioural dispatch is deferred to D4b behind the `runtime.stage.collective_decision_not_active` interim gate. All seven designators are therefore EVIDENCE-PENDING with additive realisation at their respective D2/D4b milestone acceptances. Deferred language constructs (`define`, `for each`, `on error`, computed indexing, general arithmetic) are scheduled to WS-LE (WS6D-WSLE-SCHEDULING-NOTE-01) and must not be presented as authorable. No example generation is authorised.

**WS-LE language-evolution reconciliation update (2026-12-21).** This matrix was reconciled against accepted WS-LE capability under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01 (recorded verbatim at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01.md`; reconciliation report `WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-REPORT-01.md`). **Historical attribution:** the last substantive capability update to this matrix was commit `6489fb99` (WS6-D D2-L1, 2026-12-18) — identical for all three sibling matrices, which have been updated together throughout their history; the preceding `1919440b` edit (2026-12-17) was note-only and added no designators. The reconciliation window is therefore `6489fb99` → HEAD `f006f22b`. **Intervening accepted work inventoried:** WS6-D D2-L2..L5 and D3..D7 with WS6-D/WS-6 formal closure (`2d243862`, 2026-12-19); WS-7 D0..M7 — canonical governance/evidence, canonical error taxonomy, error propagation/termination/journal integrity, ON_ERROR transition reconciliation, AD-5 architecture investigations, MVP-PROD audit, PB-2/FM-M9 production conformance, MVP-R1 CLI recorded-replay remediation, MVP-R2 correction of ten existing example documents (content repair under WS-7 only — the matrix rows were not updated at that time; recorded here as historical coverage evidence), W7-M6 evidence-integrity/error-and-termination replay, W7-M7 final regression, and WS-7 final closure `defcf06c` (CLOSED WITH SUCCESSOR OBLIGATIONS); RC-WS5A Option C provider-identity binding (`deb80d8d`); WS-LE LE-M0 acceptance, pre-M1 preservation anchor (`46c7172a`), LE-M1 computed indexing, LE-M2 immutable `define` publication and LE-M3 bounded `for each` plus persona-scoped `with` (`98595d68` implementation / `f006f22b` recording). **Additive supersession:** the "runtime D2-L3/L4/L5 pending" and "D4b dispatch pending" realisation statements in DOC-EX-056–062 (and their index-table cells) are superseded by this note — D2-L3/L4/L5 were accepted under COMMISSION-02, D4b retired the interim `runtime.stage.collective_decision_not_active` gate and three-mode collective-decision dispatch is live (`cce_only`/`equal_voice`/`both`), with WS6-D formally closed. Original designator rows and index cells are preserved verbatim per the additive recording rule; this note is the authoritative realisation record for the WS6-D family. **New family added:** DOC-EX-063–070 (WS-LE language evolution — computed indexing, immutable publication, bounded iteration, persona-scoped `with`, with negative-mode designators), all EVIDENCE-PENDING: **no example generation is authorised by the reconciliation commission (§9/D-9); these matrices are planning and coverage instruments, not implementation evidence (§10).** Deferred WS-LE constructs (`on error` Model A′ — LE-M4, final integration — LE-M5, general arithmetic) and permanent language exclusions (mutable variables, unbounded loops) remain NOT IMPLEMENTED and must not be presented as authorable.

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
| DOC-EX-041 | Memory write and output pairing | R4 | READY-FOR-GENERATION |
| DOC-EX-042 | Cross-execution memory retrieval | R4 | READY-FOR-GENERATION |
| DOC-EX-043 | Missing-value handling (negative) | R4 | READY-FOR-GENERATION |
| DOC-EX-044 | `default` fallback on missing value | R4 | READY-FOR-GENERATION |
| DOC-EX-045 | `exists` check | R4 | READY-FOR-GENERATION |
| DOC-EX-046 | Declared composition output (literal, multiple, structured) | R4 | READY-FOR-GENERATION |
| DOC-EX-047 | Transformed and join-selected output | R4 | READY-FOR-GENERATION |
| DOC-EX-048 | CLI OUTPUTS block | R4 | READY-FOR-GENERATION |
| DOC-EX-049 | Governance refusal at output (negative) | R4 | READY-FOR-GENERATION |
| DOC-EX-050 | Integrated memory-output execution journey | R4 | READY-FOR-GENERATION |
| DOC-EX-051 | First Chord-authored persona execution (literal CLI) | R4 | READY-FOR-GENERATION |
| DOC-EX-052 | Authored persona identity and cognition carriage | R4 | READY-FOR-GENERATION |
| DOC-EX-053 | Persona provider selection and attribution (mock-first) | R4 | READY-FOR-GENERATION |
| DOC-EX-054 | Persona governance refusal (negative) | R4 | READY-FOR-GENERATION |
| DOC-EX-055 | Persona result binding and downstream consumption | R4 | READY-FOR-GENERATION |
| DOC-EX-056 | Authored `strategy` conflict-resolution map key | Grammar-realised (D2-L1); runtime D4b pending | EVIDENCE-PENDING |
| DOC-EX-057 | Predicate-filtered uses with selection-policy reference | Grammar-realised (D2-L1); runtime D2-L2 pending | EVIDENCE-PENDING |
| DOC-EX-058 | Immutable `let` lexical binding | Grammar-realised (D2-L1); runtime D2-L3 pending | EVIDENCE-PENDING |
| DOC-EX-059 | Typed scalar expressions and numeric comparisons | Grammar-realised (D2-L1); runtime D2-L3 pending | EVIDENCE-PENDING |
| DOC-EX-060 | `if` / `else` conditional execution | Grammar-realised (D2-L1); runtime D2-L4 pending | EVIDENCE-PENDING |
| DOC-EX-061 | Literal bracket ordinal indexing | Grammar-realised (D2-L1); runtime D2-L5 pending | EVIDENCE-PENDING |
| DOC-EX-062 | Authored collective-decision configuration (three-mode) | Validated (D1); dispatch D4b pending | EVIDENCE-PENDING |
| DOC-EX-063 | Computed bracket indexing (literal versus computed) | Runtime-realised (LE-M1); documentation not generated | EVIDENCE-PENDING |
| DOC-EX-064 | Computed-index typed failures (negative) | Runtime-realised (LE-M1); documentation not generated | EVIDENCE-PENDING |
| DOC-EX-065 | Immutable `define` publication and `${definitions.name}` consumption | Runtime-realised (LE-M2); documentation not generated | EVIDENCE-PENDING |
| DOC-EX-066 | Publication failure modes (negative) | Runtime-realised (LE-M2); documentation not generated | EVIDENCE-PENDING |
| DOC-EX-067 | Bounded `for each` iteration | Runtime-realised (LE-M3); documentation not generated | EVIDENCE-PENDING |
| DOC-EX-068 | Iteration failure modes (negative) | Runtime-realised (LE-M3); documentation not generated | EVIDENCE-PENDING |
| DOC-EX-069 | Persona-scoped `with` execution | Runtime-realised (LE-M3); documentation not generated | EVIDENCE-PENDING |
| DOC-EX-070 | `with` failure modes (negative) | Runtime-realised (LE-M3); documentation not generated | EVIDENCE-PENDING |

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

## WS3-D memory, persistence and composition-output examples (R4)

**H4 CLI-alignment update (2026-12-15).** DOC-EX-048 was updated additively at the WS3-D-H4 CLI-alignment gate (ADDENDUM WS3-D-H4 under AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01): `chorais run` gained the ratified per-command `--output text|json|yaml` option (Q2), T2 text presentation (OUTPUTS block + envelope summary, Q3), fail-explicit unsupported-format handling (Q4), and per-command-over-global precedence documentation. No designator identifier was renumbered; historical figures are preserved with "at record date" attribution.

### DOC-EX-041 — Memory write and output pairing
- **ID:** DOC-EX-041
- **Title:** Memory write and output pairing
- **Type:** Example
- **Scenario:** Author a staged-scena composition with an authored `memory` block and a declared output; observe the declared output value persisted into the authored memory slot (slot-pairing).
- **Audience:** Developers introducing stateful compositions.
- **Learning objective:** Understand how an authored slot-keyed `memory{}` block normalises into the canonical scope-keyed `memory_scopes` governance shape, how the declared output becomes a `memory_write` binding, and that memory write and output publication remain separate concerns (D-2: memory is not output; D-3: output is not persistence).
- **Capabilities:** Authored `memory{}` block (staged-scena); EBC-1A scope-keyed normalisation; scoped memory governance; memory_write output binding; declared composition outputs (WS3-D D5).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D (D1/D5).
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-046 (output declarations); DOC-WT-005 (walkthrough).
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd06_memory_write_output_pairing.chord`.
- **Runtime evidence:** `test_ws3d_fixture_corpus_fd.py` FD-AC-01..03 (parse, lowering, `memory_writes` evidence, authored-order names); `test_ws3d_memory_absence_realisation.py` MEM-01/MEM-02 (authorised write persists; same-execution retrieval); `chord-sanity-all`.
- **Expected outcome:** The declared output value is persisted into the authored scope/slot; governance scope allowlist contains scope names (not slot names); provenance records the write.
- **Negative cases:** Unscoped/slot-named governance refusal (`runtime.policy.memory_scope_disallowed`) — the pre-D5 defect is fixed; authored memory block without matching output slot does not publish.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-memory-write-output-pairing.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01 (§5 D-2/D-3, §6 WS3-D1).

### DOC-EX-042 — Cross-execution memory retrieval
- **ID:** DOC-EX-042
- **Title:** Cross-execution memory retrieval
- **Type:** Example
- **Scenario:** Persist a value in one execution (opt-in SQLite backend), terminate, start a separate execution, retrieve the value via a `memory.<scope>.<key>` reference with an `| upper` transformation, and pass it to a consuming tool.
- **Audience:** Developers needing durable state across runs.
- **Learning objective:** Understand the `memory.` reference form (`memory.<scope>.<key>[.<field>...]`), the opt-in SQLite persistence backend (default remains InMemory), and what constitutes genuine persistence evidence (a second stage within one execution is insufficient).
- **Capabilities:** `memory.` root resolution through the WS3-A resolver (WS3-D D2); opt-in SQLite persistence (WS3-D D3, fail-closed backend selection); WS3-C transformation chains on retrieved values; governance before consumption (D-4).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D (D2/D3).
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-041; DOC-EX-035 (transformation).
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd07_memory_read_transformed.chord`.
- **Runtime evidence:** `test_sqlite_scope_backend_d3.py` (23 passed: MEM-03/MEM-12 reopen + cross-execution run-level retrieval via the existing System Probe wheel, governance `allowed`, resolved metadata `root="memory"`); `test_ws3d_memory_absence_realisation.py` MEM-03/MEM-05/MEM-11/MEM-12; `test_ws3d_fixture_corpus_fd.py` FD-AC-01/02 (fd07 FileIR memory-reference verification `('memory','session','note')` with `upper` filter); `chord-sanity-all`.
- **Expected outcome:** The value produced in execution one is retrieved in an independent execution two with preserved type and provenance, transformed, and actually consumed by the tool subprocess.
- **Negative cases:** `memory.session.absent_key` fails explicitly (`binding.interpolation.absent_value`, no synthetic success); `sqlite` backend without db path fails loud; db path without sqlite backend fails loud; retrieval performs no unintended writes (MEM-13).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-cross-execution-memory-retrieval.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01 (§7 WS3-D3, §11 MEM matrix).

### DOC-EX-043 — Missing-value handling (negative)
- **ID:** DOC-EX-043
- **Title:** Missing-value handling (negative)
- **Type:** Example (negative-path)
- **Scenario:** Declare a composition output (or tool argument) referencing a nonexistent memory key and observe explicit failure — never an empty string or silent success.
- **Audience:** Developers learning absence semantics.
- **Learning objective:** Understand the six-value distinction (present / missing / null / empty / refused / failed — D-6: no silent absence) and that a missing reference fails loud before dependent execution or output publication.
- **Capabilities:** `memory.` root; typed-absence sentinels (`runtime.memory.not_found` → Missing); absence-chain interception (WS3-D D4); missing-output-reference failure (OUT-08).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D (D4/D5).
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-042; contrasts DOC-EX-044 (default fallback) and DOC-EX-016 (missing non-memory reference).
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd10_missing_output_reference.chord` (runtime negative — parses and lowers; NOT a parser negative); `tests/fixtures/runtime/ws3d/fd08_memory_default_missing.chord` (absent-key reference under `default`).
- **Runtime evidence:** `test_ws3d_scena_output_realisation.py` `test_out_b10_missing_reference_fails_loud_no_output_stage`; `test_ws3d_memory_absence_realisation.py` MEM-07/ABS-09; `test_ws3d_fixture_corpus_fd.py` FD-AC-01/02 (fd08 `('memory','session','absent_key')` reference); `chord-sanity-all`.
- **Expected outcome:** Explicit failure (`binding.interpolation.absent_value` or canonical equivalent) before the dependent stage executes; no output stage is published on failure; CLI shows a failure indication, not a successful empty output (OB-05/OUT-BLOCK-5).
- **Negative cases:** Entire designator is negative-path content; missing must remain distinguishable from refused and failed (ABS-09 — an operational retrieval failure is not absence).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-missing-value-handling.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01 (§8.1 value distinctions, §12 ABS matrix).

### DOC-EX-044 — `default` fallback on missing value
- **ID:** DOC-EX-044
- **Title:** `default` fallback on missing value
- **Type:** Example
- **Scenario:** Author `memory.session.absent_key | default('fallback-text')` and observe the fallback value reach the consuming stage and/or declared output.
- **Audience:** Developers writing resilient compositions.
- **Learning objective:** Understand the accepted `default` contract: it applies to an eligible MISSING value; a governance refusal never becomes a successful default; null/empty treatment follows the accepted absence semantics; the fallback participates in typed filter chains in authored order.
- **Capabilities:** `default` runtime filter (WS3-D D4, FilterRegistry consumption via the WS3-C chain); absence semantics; binding-safety rule (RC-WS3C-1 closure behaviour).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D (D4).
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-042, DOC-EX-043, DOC-EX-035.
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd08_memory_default_missing.chord`.
- **Runtime evidence:** `test_ws3d_memory_absence_realisation.py` ABS-01..ABS-05, ABS-10, ABS-11; `test_ws3d_fixture_corpus_fd.py` FD-AC-01/02 (fd08 FileIR `default` filter verification); `chord-sanity-all`.
- **Expected outcome:** Missing key yields the declared fallback; present key retains its original value (ABS-02); refused value preserves the refusal (ABS-05 — fallback NEVER substitutes for refusal).
- **Negative cases:** Governance refusal must not be converted into a fallback value (RC-WS3C-1 binding-safety rule; commission §8.4).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-default-fallback.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01 (§8.2, §12 ABS matrix); WS3-C ACCEPTANCE AND RESIDUAL DISPOSITION-01 §3 (RC-WS3C-1).

### DOC-EX-045 — `exists` check
- **ID:** DOC-EX-045
- **Title:** `exists` check
- **Type:** Example
- **Scenario:** Author `memory.session.<key> | exists` and observe the boolean result consumed downstream.
- **Audience:** Developers writing conditional-style compositions.
- **Learning objective:** Understand the accepted `exists` contract: present and authorised → true; missing → false; refused → explicit refusal; operational failure → explicit failure. The filter must not reveal prohibited information merely by indicating existence.
- **Capabilities:** `exists` runtime filter (WS3-D D4); absence semantics; governance refusal distinction (RC-WS3C-1).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D (D4).
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-042, DOC-EX-044, DOC-EX-035.
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd09_memory_exists_check.chord`.
- **Runtime evidence:** `test_ws3d_memory_absence_realisation.py` ABS-06..ABS-08; `test_ws3d_fixture_corpus_fd.py` FD-AC-01/02 (fd09 FileIR `exists` filter verification); `chord-sanity-all`.
- **Expected outcome:** Boolean true/false per the accepted contract; refusal surfaces as refusal, never as `false`.
- **Negative cases:** Refused value must not be disclosed through an existence indication (commission §8.3).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-exists-check.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01 (§8.3, §12 ABS matrix).

### DOC-EX-046 — Declared composition output (literal, multiple, structured)
- **ID:** DOC-EX-046
- **Title:** Declared composition output (literal, multiple, structured)
- **Type:** Example
- **Scenario:** Declare Scena-level `output`/`outputs` values — a literal, multiple named outputs in authored order, and a structured collection — and observe each returned through the canonical runtime.
- **Audience:** Developers publishing composition results.
- **Learning objective:** Understand declarative composition-level output (ratified Option B): output bindings ride the existing terminal-stage `output_bindings` contract (no second resolver); declared order is preserved; structured types are preserved (OUT-B12); output does not imply persistence and persistence does not imply publication (D-2/D-3).
- **Capabilities:** Scena-level `output`/`outputs` declarations (Option B grammar production); terminal-stage `output_bindings` consumption; canonical composition output; type preservation.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D (D5; WS3-D-OUTPUT-ARCHITECTURE-DETERMINATION-01 §2).
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-001 (basic execution).
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd01_scena_output_literal.chord`, `tests/fixtures/runtime/ws3d/fd02_scena_output_multiple.chord`, `tests/fixtures/runtime/ws3d/fd03_scena_output_structured.chord`.
- **Runtime evidence:** `test_ws3d_scena_output_realisation.py` OUT-B01..B12 gates; `test_ws3d_fixture_corpus_fd.py` FD-AC-01..03 (parse, `scena_outputs` metadata schema `ws3-d/d5/scena-outputs`, terminal-stage `stage_ScenaOutputs`, names tuple in authored order); `chord-sanity-all`.
- **Expected outcome:** Each declared output resolves to its exact authored/resolved value; structured values keep type and structure; no memory write occurs as a side effect (OUT-14/OUT-B15).
- **Negative cases:** Missing output reference fails loud (DOC-EX-043); no-declared-outputs executions are byte-identical to pre-D5 behaviour (OUT-B03, `test_ob_15_no_declared_outputs_byte_identical`).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-declared-composition-output.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01 (§9, §13 OUT matrix); AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-OUTPUT-ARCHITECTURE-DETERMINATION-01 (§2–§3).

### DOC-EX-047 — Transformed and join-selected output
- **ID:** DOC-EX-047
- **Title:** Transformed and join-selected output
- **Type:** Example
- **Scenario:** Publish a WS3-C-transformed value as a declared output, and publish QUORUM-selected delayed_echo join results as a declared output.
- **Audience:** Developers composing advanced data flow into results.
- **Learning objective:** Understand that declared outputs consume the full WS3-A/B/C binding stack: WS3-A resolution, WS3-B eligible join results (eligibility derives from join evidence — transformation never rescues an ineligible participant), WS3-C transformation chains in authored order.
- **Capabilities:** Declared outputs; WS3-C transformation chains; `joins.` root with `quorum_2`; join-result eligibility.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D (D5).
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-046, DOC-EX-039, DOC-EX-028.
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd04_scena_output_join_selected.chord`, `tests/fixtures/runtime/ws3d/fd05_scena_output_transformed.chord`.
- **Runtime evidence:** `test_ws3d_scena_output_realisation.py` OUT-B07 (eligible join results only), OUT-B09 (transformation chain honoured); `test_ws3d_fixture_corpus_fd.py` FD-AC-01..02; `chord-sanity-all`.
- **Expected outcome:** The transformed value and the eligible selected participant population appear as declared outputs; only eligible results are exposed; failed/late participants are not reintroduced (OUT-10).
- **Negative cases:** Ineligible participants not exposed; unknown transformation in an output chain fails loud before publication.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-transformed-and-join-selected-output.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01 (§9.1, §13 OUT matrix).

### DOC-EX-048 — CLI OUTPUTS block
- **ID:** DOC-EX-048
- **Title:** CLI OUTPUTS block
- **Type:** Example
- **Scenario:** Execute a composition with declared outputs via `chord run` and `chorais run` and observe the dedicated always-visible expanded OUTPUTS block, independent of trace/verbosity/debug settings.
- **Audience:** All Chorais developers (CLI users).
- **Learning objective:** Understand that declared outputs are part of the composition result (not diagnostics): displayed automatically, expanded by default, names and declared order preserved, structured values preserved in `--output json`/`chorais run` JSON modes, refusal-safe presentation, no additional flag required.
- **Capabilities:** CLI presentation boundary (`chord run --output` text/json/yaml; `chorais run --output` text/json/yaml — ratified T2 text presentation: expanded OUTPUTS block plus concise execution-envelope summary); per-command `--output` precedence over global `--output-format` (Q2); fail-explicit unsupported-format handling (Q4); canonical output consumption (no re-resolution); output-block visibility rules (OUT-BLOCK-1..6).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D (D5; ADDENDUM WS3-D-OUTPUT-01).
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-046.
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd01..fd03` (presentation inputs); fd10 (failure indication).
- **Runtime evidence:** `test_ws3d_scena_output_realisation.py` OB-01..OB-20 gate family (incl. `test_ob_15_no_declared_outputs_byte_identical`); probe scripts `.fugue/work/...WS3-D.../probes/ws3d_ob_cli_probe.py`; `chord-sanity-all`; H4 CLI alignment: `tests/unit/test_cli_output_parity_h3.py` CP-01..CP-12 families (cross-command parity, precedence, fail-explicit) and `tests/unit/test_ws3d_h4_probe_output_evidence.py` SP-H4-01..05 (probe end-to-end through both CLI commands).
- **Expected outcome:** OUTPUTS block visible through both CLI commands regardless of trace settings; structured modes carry typed `outputs` data; failure shown as explicit failure indication; refused values never displayed.
- **Negative cases:** Failed output reported as failure, never as a successful empty value (OUT-BLOCK-5); governance-refused output shows attributable refusal status without disclosing the value (OUT-BLOCK-6).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-cli-outputs-block.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01 (§10, §13 OUT matrix); ADDENDUM WS3-D-OUTPUT-01 (§2–§8); AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01 (§3 Q1–Q7, §5 CLI-A01..A18) + ADDENDUM WS3-D-H4 (§5–§9). Capabilities line updated additively at the H4 CLI-alignment gate (2026-12-15): `chorais run` gained the ratified per-command `--output text|json|yaml` option (Q2/Q3); previously only `chorais run` JSON was realised.

### DOC-EX-049 — Governance refusal at output (negative)
- **ID:** DOC-EX-049
- **Title:** Governance refusal at output (negative)
- **Type:** Example (negative-path)
- **Scenario:** Attempt to publish a governance-restricted value as a composition output; observe the refusal preserved end-to-end — no restricted value reaches the tool, the output, or the CLI.
- **Audience:** Developers learning governance-at-output semantics.
- **Learning objective:** Understand that a value refused at retrieval remains refused at transformation and output (commission §18): no output formatter restores or reveals a prohibited value; refusal is displayed as an attributable status without disclosure. NOTE: governance refusal today is exercised at executor level — there is no authored governance-refusal syntax yet (RC-WS3A-2 binding-root permission authoring remains open).
- **Capabilities:** Binding-root governance (MVP-GOV1-01); refusal-before-consumption (D-4); refusal-safe CLI presentation; reserved-key protection.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D (D4/D5 governance evidence).
- **Realisation:** R4 RUNTIME-REALISED at executor level (labelled content); authored-permission authoring is NOT realised (RC-WS3A-2, owner MVP-GOV1-01).
- **Dependencies:** DOC-EX-014, DOC-EX-043, DOC-EX-048.
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd10_missing_output_reference.chord` (companion loud-failure behaviour); `tests/fixtures/runtime/ws3d/fd17_journey_refusal.chord` (dedicated refusal fixture — added at WS3-D Completion Hardening gate; attributable correction to the record-date note that no dedicated refusal fixture existed).
- **Runtime evidence:** `test_ws3d_scena_output_realisation.py` `test_governance_refusal_never_becomes_output`; `test_ws3d_memory_absence_realisation.py` MEM-06/MEM-09/ABS-05/ABS-08; `test_ws3d_integrated_journey_h2.py` Execution C (IE-10/IE-11, refusal without disclosure, default never converts refusal); `chord-sanity-all`.
- **Expected outcome:** Refusal preserved at transformation and publication; restricted value never disclosed; refusal status safely visible (OB-14).
- **Negative cases:** Entire designator is negative-path content; a refusal must never become a default value (RC-WS3C-1 binding-safety rule).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-governance-refusal-at-output.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01 (§18 Governance and Security); WS3-C ACCEPTANCE AND RESIDUAL DISPOSITION-01 §6 (RC-WS3A-2 routing).

### DOC-EX-050 — Integrated memory-output execution journey
- **ID:** DOC-EX-050
- **Title:** Integrated memory-output execution journey
- **Type:** Example
- **Scenario:** Execute the three-phase WS3-D hardening journey with real CLI processes and a real System Probe subprocess: Execution A (`fd15`) produces a probe greet result and persists it through slot-paired declared output, then terminates; Execution B (`fd16`) — a separate process against the same SQLite store — retrieves the stored value via `memory.session.note`, applies an authored `upper` transformation, and publishes it as declared output `restored`; Execution C (`fd17`) attempts a governance-restricted retrieval and observes refusal-before-disclosure with no default conversion.
- **Audience:** Developers who need a single reproducible demonstration that WS3-D memory, binding, transformation, output, CLI and governance capabilities genuinely work together across independent executions.
- **Learning objective:** Understand the complete produce→persist→terminate→retrieve→transform→publish→present→refuse chain, including the recovery limitations: a persisted value is not a resumable execution (REC-P1), replay is not recovery (REC-P2), restart is not automatically idempotent (REC-P3); checkpointing/recovery remains PROPOSED (CAND-0162, RC-WS3D-1), not realised.
- **Capabilities:** Governed memory write and read (MVP-GOV1-01); SQLite cross-execution persistence (fail-closed backend selection: set both `CHORAIS_MEMORY_BACKEND=sqlite` and `CHORAIS_MEMORY_DB_PATH`, or neither); slot-paired write vs unpaired read-only retrieval (MEM-13); `memory.` resolution through the WS3-A resolver; WS3-C transformation chains; canonical composition output; CLI OUTPUTS block in text and JSON modes; governance refusal preserved at transformation and output; absence semantics (`default` never converts a refusal).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS3-D Completion Hardening (ADDENDUM WS3-D-H2 §3–§6).
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-041–049 (the WS3-D capability family this journey integrates).
- **Fixture references:** `tests/fixtures/runtime/ws3d/fd15_journey_write.chord`, `tests/fixtures/runtime/ws3d/fd16_journey_read.chord`, `tests/fixtures/runtime/ws3d/fd17_journey_refusal.chord`.
- **Runtime evidence:** `test_ws3d_integrated_journey_h2.py` (18 tests, IE-01..16); `test_ws3d_fixture_corpus_fd.py` (fd15–fd17 corpus verification); `chord-sanity-all` 141/141; full unit regression 10,525 passed / 12 skipped / 0 failed (hardening gate, 2026-12-15); journey execution record and evidence-classification matrix in `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/` (H2-D4, H2-D6).
- **Expected outcome:** The value produced and persisted in Execution A is retrieved with preserved type and provenance in independent Execution B, transformed and published as a declared output visible in both CLI presentation modes, with no write side effect during retrieval; the restricted retrieval in Execution C is refused with the value never disclosed.
- **Negative cases:** fd17 governance refusal (`memory_scope_disallowed` — declared-slot vs referenced-scope mismatch is the designed refusal vehicle); IE-10/IE-11 refusal-without-disclosure; ABS-05 (refusal not defaulted); MEM-13 (no write on retrieval).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-integrated-memory-output-journey.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (ADDENDUM WS3-D-H2 §3–§6, §8).

### DOC-EX-051 — First Chord-authored persona execution (literal CLI)
- **ID:** DOC-EX-051
- **Title:** First Chord-authored persona execution (literal CLI)
- **Type:** Example
- **Scenario:** Execute a composition containing persona stages via the canonical `chord run` CLI and observe each authored persona dispatch through the EXISTING `PersonaExecutor`, with attributable stage results in the canonical CLI JSON.
- **Audience:** Developers executing Chord-authored personas.
- **Learning objective:** Understand that a Chord-authored persona reaches runtime dispatch through the canonical lowering carriage and the existing persona execution machinery (Option A bounded delegation — no second persona engine); stage results are consumable through the generic WS-3 binding model; Level-S parallel persona execution is NOT authorised (WS5-B remains unopened).
- **Capabilities:** Persona stage-kind dispatch; authored persona carriage; existing `PersonaExecutor` delegation; canonical CLI result presentation (`--output-format json`); sequential two-persona chain (single-persona dispatch per stage).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS5-A (SF-3(b) corrective phase).
- **Realisation:** R4 RUNTIME-REALISED (labelled content). R5 end-user operational content NOT claimed.
- **Dependencies:** DOC-EX-001, DOC-EX-003, DOC-EX-010.
- **Fixture references:** `tests/fixtures/persona/ws5a_persona_cli_downstream.chord`.
- **Runtime evidence:** `tests/unit/test_ws5a_sf3b_cli_conformance.py` COR-04/SF4-T1/SF4-T2 (actual canonical CLI execution — component-only tests are NOT the evidence for this designator); `chord-sanity` 149/149 (WS5-A corrective gate).
- **Expected outcome:** Both persona stages execute sequentially (cumulative provider invocation counts 1 and 2); status `terminated`; no canonical errors; results under the plain stage keys.
- **Negative cases:** Unsupported parallel persona rows fail loudly (PA-21); personas without carriage fail loud (`runtime.stage.authored_persona_missing`).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-first-persona-execution.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS5-SCOPE-AND-PHASE-BOUNDARY-01 (§3); AUTHORITY-CHORAIS-MVP-ER-01-WS5A-PERSONA-EXECUTION-REALISATION-01 (§7); AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-CORRECTIVE-DIRECTION-01 (§5.2, D-5/D-6).

### DOC-EX-052 — Authored persona identity and cognition carriage
- **ID:** DOC-EX-052
- **Title:** Authored persona identity and cognition carriage
- **Type:** Example
- **Scenario:** Declare a persona with authored name@version and cognition/config (including an accepted `io_schema` response-shape channel) and observe identity preserved verbatim in stage outputs and provenance, and cognition configuration CONSUMED (structured-versus-opaque materialisation differential).
- **Audience:** Developers authoring personas.
- **Learning objective:** Understand PA-02/PA-03 carriage fidelity: authored identity/version never replaced by a synthetic default; supported cognition fields survive lowering and drive runtime behaviour; unsupported authored fields are not silently accepted (PA-04 QUALIFIED — inert passthrough of non-consumed keys, recorded limitation).
- **Capabilities:** Authored persona identity carriage; cognition/config carriage (deepcopied MapIR, provenance "derived"); `io_schema` structured materialisation; opaque-text D2 shape when no schema is declared (PM-18).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS5-A (P2 carriage; SF-3(b) corrective CLI evidence).
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-051.
- **Fixture references:** `tests/fixtures/persona/ws5a_persona_identity_cognition.chord`, `tests/fixtures/persona/ws5a_persona_cli_downstream.chord` (identity via literal CLI).
- **Runtime evidence:** `tests/unit/test_ws5a_persona_dispatch.py` PA-01..PA-04; `tests/unit/test_ws5a_persona_e2e.py` E2E-P3/P4 (io_schema personas); `tests/unit/test_ws5a_sf3b_cli_conformance.py` COR-09 (identity via CLI) and COR-10 (io_schema carriage differential through the literal CLI).
- **Expected outcome:** Persona dicts `{"name": ..., "version": ...}` byte-faithful in outputs and provenance (`source: authored_chord_persona`); io_schema personas drive structured materialisation; schema-less personas materialise opaque_text.
- **Negative cases:** Malformed declared io_schema fails loud before any execution side effect (`runtime.stage.authored_io_schema_invalid`); non-JSON mock output against a declared schema fails loud `runtime.stage.persona_output_parse_failed` (PM-03, no successful publish).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-persona-identity-cognition.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01 (§5, §8); WS5-A2-P-PROVIDER-AND-MATERIALISATION-01 (Part B); AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-CORRECTIVE-DIRECTION-01 (D-1, D-2).

### DOC-EX-053 — Persona provider selection and attribution (mock-first)
- **ID:** DOC-EX-053
- **Title:** Persona provider selection and attribution (mock-first)
- **Type:** Example
- **Scenario:** Declare scena providers; a persona stage executes against the resolved provider; provenance records the ACTUAL resolved provider identity; an unauthorised provider binding is refused before execution.
- **Audience:** Developers wiring persona providers.
- **Learning objective:** Understand the governed provider-resolution contract: the cognition engine receives an explicitly resolved provider (never a hard-coded one); the literal "default" alias is never passed as a provider identity (PR-04); the actual provider id is attributable in provenance (PR-10); real transport remains default OFF (PA-11) with deterministic mock behaviour for acceptance (PA-09).
- **Capabilities:** Scena `providers {}` declarations; provider binding resolution (`provider_bindings["default"]`); `MockProviderAdapter` backend registration; provider provenance attribution; provider-missing loud policy failure (`runtime.policy.provider_missing`).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS5-A (supplementary commission; SF-3(b) bootstrap materialisation).
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-051, DOC-EX-003.
- **Fixture references:** `tests/fixtures/persona/ws5a_persona_provider_selection.chord`, `tests/fixtures/persona/ws5a_persona_cli_downstream.chord` (CLI provenance attribution).
- **Runtime evidence:** `tests/unit/test_ws5a_persona_e2e.py` E2E-P1/P2; `tests/unit/test_ws5a_sf3b_cli_conformance.py` COR-05/COR-06 (provider metadata honestly records the mock backend; provenance records the declared provider id).
- **Recorded limitation (SF-1 / RC-WS5A-P-1):** the existing Chord authoring vocabulary does NOT establish general provider/model authorability — runtime provider injection is NOT represented as Chord-authored provider selection; any generated example must carry this limitation verbatim.
- **Negative cases:** Unknown/unavailable provider fails explicitly (PR-06/PR-07); unauthorised provider refused before execution (PA-10); provider failure never silently substituted (PR-11).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-persona-provider-selection.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS5A-PROVIDER-RESOLUTION-AND-MATERIALISATION-IMPLEMENTATION-01 (§3–§5); WS5-A2-P-PROVIDER-AND-MATERIALISATION-01 (Part A); AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-CORRECTIVE-DIRECTION-01 (§3 SF-1).

### DOC-EX-054 — Persona governance refusal (negative)
- **ID:** DOC-EX-054
- **Title:** Persona governance refusal (negative)
- **Type:** Example
- **Scenario:** A governance-narrowed provider allowlist refuses a persona BEFORE provider execution (X9.E002); the refused persona produces attributable refusal evidence and cannot publish a successful output; a downstream consumer can never receive a successful value from a refused persona.
- **Audience:** Developers reasoning about persona governance.
- **Learning objective:** Understand admission-before-execution (PA-12..PA-14): governance is evaluated inside the existing admission mechanism before any provider invocation; refusal preserves authored identity; refused execution cannot materialise as success (PM-13); the downstream chain terminates so no successful value is consumed (SF4-T8).
- **Capabilities:** Governance admission (`governanceMetadata` provider allowlist); X9.E002 refusal classification; `refused_before_provider_execution` attribution; provenance status `refused`.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS5-A (P3 refusal integrity; SF-3(b) corrective revalidation).
- **Realisation:** R4 RUNTIME-REALISED (labelled content).
- **Dependencies:** DOC-EX-051, DOC-EX-053, DOC-EX-014 (tool-stage refusal contrast).
- **Fixture references:** `tests/fixtures/persona/ws5a_persona_governance_refusal.chord`.
- **Runtime evidence:** `tests/unit/test_ws5a_persona_e2e.py` E2E-P7 (X9.E002, refused-before-provider-execution, no materialisation); `tests/unit/test_ws5a_sf3b_cli_conformance.py` COR-08/SF4-T8 (refusal prevents downstream consumption).
- **Recorded limitation (SF-1):** governance narrowing is not authorable from Chord syntax on the WS5-A path; refusal is demonstrated at harness level via the authorised `persona_executor` injection seam. Generated examples must state this limitation.
- **Negative cases:** Refused persona cannot publish successful output (PA-14); refusal metadata shape per SF-3(a) (ACCEPTED, no correction); refused chain never reaches the downstream stage.
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-persona-governance-refusal.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01 (§9); AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-CORRECTIVE-DIRECTION-01 (§4 SF-2, §5 SF-3(a), §7).

### DOC-EX-055 — Persona result binding and downstream consumption
- **ID:** DOC-EX-055
- **Title:** Persona result binding and downstream consumption
- **Type:** Example
- **Scenario:** A sequential second persona stage consumes the upstream persona result through the accepted WS-3 field-keyed reference (`${stages.Invoke.output}`) inside its authored arguments; declared composition outputs present both persona results; unresolvable references fail loud.
- **Audience:** Developers composing persona results into downstream stages.
- **Learning objective:** Understand that persona results enter the GENERIC WS-3 stage binding model (field-keyed `output`/`persona`/`provider_metadata`; no persona-specific namespace); authored persona arguments resolve through the SAME canonical WS-3 marker resolver as tool/prompt stages (no second resolver); unresolvable references fail loud before persona dispatch (SF4-T7); wrong-form persona-name-keyed references fail loud (SF4-T6).
- **Capabilities:** WS-3 field-keyed persona result binding; persona-argument marker resolution; declared composition outputs; loud binding failures (`binding.reference.unresolved_path`).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS5-A (SF-4 bounded revalidation, P5 disposition §6).
- **Realisation:** PA-16 RECOMMENDED FOR PASS following literal-CLI revalidation (Authority adjudication pending; never self-certified).
- **Dependencies:** DOC-EX-010, DOC-EX-051.
- **Fixture references:** `tests/fixtures/persona/ws5a_persona_cli_downstream.chord` (positive), `tests/fixtures/persona/ws5a_persona_cli_missing_field.chord` (negative), `tests/fixtures/persona/ws5a_persona_result_binding_downstream.chord` (structured, pipeline), `tests/fixtures/persona/ws5a_persona_wrong_form_reference.chord` (wrong-form, pipeline).
- **Runtime evidence:** `tests/unit/test_ws5a_sf3b_cli_conformance.py` COR-11/COR-12/SF4-T2..T7 (actual CLI execution); `tests/unit/test_ws5a_persona_e2e.py` E2E-P4/P8.
- **Recorded qualification:** downstream TOOL-stage consumption is unreachable on the literal CLI path (frozen provider-binding layer admits no composition-declarable plugin provider ids) — recorded as a residual concern for Authority adjudication; downstream consumption is evidenced through sequential persona stages and declared outputs.
- **Negative cases:** Missing field fails loud (SF4-T7); wrong-form reference fails loud (SF4-T6); refused results cannot be consumed as successful values (SF4-T8).
- **Generation status:** READY-FOR-GENERATION.
- **Destination:** `docs/examples/chord-example-persona-result-binding.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-CORRECTIVE-DIRECTION-01 (§6 SF-4, D-6, §8 COR gates).

Attributable correction (2026-12-15, WS5-A SF-3(b) corrective documentation gate): the DOC-EX-050 entry had been truncated after its Dependencies field by the DOC-EX-051..055 additive edit, with its remaining fields duplicated onto the DOC-EX-055 tail; DOC-EX-050's fields are restored above and the duplicated block removed. No designator identifier changed; DOC-EX-050 content is otherwise unchanged from its WS3-D-hardening record.

### DOC-EX-056 — Authored `strategy` conflict-resolution map key
- **ID:** DOC-EX-056
- **Title:** Authored `strategy` conflict-resolution map key
- **Type:** Example
- **Scenario:** Author `conflict_resolution { strategy: fail_explicit }` inside a cluster stage and observe it parse into the accepted AST/IR — the formerly reserved-but-unauthorable `STRATEGY` lexer token is now an accepted map-key alternative.
- **Audience:** Developers authoring cluster-stage conflict resolution.
- **Learning objective:** Understand that the `strategy` keyword was always reserved in the lexer but previously rejected by the `mapKey` production (D1 finding #2), and that the D2-L1 consolidated grammar correction makes it authorable without any unrelated keyword relaxation.
- **Capabilities:** Reserved-token map-key authoring; `conflict_resolution` block carriage (fail_explicit default, arbiter/strategy and max_rounds mutual constraints, D1 validation); no silent keyword relaxation.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS6-D (D1 finding; D2-L1 correction).
- **Realisation:** Grammar-realised (D2-L1, pending Authority checkpoint acceptance). Runtime strategy dispatch remains D4b; until then the D1 validated contract fails closed behind `runtime.stage.collective_decision_not_active`.
- **Dependencies:** DOC-EX-062 (the `conflict_resolution` carrier). Required walkthrough: DOC-WT-013.
- **Fixture references:** `tests/fixtures/ws6d/d2l1_smoke.chord`; inline authored sources in the D2-L1 grammar suite.
- **Runtime evidence:** `tests/unit/test_ws6d_d2l1_grammar.py` L1-AC01 (strategy parses correctly); `tests/unit/test_ws6d_d1_institutional_identity.py` (validated conflict-resolution contract over the programmatic route).
- **Expected outcome:** The authored block parses and validates; no parse error near `strategy`.
- **Negative cases:** Unsupported strategy vocabulary fails loud (`…_strategy_unsupported` with accepted_strategies); arbiter-without-appointment fails loud.
- **Generation status:** EVIDENCE-PENDING (additive realisation at D2-L1 checkpoint acceptance and D4b dispatch).
- **Destination:** `docs/examples/chord-example-strategy-conflict-resolution-map-key.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 (§6, L1-AC01); AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D1 checkpoint (concern #2).

### DOC-EX-057 — Predicate-filtered uses with selection-policy reference
- **ID:** DOC-EX-057
- **Title:** Predicate-filtered uses with selection-policy reference
- **Type:** Example
- **Scenario:** Author a `uses` declaration filtering Registry candidates with a typed predicate (`where capability == "review"`) and a versioned selection-policy reference (`select policy "highest_compatible"`), and observe it parse into the accepted AST/IR representation.
- **Audience:** Developers authoring Registry-candidate discovery.
- **Learning objective:** Understand the mandated separation of Registry stewardship, candidate discovery, predicate filtering and Candidate Selection Process; deterministic candidate sets; no silent first-match, no random selection, no Registry mutation.
- **Capabilities:** Predicate-filtered uses grammar; versioned selection-policy carriage; typed predicates; PPRST identity compatibility.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS6-D D2 (LANG-02/LANG-03).
- **Realisation:** Grammar-realised (D2-L1, pending Authority checkpoint acceptance). Predicate filtering and policy execution are D2-L2 — NOT YET IMPLEMENTED.
- **Dependencies:** DOC-EX-001 (basic composition). Required walkthrough: DOC-WT-013.
- **Fixture references:** `tests/fixtures/ws6d/d2l1_smoke.chord`; inline authored sources in the D2-L1 grammar suite.
- **Runtime evidence:** `tests/unit/test_ws6d_d2l1_grammar.py` L1-AC02/L1-AC03 (predicate uses and selection-policy references parse).
- **Expected outcome:** The authored block parses; unsupported execution remains fail-closed (L1-AC10).
- **Negative cases:** Missing or invalid policy reference fails explicitly (D2-L2 contract, pending); ambiguity never silently resolved.
- **Generation status:** EVIDENCE-PENDING (additive realisation at D2-L2 acceptance).
- **Destination:** `docs/examples/chord-example-predicate-filtered-uses.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 (§7, L2-AC01..08).

### DOC-EX-058 — Immutable `let` lexical binding
- **ID:** DOC-EX-058
- **Title:** Immutable `let` lexical binding
- **Type:** Example
- **Scenario:** Author `let decision = stages.Deliberate.collective_outcome.decision` in a stage and observe it parse into the accepted AST/IR lexical-binding representation.
- **Audience:** Developers authoring named local values.
- **Learning objective:** Understand immutable lexical bindings: created once per lexical scope, never reassigned, visible to nested scopes, no forward references, no implicit global publication, controlled shadowing only.
- **Capabilities:** `let` grammar; lexical scope carriage; PPRST/lexical namespace separation (a local binding never alters Registry-object identity resolution).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS6-D D2 (LANG-04).
- **Realisation:** Grammar-realised (D2-L1, pending Authority checkpoint acceptance). Binding evaluation is D2-L3 — NOT YET IMPLEMENTED.
- **Dependencies:** DOC-EX-010 (stage-output references). Required walkthrough: DOC-WT-012.
- **Fixture references:** `tests/fixtures/ws6d/d2l1_smoke.chord`; inline authored sources in the D2-L1 grammar suite.
- **Runtime evidence:** `tests/unit/test_ws6d_d2l1_grammar.py` L1-AC04 (let parses); L1-AC10 (fail-closed execution).
- **Expected outcome:** The authored binding parses; executable validation rejects evaluation until D2-L3.
- **Negative cases:** Duplicate definition in one scope fails loud; invalid forward reference fails loud; mutable use is excluded from the language programme.
- **Generation status:** EVIDENCE-PENDING (additive realisation at D2-L3 acceptance).
- **Destination:** `docs/examples/chord-example-let-immutable-binding.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 (§8.4, L3-AC08..10).

### DOC-EX-059 — Typed scalar expressions and numeric comparisons
- **ID:** DOC-EX-059
- **Title:** Typed scalar expressions and numeric comparisons
- **Type:** Example
- **Scenario:** Author typed comparison expressions over integer, floating-point, string, Boolean and nil scalars (e.g. `${temperature} >= 0.75`, `3 == 3.0`) and observe them parse into the accepted AST/IR expression representation.
- **Audience:** Developers authoring conditional comparisons.
- **Learning objective:** Understand the bounded typed expression contract: comparison operators (`==`, `!=`, `<`, `<=`, `>`, `>=`) and Boolean operators (`and`, `or`, `not`) only; no implicit coercion of any kind; non-finite numeric values rejected; deterministic evaluation through the single WS-3 resolver.
- **Capabilities:** Typed expression grammar; numeric integer/float comparison semantics (3 == 3.0 true; -0.0 == 0.0 true); finite-number validation; `WIDE_NUMBER` literal carriage.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS6-D D2 (LANG-06; NUMERIC-LITERALS-AND-TYPED-COMPARISON-ADDENDUM-02).
- **Realisation:** Grammar-realised (D2-L1, pending Authority checkpoint acceptance). Expression evaluation is D2-L3 — NOT YET IMPLEMENTED.
- **Dependencies:** DOC-EX-058. Required walkthrough: DOC-WT-012.
- **Fixture references:** `tests/fixtures/ws6d/d2l1_smoke.chord`; inline authored sources in the D2-L1 grammar suite.
- **Runtime evidence:** `tests/unit/test_ws6d_d2l1_grammar.py` L1-AC05 (typed expressions parse); L1-AC10 (fail-closed execution).
- **Expected outcome:** The authored expressions parse; evaluation is fail-closed until D2-L3.
- **Negative cases:** String/number comparison fails with an explicit type error; Boolean/numeric equality never coerces (the Python `True == 1` hazard is a mandatory negative fixture); non-finite literals (`1e400`) rejected explicitly.
- **Generation status:** EVIDENCE-PENDING (additive realisation at D2-L3 acceptance).
- **Destination:** `docs/examples/chord-example-typed-expressions.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 (§8.2–8.3, L3-AC01..07).

### DOC-EX-060 — `if` / `else` conditional execution
- **ID:** DOC-EX-060
- **Title:** `if` / `else` conditional execution
- **Type:** Example
- **Scenario:** Author an `if ${decision.reached} { … } else { … }` stage block and observe it parse into the accepted AST/IR branch representation.
- **Audience:** Developers authoring conditional execution.
- **Learning objective:** Understand deterministic conditional execution: exactly one branch executes; unselected branches make zero provider calls; Boolean-only condition admissibility with typed errors for every other scalar; branch-local bindings do not leak; governance applies to the selected branch.
- **Capabilities:** `if`/`else` grammar; Boolean-only condition admissibility; branch identity carriage; existing sequential scheduler reuse (no second scheduler).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS6-D D2 (LANG-07).
- **Realisation:** Grammar-realised (D2-L1, pending Authority checkpoint acceptance). Conditional execution is D2-L4 — NOT YET IMPLEMENTED.
- **Dependencies:** DOC-EX-058, DOC-EX-059. Required walkthrough: DOC-WT-012.
- **Fixture references:** `tests/fixtures/ws6d/d2l1_smoke.chord`; inline authored sources in the D2-L1 grammar suite.
- **Runtime evidence:** `tests/unit/test_ws6d_d2l1_grammar.py` L1-AC06 (if/else parses); L1-AC10 (fail-closed execution).
- **Expected outcome:** The authored branch parses; executable validation rejects execution until D2-L4.
- **Negative cases:** Non-Boolean condition (`1`, `0.8`, `"true"`, nil) fails with a typed condition error — no implicit truthiness; invalid condition prevents both branches executing.
- **Generation status:** EVIDENCE-PENDING (additive realisation at D2-L4 acceptance; the mandatory F-C01..F-C32 fixture package will supply the runtime evidence).
- **Destination:** `docs/examples/chord-example-if-else-conditional.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 (§9–11, L4-AC01..14).

### DOC-EX-061 — Literal bracket ordinal indexing
- **ID:** DOC-EX-061
- **Title:** Literal bracket ordinal indexing
- **Type:** Example
- **Scenario:** Author zero-based bracket indexing (`${stages.Deliberate.members.Rev.outputs[0].statement}`, nested `a.b[0].items[2].value`) and observe it parse into the typed field/index reference-path representation.
- **Audience:** Developers addressing sequence elements in reference paths.
- **Learning objective:** Understand literal bracket indexing: zero-based, non-negative integer literals only; bracket and existing numeric-segment forms resolve to the same typed value; numeric mapping keys are never silently reinterpreted as sequence indices; explicit out-of-range and wrong-container failures.
- **Capabilities:** Bracket-index grammar; typed field/index path segments; existing WS-3 numeric-segment compatibility (no second resolver).
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS6-D D2 (ORDINAL-INDEX-PARSING-AND-EVALUATION-ADDENDUM-01).
- **Realisation:** Grammar-realised (D2-L1, pending Authority checkpoint acceptance). Index evaluation is D2-L5 — NOT YET IMPLEMENTED.
- **Dependencies:** DOC-EX-010. Required walkthrough: DOC-WT-012.
- **Fixture references:** `tests/fixtures/ws6d/d2l1_smoke.chord`; inline authored sources in the D2-L1 grammar suite.
- **Runtime evidence:** `tests/unit/test_ws6d_d2l1_grammar.py` L1-AC07 (literal bracket indexing parses).
- **Expected outcome:** The authored paths parse; evaluation is fail-closed until D2-L5.
- **Negative cases:** Negative and fractional indices fail at parse; out-of-range access fails explicitly at evaluation; computed `[i]` indexing is excluded from D2 (scheduled WS-LE).
- **Generation status:** EVIDENCE-PENDING (additive realisation at D2-L5 acceptance).
- **Destination:** `docs/examples/chord-example-bracket-indexing.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-ORDINAL-INDEX-PARSING-AND-EVALUATION-ADDENDUM-01 (LANG-AP25..32); AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 (§12, L5-AC01..10).

### DOC-EX-062 — Authored collective-decision configuration (three-mode)
- **ID:** DOC-EX-062
- **Title:** Authored collective-decision configuration (three-mode)
- **Type:** Example
- **Scenario:** Author a cluster stage carrying a `collective_decision` configuration (closed three-mode vocabulary `equal_voice` / `cce_only` / `both`; chairman; `cce`; `decision_projection` with `typed_exact`; `conflict_resolution` with `strategy`, arbiter appointment and bounded `max_rounds`) and observe the D1 contract validate it fail-closed before member dispatch.
- **Audience:** Developers authoring institutional collective decisions.
- **Learning objective:** Understand the authored institutional-identity contract: mode-required/forbidden sub-blocks; the Arbiter identified by exactly one declared member alias (never a persona name); no implicit authority; missing/refused authority failing explicitly before any dispatch; valid collective non-convergence treated as an ordinary value, not an exception.
- **Capabilities:** `collective_decision` configuration carriage (programmatic and authored routes, never merged); closed strategy and Equal-Voice procedure vocabularies; authority-alias resolution; legacy-path byte-identity when the block is absent.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS6-D D0/D1 (three-mode collective decision and institutional contract).
- **Realisation:** Validation-realised (D1 Authority checkpoint accepted). Behavioural mode dispatch is D4b — validated contracts currently fail closed behind `runtime.stage.collective_decision_not_active` with zero member dispatches; the authored `strategy` key is authorable only from D2-L1 (DOC-EX-056).
- **Dependencies:** DOC-EX-001. Required walkthrough: DOC-WT-013.
- **Fixture references:** `tests/fixtures/ws6d/d2l1_smoke.chord`; inline authored sources in the D1 and D2-L1 suites.
- **Runtime evidence:** `tests/unit/test_ws6d_d1_institutional_identity.py` (41 conformance tests, D1 checkpoint); `tests/unit/test_ws6d_d2l1_grammar.py` (authored-route parse evidence).
- **Expected outcome:** Validated contract gates pre-dispatch with correct metadata (`stage_id`, `decision_mode`, `chairman`, `arbiter`); zero member dispatches.
- **Negative cases:** Missing/unsupported mode; required sub-block missing or forbidden sub-block present; `first_non_empty` excluded from Equal-Voice; zero/ambiguous authority aliases; canonical persona name never substitutes for an authored alias.
- **Generation status:** EVIDENCE-PENDING (additive realisation at D4b dispatch acceptance).
- **Destination:** `docs/examples/chord-example-collective-decision-configuration.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01 (Milestone D1); WS6-D D0 decision-outcome schema binding and acceptance addendum; WS6-D D1 Authority checkpoint disposition.

---

## WS-LE language-evolution examples (runtime-realised planning records)

Added at the WS-LE pre-LE-M4 documentation-matrix reconciliation gate (2026-12-21). Realisation is recorded against accepted WS-LE milestones only; **no example content has been generated** and none is authorised by the reconciliation commission.

### DOC-EX-063 — Computed bracket indexing (literal versus computed)
- **ID:** DOC-EX-063
- **Title:** Computed bracket indexing (literal versus computed)
- **Type:** Example
- **Scenario:** Retrieve typed elements from stage-output collections using zero-based literal bracket indexing alongside computed index expressions — `let`-bound ordinals, `${stages.*.output.*}`-sourced index values — in tool arguments and `if` conditions, distinguishing existing literal ordinal indexing from LE-M1 computed indexing.
- **Audience:** Developers addressing collection elements when the ordinal is not a literal.
- **Learning objective:** Understand that evaluated indices must be non-negative integers, that Boolean indices are rejected independently of Python's integer-subtype behaviour, that index expressions evaluate deterministically through the existing expression evaluator, and that canonical ordinal segments continue to resolve through the existing WS-3 resolver — with literal ordinal indexing unchanged.
- **Capabilities:** LE-M1 computed indexing in the authorised evaluated operand positions (binding values, conditional expressions, `where` predicates, supported runtime marker resolution); nested computed indexing; typed Integer index requirement; immutable lexical binding compatibility.
- **Origin:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 / WS-LE LE-M1 (computed indexing).
- **Realisation:** Runtime-realised (LE-M1 ACCEPTED GREEN — commissioned IDX/GEN/GOLD/DARK/INT populations passed, including production CLI INT14). Documentation NOT generated.
- **Dependencies:** DOC-EX-061 (literal bracket indexing), DOC-EX-058 (`let`), DOC-EX-010 (stage-output consumption).
- **Fixture references:** Authorable forms per the accepted grammar epoch; LE-M1 fixture sources in the LE-M1 implementation report.
- **Runtime evidence:** `tests/unit/test_wsle_m1_computed_indexing.py` (83-test family incl. GOLD/DARK/INT; production CLI evidence INT14); regenerated parser digest `fc2221cf…`.
- **Expected outcome:** Reader can author computed index expressions that evaluate to typed, deterministic element selection.
- **Negative cases:** See DOC-EX-064 (owned by the negative-mode designator).
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/chord-example-computed-indexing.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-IMMUTABLE-DEFINE-PUBLICATION-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01 context; AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-FINAL-ACCEPTANCE-AND-M2-PROGRESSION-DISPOSITION-01; AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01.

### DOC-EX-064 — Computed-index typed failures (negative)
- **ID:** DOC-EX-064
- **Title:** Computed-index typed failures (negative)
- **Type:** Example (negative)
- **Scenario:** Attempt indexing with float, string, nil, negative and Boolean index values and observe explicit canonical typed failures rather than silent coercion.
- **Audience:** Developers learning the fail-closed index contract.
- **Learning objective:** Every unsupported index form fails explicitly with a canonical typed error; malformed bracket operands (including negative literals inside computed brackets) are never silently transformed into positive ordinals (capturing-group defect DARK05/DARK11 evidence).
- **Capabilities:** Typed index rejection (Float/String/nil/negative/Boolean); explicit failure over Python implicit int coercion; bracket-scanner correctness.
- **Origin:** WS-LE LE-M1 (incl. found-and-fixed capturing-group defect disposition).
- **Realisation:** Runtime-realised (LE-M1 ACCEPTED GREEN; DARK05/DARK11 accepted as negative evidence). Documentation NOT generated.
- **Dependencies:** DOC-EX-063.
- **Runtime evidence:** `tests/unit/test_wsle_m1_computed_indexing.py` DARK population.
- **Expected outcome:** Reader can enumerate the rejected index forms and their canonical error class.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/chord-example-computed-index-failures.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-FINAL-ACCEPTANCE-AND-M2-PROGRESSION-DISPOSITION-01 (D-7 found-and-fixed disposition); reconciliation commission.

### DOC-EX-065 — Immutable `define` publication and `${definitions.name}` consumption
- **ID:** DOC-EX-065
- **Title:** Immutable `define` publication and `${definitions.name}` consumption
- **Type:** Example
- **Scenario:** Publish a stage-computed value once with `define answer = ${stages.Generate.output.response}` and consume it downstream through `${definitions.answer}` — the let-versus-define distinction in one composition.
- **Audience:** Developers needing values that survive their originating lexical scope.
- **Learning objective:** `let` remains stage/branch-local and immutable; `define` publishes once into the execution-scoped publication namespace (runtime namespace `__definitions__`, consumed through the `${definitions.name}` reference root); typed values and source provenance are preserved; publication is journalled (`wsle-publication:1.0`) and replay-safe; no mutable global state is introduced.
- **Capabilities:** LE-M2 immutable publication; single assignment; deterministic publication identity (execution ID, stage ID, name, source-order position, typed value identity, provenance); downstream WS-3 consumption of the publication root.
- **Origin:** WS-LE LE-M2 (immutable define publication).
- **Realisation:** Runtime-realised (LE-M2 ACCEPTED GREEN — GOLD/DARK/INT/PUB populations passed, incl. production CLI INT16 three-stage publication/consumption composition). Documentation NOT generated.
- **Dependencies:** DOC-EX-058 (`let`), DOC-EX-010 (stage-output consumption).
- **Runtime evidence:** `tests/unit/test_wsle_m2_define_publication.py`; publication record schema `wsle-publication:1.0`.
- **Expected outcome:** Reader can author a publication and its downstream consumption and explain why it is not a mutable global.
- **Negative cases:** See DOC-EX-066.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/chord-example-define-publication.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-IMMUTABLE-DEFINE-PUBLICATION-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01; AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-FINAL-ACCEPTANCE-AND-M3-PROGRESSION-DISPOSITION-01; reconciliation commission.

### DOC-EX-066 — Publication failure modes (negative)
- **ID:** DOC-EX-066
- **Title:** Publication failure modes (negative)
- **Type:** Example (negative)
- **Scenario:** Attempt duplicate publication, overwrite, forward reference before publication, reserved publication names, and observe typed canonical failures with zero partial publication.
- **Audience:** Developers learning the single-assignment boundary.
- **Learning objective:** A second publication of the same execution-scoped identity fails closed (no last-write-wins); parallel publication conflicts fail closed (no nondeterministic winner); forward references fail explicitly; reserved names are rejected; a failed evaluation never creates a partially published value; no cross-execution leakage occurs.
- **Capabilities:** Duplicate-publication rejection; forward-reference rejection; reserved-name rejection; atomic publication boundary.
- **Origin:** WS-LE LE-M2.
- **Realisation:** Runtime-realised (LE-M2 ACCEPTED GREEN; DARK population). Documentation NOT generated.
- **Dependencies:** DOC-EX-065.
- **Runtime evidence:** `tests/unit/test_wsle_m2_define_publication.py` DARK population.
- **Expected outcome:** Reader can enumerate every rejected publication form and its canonical error.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/chord-example-publication-failures.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-IMMUTABLE-DEFINE-PUBLICATION-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01; reconciliation commission.

### DOC-EX-067 — Bounded `for each` iteration
- **ID:** DOC-EX-067
- **Title:** Bounded `for each` iteration
- **Type:** Example
- **Scenario:** Iterate a finite stage-output collection — `for each item in ${stages.Search.results} { let title = ${item.title} ... }` — with immutable current-item binding and deterministic ordering.
- **Audience:** Developers processing collections under governance.
- **Learning objective:** The input collection must be finite and iterable; iteration order is deterministic; the current item binds into an immutable child lexical scope resolved lexical-first (`${item.field}`); the optional ordinal binds where supported; governance admission applies per invocation; per-iteration evidence is recorded; failures attribute per item.
- **Capabilities:** LE-M3 bounded `for each` (BOUND01..BOUND12 contract): single/multi/empty collections, nested iteration scope isolation, iteration ceiling enforcement, immutable current-item binding, no mutable loop-carried state, no implicit parallelism.
- **Origin:** WS-LE LE-M3 (bounded iteration).
- **Realisation:** Runtime-realised (LE-M3 — BOUND/GOLD/DARK/INT/EVID populations passed, incl. production CLI INT18 per construct). Documentation NOT generated.
- **Dependencies:** DOC-EX-010, DOC-EX-058, DOC-EX-063 (computed indexing within iteration).
- **Runtime evidence:** `tests/unit/test_wsle_m3_iteration_and_with.py` (83 tests: BOUND/GOLD/DARK/INT/EVID).
- **Expected outcome:** Reader can author a bounded deterministic iteration with item-field consumption.
- **Negative cases:** See DOC-EX-068.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/chord-example-foreach-iteration.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-COMMISSION-01; AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-ACCEPTANCE-FIXTURE-AND-MILESTONE-CHECKLIST-01; reconciliation commission.

### DOC-EX-068 — Iteration failure modes (negative)
- **ID:** DOC-EX-068
- **Title:** Iteration failure modes (negative)
- **Type:** Example (negative)
- **Scenario:** Attempt iteration over non-iterable or missing collections, exceed the iteration ceiling, duplicate a `define` publication from multiple iterations, and observe per-item attributed canonical failures.
- **Audience:** Developers learning the bounded-iteration boundary.
- **Learning objective:** Non-iterable and missing inputs fail explicitly; the ceiling is enforced; published names cannot be overwritten by later iterations (duplicate publication from multiple iterations fails closed); mutable loop-carried assignment is rejected; termination is deterministic.
- **Capabilities:** DARK01–DARK09-class rejection forms of the LE-M3 population; per-item error attribution.
- **Origin:** WS-LE LE-M3.
- **Realisation:** Runtime-realised (LE-M3 DARK population). Documentation NOT generated.
- **Dependencies:** DOC-EX-067, DOC-EX-066 (publication conflicts).
- **Runtime evidence:** `tests/unit/test_wsle_m3_iteration_and_with.py` DARK population.
- **Expected outcome:** Reader can enumerate rejected iteration forms and their canonical errors.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/chord-example-iteration-failures.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-ACCEPTANCE-FIXTURE-AND-MILESTONE-CHECKLIST-01; reconciliation commission.

### DOC-EX-069 — Persona-scoped `with` execution
- **ID:** DOC-EX-069
- **Title:** Persona-scoped `with` execution
- **Type:** Example
- **Scenario:** Fan out authored invocation statements across an authorised persona target set — an explicit persona target and `with all` — with deterministic target ordering and per-target evidence.
- **Audience:** Developers authoring persona-scoped invocations.
- **Learning objective:** `with` resolves a persona target or authorised persona set (all/_all normalised consistently), validates targets against the authorised persona context, executes the invocation body per applicable target in deterministic order, preserves persona identity and authored ordering, applies governance admission per invocation, and journals per-target evidence.
- **Capabilities:** LE-M3 persona-scoped `with`; explicit target; `with all`; persona identity preservation; authored invocation ordering; typed output materialisation.
- **Origin:** WS-LE LE-M3 (persona-scoped with realisation).
- **Realisation:** Runtime-realised (LE-M3 ACCEPTED — GOLD13–GOLD18, per-target evidence EVID02/EVID06, production CLI INT18). Documentation NOT generated.
- **Dependencies:** DOC-EX-051–055 (WS5-A persona family).
- **Runtime evidence:** `tests/unit/test_wsle_m3_iteration_and_with.py` GOLD/DARK/INT populations.
- **Expected outcome:** Reader can author a deterministic persona fan-out with per-target results.
- **Negative cases:** See DOC-EX-070.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/chord-example-with-persona-scoping.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-COMMISSION-01; reconciliation commission.

### DOC-EX-070 — `with` failure modes (negative)
- **ID:** DOC-EX-070
- **Title:** `with` failure modes (negative)
- **Type:** Example (negative)
- **Scenario:** Attempt `with` against unknown, unauthorised or empty persona targets and unsupported `with` forms; observe per-target attributed canonical refusals.
- **Audience:** Developers learning the persona-target boundary.
- **Learning objective:** Unknown and unauthorised persona targets fail explicitly; unsupported `with` forms continue to fail REJECTED-LOUD (`scena.materialisation.unsupported_with_blocks` remains live at `chorais/scena/ast.py` for non-tool/roster-less forms); no invocation is silently dropped; per-target error attribution is observable.
- **Capabilities:** DARK10–DARK12-class rejections; supported-versus-unsupported stage-kind distinction.
- **Origin:** WS-LE LE-M3 (with graduation per commission §16).
- **Realisation:** Runtime-realised (LE-M3 DARK population; graduation of `stage_ir.with_blocks` recorded as a structural disposition with historical REJECTED-LOUD evidence preserved). Documentation NOT generated.
- **Dependencies:** DOC-EX-069, DOC-EX-054 (governance refusal contrast).
- **Runtime evidence:** `tests/unit/test_wsle_m3_iteration_and_with.py` DARK population; preserved REJECTED-LOUD fixtures.
- **Expected outcome:** Reader can distinguish supported `with` forms from permanently rejected forms.
- **Generation status:** EVIDENCE-PENDING.
- **Destination:** `docs/examples/chord-example-with-failures.md`
- **Review owner:** ECOS-J-DEVELOPER-DOCUMENTATION-01.
- **Authority reference:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-COMMISSION-01 (§16 graduation requirements); reconciliation commission.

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
| DOC-EX-041–DOC-EX-050 | WS3-D family; 041 pairs with 046; 042 on 041 + 035; 043 contrasts 044 and pairs with 016; 044 on 042 + 035; 045 on 042 + 044; 046 on 001; 047 on 046 + 028 + 039; 048 on 046; 049 contrasts 014 and pairs with 043 + 048; 050 integrates 041–049 |
| DOC-EX-051–DOC-EX-055 | WS5-A single-persona family (SF-3(b) corrective gate): 052–055 build on 051; 053 and 054 build on 051's provider/governance surfaces; 054 contrasts DOC-EX-014 (tool-stage refusal); 055 builds on 051 + 010; the legacy persona-compatibility example is NOT WS5-A evidence and is consumed by none of these designators |
| DOC-EX-056–DOC-EX-062 | WS6-D language-evolution and collective-decision family (all EVIDENCE-PENDING): 056 is the authored key of the D1 `conflict_resolution` contract carried by 062; 057 is the D2-L2 discovery surface; 058–061 form the D2 language chain (059 on 058; 060 on 058 + 059; 061 on 010); 062 requires 001; walkthrough consumers DOC-WT-012 (058–061) and DOC-WT-013 (056, 057, 062) — see `docs/walkthrough-matrix.md` |
| DOC-EX-063–DOC-EX-070 | WS-LE language-evolution family (all EVIDENCE-PENDING, runtime-realised planning records): 064 is the negative of 063; 066 the negative of 065; 068 the negative of 067; 070 the negative of 069; 067 builds on 010 + 058 + 063; 069 builds on the WS5-A persona family 051–055; walkthrough consumers DOC-WT-014–019 — see `docs/walkthrough-matrix.md` |
| Walkthroughs consuming examples | WT-001 (001–007), WT-002 (002, 021), WT-003 (010, 011), WT-004 (020, 021, 027–029), WT-008 (041, 042, 044, 046), WT-009 (041–043, 046–048), WT-010 (041–049), WT-011 (051–055), WT-014 (010, 063, 064), WT-015 (010, 065, 066), WT-016 (067, 068), WT-017 (051–055, 069, 070), WT-018 (006, 014, 049, 064, 066, 068, 070), WT-019 (005, 065, 067, 069) — see `docs/walkthrough-matrix.md` |
| Tutorials consuming examples | TUT-001 (002, 018, 021, WT-001, WT-002), TUT-002 (002–004), TUT-003 (018, 021, 027, 028), TUT-004 (008, 010, 023, 027–030), TUT-007 (006, 014, 030), TUT-008 (001, 003), TUT-011 (041–049, WT-008, WT-009) — see `docs/tutorials-matrix.md` |

---

## Summary

| Generation status | Count |
|---|---|
| READY-FOR-GENERATION | 54 |
| EVIDENCE-PENDING | 16 |
| DESIGNATED | 0 |
| GENERATED | 0 |
| VALIDATED | 0 |
| PUBLISHED | 0 |
| **Total designators** | **70 |

Attributable count reconciliation (2026-12-18, WS6-D language-evolution directive gate): the previous summary (54 READY-FOR-GENERATION / 1 EVIDENCE-PENDING) had no total row and did not reflect the DOC-EX-051–055 WS5-A additions in its header-era totals. With DOC-EX-056–062 added the reconciled counts are 54 READY-FOR-GENERATION / 8 EVIDENCE-PENDING (DOC-EX-034 MCP placeholder and the seven WS6-D designators) / 62 total. No designator identifier changed; no example generation is authorised.

Attributable count reconciliation (2026-12-21, WS-LE pre-LE-M4 documentation-matrix reconciliation gate): with DOC-EX-063–070 added the reconciled counts are 54 READY-FOR-GENERATION / 16 EVIDENCE-PENDING (DOC-EX-034 MCP placeholder, the seven WS6-D designators and the eight WS-LE designators) / 70 total. The WS-LE family rows are runtime-realised planning records whose realisation is established by the accepted LE-M1/M2/M3 evidence; their Generation status remains EVIDENCE-PENDING because no documentation generation is authorised. No designator identifier changed; no example generation is authorised.

Corpus status at record date: `chord-sanity-all` 138/138 (2026-12-15, WS3-D gate; 124 + 14 WS3-D fd fixtures); full unit suite 10,499 passed / 12 skipped / 0 failed (WS3-D gate).

Corpus status at hardening gate: `chord-sanity-all` 141/141 (2026-12-15, WS3-D Completion Hardening gate; fd15–fd17 journey fixtures added); full unit suite 10,525 passed / 12 skipped / 0 failed (hardening gate, 2026-12-15).

Corpus status at WS5-A SF-3(b) corrective gate: `chord-sanity tests` 149/149 (2026-12-15; the two additive `ws5a_persona_cli_*.chord` fixtures included); full unit suite 10,590 passed / 12 skipped / 0 failed (corrective gate, 2026-12-15). DOC-WT-006 and DOC-TUT-009 remain EVIDENCE-PENDING; the WS5-A single-persona family (DOC-EX-051–055, DOC-WT-011) is R4-labelled runtime-realised content, NOT R5 end-user content.

End of examples-matrix (with WS5-A SF-3(b) corrective-gate additive update).
