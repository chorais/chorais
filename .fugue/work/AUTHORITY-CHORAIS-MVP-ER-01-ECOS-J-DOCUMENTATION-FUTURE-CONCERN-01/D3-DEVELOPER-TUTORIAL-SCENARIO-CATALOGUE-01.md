# D3 — DEVELOPER TUTORIAL SCENARIO CATALOGUE 01

| Field | Value |
|---|---|
| Commission | AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01 |
| Deliverable | D3 — Developer Tutorial Scenario Catalogue |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 |
| Executor | Zed |
| Date | 2026-12-14 |
| Classification | Documentation planning deliverable — no implementation |

Read-only planning deliverable. Scenarios follow the ten mandated by commission §6. Feasibility classifications use the generation-readiness vocabulary of ADDENDUM-DOC-MATRIX-01 (DESIGNATED / EVIDENCE-PENDING / READY-FOR-GENERATION) and the addendum's mandatory distinction: a designator is NOT classified READY-FOR-GENERATION as an executable end-user tutorial unless its required capabilities have sufficient implementation evidence.

**Proposed destination for all generated tutorials: `docs/examples/tutorials/` — this directory does not exist today (verified 2026-12-14) and would be created at generation time.**

---

## 1. Catalogue Summary

| # | Scenario | Classification |
|---|---|---|
| 1 | System information collection | READY-FOR-GENERATION CANDIDATE |
| 2 | Personalised greeting workflow | READY-FOR-GENERATION CANDIDATE |
| 3 | Parallel engineering checks | READY-FOR-GENERATION CANDIDATE |
| 4 | Release-readiness assessment | READY-FOR-GENERATION CANDIDATE |
| 5 | Data transformation | EVIDENCE-PENDING (WS3-C not opened) |
| 6 | Memory-backed workflow | EVIDENCE-PENDING (WS3-D not opened) |
| 7 | Governed tool execution | READY-FOR-GENERATION CANDIDATE |
| 8 | Custom plugin development | PARTIALLY READY (realised WS-1 scope: READY-FOR-GENERATION CANDIDATE; broader authoring/publishing: EVIDENCE-PENDING) |
| 9 | Multi-persona analysis | EVIDENCE-PENDING (WS-5 not opened) |
| 10 | Knowledge-enriched orchestration | EVIDENCE-PENDING (Lattice not authorised) |

Feasibility counts: **5 READY-FOR-GENERATION CANDIDATES** (1, 2, 3, 4, 7) · **1 PARTIALLY READY** (8) · **4 EVIDENCE-PENDING** (5, 6, 9, 10).

## 2. Scenario Catalogue

### TUT-01 — System information collection

| Field | Value |
|---|---|
| Proposed title | "First Execution: Collecting System Information with the System Probe" |
| Problem scenario | A developer wants to observe facts about the execution environment from inside a Chord composition, before trusting any richer pipeline. |
| Capabilities exercised | Canonical plugin execution; System Probe (four operations); invocation envelopes; provenance and replay metadata on outputs. |
| Realisation level | **REALISED.** WS-1 CLOSED/ACCEPTED — System Probe R5 END-USER-REALISED, with two recorded qualifications that the tutorial must state honestly: plugin identity collision RC-I11-1; registry precedence RC-P4-1. |
| Fixtures / tests | `tests/fixtures/runtime/ws3a/fa03_probe_authored_input.chord`; `tests/fixtures/runtime/plugins/system_probe_reference.chord`; `tests/unit/test_ws3a_system_probe_sp_a.py` (SP-A1..A4); `tests/unit/test_ws3b_system_probe_sp_b.py` (SP-B1..B5); `tests/unit/test_ws1_probe_adapter.py`, `tests/unit/test_ws1_probe_manifest_admission.py`. |
| Feasibility | **READY-FOR-GENERATION CANDIDATE** — accepted evidence complete; qualifications to be included verbatim. |
| Destination | `docs/examples/tutorials/` (new directory). |

### TUT-02 — Personalised greeting workflow

