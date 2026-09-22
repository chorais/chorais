# chord-test-all

Parallel test runner for Chord programs.

## Synopsis

```bash
chord-test-all [--test-dir <PATH>] [--pattern <GLOB>] [--json] [--verbose] [--max-workers <N>] [--output <FILE>] [--only-failures]
```

## Description

`chord-test-all` runs Chord tests in parallel across a test directory. It discovers test files, executes them concurrently, collects results, and generates a report.

Key features:
- Automatic test discovery with glob patterns
- Parallel execution for fast feedback
- JSON output for CI/CD systems
- Verbose output
- Only-failures reporting

## Arguments

None. All configuration via options.

## Options

- `--test-dir <PATH>` — Directory containing tests (default: `tests`)
- `--pattern <GLOB>` — Glob pattern for test files (default: `test_*.py`)
- `--json` — Output results as JSON (default: text)
- `--verbose` — Verbose output with all details
- `--max-workers <N>` — Maximum concurrent workers (default: 4)
- `--output <FILE>` — Write results to file
- `--only-failures` — Output only non-passed tests (failed, timeout, error)

## Examples

### Run all tests in the default directory

```bash
chord-test-all
```

### Run tests in a specific directory with a custom pattern

```bash
chord-test-all --test-dir ./tests --pattern "test_*.py"
```

### JSON output with results written to a file

```bash
chord-test-all --json --output test-results.json
```

### Verbose output showing only failures

```bash
chord-test-all --verbose --only-failures
```

### Run with more parallel workers

```bash
chord-test-all --max-workers 8
```

## Output Format

### Text Format (default)

Human-readable report of the test run, including pass/fail counts and per-test details.

### JSON Format

Structured output with full test details, suitable for parsing by tools and CI systems.

## Environment Variables

None.

## Error Codes

- `0` — All tests passed
- `1` — Some tests failed, timed out, or errored
- `2` — Test directory not found

## Related Commands

- [`chord run`](../chord/run/index.md) — Execute a single Chord program
- [`chord-sanity`](../chord-sanity/index.md) — Syntax validation
- [`chorais`](../chorais/index.md) — Runtime tooling

## See Also

- [Testing Guide](../../guides/testing.md)
- [CI/CD Integration](../../guides/ci-cd.md)
