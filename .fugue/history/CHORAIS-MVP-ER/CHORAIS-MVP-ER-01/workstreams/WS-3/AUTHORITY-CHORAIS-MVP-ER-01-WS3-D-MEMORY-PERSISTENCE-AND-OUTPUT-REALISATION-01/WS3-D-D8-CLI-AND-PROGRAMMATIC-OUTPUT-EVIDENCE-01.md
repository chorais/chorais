# WS3-D D8 — CLI and Programmatic Output Evidence (Gate WS3-D6 + Addendum OB Gates)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

Addendum authority: WS3-D-OUTPUT-01 (mandatory always-visible expanded OUTPUTS block).
Implementation: commit `12e9ceee`.

## 1. Determination

**Gate WS3-D6: SATISFIED.** Declared outputs are observable through both CLI commands
from the canonical resolved output contract; structured output is available
programmatically. The frozen `RuntimeResult` shape is unchanged; the canonical envelope
remains available.

## 2. CLI surfaces (existing presentation pathway, both commands reach one contract)

| Command | Surface | Behaviour |
|---|---|---|
| `chord run` | `chord/cli.py` run handler → `run_test_runner_pipeline(output_format=…)` → `chord/test_runner/reporter.py` | `--output text` renders the human-readable **OUTPUTS** block (`_print_outputs_text_block`, `OUTPUTS` / `=======` header, `_render_text_value` indented rendering); `--output json` / `yaml` render declared outputs structured; no declared outputs → canonical runtime JSON as before (`--output` was previously reserved; now consumed — OB-15 byte-identity preserved) |
| `chorais run` | `chorais/cli/main.py` → `_envelope_declared_outputs` (`:76–137`) | Envelope gains additive `outputs` (resolved, authored order) + `outputs_failures` (attributable codes) fields; `None` when no declared outputs (existing envelope unchanged, OB-15); synthesized `_<name>_memory_write` keys never presented; JSON per the existing `--output-format` contract |

Both commands consume the **canonical resolved output values** — neither CLI resolves
references independently (addendum §3; addendum §7 integration boundary).

## 3. Addendum behaviour conformance

| Addendum requirement | Status | Evidence |
|---|---|---|
| OUT-BLOCK-1 always visible, independent of trace/debug/verbosity | SATISFIED — declared outputs are part of the run result, not diagnostics; no trace setting participates in the presentation code path | `test_text_block_authored_order_and_values`, `test_json_additive_outputs_no_memory_write_key`; presentation is unconditional when outputs are declared |
| OUT-BLOCK-2 expanded by default | SATISFIED — block printed without interaction | reporter `_print_outputs_text_block` |
| OUT-BLOCK-4 no declared outputs → existing behaviour | SATISFIED | `test_ob_15_no_declared_outputs_byte_identical` (byte-identical output), `test_no_declared_outputs_returns_none` |
| OUT-BLOCK-5 failure integrity | SATISFIED — explicit failure indication, never an empty success | `test_json_failures_reported_with_code`, `test_failures_when_terminal_stage_missing`, `test_text_block_failure_marker_with_code_no_disclosure` |
| OUT-BLOCK-6 refusal integrity | SATISFIED — refused value not displayed; attributable refusal status only | `test_text_block_failure_marker_with_code_no_disclosure`; `test_governance_refusal_never_becomes_output` at runtime |
| Authored ordering preserved | SATISFIED | `test_authored_order_from_parsed_source`, `test_text_block_authored_order_and_values` |
| Structured types preserved | SATISFIED | `test_out_b12_structured_output_preserves_type`, `test_yaml_output_parses_with_outputs` |

## 4. Programmatic access

The same underlying resolved-output contract feeds both presentation routes; the full
canonical envelope (including `outputs`/`outputs_failures` in the `chorais run` JSON)
remains available to programmatic consumers. `RuntimeResult`, `to_canonical_dict` and the
NatosEnvelope shape are unchanged (OB-17).

## 5. Executable evidence

- `tests/unit/test_ws3d_scena_output_realisation.py` (46 passed) — OB-15/16/17 classes
  and failure/refusal presentation.
- Probe script `probes/ws3d_ob_cli_probe.py` (work item) — recorded CLI-level end-to-end
  SP-OB evidence via real System Probe executions (D12 / OB-D4).
