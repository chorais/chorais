# D6 — FIXTURE-TO-DOCUMENTATION-TRACEABILITY-MATRIX-01

| Field | Record |
|---|---|
| Commission | AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01 (§9) + Addendum DOC-MATRIX-01 (§11 evidence-chain format) |
| Deliverable | D6: Fixture-to-Documentation Traceability Matrix |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 |
| Executor | Zed |
| Date | 2026-12-14 |
| Classification | Documentation planning deliverable — read-only reconciliation, no implementation, no .fugue/future edits |
| Corpus inspected | `tests/fixtures/**/*.chord` — **92 files enumerated 2026-12-14** |

---

## 1. Corpus inventory

| Fixture group | Files | Count | Character |
|---|---|---|---|
| `tests/fixtures/runtime/ws3a/` | fa01..fa08 | 8 | WS3-A reference-resolution fixture corpus (FA-01..FA-08) — individually enumerated in §3 |
| `tests/fixtures/runtime/ws3b/` | fb01..fb04 | 4 | WS3-B join-result-binding fixture corpus (FB-01..FB-04) — individually enumerated in §3 |
| `tests/fixtures/runtime/plugins/` | `system_probe_reference.chord` | 1 | System Probe reference composition |
| `tests/fixtures/scena/` | 10 valid top-level + 11 `invalid/` | 21 | Scena block-level language fixtures (parser/validator negative set) |
| `tests/fixtures/concurrency/` | aggregate*, barrier, deterministic, full, parallel_*, wait_* | 19 | WS-4 parallel/join/aggregate corpus (Level-I and Level-S shapes) |
| `tests/fixtures/persona/` | persona_hydration_scena, persona_profile_refs, persona_uses_*, persona_visibility_imports, test_inheritance, unified_persona_full | 7 | Persona declaration/hydration/visibility shapes |
| `tests/fixtures/expansions/` | 9 `valid/` + 4 `invalid/` | 13 | Expansion/default-category fixtures (providers, memory, persona, cognition, safety, cluster, assembly, composition, general) |
| `tests/fixtures/chorus/` | 4 valid + 3 `invalid/` | 7 | Chorus composition semantics (routing, assembly references) |
| `tests/fixtures/hitl_3/reference_corpus/` | batches L, M, N, O, P (one `.chord` each) | 5 | HITL-3 reference corpus (domain remediation, grammar unification, governed cognition, cluster materialisation/consensus) |
| `tests/fixtures/breakthrough/` | `sky_blue.chord`, `sky_blue_unknown_model.chord` | 2 | Visualise-execution-plan golden corpus (E3-A) |
| `tests/fixtures/minor/` | minimal_assembly, minimal_cluster, minimal_persona | 3 | Minimal milestone corpus |
| `tests/fixtures/major/` | `reference_persona_major.chord` | 1 | Major milestone reference |
| `tests/fixtures/mvp/dark/` | `governance_metadata_error.chord` | 1 | Negative governance-metadata validation fixture |
| **Total** | | **92** | |

**Linked sanity corpus:** the accepted baseline is **chord-sanity-all 118/118, ACCEPTED 2026-12-14** (WS3-B acceptance disposition §8, D-7: "every subsequent workstream changing Chord semantics SHALL maintain the accepted fixture corpus; no fixture may be silently excluded, weakened or rewritten"). The 118-fixture corpus spans the wider `tests/` Chord corpus (beyond the 92 files under `tests/fixtures/`); **per-file membership of each of the 92 in the 118 was not re-executed in this reconciliation and is UNVERIFIED at file grain** — the group-level linkage to the accepted baseline is recorded, not re-proven.

---

## 2. WS3-A fixtures — individual enumeration (R4 RUNTIME-REALISED, WS3-A ACCEPTED AND COMPLETE)

Realisation level for all eight: **R4 RUNTIME-REALISED** (WS3-A acceptance disposition §5; RC-WS3A-5 CLOSED — the fixtures become part of the continuing Chord language-conformance baseline). All positive; FA-07 additionally exercises governance metadata disclosure. Source of capability truth: `WS3-A-FIXTURE-COMPLETION-REPORT-01.md`; tests: FA-AC-01..10 + C8A-01..10 + SP-A1..A4 + GOV1-01..10 (31 WS3-A conformance tests passing).

