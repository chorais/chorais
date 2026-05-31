# Test File Index — Tranche X.8.6

Generated: 2026-04-21
Ticket: X.8.6.10 — Relocate Test Code and Construct Documentation Summaries
Persona: Implementer

---

## Overview

All executable test files originally generated under this documentation namespace
during X.8.6.9 have been relocated to the system-level testing hierarchy under
`tests/<domain>/`. This directory now contains documentation-only artefacts.

Shared fixture helper module:
- `tests/fixtures/x86_precedence_fixtures.py`

---

## Relocated Test Files

| # | Test Category | Original Path (fugue_docs) | Relocated Path (tests/) | Domain |
|---|---------------|---------------------------|--------------------------|--------|
| 1 | Regression | `fugue_docs/testing/tranche-X.8.6/test_regression_x86.py` | `tests/runtime/test_regression_x86.py` | runtime |
| 2 | Golden | `fugue_docs/testing/tranche-X.8.6/test_golden_x86.py` | `tests/runtime_validation/test_golden_x86.py` | runtime_validation |
| 3 | Dark / Failure | `fugue_docs/testing/tranche-X.8.6/test_dark_x86.py` | `tests/runtime_failure/test_dark_x86.py` | runtime_failure |
| 4 | Compatibility | `fugue_docs/testing/tranche-X.8.6/test_compat_x86.py` | `tests/compatibility/test_compat_x86.py` | compatibility |
| 5 | Metadata Propagation | `fugue_docs/testing/tranche-X.8.6/test_metadata_x86.py` | `tests/runtime_metadata/test_metadata_x86.py` | runtime_metadata |
| 6 | Evaluator Precedence | `fugue_docs/testing/tranche-X.8.6/test_precedence_x86.py` | `tests/routing/test_precedence_x86.py` | routing |
| 7 | Restartability | `fugue_docs/testing/tranche-X.8.6/test_restart_x86.py` | `tests/runtime_restart/test_restart_x86.py` | runtime_restart |
| 8 | Behavioural Boundary | `fugue_docs/testing/tranche-X.8.6/test_behavioural_x86.py` | `tests/runtime_behaviour/test_behavioural_x86.py` | runtime_behaviour |

---

## Fixture Infrastructure

The original `conftest.py` (which contained executable fixture definitions) was:
- Extracted to `tests/fixtures/x86_precedence_fixtures.py` (shared helper module)
- Removed from this documentation namespace

Domain conftest.py files created at each target:

| Domain Folder | conftest.py | Fixtures Provided |
|---|---|---|
| `tests/runtime/` | `tests/runtime/conftest.py` | `hub_canonical`, `build_context` |
| `tests/runtime_validation/` | `tests/runtime_validation/conftest.py` | `hub_canonical`, `build_context` |
| `tests/runtime_failure/` | `tests/runtime_failure/conftest.py` | `hub_divergent`, `build_context` |
| `tests/compatibility/` | `tests/compatibility/conftest.py` | `tranche_root`, `decor_root` |
| `tests/runtime_restart/` | `tests/runtime_restart/conftest.py` | `hub_canonical`, `build_context` |
| `tests/runtime_behaviour/` | `tests/runtime_behaviour/conftest.py` | `hub_canonical`, `hub_block`, `build_context` |
| `tests/runtime_metadata/` | (none required — self-contained) | — |
| `tests/routing/` | (none required — self-contained) | — |

---

## New Directories Created

- `tests/runtime_failure/`
- `tests/runtime_metadata/`
- `tests/routing/`
- `tests/compatibility/`
- `tests/runtime_restart/`
- `tests/runtime_behaviour/`

---

## Verification

Full execution after relocation:

```
/home/calum/dev/chorus/.venv/bin/python -m pytest \
  tests/runtime/test_regression_x86.py \
  tests/runtime_validation/test_golden_x86.py \
  tests/runtime_failure/test_dark_x86.py \
  tests/compatibility/test_compat_x86.py \
  tests/runtime_metadata/test_metadata_x86.py \
  tests/routing/test_precedence_x86.py \
  tests/runtime_restart/test_restart_x86.py \
  tests/runtime_behaviour/test_behavioural_x86.py -q
```

Result: **12 passed, 0 failed**