| Field | Value |
|---|---|
| Proposed title | "Passing Values into a Composition: Inputs and Tool Arguments" |
| Problem scenario | A developer wants a composition whose behaviour depends on caller-supplied data — e.g. a greeting composed from a `name` input — rather than hard-coded values. |
| Capabilities exercised | Composition inputs (`inputs.` binding); authored tool invocation arguments; provider identity and arguments (WS-1); stage-output consumption for a second stage. |
| Realisation level | **REALISED.** WS-1 provider identity/arguments CLOSED/ACCEPTED (R5); WS3-A ACCEPTED AND COMPLETE (C-8a CLOSED, R4 RUNTIME-REALISED). |
| Fixtures / tests | `tests/fixtures/runtime/ws3a/fa01_inputs_reference.chord`, `fa03_probe_authored_input.chord`, `fa05_typed_reference.chord`; conformance C8A-01..10; `tests/unit/test_ws3a_binding_realisation.py`. |
| Feasibility | **READY-FOR-GENERATION CANDIDATE.** |
| Destination | `docs/examples/tutorials/`. |

### TUT-03 — Parallel engineering checks

| Field | Value |
|---|---|
| Proposed title | "Checking Many Things at Once: Parallel Scopes with ALL, ANY and QUORUM" |
| Problem scenario | A developer must run several independent checks (lint, type, licence, security) and combine their outcomes under different acceptance rules: all must pass (ALL), first success suffices (ANY/FIRST), or a threshold must be met (QUORUM). |
| Capabilities exercised | Sequential vs parallel execution; ALL/FIRST/ANY; QUORUM; aggregate strategy; timeouts; empty-scope refusal; participant attribution; join-result selection (ANY winner, QUORUM-selected results). |
| Realisation level | **REALISED.** WS-4 CLOSED/ACCEPTED (all listed strategies realised). WS3-B join results ACCEPTED AND COMPLETE (C-8b CLOSED, R4 RUNTIME-REALISED). |
| Fixtures / tests | `tests/fixtures/concurrency/parallel_fanout.chord`, `parallel_actions.chord`, `parallel_strategy.chord`, `parallel_join_strategies.chord`, `parallel_timeout.chord`, `aggregate_strategy_quorum.chord`; `tests/fixtures/runtime/ws3b/fb01_any_winner_reference.chord`, `fb02_quorum_selected_results.chord`; negative grammar: `tests/golden/errors/parallel_parenthesised_quorum.chord`, `aggregate_parenthesised_quorum.chord`, `parallel_lowercase_strategy_all.chord`; tests `test_ws4_parallel_coordinator.py`, `test_ws4_runtime_loop_parallel.py`, `test_ws4_stage_executor_parallel.py`, `test_g3_parallel_aggregate.py`; conformance C8B-01..12. |
| Feasibility | **READY-FOR-GENERATION CANDIDATE.** |
| Destination | `docs/examples/tutorials/`. |

### TUT-04 — Release-readiness assessment

| Field | Value |
|---|---|
| Proposed title | "Coordinating Evidence from Many Sources: A Release-Readiness Composition" |
| Problem scenario | A developer must assemble a go/no-go assessment from multiple evidence sources (test results, probe outputs, check outcomes), wait on named participants, exclude failed/late contributors, and hand the selected result to a downstream tool stage. |
| Capabilities exercised | NAMED wait; participant attribution; QUORUM-selected and participant-qualified results; join-to-tool hand-off; failed/late-result exclusion; stage identity mapping; timeouts; aggregate strategy. |
| Realisation level | **REALISED.** WS-4 CLOSED/ACCEPTED; WS3-B ACCEPTED AND COMPLETE (C-8b CLOSED, R4 RUNTIME-REALISED). |
| Fixtures / tests | `tests/fixtures/runtime/ws3b/fb01_any_winner_reference.chord`, `fb02_quorum_selected_results.chord`, `fb03_participant_qualified_reference.chord`, `fb04_join_to_tool_handoff.chord`; `tests/fixtures/runtime/plugins/system_probe_reference.chord`; `tests/fixtures/concurrency/parallel_join_strategies.chord`, `aggregate_strategy_quorum.chord`; conformance C8B-01..12, SP-B1..B5. |
| Feasibility | **READY-FOR-GENERATION CANDIDATE.** |
| Destination | `docs/examples/tutorials/`. |

