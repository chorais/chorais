# Scripts Index

Utility scripts for testing, debugging, analysis, and auditing.

**Total Files:** 55 scripts

## Quick Navigation

| Category | Scripts | Purpose |
|----------|---------|---------|
| [Debug](#debug) | 8 files | AST, context, parsing debug utilities |
| [Analysis](#analysis) | 6 files | Test result analysis, quality audit, grammar comparison |
| [Testing](#testing) | 7 files | Unit tests and test infrastructure |
| [Audit](#audit) | 2 files | CLI auditing and compliance verification |

---

## Debug

Debug utilities for diagnosing issues in the runtime and language processing.

### Files

- **debug_ast.py** — Abstract syntax tree debugging
- **debug_ast_qualifier.py** — AST qualifier debugging
- **debug_context.py** — Execution context debugging
- **debug_extraction.py** — Data extraction debugging
- **debug_invocation_location.py** — Invocation location tracking
- **debug_parse_tree.py** — Parse tree visualization and debugging
- **debug_scena_keys.py** — Scena key extraction debugging
- **debug_text.py** — Text processing debugging

**Purpose:** Low-level debugging for grammar, parsing, and semantic analysis

[View debug scripts →](debug/)

---

## Analysis

Analysis tools for test results, code quality, and specification changes.

### Files

- **analyze_test_results.py** — Parse and analyze test execution results
- **compare_grammars.py** — Compare EBNF grammar versions
- **ciet_2_9_23_test_quality_auditor.py** — CIET 2.9.23 quality audit
- **drift-locator.py** — Detect semantic drifts in implementations
- **freeze_violation_detection_harness.py** — Detect freeze point violations
- **phase2_analysis.py** — Phase 2 analysis and reporting

**Purpose:** Post-test analysis, quality assurance, and specification verification

[View analysis scripts →](analysis/)

---

## Testing

Unit test files and test infrastructure.

### Files

- **test_ciet_2_10_1_3_determinism.py** — Determinism test suite
- **test_ciet_2_10_3_execution.py** — Execution tests
- **test_ciet_2_10_4_execution.py** — Extended execution tests
- **test_ciet_2_10_5_execution.py** — Phase 5 execution tests
- **test_ciet_2_10_6_execution.py** — Phase 6 execution tests
- **test_ciet_2_10_7_execution.py** — Phase 7 execution tests
- **test_parser_debug.py** — Parser debug tests

**Purpose:** Unit testing infrastructure and specific test suites

[View test scripts →](testing/)

---

## Audit

Shell scripts for auditing and compliance verification.

### Files

- **run_cli_natos.sh** — Run CLI against NATOS specification
- **run_cli_natos_audit.sh** — Audit CLI compliance with NATOS

**Purpose:** CLI validation and compliance verification

[View audit scripts →](audit/)

---

## Usage

All scripts can be run from the repository root:

```bash
# Run a debug script
python scripts/debug/debug_ast.py

# Run analysis
python scripts/analysis/analyze_test_results.py

# Run tests
python scripts/testing/test_ciet_2_10_1_3_determinism.py

# Run audit
bash scripts/audit/run_cli_natos.sh
```

---

## Script Categories Summary

- **Debug (8):** Diagnostic tools for runtime troubleshooting
- **Analysis (6):** Post-test analysis and quality verification
- **Testing (7):** Unit test suites and test infrastructure
- **Audit (2):** Compliance and CLI validation

**Total Utility Scripts:** 23
**Type Distribution:** Python utilities (21), Shell scripts (2)

See [../README.md](../README.md) for project overview and [../docs/INDEX.md](../docs/INDEX.md) for documentation index.
