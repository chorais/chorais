# Testing Chord Programs

A comprehensive guide to testing Chord programs — from single-file validation to golden-file regression testing, batch test execution, and CI/CD integration.

## Quick Start

```bash
# Validate a single file
chord test program.chord

# Create a golden file for a verified program
chord test program.chord --generate-golden

# Validate an entire directory of Chord files
chord-sanity tests/

# Run the full Python test suite in parallel
chord-test-all
```

## Concepts

Testing in Chorais happens at two levels:

- **Chord-level testing** (`chord test`, `chord-sanity`) — validates `.chord` source files. `chord test` runs the full pipeline (parse → scena → IR → EffectiveIR → execute) and compares the result against a **golden file**. `chord-sanity` round-trips every file in a directory to catch syntax and structural errors.
- **Python-level testing** (`chord-test-all`) — runs the project's Python test suite (`test_*.py` files) with a 15-second timeout per test, in parallel.

The core idea is **determinism**: Chord programs should produce identical output for identical input. Golden files capture that expected output so regressions are caught automatically.

## Prerequisites

- The toolchain installed (`chord`, `chord-sanity`, `chord-test-all`)
- A Chord program whose output you can verify as correct
- A directory of `.chord` files to validate

## Step-by-Step Workflow

### 1. Validate a single file

```bash
chord test program.chord
```

If no golden file exists, `chord test` warns you and validates the pipeline runs without errors.

### 2. Create a golden file

Once you've verified the output is correct, capture it:

```bash
chord test program.chord --generate-golden
```

This creates `program.chord.golden` next to the source file.

### 3. Run regression tests

```bash
chord test program.chord
```

Now the output is compared against the golden file. Any difference is reported as a failure.

### 4. Update a golden file safely

When you make a deliberate change that alters output:

```bash
# 1. Run the test to see the diff
chord test program.chord

# 2. Verify the new output is correct, then update
chord test program.chord --update-golden
```

### 5. Validate a whole directory

```bash
chord-sanity tests/
```

Options:

```bash
# Strict mode (warnings become errors)
chord-sanity tests/ --strict

# JSON report for CI
chord-sanity tests/ --json

# Summary only
chord-sanity tests/ --summary

# Ignore a directory
chord-sanity tests/ --ignore vendor/

# Stop on first error
chord-sanity tests/ --fail-fast
```

### 6. Run the Python test suite

```bash
chord-test-all
```

Options:

```bash
# Custom test directory
chord-test-all --test-dir tests/

# Custom pattern
chord-test-all --pattern "test_*.py"

# More parallelism
chord-test-all --max-workers 8

# JSON report
chord-test-all --json

# Only show failures
chord-test-all --only-failures
```

## Example: Golden File Workflow

```bash
# First run — no golden file yet
$ chord test program.chord
⚠️  No golden file found. Use --generate-golden to create one.

# Verify output is correct, then generate
$ chord test program.chord --generate-golden
✓ Golden file created: program.chord.golden

# Later — regression check
$ chord test program.chord
✓ program.chord: PASS
```

## Best Practices

- **Generate golden files only after manual verification** — never generate from unverified output.
- **Commit golden files** — they are the source of truth for expected behavior.
- **Use `--strict` in CI** — treat warnings as errors to catch issues early.
- **Run `chord-sanity` on every directory** of Chord files before merging.
- **Use `--only-failures` in CI logs** — keeps output focused on what broke.
- **Keep golden files deterministic** — avoid timestamps, random values, or environment-dependent output.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Golden file mismatch | Inspect the diff; if the new output is correct, `--update-golden` |
| `chord-sanity` reports parse errors | Run `chord run <file>` for a detailed error message |
| Tests timing out | Increase timeout or reduce test scope; check for infinite loops |
| Non-deterministic output | Find and remove sources of randomness (timestamps, hashes, env vars) |

## Performance Considerations

- `chord-test-all` parallelizes with `--max-workers` (default 4). Increase on multi-core CI runners.
- `chord-sanity --summary` skips per-file details for faster large-directory scans.
- Golden file comparison is fast, but large programs benefit from `--output json` for machine-readable diffs.

## Advanced Topics

- [CI/CD Guide](ci-cd.md) — integrating tests into pipelines
- [Golden Files Guide](golden-files.md) — advanced golden file strategies
- [Performance Testing Guide](performance-testing.md) — load and performance testing

## See Also

- Related CLI commands: `chord test`, `chord-sanity`, `chord-test-all`
- Related guides: [Getting Started](getting-started.md), [CI/CD](ci-cd.md)
- Reference: [chord test](../cli/chord/test/index.md), [chord-sanity](../cli/chord-sanity/index.md), [chord-test-all](../cli/chord-test-all/index.md)
- Examples: [Chord Language Guide](../user/chord/01-getting-started.md)
