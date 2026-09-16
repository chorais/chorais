# BATCH G.6: Chord Test Runner with Timeout

**Phase:** Stability & Regression Validation (G.6 Tooling)  
**Status:** ✅ IMPLEMENTATION COMPLETE  
**Date:** 2026-09-17

## Overview

The **Chord Test Runner** (`chord-test-all`) discovers and executes all tests in the repository with a **hard 15-second timeout per test file**. It provides comprehensive reporting with both human-readable and JSON output formats.

This utility ensures test suite health and detects regressions across:
- Unit tests
- Golden tests (determinism validation)
- Dark tests (chaos/edge cases)
- Integration tests
- G.2/G.3/G.4/G.5 semantic tests

## CLI Usage

### Basic Usage

```bash
chord-test-all
```

Discovers all tests under `tests/` directory and runs them with 15-second timeout per test.

### With Options

```bash
# Output results as JSON
chord-test-all --json

# Use custom test directory
chord-test-all --test-dir tests/unit

# Run tests matching pattern
chord-test-all --pattern "test_g5*"

# Use more parallel workers
chord-test-all --max-workers 8

# Verbose output
chord-test-all --verbose

# Write results to file
chord-test-all --json --output test_results.json

# Combination: all custom options
chord-test-all --test-dir tests --pattern "test_g*.py" --max-workers 4 --json --output report.json
```

## CLI Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `--test-dir` | PATH | tests | Test directory to scan |
| `--pattern` | GLOB | test_*.py | Glob pattern for test files |
| `--json` | flag | off | Output machine-readable JSON |
| `--verbose` | flag | off | Verbose output |
| `--max-workers` | INT | 4 | Maximum concurrent workers |
| `--output` | PATH | - | Write results to file |

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | All tests passed |
| 1 | One or more tests failed/timed out |
| 2 | Fatal error (invalid directory, etc.) |

## Timeout Behavior

### Hard 15-Second Timeout

Every test file is subject to a **hard 15-second timeout**. This means:

- If a test runs longer than 15 seconds, it is terminated
- The test is marked as `TIMEOUT` in the report
- The runner continues with the next test
- Timeout count is tracked separately from failures

### Timeout Suggestions

When a test times out, the report includes diagnostic suggestions:

| Timeout Type | Suggestion |
|--------------|-----------|
| Single test timeout | Check for infinite loops or excessive computation in tests |
| Full file timeout | Test file may have slow setup/teardown or memory-intensive operations |
| Multiple timeouts | Consider splitting large test files or optimizing test setup |

### Handling Slow Tests

**For intentionally slow tests:**

```python
# Mark slow tests with pytest marker
@pytest.mark.slow
def test_expensive_operation():
    # This test may take 20+ seconds
    pass
```

**Run without slow tests:**
```bash
chord-test-all --pattern "test_*.py" --verbose
# Note: pytest.ini can exclude @pytest.mark.slow tests
```

**Run only slow tests:**
```bash
pytest tests -m slow -v
```

## Test Discovery

### Discovery Process

1. Scan test directory recursively
2. Collect all files matching pattern (default: `test_*.py`)
3. Sort alphabetically for consistent ordering
4. Report discovery count to stderr (if verbose)

### Discovery Examples

```bash
# Discover all tests
chord-test-all
# Scanned: tests/unit/*.py, tests/golden/*.py, tests/dark/*.py, etc.

# Discover G.5 tests only
chord-test-all --pattern "test_g5*"
# Scanned: tests/test_g5_timeout_semantics.py, etc.

# Discover in subdirectory
chord-test-all --test-dir tests/unit --pattern "test_*.py"
```

### Test Categories

The repository contains several test categories:

| Category | Location | Purpose | Notes |
|----------|----------|---------|-------|
| Unit tests | tests/unit/ | Individual component testing | Fast, isolated |
| Golden tests | tests/golden/ | Determinism validation | May timeout |
| Dark tests | tests/dark/ | Chaos & edge cases | Stress tests |
| Integration | tests/integration/ | End-to-end workflows | Slow, complex |
| G.2/G.3 tests | tests/ | Implicit transitions, parallel | Core semantics |
| G.4 tests | tests/test_g4_with_blocks.py | With-block validation | Medium-complexity |
| G.5 tests | tests/test_g5_timeout_semantics.py | Timeout/mode semantics | 22 tests, fast |

## Execution Model

### Sequential vs. Parallel

**Default (Parallel):**
- 4 concurrent workers
- Tests from different files run in parallel
- Faster overall execution
- Suitable for multi-core systems

**Custom Parallelism:**
```bash
# Single-threaded (for debugging)
chord-test-all --max-workers 1

# High parallelism
chord-test-all --max-workers 16
```

