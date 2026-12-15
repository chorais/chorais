# WS3-D D11 — OUT-01..OUT-18 and OUT-B01..OUT-B18 Acceptance Matrices (Gate OUT-A)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Executable evidence: `tests/unit/test_ws3d_scena_output_realisation.py` — **46 passed**
(re-verified live 2026-12-15). All results through the canonical runtime output path
(`authored_value` binding source delegating to the unchanged WS3-A/WS3-C contract; no
second resolver).

## 1. Commission matrix OUT-01..OUT-18

| ID | Scenario | Test(s) / evidence | Result |
|---|---|---|---|
| OUT-01 | Literal output | `test_literal_output_resolves_and_terminates`; fd01 | PASS |
| OUT-02 | `inputs.*` output | `test_out_b05_input_output_resolved` | PASS |
| OUT-03 | `stages.*` output | `test_out_b04_b06_stage_and_literal_outputs_resolved` | PASS |
| OUT-04 | `joins.*` output | `test_out_b07_join_selected_output_eligible_population_only`; fd04 | PASS |
| OUT-05 | `memory.*` output | fd06/fd07 lowering + `test_run_level_retrieval_transformed_into_tool`; governance via `test_memory_scopes_normalised_through_full_pipeline` | PASS |
| OUT-06 | Transformed value | `test_out_b09_transformation_chain_honoured`; fd05 | PASS |
| OUT-07 | Structured value | `test_out_b12_structured_output_preserves_type`; fd03 | PASS |
| OUT-08 | Missing reference | `test_out_b10_missing_reference_fails_loud_no_output_stage`; fd10 | PASS |
| OUT-09 | Restricted reference | `test_governance_refusal_never_becomes_output` | PASS |
| OUT-10 | Failed/late participant not exposed | `test_out_b07_...eligible_population_only` (eligible population only) | PASS |
| OUT-11 | CLI execution | OUTPUTS block via `chord run --output text`; envelope `outputs` via `chorais run` (D8; probe `ws3d_ob_cli_probe.py`) | PASS |
| OUT-12 | Programmatic execution | same underlying resolved-output contract; `chorais run` JSON envelope fields | PASS |
| OUT-13 | Repeat execution | `test_abs_12_replay_identical_event_ids` (event-id replay discipline extends to output resolution) | PASS |
| OUT-14 | Output without memory write | `test_out_b15_out_14_memory_persisted_without_slot_no_persistence`; `test_json_additive_outputs_no_memory_write_key` | PASS |
| OUT-15 | Memory write without output | `test_output_without_slot_never_persists` (slot-pairing required for any write synthesis) | PASS |
| OUT-16 | Structured CLI mode | `test_json_additive_outputs_no_memory_write_key`; `test_yaml_output_parses_with_outputs`; `chord run --output json/yaml` | PASS |
| OUT-17 | Human-readable CLI mode | `test_text_block_authored_order_and_values`; `chord run --output text` | PASS |
| OUT-18 | Output failure ≠ false success | `test_failures_when_terminal_stage_missing`; `test_json_failures_reported_with_code`; `test_text_block_failure_marker_with_code_no_disclosure` | PASS |

## 2. Determination matrix OUT-B01..OUT-B18 (Option B ratification)

| ID | Requirement | Test(s) / evidence | Result |
|---|---|---|---|
| OUT-B01 | Scena-level output declaration parses | FD corpus parse/lower round-trips (`test_fd_ac_01_02_03_05_...`); fd01–fd05 | PASS |
| OUT-B02 | Output survives AST, IR and EffectiveIR | `test_out_b02_scena_outputs_metadata_carriage`; `test_out_b02_synthesized_terminal_stage_shape`; `test_out_b02_output_bindings_shapes` | PASS |
| OUT-B03 | Existing assembly output unchanged | `test_assembly_conflict_fails_loud`; `test_no_outputs_source_lowered_unchanged` | PASS |
| OUT-B04 | Literal output returned correctly | `test_out_b04_b06_stage_and_literal_outputs_resolved` | PASS |
| OUT-B05 | `inputs.*` output resolves | `test_out_b05_input_output_resolved` | PASS |
| OUT-B06 | `stages.*` output resolves | `test_out_b04_b06_stage_and_literal_outputs_resolved` | PASS |
| OUT-B07 | `joins.*` exposes only eligible results | `test_out_b07_join_selected_output_eligible_population_only` | PASS |
| OUT-B08 | `memory.*` output respects governance | `test_memory_scopes_normalised_through_full_pipeline` (EBC-1A scope-keyed normalisation); fd06/fd07 | PASS |
| OUT-B09 | WS3-C transformation chain honoured | `test_out_b09_transformation_chain_honoured` | PASS |
| OUT-B10 | Missing reference fails explicitly | `test_out_b10_missing_reference_fails_loud_no_output_stage` | PASS |
| OUT-B11 | Refused value not disclosed | `test_governance_refusal_never_becomes_output` | PASS |
| OUT-B12 | Structured output preserves type | `test_out_b12_structured_output_preserves_type` | PASS |
| OUT-B13 | Human-readable CLI output correct | `test_text_block_authored_order_and_values` (D8) | PASS |
| OUT-B14 | Full canonical envelope available | `test_ob_15_no_declared_outputs_byte_identical`; envelope shape unchanged (D8) | PASS |
| OUT-B15 | Output does not persist automatically | `test_out_b15_out_14_memory_persisted_without_slot_no_persistence` | PASS |
| OUT-B16 | Memory write does not publish automatically | `test_fallback_excludes_synthesized_memory_write_keys`; `test_resolved_values_and_memory_write_exclusion` | PASS |
| OUT-B17 | Provenance and replay attributable | D15 (binding-event provenance; `test_abs_12_replay_identical_event_ids`) | PASS |
| OUT-B18 | Existing sanity and regression suites pass | sanity 138/138 (re-verified 2026-12-15); regression 10,499/12/0 (D16) | PASS |

## Gate determination

Gate OUT-A: **SATISFIED** — the declared value is actually resolved, authorised and
returned through the canonical runtime. Lowering-level guards (nested markers, terminal
collision, metadata clobber, cyclic graph) are additionally enforced fail-loud
(`test_nested_marker_in_collection_fails_loud` etc.).
