# WS3-A D7: C8A-01..10 Acceptance Matrix

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01
Executor: Zed · Date: 2026-12-14

Suite: `tests/unit/test_ws3a_binding_realisation.py` — 27 passed
(invoked via `.venv/bin/python -m pytest`).

## Matrix

| ID | Scenario | Required outcome | Test | Result |
|---|---|---|---|---|
| C8A-01 | Valid composition input | Correct value resolved and consumed | `test_c8a_01_valid_composition_input_resolves` | PASS |
| C8A-02 | Unknown reference | Explicit pre-execution failure | `test_c8a_02_unknown_reference_fails_before_execution` | PASS |
| C8A-03 | Intentional literal | Preserved unchanged | `test_c8a_03_intentional_literal_preserved_unchanged` | PASS |
| C8A-04 | Conflicting binding sources | Documented precedence | `test_c8a_04_conflicting_sources_documented_precedence` (resolved bindings override authored args; x1b precedence pin preserved) | PASS |
| C8A-05 | Typed argument | Type preserved through accepted contract | `test_c8a_05_typed_argument_preserved` | PASS |
| C8A-06 | Replay | Binding source attributable | `test_c8a_06_binding_provenance_attributable_and_replayable` | PASS |
| C8A-07 | Missing optional value | Explicit failure until optional semantics authorised (AD-3/AD-4) | `test_c8a_07_missing_value_fails_until_optional_authorised` | PASS |
| C8A-08 | Prohibited reference | Governance refusal | `test_c8a_08_prohibited_reference_refused_by_governance` | PASS |
| C8A-09 | Reference in tool arguments | Actual resolved value reaches provider | `test_c8a_09_resolved_value_reaches_provider` | PASS |
| C8A-10 | Invalid field path | Actionable diagnostic | `test_c8a_10_invalid_field_path_actionable_diagnostic` | PASS |

## Supplementary resolution-surface tests (same suite)

| Concern | Test | Result |
|---|---|---|
| Filter suffix deferred to WS3-C (`binding.reference.filter_deferred`) | `test_filter_suffix_deferred_to_ws3_c` | PASS |
| Unknown root lists supported vocabulary | `test_unknown_root_fails_with_supported_vocabulary` | PASS |
| `joins.`/`memory.` vocabulary-only roots refused pending WS3-B/WS3-D | `test_vocabulary_only_roots_deferred_to_ws3b_ws3d` | PASS |
| `error.` root reads last canonical error | `test_error_root_reads_last_error` | PASS |
| Authored binding without documented source fails loudly | `test_unknown_binding_source_fails_loudly` | PASS |
| `stages.` root resolves whole values and paths | `test_stages_root_resolves_accumulated_outputs` | PASS |
| Prompt-stage marker resolution | `test_prompt_stage_marker_resolution` | PASS |
| Prompt-stage refusal prevents provider invocation | `test_prompt_stage_refusal_prevents_provider_invocation` | PASS |
| Prompt-stage whole-marker typed carriage | `test_prompt_stage_whole_marker_typed_carriage` | PASS |

## MVP-GOV1-01 governance tests

| GOV1 requirement | Test | Result |
|---|---|---|
| GOV1-03 reserved keys inaccessible | `test_gov1_03_reserved_keys_not_author_accessible` | PASS |
| GOV1-04 refusal prevents dependent invocation | `test_gov1_04_refusal_prevents_dependent_invocation` | PASS |
| GOV1-05 memory preflight remains authoritative | `test_gov1_05_memory_preflight_remains_authoritative` | PASS |
| GOV1-06 existing tool governance preserved | `test_gov1_06_existing_tool_governance_preserved` | PASS |
| GOV1-07 refusal provenance attributable | `test_gov1_07_refusal_provenance_attributable` | PASS |
| GOV1-08 malformed permissions fail closed | `test_gov1_08_malformed_permissions_fail_closed` | PASS |
| GOV1-09 explicit governance metadata authoritative (no competing mechanism) | `test_gov1_09_explicit_governance_metadata_is_authoritative` | PASS |
| GOV1-10 ungoverned contexts default-open | `test_gov1_10_ungoverned_context_default_open` | PASS |

(GOV1-01/02 are realised by C8A-01 and C8A-08 respectively.)

**Gate WS3-A1: satisfied.** All C8A-01..10 pass through the canonical executor
resolution pathway; component-only claims are superseded by the SP-A evidence (D8).
