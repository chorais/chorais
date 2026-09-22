# chord test

Run validation pipeline with golden file comparison.

## Synopsis

```bash
chord test <file> [OPTIONS]
```

## Description

`chord test` executes Chord source files through the validation pipeline and compares output against golden files. This is used for regression testing and CI/CD pipelines.

Features:
- Golden file generation and comparison
- Deterministic output validation
- Batch test execution
- JSON report generation
- Automatic update mode for legitimate changes

## Arguments

- `<file>` — Path to `.chord` source file (required)

## Options

### Golden Files

- `--generate-golden` — Generate golden files (use only when output is verified as correct)
- `--update-golden` — Update golden files (dangerous - use carefully)
- `--golden-dir <DIR>` — Directory for golden files (default: same as source)
- `--golden-extension <EXT>` — Golden file extension (default: `.golden`)

### Validation

- `--strict` — Treat warnings as errors
- `--compare-exact` — Exact byte comparison (default: semantic comparison)
- `--ignore-metadata` — Ignore metadata fields in comparison

### Output

- `--output-format {text|json|yaml}` — Output format
- `--no-color` — Disable ANSI colors
- `--json-report <FILE>` — Write detailed JSON report

### Behavior

- `--fail-fast` — Stop on first failure
- `--verbose` — Verbose output

## Examples

### Run tests

```bash
chord test program.chord
```

### Generate golden files (first run)

```bash
chord test program.chord --generate-golden
```

### Update golden files (after verified changes)

```bash
chord test program.chord --update-golden
```

### Strict validation

```bash
chord test program.chord --strict
```

### JSON report

```bash
chord test program.chord --output-format json > report.json
```

### Custom golden file directory

```bash
chord test program.chord --golden-dir ./golden-files
```

## Output Format

### Success

```
✓ program.chord
  Execution: PASS
  Output: PASS
  Metadata: PASS
```

### Failure

```
✗ program.chord
  Execution: FAIL (12 differences)
  Output: PASS
  Metadata: PASS
```

### JSON Report

```json
{
  "file": "program.chord",
  "status": "pass",
  "execution": {
    "status": "pass",
    "duration_ms": 142
  },
  "output": {
    "status": "pass",
    "expected": {...},
    "actual": {...},
    "differences": []
  },
  "metadata": {
    "status": "pass"
  }
}
```

## Error Codes

- `0` — All tests passed
- `1` — Some tests failed
- `2` — Golden file not found
- `3` — Validation error

## Related Commands

- [`chord run`](../run/index.md) — Execute programs
- [`chord-test-all`](../../chord-test-all/index.md) — Parallel runner