| Fixture | Capability demonstrated | Runtime test | WS origin | Level | Pos/neg | Documentation family | Sanity |
|---|---|---|---|---|---|---|---|
| `fa01_inputs_reference.chord` | Composition inputs (`<inputs>`) reference resolution | `tests/unit/test_ws3a_fixture_corpus_fa.py` (FA-AC-01..10); `tests/unit/test_ws3a_binding_realisation.py` | WS3-A | R4 | positive | Getting started / Data flow | chord-sanity-all 118/118 (2026-12-14) |
| `fa02_stage_output_reference.chord` | Stage-output qualified reference consumption | `test_ws3a_fixture_corpus_fa.py`; `test_ws3a_binding_realisation.py` | WS3-A | R4 | positive | Data flow | 118/118 |
| `fa03_probe_authored_input.chord` | Authored input through the canonical binding contract into a probe subprocess | `test_ws3a_fixture_corpus_fa.py`; `tests/unit/test_ws3a_system_probe_sp_a.py` (SP-A) | WS3-A | R4 (System Probe evidence) | positive | Getting started / System Probe | 118/118 |
| `fa04_chained_execution.chord` | Multi-stage chained execution with intermediate bindings | `test_ws3a_fixture_corpus_fa.py`; `test_ws3a_binding_realisation.py` | WS3-A | R4 | positive | Data flow | 118/118 |
| `fa05_typed_reference.chord` | Typed reference carriage through resolution | `test_ws3a_fixture_corpus_fa.py`; `test_ws3a_binding_realisation.py` | WS3-A | R4 | positive | Data flow / Language reference | 118/118 |
| `fa06_literal_preservation.chord` | Literal preservation when no reference resolves (intentional literal-string behaviour) | `test_ws3a_fixture_corpus_fa.py`; `test_ws3a_binding_realisation.py` | WS3-A | R4 | positive | Data flow / Troubleshooting | 118/118 |
| `fa07_governance_metadata.chord` | Governance metadata disclosure through the binding path | `test_ws3a_fixture_corpus_fa.py`; `tests/unit/test_governance_fixture_semantics_x577.py` (governance fixture semantics) | WS3-A | R4 | positive | Governance | 118/118 |
| `fa08_error_reference.chord` | Missing-reference loud failure diagnostics | `test_ws3a_fixture_corpus_fa.py`; `test_ws3a_binding_realisation.py` | WS3-A | R4 | **negative-path capability (loud failure)** | Troubleshooting / Data flow | 118/118 |

## 3. WS3-B fixtures — individual enumeration (R4 RUNTIME-REALISED, WS3-B ACCEPTED AND COMPLETE)

Realisation level for all four: **R4 RUNTIME-REALISED** (WS3-B acceptance disposition §7, D-3, via SP-B1..SP-B5 end-to-end subprocess evidence). All positive; negative behaviour covered by NB-01..10 in the WS3-B test files.

| Fixture | Capability demonstrated | Runtime test | WS origin | Level | Pos/neg | Documentation family | Sanity |
|---|---|---|---|---|---|---|---|
| `fb01_any_winner_reference.chord` | ANY join — winner selection and participant-qualified access | `tests/unit/test_ws3b_fixture_corpus_fb.py` (FB-AC-01..10); `tests/unit/test_ws3b_join_result_binding.py` (C8B-01..12); `tests/unit/test_ws3b_system_probe_sp_b.py` (SP-B1..B5) | WS3-B | R4 | positive | Parallel execution / Coordination | 118/118 |
| `fb02_quorum_selected_results.chord` | QUORUM join — selected-result access semantics | same three files | WS3-B | R4 | positive | Parallel execution / Coordination | 118/118 |
| `fb03_participant_qualified_reference.chord` | Participant-qualified result references (`stage:<id>` mapping to authored identity) | same three files | WS3-B | R4 | positive | Coordination / Data flow | 118/118 |
| `fb04_join_to_tool_handoff.chord` | Join-result binding → subsequent tool stage hand-off (canonical Alternative-2 pattern) | same three files | WS3-B | R4 | positive | Coordination | 118/118 |

## 4. Remaining fixture groups

Where no direct unit-test linkage could be located, the entry says so explicitly (DOC-MATRIX §11: "where a link is unavailable, the entry SHALL identify the missing dependency") rather than asserting one. Realisation levels are recorded only where an authoritative instrument records them; otherwise "R-level not recorded (UNVERIFIED)".

