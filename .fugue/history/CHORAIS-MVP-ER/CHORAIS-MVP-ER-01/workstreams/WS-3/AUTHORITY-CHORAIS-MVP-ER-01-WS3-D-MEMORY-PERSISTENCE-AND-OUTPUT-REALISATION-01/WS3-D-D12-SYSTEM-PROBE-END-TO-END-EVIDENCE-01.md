# WS3-D D12 — System Probe End-to-End Evidence (SP-D1..SP-D6, Gate WS3-D7)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D7: SATISFIED** within the accepted implementation scope. The existing System
Probe (four operations: `system_name`, `greet`, `read_fixture`, `delayed_echo`) remains
the conformance instrument; no probe modification was made (fixtures trace to the
unchanged `probe@0.1.0` provider — FD-AC-07).

## 2. Evidence instrument

- **Recorded probe scripts** (linked and existence-asserted by FD-AC-07 in
  `tests/unit/test_ws3d_fixture_corpus_fd.py`): `probes/ws3d_p1p2_probe.py` (P1: slot-paired
  declared output → governed `memory_write` → resolved value persisted to the SQLite KV
  store; P2: host-style entry-terminal scena with declared outputs consuming
  `inputs.query` at the synthesized output stage) and `probes/ws3d_ob_cli_probe.py`
  (CLI-level SP-OB evidence through real System Probe executions).
- **Runtime-pathway unit equivalents** (`tests/unit/test_sqlite_scope_backend_d3.py`,
  `test_ws3d_scena_output_realisation.py`) execute Chord-authored compositions through
  the canonical runtime and the plugin invocation bridge.

## 3. Scenario disposition

| ID | Scenario | Evidence | Result |
|---|---|---|---|
| SP-D1 | Store and retrieve; persist `greet` output; new execution retrieves and returns it as composition output | P1 probe (governed write of the resolved value to SQLite KV); `test_value_persists_across_backend_reopen` + `test_continuity_across_three_generations`; retrieval → declared output per fd06/fd07 forms | PASS |
| SP-D2 | Join results to output (A/B/C `delayed_echo`, `quorum_2`, eligible selected results published) | `test_out_b07_join_selected_output_eligible_population_only`; fd04 | PASS |
| SP-D3 | Memory → tool (retrieved value + existing WS3-C filter → `greet`) | `test_run_level_retrieval_transformed_into_tool` (actual subprocess consumption) | PASS |
| SP-D4 | Governance refusal (prohibited retrieval; no restricted value reaches tool or output) | `test_mem_06_refusal_skips_adapter`; `test_abs_05_root_refusal_never_becomes_default`; `test_governance_refusal_never_becomes_output` | PASS |
| SP-D5 | Missing memory with `default` (fallback published as output) | `test_abs_01_default_on_missing_returns_fallback`; fd08; `test_run_level_missing_memory_key_fails_before_subprocess` (no-default negative: failure precedes the subprocess) | PASS |
| SP-D6 | Structured output (canonical runtime + CLI and programmatic representations) | `test_out_b12_structured_output_preserves_type`; `test_json_additive_outputs_no_memory_write_key`; `test_yaml_output_parses_with_outputs`; SP-OB probe | PASS |

## 4. Chord-authored provenance

Every scenario originates from Chord-authored compositions (fd01–fd14 fixtures plus the
probe scripts' embedded compositions). Direct memory-backend or Python-only tests are
used only as supplementary persistence-layer evidence (MEM-03/12 reopen semantics), not
as substitutes for the Chord-authored pathway.

## 5. Scope note

SP evidence was captured during the D3–D5 implementation sessions and recorded under
this work item; the probe scripts remain linked and existence-asserted by FD-AC-07 so
the evidence chain cannot silently decay. No claim of new probe operations is made.