### TUT-05 — Data transformation

| Field | Value |
|---|---|
| Proposed title | (proposed) "Transforming Values: Interpolators and Typed Values" |
| Problem scenario | A developer wants to compose, format and transform values between stages (e.g. interpolate a probe result into a message, apply typed conversions). |
| Capabilities exercised | Interpolators; typed values. |
| Realisation level | **NOT REALISED — DEFERRED.** WS3-C interpolators: **not opened**. No conformance corpus, no fixtures, no accepted evidence. Adjacent realised capability: WS3-A typed reference values (`fa05_typed_reference.chord`) cover typed binding, NOT interpolation — the tutorial must not conflate them. |
| Fixtures / tests | None for interpolation (adjacent: `tests/fixtures/runtime/ws3a/fa05_typed_reference.chord`; unrelated test artefact `tests/test_hitl_2_batch_f_interpolation.py` is HITL-era and is not evidence). |
| Feasibility | **EVIDENCE-PENDING.** Designator may be recorded as DESIGNATED only; SHALL NOT be classified READY-FOR-GENERATION (addendum §5 mandatory distinction). |
| Destination | `docs/examples/tutorials/` (recorded now, generated after WS3-C acceptance). |

### TUT-06 — Memory-backed workflow

| Field | Value |
|---|---|
| Proposed title | (proposed) "Remembering Between Runs: A Memory-Backed Workflow" |
| Problem scenario | A developer wants to persist information from one execution and retrieve it in a later one. |
| Capabilities exercised | Memory reference semantics (`memory.` root); persistence and retrieval authoring. |
| Realisation level | **NOT REALISED — DEFERRED.** WS3-D memory: **not opened**. The `memory.` qualified-reference grammar is ratified in WS3-A's reference namespace, but no runtime memory capability exists. **Caution:** `tests/fixtures/scena/memory.chord` exists as a parser-era scena fixture — it is NOT runtime memory evidence and must not be cited as such. |
| Fixtures / tests | None (see caution above). |
| Feasibility | **EVIDENCE-PENDING** (DESIGNATED only). |
| Destination | `docs/examples/tutorials/` (generated after WS3-D acceptance). |

### TUT-07 — Governed tool execution

| Field | Value |
|---|---|
| Proposed title | "When the Platform Says No: Governed Execution, Admission and Refusal" |
| Problem scenario | A developer wants to understand what happens when a tool invocation is not permitted: how governance is expressed in source, how admission is checked, how refusal surfaces, and how to diagnose it. |
| Capabilities exercised | Governance expression in Chord; WS-1 governance refusal on the canonical plugin execution path; binding governance (WS3-A); refusal diagnostics; governance/provenance explanation (parent criteria DOC-07/DOC-08). |
| Realisation level | **REALISED** (scope: WS-1 governance refusal; WS3-A binding governance; WS-4 empty-scope refusal). Language-block governance (`@policy(strict)`, `allow/deny` transitions) is separately documented at spec level (`docs/spec/chord/chord-governance-blocks.md`) but predates the MVP admission path. |
| Fixtures / tests | `tests/fixtures/runtime/ws3a/fa07_governance_metadata.chord`, `fa08_error_reference.chord` (loud failure); `tests/fixtures/scena/allow_deny.chord` + `tests/fixtures/scena/invalid/allow_deny_*.chord` (parser-level governance validation); `tests/unit/test_ws1_probe_manifest_admission.py`; `tests/unit/test_ws1_i11_loader_disposition.py`. |
| Feasibility | **READY-FOR-GENERATION CANDIDATE** (realised scope; must distinguish runtime admission/refusal from spec-era governance blocks). |
| Destination | `docs/examples/tutorials/`. |

### TUT-08 — Custom plugin development