### Worker Pool

- Each worker runs one test file at a time
- Timeout is per-file, not per-worker
- Workers are managed by ThreadPoolExecutor
- Results are collected as workers complete

## Output Formats

### Human-Readable Output (Default)

```
======================================================================
CHORD TEST RUNNER REPORT
======================================================================

Tests discovered:  1175 files
Tests executed:    1175
Tests passed:      1152 ✓
Tests failed:      15 ✗
Tests timed out:   8 ⏱
Tests skipped:     0 ○
Tests with errors: 0 ⚠
Pass rate:         96.8%
Total duration:    43.27s

FAILURES:
----------------------------------------------------------------------

Test: tests/dark/test_chaos_nested_stages.py::test_deeply_nested
Status: TIMEOUT
Duration: 15.00s
Error: Test file exceeded 15s timeout
Suggestion: Check for infinite loops or excessive computation in tests

Test: tests/golden/test_distributed_determinism_golden_x27.py::test_seed_001
Status: FAILED
Duration: 3.42s
Error: One or more tests failed (see details above)
Suggestion: Check assertion errors and test logic

... and 21 more failures (see JSON output)

======================================================================
```

### JSON Output (--json flag)

```json
{
  "summary": {
    "total_tests": 1175,
    "total_executed": 1175,
    "passed": 1152,
    "failed": 15,
    "timeout": 8,
    "skipped": 0,
    "errors": 0,
    "pass_rate_percent": 96.8,
    "total_duration_sec": 43.27
  },
  "results": [
    {
      "test_file": "tests/unit/test_lexer.py",
      "test_name": "<all>",
      "status": "passed",
      "duration_sec": 0.45,
      "error_message": "",
      "suggestion": ""
    },
    {
      "test_file": "tests/dark/test_chaos_nested_stages.py",
      "test_name": "<all>",
      "status": "timeout",
      "duration_sec": 15.00,
      "error_message": "Test file exceeded 15s timeout",
      "suggestion": "Check for infinite loops or excessive computation in tests"
    },
    {
      "test_file": "tests/golden/test_distributed_determinism_golden_x27.py",
      "test_name": "<all>",
      "status": "failed",
      "duration_sec": 3.42,
      "error_message": "One or more tests failed (see details above)",
      "suggestion": "Check assertion errors and test logic"
    }
  ],
  "status": "fail"
}
```

## JSON Schema

### Root Object

```json
{
  "summary": { ... },
  "results": [ ... ],
  "status": "pass" | "fail"
}
```

### Summary Object

| Field | Type | Description |
|-------|------|-------------|
| total_tests | int | Number of test files discovered |
| total_executed | int | Tests that ran (not skipped) |
| passed | int | Tests that passed |
| failed | int | Tests that failed |
| timeout | int | Tests that timed out |
| skipped | int | Tests that were skipped |
| errors | int | Tests with execution errors |
| pass_rate_percent | float | Percentage passed |
| total_duration_sec | float | Total execution time |

### Result Object

| Field | Type | Description |
|-------|------|-------------|
| test_file | string | Path to test file |
| test_name | string | Test name (or `<all>` for file-level results) |
| status | string | PASSED, FAILED, TIMEOUT, SKIPPED, ERROR |
| duration_sec | float | Execution time |
| error_message | string | Error description (if failed/timeout) |
| suggestion | string | Suggested fix |

## Diagnostic Messages

### Timeout Diagnostics

| Scenario | Message | Suggestion |
|----------|---------|-----------|
| File timeout | Exceeded 15s timeout | Check for infinite loops or slow operations |
| Multiple tests timeout | Several tests timed out | Consider splitting test file |
| Consistent timeout | Same test always times out | Mark with @pytest.mark.slow for manual runs |

### Failure Diagnostics

| Scenario | Message | Suggestion |
|----------|---------|-----------|
| Assertion failure | One or more tests failed | Check assertion errors and test logic |
| Import error | Failed to run test file | Verify pytest is installed and dependencies available |
| Syntax error | Invalid Python syntax | Check test file syntax |

### Error Diagnostics

| Scenario | Message | Suggestion |
|----------|---------|-----------|
| Pytest not found | Pytest module not found | Install: pip install pytest |
| Invalid directory | Test directory not found | Verify directory path |
| Permission denied | Cannot access test files | Check file permissions |

## Integration Examples

### Command-Line Usage

```bash
# Full test suite with report
chord-test-all --json --output test_results.json

# Quick unit tests only
chord-test-all --test-dir tests/unit

# G.5 timeout tests with verbose output
chord-test-all --pattern "test_g5*" --verbose

# All tests with single worker (for debugging)
chord-test-all --max-workers 1 --verbose
```

