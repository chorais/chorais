# H4-D4 — Text/JSON/YAML Conformance Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
Addendum: WS3-D-H4 (deliverable H4-D4; gates H4-3 and H4-4)
Executor: Zed · Authority: figurativelycthulhu · Date: 2026-12-15
Classification: conformance evidence; advisory

## 1. Gate H4-3 — T2 human-readable output (CLI-A02, CLI-A10)

| # | Checklist item | Result | Evidence |
|---|---|---|---|
| 1 | `chorais run --output text` produces genuine text | PASS | CP-01; live fd01 run |
| 2 | Declared outputs appear in an expanded OUTPUTS block | PASS | CP-01/CP-04/SP-H4-01..03 |
| 3 | Output names retain authored order | PASS | CP-04 (`zulu`/`alpha`/`mike` non-alphabetical fixture); both CLIs |
| 4 | Structured values rendered intelligibly | PASS | CP-05 (typed literal rendering: int, bool, null, list, mapping-as-canonical-JSON) |
| 5 | Execution status remains visible | PASS | CP-01/CP-08 (`EXECUTION` summary, `status` line, `runtime.success`/`runtime.error`) |
| 6 | Execution identity remains visible | PASS | CP-01 (`execution_id`, `trace_id` lines) |
| 7 | Failure information remains attributable | PASS | CP-07 (missing output), CP-06 (refusal code), fd02 failure presentation (`[not resolved]` + `last_error`) |
| 8 | Full envelope available through structured modes | PASS | CLI-PARITY-02 (json), CP-09 yaml-over-json, CP-12 replay json |
| 9 | Trace/verbosity settings do not suppress outputs | PASS | CP-11 (stripped diagnostic env); the run command exposes no trace-suppression flags |

Illustrative accepted shape (fd01, `chorais run --output text`):

```
OUTPUTS
=======

status_line:
  composition-complete

EXECUTION
=========
status:      runtime.success
execution:   <execution-id>
trace_id:    <trace-id>
source:      /…/fd01_scena_output_literal.chord
```

(The uppercase header is ratified and explicitly user-approved.)

## 2. Gate H4-4 — structured output (CLI-A03/A04/A05/A09)

### JSON

| # | Checklist item | Result | Evidence |
|---|---|---|---|
| 1 | Valid JSON produced | PASS | CLI-PARITY-02/04/05; CP families |
| 2 | Declared outputs included | PASS | additive `outputs` envelope key |
| 3 | Native types preserved | PASS | CP-05: int 42, bool true, null, list, mapping all native in `json.loads` |
| 4 | Failure information retained | PASS | CP-06/CP-07 `outputs_failures` with `last_error_code` |
| 5 | No diagnostic text contaminates stdout | PASS | all JSON-mode tests parse stdout directly with `json.loads` |

### YAML

| # | Checklist item | Result | Evidence |
|---|---|---|---|
| 1 | Valid YAML produced | PASS | `test_cp_09_global_applies_when_no_local`, SP-H4-01/02 (parsed via `yaml.safe_load`) |
| 2 | Declared outputs included | PASS | same tests |
| 3 | Native types preserved | PASS | `yaml.safe_load` payloads typed-equal to JSON payloads |
| 4 | No JSON substituted for YAML | PASS | yaml responses parse as YAML mappings; CP-09 json-over-yaml direction confirms the requested format wins |
| 5 | Unavailable YAML support fails explicitly | PASS | H4-5 negative-path tests (H4-D5 §3): `ImportError` → explicit error, exit 1 (chorais new-run and replay paths), `RuntimeError` (chord reporter) — no silent JSON fallback |

### Fail-explicit negative-path tests (gate H4-5)

Formatter-level unit evidence plus CLI-level CP-10:

- `chord` reporter: yaml ImportError → `RuntimeError` (no JSON fallthrough).
- `chorais` runtime_cli `format_output`: yaml ImportError → `RuntimeError`;
  unknown format → `ValueError`.
- `chorais` observability `render_result`: unknown format → `ValueError`.
- CLI: `--output bogus` / `--output-format bogus` → argparse rejection,
  exit 2, both positions (CP-10).

## 3. Parity across presentation modes

For the same sources, the three modes carry identical typed values (differing
only in envelope, per existing contracts — documented in H3-D2):

- fd03 mixed outputs: text block, JSON envelope and YAML document agree on
  values and types (executed in the CP/CLI-PARITY families and live smoke).
- SP-H4-01/02: system_name and transformed greet values equal across
  chord-json, chorais-json and chorais-yaml.

## 4. Known documented carriage differences (unchanged, per existing contracts)

- JSON carriage is key-sorted; text block is authored-order (CP-04 asserts
  both, with the divergence documented).
- chord text mode for a no-outputs composition emits the canonical runtime
  JSON envelope (accepted behaviour, CP-08); chorais T2 emits the EXECUTION
  summary only (OUT-BLOCK-4).