| Fixture group (path) | Capability demonstrated | Associated runtime test file(s) | WS origin | Realisation level | Pos/neg | Documentation family | Sanity |
|---|---|---|---|---|---|---|---|
| `tests/fixtures/runtime/plugins/system_probe_reference.chord` | System Probe reference composition (probe operations context) | **NONE LOCATED** — no test file in `tests/` references this fixture by name; SP-A/SP-B probe tests build their Chord sources inline | WS-1 (System Probe lineage) | System Probe = **R5 qualification context** (WS-1 closure §4) | positive | System Probe / Plugin tutorials | 118/118 (group-level) |
| `tests/fixtures/scena/` (10 valid: allow_deny, full, ingress, memory, minimal, providers, registry, resources, run, safety) | Scena block language: run, registry, ingress, allow/deny, resources, providers, safety, memory sections; end-to-end emit/validate | `tests/unit/test_scena_parser.py` (direct `FIXTURES = tests/fixtures/scena`); family: `test_scena_validator.py`, `test_scena_ir.py`, `test_scena_end_to_end_emitter.py`, `test_scena_end_to_end_validator.py` | WS-1 / Chord language lineage (pre-WS-3) | R-level not recorded (UNVERIFIED) — language-conformance corpus | positive | Language reference | 118/118 (group-level) |
| `tests/fixtures/scena/invalid/` (11: allow_deny_conflict, allow_deny_invalid_pattern, allow_duplicate_pattern, ingress_invalid_exposure, ingress_missing_exposure, ingress_non_scalar_field, registry_invalid_overlay_path, resources_compute_cores_zero, resources_memory_limit_invalid, run_invalid_version, run_unknown_chorus) | Loud rejection of invalid scena semantics (conflicts, invalid patterns, bad versions, unknown chorus refs, invalid resources) | `test_scena_parser.py` (invalid set still parses for validator) + validator family above | WS-1 / Chord language lineage | R-level not recorded (UNVERIFIED) | **negative** | Language reference / Troubleshooting | 118/118 (group-level) |
| `tests/fixtures/concurrency/` (19: aggregate, aggregate_strategy_all/any/first/named/quorum/timeout/unknown, aggregate_timeout, barrier, deterministic, full, parallel_actions, parallel_fanout, parallel_join_strategies, parallel_strategy, parallel_timeout, wait_join, wait_timeout) | Level-I parallel authoring (strategy, timeout), Level-S wait/aggregate qualifier shapes, join strategies ALL/first/any/quorum_n, barrier/deterministic semantics | `tests/unit/test_ws4_stage_executor_parallel.py` (canonical stage-executor parallel/join evidence; references fixture shapes; direct file-load linkage **NOT LOCATED** for most files — linkage is shape/comment-level); `tests/unit/test_ws1_semantic_fidelity_x1a.py` (inline sources with matching filenames: parallel_fanout, barrier, wait_joiner); per D2: `tests/unit/test_ws4_parallel_coordinator.py`, `tests/unit/test_ws4_runtime_loop_parallel.py`, `tests/test_g3_parallel_aggregate.py` | WS-4 | **R4 RUNTIME-REALISED** (WS-4 CLOSED/ACCEPTED; Level-S timeout/strategy authoring additionally accepted via RC-WS4-6 / RC-FCP-1A, 2026-12-14) | positive + negative shapes (`aggregate_strategy_unknown`, timeout failures) | Parallel execution / Coordination | 118/118 (group-level) |
| `tests/fixtures/persona/` (7) | Persona declaration, hydration (scena), profile refs, transitive/conflicting uses, visibility imports, unified persona shape | **NONE LOCATED** — no test file in `tests/` references `fixtures/persona` by path; only a HITL-3 results artefact mentions it | WS-5 lineage (persona/cognition — WS-5 NOT OPENED) | Persona execution **unrealised** (WS-5 unopened); parse-shape coverage only | positive (parse-shape) | **Personas — NO FIXTURE-SUPPORTED REALISED FAMILY** (placeholder family per DOC-MATRIX §9: WS-5 persona execution) | 118/118 (group-level) |
| `tests/fixtures/expansions/valid/` (9 categories) | Expansion/default categories: assembly, cluster, cognition, composition, general, memory, persona, providers, safety | `tests/unit/test_expansion_regression_suite.py` (`FIXTURES = tests/fixtures`; valid-category coverage test) | Chord language / loader lineage | R-level not recorded (UNVERIFIED) | positive | Language reference / Getting started | 118/118 (group-level) |
| `tests/fixtures/expansions/invalid/` (4) | Loud rejection of invalid expansion blocks (block, category, name, version) | `test_expansion_regression_suite.py` (invalid category/name/version tests) | Chord language / loader lineage | R-level not recorded (UNVERIFIED) | **negative** | Language reference / Troubleshooting | 118/118 (group-level) |
| `tests/fixtures/chorus/` (full, full_2part, literals, minimal + 3 invalid: assembly_reference, routing_cycle, routing_unknown_alias) | Chorus composition semantics: multi-part composition, routing (incl. cycle and unknown-alias refusals), assembly references | `tests/unit/test_chorus_parser.py` (direct `FIXTURES = tests/fixtures/chorus`); `tests/test_roundtrip_g2b.py`; `tests/unit/test_query_propagation_x10.py` (loads `full.chord`) | Chorais composition lineage (X55-series) | R-level not recorded (UNVERIFIED) | positive + **negative** | Language reference / Coordination | 118/118 (group-level) |
| `tests/fixtures/hitl_3/reference_corpus/` (batch_l domain_remediation_contract_stabilisation, batch_m grammar_unification_ir_pipeline, batch_n production_governed_cognition, batch_o cluster_materialisation_consensus, batch_p governed_cluster_capability_completion) | Historical reference corpus: governed cognition, cluster materialisation/consensus, grammar-unification era compositions | `tests/test_hitl_3_batch_p_p4_5_chord_reference_corpus.py` (chord reference-corpus validation) | HITL-3 (historical programme, CLOSED) | R-level not recorded (UNVERIFIED) — historical reference corpus | positive | Language reference (historical) / Governance (historical context) | 118/118 (group-level) |
| `tests/fixtures/breakthrough/` (sky_blue, sky_blue_unknown_model) | Visualise-execution-plan golden corpus; plan shape stability; unknown-model handling | `tests/unit/test_chord_visualise_execution_plan_e3a.py` (direct fixture paths + golden `.mmd` comparison) | Chorais tooling lineage (E3-A) | R-level not recorded (UNVERIFIED) | positive (+ unknown-model variant) | Getting started (visualisation) / Testing | 118/118 (group-level) |
| `tests/fixtures/minor/` (minimal_assembly, minimal_cluster, minimal_persona) | Minimal milestone compositions for assembly/cluster/persona | `tests/smoke/test_persona_cluster_integration.py`, `tests/smoke/test_cognition_engine_smoke.py`, `tests/unit/test_cluster_runtime_contract_x55b3.py`, `tests/unit/test_execution_cluster.py`, `tests/unit/test_execution_assembly.py` (minimal_cluster/minimal_assembly references located; minimal_persona linkage UNVERIFIED at test-grain) | Chorais runtime lineage | R-level not recorded (UNVERIFIED) | positive | Getting started | 118/118 (group-level) |
| `tests/fixtures/major/reference_persona_major.chord` | Major-milestone persona reference composition | **NONE LOCATED** — no direct test reference found (inventory test only: `tests/test_batch_g1_inventory.py`) | Chorais runtime lineage | R-level not recorded (UNVERIFIED) | positive | Getting started (milestone reference) | 118/118 (group-level) |
| `tests/fixtures/mvp/dark/governance_metadata_error.chord` | Governance-metadata error classification (dark pipeline) | `tests/mvp/test_xm7_full_system_validation.py` (fixture referenced); pinned in `tests/fixtures/mvp/lockdown_manifest.json` | MVP validation lineage (XM7) | R-level not recorded (UNVERIFIED) | **negative** | Governance / Troubleshooting | 118/118 (group-level) |