### CI/CD Integration

**GitHub Actions Example:**
```yaml
- name: Run Chord Tests
  run: chord-test-all --json --output test_results.json
  continue-on-error: true

- name: Upload Results
  uses: actions/upload-artifact@v3
  with:
    name: test-results
    path: test_results.json

- name: Check Status
  run: |
    if [ "$(jq -r '.status' test_results.json)" = "fail" ]; then
      echo "Tests failed!"
      exit 1
    fi
```

**GitLab CI Example:**
```yaml
test:
  script:
    - chord-test-all --json --output test_results.json
  artifacts:
    reports:
      - test_results.json
    when: always
```

**Pre-Commit Hook Example:**
```bash
#!/bin/bash
# .git/hooks/pre-commit

echo "Running Chord tests..."
chord-test-all --max-workers 2 --pattern "test_g*.py" --fail-fast

if [ $? -ne 0 ]; then
  echo "Tests failed. Commit aborted."
  exit 1
fi
```

## Performance Optimization

### Parallel Execution

```bash
# Default: 4 workers
chord-test-all

# For 8-core system
chord-test-all --max-workers 8

# For 2-core system (or debugging)
chord-test-all --max-workers 2
```

### Selective Test Running

```bash
# Run only fast tests
chord-test-all --test-dir tests/unit

# Run specific batch tests
chord-test-all --pattern "test_g4*"

# Run golden tests for regression checking
chord-test-all --pattern "test_*_golden*.py"
```

### Timeout Tuning

The 15-second timeout is hardcoded for consistency. If needed to adjust:

1. Edit `chord/tools/chord_test_runner.py`
2. Modify `TEST_TIMEOUT_SEC = 15` constant
3. Recompile/reinstall

```python
class ChordTestRunner:
    TEST_TIMEOUT_SEC = 15  # Modify this value
```

## Troubleshooting

### "Test directory not found"
```bash
Error: Test directory not found: tests
```
**Solution:** Verify `tests/` directory exists. Use `--test-dir` to specify custom path.

### "No test files found"
```bash
No test files found in tests/
```
**Solution:** Check pattern matches test files. Default is `test_*.py`. Adjust with `--pattern`.

### Tests always timeout

**Possible Causes:**
1. Test is genuinely slow (mark with @pytest.mark.slow)
2. Infinite loop in test code
3. System resource exhaustion
4. Network timeout in test

**Debug Steps:**
```bash
# Run single slow test without timeout
pytest tests/dark/test_slow.py -v -s

# Check if timeout is real
time pytest tests/dark/test_slow.py -v

# Check system resources
top, free, df
```

### "Pytest not installed"
```bash
ModuleNotFoundError: No module named 'pytest'
```
**Solution:** Install pytest
```bash
pip install pytest pytest-timeout
```

### Inconsistent results

**Possible Causes:**
1. Test has external dependencies (network, files)
2. Test is non-deterministic
3. Resource exhaustion
4. Timing-sensitive logic

**Debug Steps:**
```bash
# Run test in isolation
pytest tests/specific_test.py -v

# Run test multiple times
for i in {1..10}; do pytest tests/specific_test.py -q; done

# Check for slow/flaky markers
grep -r "pytest.mark" tests/
```

## Related Tools

- `chord-sanity` — Validate Chord files through round-trip testing
- `pytest` — Python unit test framework
- `tests/` — Unit, golden, dark, and integration tests
- `spec/chord.ebnf` — Language grammar specification

## Best Practices

### 1. Run Before Commits

```bash
# Quick unit test check
chord-test-all --test-dir tests/unit --max-workers 1
```

### 2. Generate CI Reports

```bash
# Create comprehensive report for inspection
chord-test-all --json --output ci_report.json

# Archive for debugging
cp ci_report.json ci_reports/run_$(date +%s).json
```

### 3. Track Performance

```bash
# Compare test duration over time
chord-test-all --json --output results_v1.json
# Make changes
chord-test-all --json --output results_v2.json
# Compare
diff <(jq '.summary.total_duration_sec' results_v1.json) \
     <(jq '.summary.total_duration_sec' results_v2.json)
```

### 4. Debug Failures

```bash
# Run with verbose output and single worker
chord-test-all --max-workers 1 --verbose

# Run specific failing test
pytest tests/specific_test.py -v --tb=long

# Inspect JSON for details
jq '.results[] | select(.status == "failed")' results.json
```

---

**Implementation:** GitHub Copilot  
**Model:** Claude Haiku 4.5  
**Status:** ✅ COMPLETE
