# WS3-C D4 — INT-01..INT-16 Acceptance Matrix (Gate WS3-C1)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01
Date: 2026-12-14 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Executable evidence: `tests/unit/test_ws3c_interpolator_realisation.py` — **36/36 PASS**
(31 INT-class + 5 SP-class; SP evidence in D5). All results through the canonical runtime
pathway (`DefaultStageExecutor`); no component-only claims.

| ID | Scenario | Test(s) | Result | Key evidence |
|---|---|---|---|---|
| INT-01 | String transformation | `test_int_01_string_transformation`, `test_int_01_string_transformation_with_arguments` | PASS | `upper` → "DAVE"; `replace("a","@")` args honoured; `authored_marker` recorded |
| INT-02 | Structured input | `test_int_02_structured_input_typed_carriage`, `..._type_changing`, `..._list_split_type_carriage` | PASS | tuple canonicalisation noted (`input_type: "tuple"`); `length`→int, `split`→list, `output_type` recorded |
| INT-03 | Chained transformations, authored order | `test_int_03_chained_transformations_authored_order`, `..._chain_order_length_after_trim`, `..._legacy_colon_suffix_then_pipe_filters` | PASS | trim→upper; trim→length; colon+pipe combined; order asserted via result values |
| INT-04 | Invalid input type | `test_int_04_invalid_input_type` | PASS | mappingproxy input → `invalid_input_type`, filter "upper", `input_type` metadata |
| INT-05 | Missing reference | `test_int_05_missing_reference_before_transformation` | PASS | failure precedes chain; no tool invocation |
| INT-06 | Transformation failure attributable | `test_int_06_transformation_failure_attributable` | PASS | `binding.interpolation.failed`, filter + reference metadata; partial failure aborts whole value (`test_partial_failure_aborts_whole_value`) |
| INT-07 | Provenance | `test_int_07_provenance_transformation_block`, `test_int_07_no_filter_events_byte_identical_shape` | PASS | `authored_marker` + `transformation` (filters/input_type/output_type); chain-free events byte-identical |
| INT-08 | Replay | `test_int_08_replay_identical_event_ids_with_chain` | PASS | identical event ids across repeat runs with chain present |
| INT-09 | Unknown interpolator / malformed | `test_int_09_unknown_interpolator`, `test_int_09_malformed_filter_expression` | PASS | `filter_not_found` (shout); `invalid_filter_expression` (bare `42`) pre-resolution |
| INT-10 | Invalid arguments | `test_int_10_invalid_regex_argument`, `test_int_10_invalid_regex_group_argument` | PASS | `invalid_regex`; `invalid_regex_group` |
| INT-11 | Literal value | `test_int_11_literal_value_no_transformation`, `test_int_11_unmarked_marker_shaped_text_stays_literal` | PASS | literals and marker-shaped text unchanged; no binding events |
| INT-12 | Stage output | `test_int_12_stage_output_transformation`, `test_int_12_authored_stage_identity_mapping_with_chain` | PASS | authored `Prev` → `stage_Prev`; `identity_source: authored_stage_mapping` + chain provenance |
| INT-13 | Join-selected result | `test_int_13_join_selected_result_transformation`, `test_int_13_ineligible_participant_not_rescued_by_transformation` | PASS | eligible result transformed (`root: joins`, `join_id`); ineligible participant refused pre-chain (`binding.reference.unknown_participant`) |
| INT-14 | Governance refusal | `test_int_14_governance_refusal_before_transformation` | PASS | prohibited root refused before any transformation; no value consumption |
| INT-15 | Type-changing transformation | `test_int_15_type_changing_output_carried` | PASS | int output carried to invocation argument with type |
| INT-16 | Repeated execution | `test_int_16_repeated_execution_stable` | PASS | stable results and evidence across repeats |

Additional conformance (beyond the INT matrix): whole-marker absence
(`test_absence_whole_marker_typed_carriage` — `absent_value`), embedded-marker absence refusal
(`test_absence_embedded_marker_fails_loudly`), embedded-marker transformation substitution,
partial-failure abort.

## Gate determination

WS3-C1 (INT-01..16 passing through the accepted runtime pathway): **SATISFIED**.
Component-only evidence was not used for any runtime-realisation claim.
