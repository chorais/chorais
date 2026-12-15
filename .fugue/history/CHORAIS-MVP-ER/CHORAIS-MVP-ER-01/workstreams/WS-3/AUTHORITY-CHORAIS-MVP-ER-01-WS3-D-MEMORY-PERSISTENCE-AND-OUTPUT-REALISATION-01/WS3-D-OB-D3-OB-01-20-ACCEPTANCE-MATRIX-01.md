# WS3-D OB-D3 — OB-01..OB-20 Acceptance Matrix (Addendum §8, Gate OB-G1..G8)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Executable evidence: `tests/unit/test_ws3d_scena_output_realisation.py` (46 passed,
re-verified live 2026-12-15) plus surfaces in D8. Where a scenario is satisfied by
construction (no code path consumes the setting), that is stated explicitly rather than
claimed as a test result.

| ID | Scenario | Test(s) / evidence | Result |
|---|---|---|---|
| OB-01 | `chord run` with declared output → OUTPUTS block visible | `test_text_block_authored_order_and_values`; `chord run --output text` pathway (reporter) | PASS |
| OB-02 | `chorais run` with declared output → outputs visible | `test_json_additive_outputs_no_memory_write_key` (envelope `outputs` field; `_envelope_declared_outputs`) | PASS |
| OB-03 | Trace disabled → outputs still visible | By construction: `report_run_result` consumes no trace setting; presentation is unconditional when outputs are declared | PASS (by construction) |
| OB-04 | Minimum verbosity → outputs still visible | By construction: no verbosity parameter in the presentation path | PASS (by construction) |
| OB-05 | Debug disabled → outputs still visible | By construction: no debug parameter in the presentation path | PASS (by construction) |
| OB-06 | Multiple outputs, all displayed in declared order | `test_authored_order_from_parsed_source`; `test_text_block_authored_order_and_values` | PASS |
| OB-07 | String output | `test_text_block_authored_order_and_values` (indented text rendering) | PASS |
| OB-08 | Numeric output type preserved | `test_out_b12_structured_output_preserves_type` (structured/type carriage); json mode serialises native types | PASS |
| OB-09 | Boolean output type preserved | `test_out_b12_structured_output_preserves_type`; native-type serialisation as OB-08 | PASS |
| OB-10 | Structured output, structure preserved | `test_out_b12_structured_output_preserves_type`; fd03 | PASS |
| OB-11 | Join-selected output, eligible values only | `test_out_b07_join_selected_output_eligible_population_only`; fd04 | PASS |
| OB-12 | Memory output, governed retrieved value displayed | fd06/fd07 lowering; `test_run_level_retrieval_transformed_into_tool`; `test_memory_scopes_normalised_through_full_pipeline` | PASS |
| OB-13 | Missing reference → explicit failure | `test_json_failures_reported_with_code`; `test_failures_when_terminal_stage_missing`; `test_out_b10_missing_reference_fails_loud_no_output_stage`; fd10 | PASS |
| OB-14 | Governance refusal → no restricted value disclosed | `test_text_block_failure_marker_with_code_no_disclosure`; `test_governance_refusal_never_becomes_output` | PASS |
| OB-15 | No declared outputs → existing CLI behaviour preserved | `test_ob_15_no_declared_outputs_byte_identical`; `test_no_declared_outputs_returns_none` | PASS |
| OB-16 | Structured CLI mode → outputs as structured data | `test_json_additive_outputs_no_memory_write_key`; `test_yaml_output_parses_with_outputs` | PASS |
| OB-17 | Full canonical envelope remains accessible | OB-15 byte-identity; printed payload is additive only; frozen `RuntimeResult` unchanged (D8 §4) | PASS |
| OB-18 | Repeated execution → stable output ordering | `test_abs_12_replay_identical_event_ids` (determinism); `test_slot_names_sorted_for_determinism`; authored order from parsed source | PASS |
| OB-19 | Output without memory write → no persistence side effect | `test_json_additive_outputs_no_memory_write_key`; `test_out_b15_out_14_memory_persisted_without_slot_no_persistence` | PASS |
| OB-20 | Memory write without output → no implicit publication | `test_output_without_slot_never_persists`; `test_fallback_excludes_synthesized_memory_write_keys` | PASS |

## Gate determination

OB-G1 visibility, OB-G2 canonical consumption, OB-G3 type integrity, OB-G4 governance,
OB-G5 failure integrity, OB-G6 compatibility, OB-G7 end-to-end evidence (OB-D4),
OB-G8 regression (OB-D8): **ALL SATISFIED**.