---

## 5. Proposed documentation designators (per DOC-MATRIX-01 §3/§9 conventions)

Designators below are **proposed catalogue positions** (status DESIGNATED / EVIDENCE-PENDING per DOC-MATRIX §5); no documentation output exists yet — the "Documentation output" link is intentionally absent for every entry and that absence is the recorded missing dependency. Numbering follows the DOC-EX pattern for fixture-backed examples; final numbering authority rests with the ECOS-J documentation commission.

| Proposed designator | Capability | Authority acceptance | Chord fixture | Runtime test | Documentation output |
|---|---|---|---|---|---|
| DOC-EX-001 (proposed) | Composition inputs → qualified reference resolution | WS3-A acceptance disposition (ACCEPTED AND COMPLETE, 2026-12-14) | `runtime/ws3a/fa01`, `fa02`, `fa04`, `fa05` | `test_ws3a_fixture_corpus_fa.py`, `test_ws3a_binding_realisation.py` | **NONE — DESIGNATED** (missing dependency: no generated doc) |
| DOC-EX-002 (proposed) | Literal preservation & missing-reference loud failure | WS3-A acceptance disposition | `runtime/ws3a/fa06`, `fa08` | same | **NONE — DESIGNATED** |
| DOC-EX-003 (proposed) | Binding governance disclosure | WS3-A acceptance + MVP-GOV1-01 locus adjudication (GOV1 evidence accepted in WS3-A suite) | `runtime/ws3a/fa07` | `test_governance_fixture_semantics_x577.py` | **NONE — DESIGNATED** |
| DOC-EX-004 (proposed) | ANY / QUORUM / participant-qualified join results; join→tool hand-off | WS3-B acceptance disposition §7 D-3 (R4 RUNTIME-REALISED) | `runtime/ws3b/fb01`..`fb04` | `test_ws3b_fixture_corpus_fb.py`, `test_ws3b_join_result_binding.py`, `test_ws3b_system_probe_sp_b.py` | **NONE — DESIGNATED** |
| DOC-EX-005 (proposed) | Parallel authoring: strategy, timeout, join-strategy shapes | WS-4 acceptance + RC-WS4-6 implementation acceptance + RC-FCP-1A acceptance (all 2026-12-13/14) | `concurrency/parallel_*`, `aggregate_strategy_*`, `aggregate_timeout`, `wait_*`, `barrier`, `deterministic` | `test_ws4_stage_executor_parallel.py` (+ coordinator/runtime-loop/aggregate tests per D2) — **direct file-load linkage not located for most files (flagged)** | **NONE — DESIGNATED** |
| DOC-EX-006 (proposed) | Scena block language: run/registry/ingress/allow-deny/resources/providers/safety/memory | Language-conformance baseline (R-level not recorded — UNVERIFIED) | `scena/*.chord` + `scena/invalid/*` | `test_scena_parser.py` family | **NONE — DESIGNATED** |
| DOC-EX-007 (proposed) | Chorus composition semantics incl. routing refusals | R-level not recorded — UNVERIFIED | `chorus/*` incl. `invalid/*` | `test_chorus_parser.py`, `test_query_propagation_x10.py`, `test_roundtrip_g2b.py` | **NONE — DESIGNATED** |
| DOC-EX-008 (proposed) | Execution-plan visualisation | R-level not recorded — UNVERIFIED | `breakthrough/sky_blue*` | `test_chord_visualise_execution_plan_e3a.py` | **NONE — DESIGNATED** |
| DOC-EX-009 (proposed) | Expansion/default categories (positive + invalid) | R-level not recorded — UNVERIFIED | `expansions/valid/*`, `expansions/invalid/*` | `test_expansion_regression_suite.py` | **NONE — DESIGNATED** |
| DOC-EX-010 (proposed) | System Probe reference composition | WS-1 closure §4 (System Probe R5 qualification) | `runtime/plugins/system_probe_reference.chord` | **NONE LOCATED — missing dependency: no test references this fixture** | **NONE — DESIGNATED** |
| DOC-EX-011 (proposed) | Governance-metadata error (negative path) | XM7 validation lineage (R-level not recorded — UNVERIFIED) | `mvp/dark/governance_metadata_error.chord` | `tests/mvp/test_xm7_full_system_validation.py` | **NONE — DESIGNATED** |
| DOC-EX-012 (proposed) | Minimal compositions (getting-started on-ramp) | R-level not recorded — UNVERIFIED | `minor/minimal_*` | smoke + cluster/assembly unit tests (partial; `minimal_persona` linkage UNVERIFIED) | **NONE — DESIGNATED** |
| DOC-TUT-001..010 (proposed placeholders) | Tutorial scenarios per parent instrument §6 catalogue | Per-scenario; persona/memory/interpolator/Lattice scenarios are **EVIDENCE-PENDING** | fixtures per §4 as available | per §4 | **NONE — DESIGNATED/EVIDENCE-PENDING** |
| DOC-EX-PERSONA / DOC-EX-MEMORY / DOC-EX-INTERPOLATOR / DOC-EX-LATTICE / DOC-EX-MCP (proposed placeholders) | Persona execution (WS-5), memory (WS3-D), interpolators (WS3-C), Lattice, MCP | **NO Authority acceptance — capabilities unrealised** | persona fixtures (parse-shape only); no interpolator/memory fixtures exist | none | **NONE — EVIDENCE-PENDING** (per DOC-MATRIX §9 placeholder rule) |

