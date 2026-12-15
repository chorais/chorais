# WS3-D OB-D4 — SP-OB-1..SP-OB-5 End-to-End Evidence (Addendum §9)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

All five scenarios originate from actual Chord source through the canonical runtime, using
the unchanged System Probe (`probe@0.1.0`; no probe modification — FD-AC-07).

| ID | Scenario | Evidence | Result |
|---|---|---|---|
| SP-OB-1 | Simple output: `system_name` result declared as composition output; OUTPUTS block via both CLI commands | probe script `probes/ws3d_ob_cli_probe.py` (recorded CLI-level evidence; P2 probe demonstrates entry-terminal declared outputs consuming `inputs.query`); fd01-class literal/stage outputs in the unit suite (`test_text_block_authored_order_and_values`, `test_json_additive_outputs_no_memory_write_key`) | PASS |
| SP-OB-2 | Transformed output: `greet` with resolved + transformed value; displayed value matches the actual subprocess result | `test_out_b09_transformation_chain_honoured`; `test_run_level_retrieval_transformed_into_tool` (real subprocess consumption); fd05 | PASS |
| SP-OB-3 | Join output: three `delayed_echo` participants, `quorum_2`, eligible selected results declared as output; OUTPUTS block contains the selected population | `test_out_b07_join_selected_output_eligible_population_only`; fd04 | PASS |
| SP-OB-4 | Memory output: persisted value declared as output; retrieval creates no additional memory write | `test_json_additive_outputs_no_memory_write_key`; `test_out_b15_out_14_memory_persisted_without_slot_no_persistence`; `test_retrieval_without_write_leaves_no_mutation` | PASS |
| SP-OB-5 | Refused output: governance-restricted value; refusal visible without disclosing the value | `test_text_block_failure_marker_with_code_no_disclosure`; `test_governance_refusal_never_becomes_output` | PASS |

Evidence chain integrity: the probe scripts are existence-asserted and
provider-pinned (`probe@0.1.0`) by `test_fd_ac_07_system_probe_evidence_remains_linked`,
so the CLI-level evidence cannot silently decay; the unit suite provides the executable
runtime-pathway equivalents for every scenario.
