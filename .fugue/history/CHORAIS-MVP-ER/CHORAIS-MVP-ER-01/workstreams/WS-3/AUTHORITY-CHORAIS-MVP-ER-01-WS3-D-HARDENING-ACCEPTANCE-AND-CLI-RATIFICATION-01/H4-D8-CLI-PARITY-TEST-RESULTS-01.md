# H4-D8 — CLI Parity Test Results

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
Addendum: WS3-D-H4 (deliverable H4-D8; gate H4-8)
Executor: Zed · Authority: figurativelycthulhu · Date: 2026-12-15
Classification: executed parity evidence; advisory

## 1. Execution

Command: `.venv/bin/python3 -m pytest tests/unit/test_cli_output_parity_h3.py -q`
Result: **18 passed** in ~20s. Every test invokes real subprocesses of
`.venv/bin/chord` and `.venv/bin/chorais` against actual Chord sources
(literal declared-output `_scena(...)` sources and the accepted fd17 fixture).
Direct formatter unit tests alone are insufficient per the gate — at least one
test per family executes an actual source through each CLI (all of them do).

## 2. CP-01..CP-12 matrix

| ID | Scenario | Test | Result |
|---|---|---|---|
| CP-01 | Text output parity | `test_cp_01_text_parity_outputs_equal` | PASS |
| CP-02 | JSON output parity | retained CLI-PARITY-02 + CP families | PASS |
| CP-03 | YAML output parity | `test_cp_09_global_applies_when_no_local`, SP-H4 yaml legs | PASS |
| CP-04 | Multiple outputs, authored ordering | `test_cp_04_text_authored_order_preserved` | PASS |
| CP-05 | Structured output, no lossy conversion | `test_cp_05_structured_output_no_lossy_conversion` | PASS |
| CP-06 | Governance refusal parity | `test_cp_06_governance_refusal_parity` (fd17 + sqlite env) | PASS |
| CP-07 | Missing output, explicit failure | `test_cp_07_text_missing_output_explicit_failure` | PASS |
| CP-08 | No declared outputs, existing behaviour | `test_cp_08_text_no_declared_outputs_summary_only` | PASS |
| CP-09 | Local/global flag precedence | `test_cp_09_precedence_local_over_global` + `test_cp_09_global_applies_when_no_local` | PASS |
| CP-10 | Invalid format, explicit rejection | `test_cp_10_invalid_format_rejected_both_positions` | PASS |
| CP-11 | Trace disabled, outputs still visible | `test_cp_11_declared_outputs_trace_independent` | PASS |
| CP-12 | Replay execution semantics | `test_cp_12_replay_exit_and_result_semantics` | PASS |

(Retained CLI-PARITY-02/03/04/05/08 families continue to run in the same
module as standing regression evidence.)

## 3. Corrections applied during execution

Three test defects were found and fixed in the parity module (test-side only;
no runtime code changed):

1. CP-05 source used JSON-style inline mapping `{"k": "v"}`, which the Chord
   grammar rejects (`mapEntry` requires bare identifier keys) — fixture
   corrected to `{ k: "v" }`; the renderers emit canonical JSON for mappings,
   so the lossy-conversion assertions hold.
2. CP-06 queried the wrong SQLite table (`kv`); the accepted backend schema is
   `memory_kv` (verified against `chorais/memory/backends/sqlite_memory.py`
   `_init_schema`) — corrected; assertion now evidences that refusal produced
   no persistence side effect.
3. CP-09's per-command-over-global leg constructed argv incorrectly (the
   helper cannot combine global and local flags) — rewritten with explicit
   argv construction covering text-over-json, yaml-over-json and
   json-over-yaml.

## 4. Parity observations recorded

- Both CLIs publish identical declared-output values for the same source
  (chord: lowering metadata; chorais: independent re-parse — H3-D2 §3).
- Presentation envelopes differ by contract (chord text = OUTPUTS block;
  chorais text = OUTPUTS block + EXECUTION summary; both structured modes =
  canonical envelopes with additive `outputs`/`outputs_failures`). These
  differences are ratified (Q3 T2) and documented.
- Refusal and missing-output semantics are equivalent across both CLIs
  (CP-06/CP-07).
