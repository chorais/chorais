# Golden Files

Using golden file comparison to lock in expected program output and catch regressions, with `chord test` and `chord-test-all`.

## Quick Start

```bash
# First run: generate a golden file from verified output
chord test program.chord --generate-golden

# Subsequent runs: validate against the golden file
chord test program.chord

# After a verified, intentional change: update the golden file
chord test program.chord --update-golden
```

## Concepts

A **golden file** is a stored copy of a program's expected output. The test pipeline runs the program, produces output, and compares it against the golden file. If they match, the test passes; if they differ, the test fails — signalling a regression or an intentional change.

The `chord test` command runs the full validation pipeline:

1. Load and parse the source
2. Build the canonical scena
3. Build the intermediate representation (IR)
4. Build the effective IR
5. Execute the runtime
6. Compare against the golden file (if present)

Golden files are managed with three modes:

- **Validate (default)** — compare output against the golden file and report differences.
- **`--generate-golden`** — auto-create a golden file when one is missing.
- **`--update-golden`** — refresh an existing golden file with the current output.

For batch runs, **`chord-test-all`** discovers and runs many tests in parallel across a test directory.

## Prerequisites

- The toolchain installed
- A Chord program whose output you trust
- Understanding of the Chord language (see [Getting Started](getting-started.md))
- Familiarity with the test pipeline (see [Testing Guide](testing.md))

## Step-by-Step Workflow

### 1. Generate a golden file (first run)

```bash
chord test program.chord --generate-golden
```

This runs the pipeline and, because no golden file exists yet, creates one from the current output. **Only do this when you have verified the output is correct** — the golden file becomes your source of truth.

### 2. Validate against the golden file

```bash
chord test program.chord
```

This runs the pipeline and compares the output against the golden file. A passing test reports success; a failing test reports the differences.

### 3. Update the golden file after a verified change

```bash
chord test program.chord --update-golden
```

When you intentionally change a program's behavior, refresh the golden file so it reflects the new expected output. **Use this carefully** — it overwrites the stored expectation.

### 4. Control output format

```bash
# JSON output for automation
chord test program.chord --output json

# YAML output
chord test program.chord --output yaml

# Text output (default)
chord test program.chord --output text
```

### 5. Suppress missing-golden warnings

```bash
chord test program.chord --no-golden-warning
```

Use this when you expect golden files to be absent (for example, during initial development) and don't want warnings.

### 6. Run the whole suite with chord-test-all

```bash
# Run all tests in the default ./tests directory
chord-test-all

# Run tests matching a glob pattern
chord-test-all --pattern "tests/handlers/**/*_test.chord"

# Run in parallel with more workers
chord-test-all --max-workers 8

# Output a machine-readable JSON report
chord-test-all --json

# Write results to a file
chord-test-all --json --output test-results.json

# Show only failures
chord-test-all --only-failures
```

## Example: Golden File Workflow

```bash
# 1. First run — generate the golden file
chord test program.chord --generate-golden

# 2. Verify it passes
chord test program.chord

# 3. Make a change to program.chord, then re-run
chord test program.chord
# → FAIL: output differs from golden file

# 4. Review the change, confirm it's correct, then update
chord test program.chord --update-golden

# 5. Confirm it passes again
chord test program.chord
```

## Best Practices

- **Generate golden files only from verified output** — the golden file becomes your source of truth.
- **Validate before updating** — run `chord test` first to see the diff, then decide whether to update.
- **Use `--update-golden` sparingly** — it overwrites expectations; prefer it only for intentional changes.
- **Keep golden files in version control** — they are part of your regression suite.
- **Use `--output json` in CI** — machine-readable output is easier to parse and report.
- **Use `chord-test-all` for the full suite** — it runs tests in parallel and reports a summary.
- **Use `--only-failures` for quick triage** — focus on what broke, not the whole suite.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Test fails with differences | Review the diff; if the change is intentional, run `--update-golden` |
| Golden file missing | Run `chord test --generate-golden` to create it |
| Golden file warnings | Use `--no-golden-warning` if missing files are expected |
| Test directory not found | Pass `--test-dir` to `chord-test-all` pointing at the right directory |
| No tests matched | Adjust the `--pattern` glob to match your test files |

## Performance Considerations

- `chord test` runs the full pipeline per file; use it for targeted checks.
- `chord-test-all` runs tests in parallel — increase `--max-workers` on multi-core machines for faster suites.
- Use `--pattern` to run only a subset of tests during development.
- Use `--only-failures` to reduce output when triaging a large suite.
- Golden file comparison is fast; the pipeline execution dominates runtime.

## Advanced Topics

- [Testing Guide](testing.md) — the full testing workflow
- [Performance Testing Guide](performance-testing.md) — load and performance testing
- [CI/CD Guide](ci-cd.md) — integrating golden files into pipelines
- [Replay & Determinism Guide](replay-determinism.md) — verifying reproducible output

## See Also

- Related CLI commands: `chord test`, `chord-test-all`, `chord run`
- Related guides: [Testing](testing.md), [Performance Testing](performance-testing.md), [CI/CD](ci-cd.md)
- Reference: [chord test](../cli/chord/test/index.md), [chord-test-all](../cli/chord-test-all/index.md)
- Examples: [Chord CLI](../cli/chord/index.md)