---

## 6. Documentation-family coverage assessment

| Family (commission §4) | Fixture support? | Evidence |
|---|---|---|
| Language reference | **YES** | scena (21), chorus (7), expansions (13) — parse/validate corpus |
| Getting started | **YES** | minor minimal corpus, breakthrough visualisation, ws3a/fa01/fa03 |
| System Probe | **PARTIAL** | `runtime/plugins/system_probe_reference.chord` exists but has **no located runtime test**; R5 probe evidence lives in inline SP-A/SP-B test sources |
| Parallel execution | **YES** | concurrency (19) + ws3b (fb01/fb02); WS-4 R4 + WS3-B R4 |
| Coordination | **YES** | concurrency aggregate/wait shapes + ws3b (fb03/fb04); RC-WS4-6 timeout authoring accepted |
| Data flow | **YES** | ws3a (fa02/fa04/fa05/fa06/fa08) + fb03 |
| Governance | **YES** | ws3a/fa07, mvp/dark negative fixture, GOV1 test evidence |
| Testing | **YES** | corpus itself + `test_batch_g1_inventory.py` categories + sanity script |
| Troubleshooting | **YES (negative corpus)** | scena/invalid (11), chorus/invalid (3), expansions/invalid (4), fa08, governance_metadata_error |
| Plugin tutorials | **PARTIAL** | plugin fixtures: only `runtime/plugins/system_probe_reference.chord`; no plugin-admission/identity fixtures; RC-I11-1/RC-P4-1 open |
| **Interpolators** | **NO** | WS3-C NOT OPENED; no interpolator fixtures exist |
| **Memory** | **NO** | WS3-D NOT OPENED; no runtime memory fixtures (only `scena/memory.chord` block syntax and `expansions/valid/memory_defaults.chord` — declaration-shape only, no memory execution evidence) |
| **Personas** | **NO (realised)** | 7 persona fixtures exist as parse-shape corpus, but persona execution is unrealised (WS-5 unopened); **no test file loads them** |