| Field | Value |
|---|---|
| Proposed title | (proposed) "Building Your Own Capability: Plugins, Manifests and Registration" |
| Problem scenario | A developer wants to author a custom capability, package it as a plugin, register it, and invoke it from a Chord composition. |
| Capabilities exercised | Plugin manifests and loading; plugin admission; registration and identity; invocation from Chord; failure modes (identity collision, registry precedence). |
| Realisation level | **PARTIALLY REALISED — split honestly.** Realised (WS-1 CLOSED/ACCEPTED, R5): canonical plugin execution, plugin manifest loading/admission, provider identity and arguments, invocation of registered plugins (evidenced by System Probe as a registered plugin and by WS-1 unit tests). Deferred/not evidenced: broader plugin authoring ergonomics, packaging/publishing/distribution surfaces beyond realised WS-1 loader/I11 scope, plugin development workflow tooling. Recorded qualifications that MUST appear in any generated tutorial: plugin identity collision RC-I11-1; registry precedence RC-P4-1. |
| Fixtures / tests | `tests/fixtures/runtime/plugins/system_probe_reference.chord` (registered-plugin invocation reference); `tests/unit/test_ws1_plugin_manifest_loader.py`, `test_ws1_probe_manifest_admission.py`, `test_ws1_i11_loader_disposition.py`, `test_ws1_i11_real_distribution.py`, `test_ws1_version_carrier.py`, `test_ws1_phase4_canonical_execution.py`. No docs-facing plugin-authoring walkthrough exists (`docs/design/capabilities/tools/*` is design-era material only). |
| Feasibility | **PARTIALLY READY:** the registration → invocation → provenance aspect is a READY-FOR-GENERATION CANDIDATE on WS-1 evidence; a full "build and register a new plugin from scratch" tutorial is **EVIDENCE-PENDING** for the aspects beyond realised WS-1 scope. Recommend a narrow tutorial scoped to manifest → admission → invocation with qualifications, or deferral until plugin formalisation (ECOS-J destination) delivers evidence. |
| Destination | `docs/examples/tutorials/`. |

### TUT-09 — Multi-persona analysis

| Field | Value |
|---|---|
| Proposed title | (proposed) "Dividing the Work: Multi-Persona Cognitive Analysis" |
| Problem scenario | A developer wants several cognitive personas to analyse the same input and combine their assessments. |
| Capabilities exercised | Persona execution; cognitive execution; cluster cognition. |
| Realisation level | **NOT REALISED — DEFERRED.** WS-5 persona execution: **not opened**. WS-6 cluster cognition: not realised. **Caution:** `docs/examples/chord-example-persona-compatibility.md` demonstrates X.10.2-era deterministic persona-registry selection — it is NOT persona-execution evidence and must not be cited as such. |
| Fixtures / tests | None for persona execution. |
| Feasibility | **EVIDENCE-PENDING** (DESIGNATED only). |
| Destination | `docs/examples/tutorials/` (generated after WS-5 acceptance). |

### TUT-10 — Knowledge-enriched orchestration

| Field | Value |
|---|---|
| Proposed title | (proposed) "Composing with Knowledge: Enriching Orchestrations with Lattice" |
| Problem scenario | A developer wants compositions enriched with knowledge retrieved from the Lattice knowledge system (e.g. feed organisational knowledge into a decision stage). |
| Capabilities exercised | Lattice knowledge integration; knowledge retrieval within Chord execution. |
| Realisation level | **NOT REALISED — DEFERRED, NOT AUTHORISED.** Lattice knowledge integration: **not authorised** in this programme. No evidence exists; no cross-programme authority act is implied by recording this scenario. |
| Fixtures / tests | None. |
| Feasibility | **EVIDENCE-PENDING** (DESIGNATED only; gated on a future Authority authorisation). |
| Destination | `docs/examples/tutorials/` (generated only after authorisation and acceptance). |

## 3. Cross-Scenario Requirements (from parent criteria DOC-01..DOC-14)

Every generated tutorial must, per the parent future-concern record:

