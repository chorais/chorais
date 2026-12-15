# WS3-D D9 — MEM-01..MEM-14 Acceptance Matrix (Gate MEM-A)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Executable evidence: `tests/unit/test_ws3d_memory_absence_realisation.py` (25 passed /
2 subtests) and `tests/unit/test_sqlite_scope_backend_d3.py` (23 passed) — re-verified
live 2026-12-15. All results through the canonical governed pathway; no direct
backend-only claim is used where a runtime-pathway test exists.

| ID | Scenario | Test(s) | Result | Key evidence |
|---|---|---|---|---|
| MEM-01 | Authorised write | `test_mem_01_02_write_then_read_round_trip`; slot-paired lowering `test_memory_write_binding_lowered_for_slot_paired_output`; probe P1 | PASS | governed `memory_write` pathway; resolved (not literal) value persisted |
| MEM-02 | Same-execution retrieval | `test_mem_01_02_write_then_read_round_trip`; `test_scalar_round_trip_value_mode_and_records` | PASS | value-mode read through `_memory_operation` |
| MEM-03 | Independent-execution retrieval | `test_value_persists_across_backend_reopen`; `test_continuity_across_three_generations` | PASS | backend close/reopen; three sequential generations |
| MEM-04 | Typed value | `test_scalar_write_read_roundtrip_types`; `test_mapping_value_structure_preserved` | PASS | scalar types and mapping structure preserved |
| MEM-05 | Provenance | `_memory_postflight_payload` sanitisation + records (`test_scalar_round_trip_value_mode_and_records`) | PASS | source and retrieval attributable (D15) |
| MEM-06 | Unauthorised write | `test_mem_06_refusal_skips_adapter` | PASS | governance refusal skips the adapter entirely |
| MEM-07 | Missing memory | `test_missing_read_maps_to_not_found`; `test_backend_missing_read_raises_keyerror`; `test_empty_key_loud_failures` | PASS | explicit absence/failure; never empty string |
| MEM-08 | Replay | `test_abs_12_replay_identical_event_ids` | PASS | identical event ids across repeats |
| MEM-09 | Read refusal | `test_abs_05_root_refusal_never_becomes_default`; `test_abs_08_exists_on_refused_preserves_refusal` | PASS | restricted value not disclosed; refusal distinct from absence |
| MEM-10 | Memory → interpolator | `test_fd_memory_references_and_filters_survive_lowering`; fd07 (`memory.session.note \| upper`); `test_abs_10_chain_order_after_default` | PASS | correct transformed value through the WS3-C chain |
| MEM-11 | Memory → tool | `test_run_level_retrieval_transformed_into_tool` | PASS | actual retrieved value consumed by the System Probe subprocess |
| MEM-12 | Reopened backend | `test_value_persists_across_backend_reopen`; `test_database_file_created_durable` | PASS | persistence verified across reopen |
| MEM-13 | Retrieval without write | `test_mem_13_retrieval_without_write_does_not_mutate`; `test_retrieval_without_write_leaves_no_mutation` | PASS | no unintended mutation |
| MEM-14 | Conflicting keys/scopes | `test_scope_isolation_same_key`; `test_key_contains_search_sorted`; `test_supports_canonical_scopes_only` | PASS | existing scope rules honoured; canonical scopes only |

## Gate determination

Gate MEM-A (MEM-01..14 satisfy the accepted memory and governance contracts): **SATISFIED**.
