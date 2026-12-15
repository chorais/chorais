# H3-D5 — CLI Parity Regression Results

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (ADDENDUM WS3-D-H3)
**Date:** 2026-12-15 · **Executor:** Zed · **Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01

Classification: CLI CONTRACT ASSESSMENT AND BOUNDED CONFORMANCE — NO FROZEN-CONTRACT CHANGE AUTHORISED

## 1. Determination

All executed CLI-PARITY evidence passes. Seven of the eight H3-D4 families were
implemented and executed (CLI-PARITY-01 as a DOCUMENTED-DIVERGENCE assertion,
not a parity assertion); CLI-PARITY-06 (governance refusal) is SPEC-ONLY. No
source, CLI, or pinned-surface file was modified; the only code artefact is the
additive test file `tests/unit/test_cli_output_parity_h3.py`.

## 2. H3 parity suite (EXECUTED, CLI-15)

Command:

```
python -m pytest tests/unit/test_cli_output_parity_h3.py -v
```

Real output (abridged to the result lines; full runner banner omitted):

```
tests/unit/test_cli_output_parity_h3.py::test_cli_parity_02_json_success_outputs_equal PASSED [ 12%]
tests/unit/test_cli_output_parity_h3.py::test_cli_parity_04_multiple_declared_outputs_declared_order PASSED [ 25%]
tests/unit/test_cli_output_parity_h3.py::test_cli_parity_05_structured_output_types_preserved PASSED [ 37%]
tests/unit/test_cli_output_parity_h3.py::test_cli_parity_08_no_declared_outputs_no_outputs_key PASSED [ 50%]
tests/unit/test_cli_output_parity_h3.py::test_cli_parity_15_adjacent_invalid_format_rejected PASSED [ 62%]
tests/unit/test_cli_output_parity_h3.py::test_cli_parity_07_missing_output_reference_attributable PASSED [ 75%]
tests/unit/test_cli_output_parity_h3.py::test_documented_divergence_parity_01_text_mode PASSED [ 87%]
tests/unit/test_cli_output_parity_h3.py::test_cli_parity_03_yaml_success_outputs_equal PASSED [100%]
============================== 8 passed in 7.93s ==============================
```

**Result: 8 passed, 0 failed, runtime 7.93 s** (within the ~30 s budget; the
module caches per-(CLI, format, source) subprocess results to stay modest).

Family disposition against H3-D4:

| Family | Disposition |
|---|---|
| CLI-PARITY-01 text success | **EXECUTED as DOCUMENTED-DIVERGENCE** — asserts chord text = OUTPUTS block and chorais text = indented JSON envelope (H3-D2 §2); no parity asserted because none exists |
| CLI-PARITY-02 JSON success | EXECUTED — both CLIs, `outputs` present and equal |
| CLI-PARITY-03 YAML success | EXECUTED — real PyYAML on both; `yaml.safe_load` parse tolerant of the documented degrade path (H3-D2 §5) |
| CLI-PARITY-04 multiple declared outputs | EXECUTED — declared-order carriage (fixture names alphabetical by design, H3-D2 §4) |
| CLI-PARITY-05 structured output | EXECUTED — list type preserved as `["alpha", "beta"]` on both |
| CLI-PARITY-06 governance refusal | **SPEC-ONLY** — reason below |
| CLI-PARITY-07 missing output reference | EXECUTED — exit 0, `outputs: {}`, `outputs_failures.broken.last_error_code = binding.reference.unresolved_path`, agreeing across CLIs |
| CLI-PARITY-08 no declared outputs | EXECUTED — no `outputs`/`outputs_failures` keys on either surface (OB-15) |
| CLI-PARITY-15-adjacent invalid format | EXECUTED — exit 2 on both CLIs |

**CLI-PARITY-06 SPEC-ONLY reason (honest classification, no fabricated
evidence):** a CLI-level governance-refusal fixture requires the
probe-distribution/policy machinery used by the WS3-D end-to-end harness
(`distributions/chorais-probe` + `CHORAIS_LOCAL_DEVELOPMENT_PLUGINS` policy
records); that machinery was deliberately not rebuilt in this commission, and
no existing CLI-subprocess-level governance-refusal fixture exists to mirror.
The family remains specified in H3-D4 with its expected observable.

## 3. Targeted CLI/output regression (EXECUTED, CLI-15)

Command as instructed was `python -m pytest tests/unit -k "cli or output" -q
--timeout=600`. **Deviation:** `pytest-timeout` is not installed in this
environment (`error: unrecognized arguments: --timeout=600`), so the flag was
dropped; the selection and quiet mode were unchanged.

Command actually run:

```
python -m pytest tests/unit -k "cli or output" -q
```

Result summary line (real):

```
561 passed, 1 skipped, 9957 deselected, 37 warnings, 24 subtests passed in 35.01s
```

The selection exercised the CLI-adjacent suites (including the WS3-D output
suites, e.g. `tests/unit/test_ws3d_scena_output_realisation.py` and the sutarti
CLI token suite) plus the new H3 parity file. No failures. The single skip and
warnings are pre-existing (FastAPI `on_event` deprecations, pytest-asyncio
fixture-scope notice) and unrelated to H3.

## 4. Coverage and limitation notes

- All subprocess invocations used `cwd=REPO_ROOT` so both CLIs resolve the
  standard library registry; sources were written to per-test `tmp_path`
  fixtures; stdout/stderr and exit codes were captured; no network access.
- Evidence produced here is observation of current behaviour; it pins nothing.
  Contract pinning is Authority scope (H3-D7 Q7).
- The divergence assertions (CLI-PARITY-01) will legitimately fail if a future
  ratified amendment implements text parity (H3-D7 Q3, e.g. option T2) — that
  failure would then be the intended signal to update the DOCUMENTED-DIVERGENCE
  tests alongside the amendment.
