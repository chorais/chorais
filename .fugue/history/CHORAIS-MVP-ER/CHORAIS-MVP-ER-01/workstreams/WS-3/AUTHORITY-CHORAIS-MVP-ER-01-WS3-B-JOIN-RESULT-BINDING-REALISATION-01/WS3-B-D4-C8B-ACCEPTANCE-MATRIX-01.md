# WS3-B D4 — C8B-01..12 Acceptance Matrix

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01
Date: 2026-12-14
Suite: `tests/unit/test_ws3b_join_result_binding.py` — all green
(batch run: 85 passed, 12 subtests across the WS3-B + WS3-A gate set)

Gate WS3-B1. Component-level conformance; end-to-end Chord-source evidence is
separately proven by D5 (SP-B) and D7 (fixtures).

| ID | Scenario | Required outcome | Test(s) | Result |
|---|---|---|---|---|
| C8B-01 | One participant output | Addressable | `test_c8b_01_single_participant_output_addressable` | PASS |
| C8B-02 | Two participants | Distinct identities preserved | `test_c8b_02_two_participants_distinct_identities` | PASS |
| C8B-03 | ANY join | Only eligible selected result exposed | `test_c8b_03_any_join_only_selected_result_exposed` | PASS |
| C8B-04 | QUORUM join | Selected result population accessible | `test_c8b_04_quorum_selected_population_accessible` | PASS |
| C8B-05 | Failed participant | Not treated as success | `test_c8b_05_failed_participant_never_selected` | PASS |
| C8B-06 | Late participant | Cannot alter completed bindings | `test_c8b_06_late_participant_excluded_from_first_join` | PASS |
| C8B-07 | Missing participant result | Explicit failure or defined absence | `test_c8b_07_missing_participant_result_explicit_failure` | PASS |
| C8B-08 | Join result passed to tool | Actual value consumed | `test_c8b_08_join_result_consumed_by_downstream_tool`; SP-B2, SP-B5; fixture fb04 | PASS |
| C8B-09 | Chord-source execution | Complete source-to-runtime evidence | SP-B1..B5 (independent subprocess); fixture-linked runtime tests fb01..fb04 | PASS |
| C8B-10 | Governance | Result access restrictions preserved | `test_c8b_10_governance_prohibits_joins_root`, `test_c8b_10b_governance_allows_permitted_joins_root` | PASS |
| C8B-11 | Same field from two participants | No silent collision | `test_c8b_11_same_field_two_participants_no_collision` | PASS |
| C8B-12 | Replay | Selected population reproducible | `test_c8b_12_replay_reproducible` | PASS |

## Stage identity mapping (gate WS3-B5, RC-WS3A-1)

`test_stage_identity_authored_ref_maps_to_plan_id`,
`test_stage_identity_exact_plan_id_form_remains_authoritative`,
`test_stage_identity_unmapped_authored_id_fails_loudly`,
`test_join_identity_plan_id_form_maps_to_authored_join` — PASS (D3 §4).

## Notes

- C8B-09 is satisfied through the System Probe suite (real Chord source →
  runtime → independent subprocess) and the four ws3b fixtures' runtime-linked
  tests; component tests alone are not claimed as C8B-09 evidence.
- The commission's requirement that eligibility derive from join evidence is
  exercised structurally by every selected-population test (B-2); NB tests
  (D6) prove the failure side.
