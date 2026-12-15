# WS3-B D6 — Negative-Path and Governance Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01
Date: 2026-12-14
Suite: `tests/unit/test_ws3b_join_result_binding.py` (NB + governance tests) and
`tests/unit/test_ws3b_system_probe_sp_b.py::test_sp_b4` — all green.
Gate WS3-B4 (governance and replay) and gate WS3-B6 (no selected-result leakage).

## NB-01..NB-10

| ID | Scenario | Test | Behaviour |
|---|---|---|---|
| NB-01 | Unknown join ID | `test_nb_01_unknown_join_id_fails_loudly` | `binding.reference.unknown_join`, explicit |
| NB-02 | Unknown participant | `test_c8b_07_missing_participant_result_explicit_failure` | `binding.reference.unknown_participant`; metadata carries participant + join_id |
| NB-03 | Failed participant value requested | `test_nb_03_failed_participant_value_requested_is_refused` | Refusal; failed participant never in `selected` |
| NB-04 | Abandoned participant requested | `test_nb_04_abandoned_participant_not_exposed` | No selected-value exposure |
| NB-05 | Late result requested | `test_nb_05_late_result_requested_never_mutates_selection`; SP-B4 subprocess-proven | No post-join mutation; dependent subprocess never starts |
| NB-06 | Ambiguous unqualified result | `test_nb_06_bare_join_reference_refused`, `test_nb_06b_unknown_category_refused` | Explicit refusal; no raw-record exposure |
| NB-07 | Reserved runtime key requested | `test_nb_07_reserved_key_through_joins_refused` | B-G-1 held through the `joins.` root; `__ws3b_join_results__` is itself reserved |
| NB-08 | Missing governance context | `test_nb_08_malformed_binding_permissions_fail_closed` | Fails closed |
| NB-09 | Aggregate body contains tool invocation | Preserved pre-existing refusal; executable coverage `test_c7a_11_body_never_executes_on_invalid_named` (`tests/unit/test_c7a_named_aggregate.py`); WS3-B introduced no aggregate-body execution | Existing loud refusal preserved |
| NB-10 | Join result unavailable before completion | `test_nb_10_join_unavailable_before_parallel_stage_runs` | Explicit failure before any dependent execution |

## Governance (MVP-GOV1-01)

- Binding-source eligibility is checked inside the existing WS3-A resolution
  locus before any value is returned (GOV-1 ruling: consume existing governance,
  no competing enforcement).
- `test_c8b_10_governance_prohibits_joins_root` — prohibited `joins` root
  refuses with `runtime.policy.binding_reference_prohibited` before the
  dependent invocation runs (`invoker.requests == []` asserted).
- `test_c8b_10b_governance_allows_permitted_joins_root` — permitted root
  resolves; the authoring contract for `binding_root_permissions` remains
  RC-WS3A-2 / MVP-GOV1-01 (D10).
- Reserved-key protection: `__ws3b_join_results__` added to
  `WS3A_RESERVED_KEYS`; `test_nb_07` and the WS3-A `test_gov1_03_reserved_keys_not_author_accessible` remain green.
- Refusal provenance is attributable: refusal errors carry root, path,
  participant/join identity, and consuming stage in `metadata`.

## Replay

- `test_c8b_12_replay_reproducible` — equivalent join evidence reproduces an
  identical eligible population and stable identity attribution.
- Evidence-derived eligibility (B-2) is deterministic: population derives only
  from `merge_order` + `decision.winner` of the recorded evidence.