---

## 7. Gaps and flags for the Authority (no action taken)

| # | Gap |
|---|---|
| G-1 | **`tests/fixtures/runtime/plugins/system_probe_reference.chord` has no located runtime-test linkage** — the only plugin-named fixture in the corpus is not referenced by any test under `tests/`. Either identify its consuming test/commission or flag it for the fixture-corpus maintenance obligation. |
| G-2 | **`tests/fixtures/persona/` (7 files) and `tests/fixtures/major/reference_persona_major.chord` have no located direct test linkage** — they appear to be exercised only by the chord-sanity corpus scan. Their capability (persona execution) is unrealised; docs must treat them as declaration-shape corpus only. |
| G-3 | **`tests/fixtures/concurrency/` direct file-load linkage is comment/shape-level** in `test_ws4_stage_executor_parallel.py`; the WS-4 runtime evidence sources are largely inline in the test files. Fixture-to-test traceability for this group is weaker than for ws3a/ws3b. |
| G-4 | **No documentation output exists for any designator** — every evidence chain currently terminates at "Runtime test"; the Documentation-output link is the systematic missing dependency. This is expected at the instruction-corpus stage (parent instrument §1) and is recorded, not a defect of the fixtures. |
| G-5 | **Interpolators, memory, personas, MCP, Lattice have no realised fixture support** — matching DOC-MATRIX §9 placeholder families, which SHALL remain EVIDENCE-PENDING. WS3-C (interpolators) and WS3-D (memory) are recorded as proposed-but-NOT-OPENED stages. |
| G-6 | Per-file membership of the 92 fixtures in the accepted 118/118 sanity baseline was **not re-executed** in this read-only reconciliation (group-level linkage recorded; per-file grain UNVERIFIED). |

---

End of D6.