- Begin with a real-world problem (DOC-03); provide complete Chord source (DOC-04); verify prerequisites and execution instructions (DOC-05); demonstrate expected results (DOC-06); document negative-path behaviour (DOC-07); explain governance and provenance (DOC-08); pass `chord-sanity-all` (DOC-09); support runtime claims with execution evidence (DOC-10); label deferred capabilities accurately (DOC-11); keep terminology consistent with `docs/glossary.md` and the Chord corpus (DOC-12).
- Introduce no unsupported syntax for readability; any new Chord example used by a tutorial SHALL be added to the appropriate fixture or documentation corpus and validated (parent §9).
- Carry the TUT designator pattern per ADDENDUM-DOC-MATRIX-01 §3 (DOC-TUT-nnn), with the 14 mandatory fields and generation-readiness status, using this catalogue as the DESIGNATED seed.

## 4. Proposed Designator Assignments (seed, per addendum §9)

| Designator | Scenario | Status of record at 2026-12-14 |
|---|---|---|
| DOC-TUT-001 | TUT-01 System information collection | DESIGNATED — evidence complete; READY-FOR-GENERATION eligible |
| DOC-TUT-002 | TUT-02 Personalised greeting workflow | DESIGNATED — READY-FOR-GENERATION eligible |
| DOC-TUT-003 | TUT-03 Parallel engineering checks | DESIGNATED — READY-FOR-GENERATION eligible |
| DOC-TUT-004 | TUT-04 Release-readiness assessment | DESIGNATED — READY-FOR-GENERATION eligible |
| DOC-TUT-005 | TUT-05 Data transformation | DESIGNATED — EVIDENCE-PENDING (WS3-C) |
| DOC-TUT-006 | TUT-06 Memory-backed workflow | DESIGNATED — EVIDENCE-PENDING (WS3-D) |
| DOC-TUT-007 | TUT-07 Governed tool execution | DESIGNATED — READY-FOR-GENERATION eligible |
| DOC-TUT-008 | TUT-08 Custom plugin development | DESIGNATED — PARTIALLY READY (narrow WS-1-scope tutorial eligible; full tutorial EVIDENCE-PENDING) |
| DOC-TUT-009 | TUT-09 Multi-persona analysis | DESIGNATED — EVIDENCE-PENDING (WS-5) |
| DOC-TUT-010 | TUT-10 Knowledge-enriched orchestration | DESIGNATED — EVIDENCE-PENDING (not authorised) |

Note on designator identity: DOC-TUT-001 was pre-recorded as a pattern in ADDENDUM-DOC-MATRIX-01 §3 but never applied to any content; assigning it to the System Probe tutorial creates no collision (verified in D1 §7). Identifier stability rule (addendum §6) applies from assignment onward.

## 5. Key Findings Summary (for completion recommendation)

1. **5 of 10 scenarios are READY-FOR-GENERATION CANDIDATES** on accepted evidence alone: System Probe (TUT-01), inputs/arguments (TUT-02), parallel checks (TUT-03), release-readiness coordination (TUT-04), governed execution (TUT-07).
2. **TUT-08 (custom plugin development) is PARTIALLY READY** — WS-1 realised manifest/admission/invocation evidence supports a narrow tutorial with the RC-I11-1 and RC-P4-1 qualifications stated; a full authoring-and-publishing tutorial is EVIDENCE-PENDING beyond realised WS-1 scope.
3. **4 scenarios are EVIDENCE-PENDING**: interpolators (WS3-C, not opened), memory (WS3-D, not opened), multi-persona (WS-5, not opened), Lattice (not authorised). Each must remain DESIGNATED-only per addendum §5; each has a same-name or near-name legacy artefact in the repo (HITL interpolation test, `tests/fixtures/scena/memory.chord`, `chord-example-persona-compatibility.md`) that must NOT be cited as runtime evidence.
4. Destination `docs/examples/tutorials/` does not exist and is a new-directory decision for the generation commission.
5. No tutorial generation was performed; no fixtures, tests, or docs were modified.

End of D3.
