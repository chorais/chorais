# FIXTURE-MANIFEST-01 — Canonical Chord Fixture Corpus

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed

Classification: F-A positive structural conformance · F-B marked negative (`// @expect_parse_error`) · F-C runtime-conformance fixture · X expansion-only (skipped by sanity after parse+lower).

Total `.chord` files: **95** (sanity scan: 95/95 pass — D7).

| Class | Path |
|---|---|
| F-A | `tests/fixtures/breakthrough/sky_blue.chord` |
| F-A | `tests/fixtures/breakthrough/sky_blue_unknown_model.chord` |
| F-A | `tests/fixtures/chorus/full.chord` |
| F-A | `tests/fixtures/chorus/full_2part.chord` |
| F-A | `tests/fixtures/chorus/invalid/assembly_reference.chord` |
| F-A | `tests/fixtures/chorus/invalid/routing_cycle.chord` |
| F-A | `tests/fixtures/chorus/invalid/routing_unknown_alias.chord` |
| F-A | `tests/fixtures/chorus/literals.chord` |
| F-A | `tests/fixtures/chorus/minimal.chord` |
| F-A | `tests/fixtures/concurrency/aggregate.chord` |
| F-A | `tests/fixtures/concurrency/aggregate_timeout.chord` · **NEW** |
| F-A | `tests/fixtures/concurrency/barrier.chord` |
| F-A | `tests/fixtures/concurrency/deterministic.chord` |
| F-A | `tests/fixtures/concurrency/full.chord` |
| F-A | `tests/fixtures/concurrency/parallel_actions.chord` |
| F-A | `tests/fixtures/concurrency/parallel_fanout.chord` |
| F-A | `tests/fixtures/concurrency/parallel_join_strategies.chord` · **NEW** |
| F-A | `tests/fixtures/concurrency/parallel_strategy.chord` |
| F-A | `tests/fixtures/concurrency/parallel_timeout.chord` |
| F-A | `tests/fixtures/concurrency/wait_join.chord` |
| F-A | `tests/fixtures/concurrency/wait_timeout.chord` · **NEW** |
| X | `tests/fixtures/expansions/invalid/invalid_block.chord` |
| F-B | `tests/fixtures/expansions/invalid/invalid_category.chord` |
| X | `tests/fixtures/expansions/invalid/invalid_name.chord` |
| X | `tests/fixtures/expansions/invalid/invalid_version.chord` |
| X | `tests/fixtures/expansions/valid/assembly_defaults.chord` |
| X | `tests/fixtures/expansions/valid/cluster_defaults.chord` |
| X | `tests/fixtures/expansions/valid/cognition_defaults.chord` |
| X | `tests/fixtures/expansions/valid/composition_defaults.chord` |
| X | `tests/fixtures/expansions/valid/general_defaults.chord` |
| X | `tests/fixtures/expansions/valid/memory_defaults.chord` |
| X | `tests/fixtures/expansions/valid/persona_defaults.chord` |
| X | `tests/fixtures/expansions/valid/providers_defaults.chord` |
| X | `tests/fixtures/expansions/valid/safety_defaults.chord` |
| F-A | `tests/fixtures/hitl_3/reference_corpus/batch_l/domain_remediation_contract_stabilisation.chord` |
| F-A | `tests/fixtures/hitl_3/reference_corpus/batch_m/grammar_unification_ir_pipeline.chord` |
| F-A | `tests/fixtures/hitl_3/reference_corpus/batch_n/production_governed_cognition.chord` |
| F-A | `tests/fixtures/hitl_3/reference_corpus/batch_o/cluster_materialisation_consensus.chord` |
| F-A | `tests/fixtures/hitl_3/reference_corpus/batch_p/governed_cluster_capability_completion.chord` |
| F-A | `tests/fixtures/major/reference_persona_major.chord` |
| F-A | `tests/fixtures/minor/minimal_assembly.chord` |
| F-A | `tests/fixtures/minor/minimal_cluster.chord` |
| F-A | `tests/fixtures/minor/minimal_persona.chord` |
| F-A | `tests/fixtures/mvp/dark/governance_metadata_error.chord` |
| F-A | `tests/fixtures/persona/persona_hydration_scena.chord` |
| F-A | `tests/fixtures/persona/persona_profile_refs.chord` |
| F-A | `tests/fixtures/persona/persona_uses_conflicts.chord` |
| F-A | `tests/fixtures/persona/persona_uses_transitive.chord` |
| F-A | `tests/fixtures/persona/persona_visibility_imports.chord` |
| F-A | `tests/fixtures/persona/test_inheritance.chord` |
| F-A | `tests/fixtures/persona/unified_persona_full.chord` |
| F-C | `tests/fixtures/runtime/plugins/system_probe_reference.chord` · **NEW** |
| F-A | `tests/fixtures/scena/allow_deny.chord` |
| F-A | `tests/fixtures/scena/full.chord` |
| F-A | `tests/fixtures/scena/ingress.chord` |
| F-A | `tests/fixtures/scena/invalid/allow_deny_conflict.chord` |
| F-A | `tests/fixtures/scena/invalid/allow_deny_invalid_pattern.chord` |
| F-A | `tests/fixtures/scena/invalid/allow_duplicate_pattern.chord` |
| F-A | `tests/fixtures/scena/invalid/ingress_invalid_exposure.chord` |
| F-A | `tests/fixtures/scena/invalid/ingress_missing_exposure.chord` |
| F-A | `tests/fixtures/scena/invalid/ingress_non_scalar_field.chord` |
| F-A | `tests/fixtures/scena/invalid/registry_invalid_overlay_path.chord` |
| F-A | `tests/fixtures/scena/invalid/resources_compute_cores_zero.chord` |
| F-A | `tests/fixtures/scena/invalid/resources_memory_limit_invalid.chord` |
| F-A | `tests/fixtures/scena/invalid/run_invalid_version.chord` |
| F-A | `tests/fixtures/scena/invalid/run_unknown_chorus.chord` |
| F-A | `tests/fixtures/scena/memory.chord` |
| F-A | `tests/fixtures/scena/minimal.chord` |
| F-A | `tests/fixtures/scena/providers.chord` |
| F-A | `tests/fixtures/scena/registry.chord` |
| F-A | `tests/fixtures/scena/resources.chord` |
| F-A | `tests/fixtures/scena/run.chord` |
| F-A | `tests/fixtures/scena/safety.chord` |
| F-B | `tests/golden/errors/aggregate_invalid_timeout_mode.chord` · **NEW** |
| F-A | `tests/golden/errors/ir_error.chord` |
| F-B | `tests/golden/errors/parallel_lowercase_strategy_all.chord` · **NEW** |
| F-B | `tests/golden/errors/parallel_parenthesised_quorum.chord` · **NEW** |
| F-B | `tests/golden/errors/parse_error.chord` |
| F-A | `tests/golden/errors/validation_error.chord` |
| F-B | `tests/golden/errors/wait_invalid_timeout_duration.chord` · **NEW** |
| F-B | `tests/golden/errors/wait_invalid_timeout_mode.chord` · **NEW** |
| F-B | `tests/golden/errors/wait_timeout_missing_duration.chord` · **NEW** |
| X | `tests/golden/expansions/input.chord` |
| F-A | `tests/golden/governance/input.chord` |
| F-A | `tests/golden/host_style/input.chord` |
| F-A | `tests/golden/invocations/input.chord` |
| F-A | `tests/golden/multi_stage/input.chord` |
| F-A | `tests/golden/simple/input.chord` |
| F-A | `tests/golden/tool_anchor/input.chord` |
| F-A | `tests/golden/transitions/input.chord` |
| F-A | `tests/results/DEMO-ALIGNMENT/DEMO-AL-5/AL5-WP2/evidence/al5wp2-evidence-journey.chord` |
| F-A | `tests/testdata/analyst.chord` |
| F-A | `tests/testdata/assembly_demo.chord` |
| F-A | `tests/testdata/assembly_full_test.chord` |
| F-A | `tests/testdata/divergent-explorer.chord` |
