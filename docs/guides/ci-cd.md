# CI/CD Integration

Integrating Chord validation, testing, and runtime checks into your CI/CD pipelines.

## Quick Start

```bash
# Validate all Chord files
chord-sanity . --strict --json

# Run golden-file tests
chord test program.chord --output json

# Run the Python test suite
chord-test-all --json --only-failures

# Validate runtime compatibility
chorais validate-chord program.chord --json
```

## Concepts

CI/CD integration for Chorais has three goals:

1. **Catch regressions early** — golden-file tests and `chord-sanity` fail fast when a change breaks behavior.
2. **Produce machine-readable results** — JSON output from every tool feeds into CI reporting and dashboards.
3. **Validate before deploy** — runtime checks (`chorais validate-chord`) confirm a program is compatible with the runtime before it ships.

Every Chorais tool supports `--json` (or `--output json`) for machine-readable output, and `--no-color` for clean logs. This makes them drop-in for any CI system.

## Prerequisites

- The toolchain installed in the CI environment
- Golden files committed to version control
- A CI system (GitHub Actions, GitLab CI, Jenkins, CircleCI)

## Step-by-Step Workflow

### 1. Validate all Chord files

```bash
chord-sanity . --strict --json
```

`--strict` treats warnings as errors. `--json` produces a machine-readable report.

### 2. Run golden-file tests

```bash
chord test program.chord --output json
```

Fail if the exit code is non-zero. The JSON report shows exactly which stage failed.

### 3. Run the Python test suite

```bash
chord-test-all --json --only-failures
```

`--only-failures` keeps the log focused on what broke.

### 4. Validate runtime compatibility

```bash
chorais validate-chord program.chord --json
```

This confirms the program is compatible with the runtime before deployment.

## Example: GitHub Actions

```yaml
name: Chord CI
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - name: Install
        run: pip install -e .
      - name: Validate Chord files
        run: chord-sanity . --strict --json
      - name: Run golden-file tests
        run: |
          chord test program.chord --output json
          if [ $? -ne 0 ]; then exit 1; fi
      - name: Run test suite
        run: chord-test-all --json --only-failures
```

## Example: GitLab CI

```yaml
stages:
  - test
  - validate

chord-test:
  stage: test
  script:
    - pip install -e .
    - chord-sanity . --strict --json
    - chord-test-all --json --only-failures

chord-validate:
  stage: validate
  script:
    - chorais validate-chord program.chord --json
```

## Best Practices

- **Use `--strict` in CI** — warnings become errors, catching issues early.
- **Use `--no-color`** — keeps logs clean and diffable.
- **Commit golden files** — they're the source of truth for expected behavior.
- **Fail fast** — run `chord-sanity` before `chord-test-all` so syntax errors surface first.
- **Collect JSON reports as artifacts** — they're useful for dashboards and post-mortems.
- **Pin the toolchain version** — install a specific version to avoid CI flakiness.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Golden file mismatch in CI | The change altered output; verify and `--update-golden` locally, commit the new golden |
| `chord-sanity` fails on generated files | Use `--ignore` to exclude generated directories |
| Tests flaky in CI | Check for non-determinism; run `chorais determinism` locally |
| Tool not found in CI | Ensure `pip install -e .` runs before any Chord command |

## Performance Considerations

- `chord-test-all --max-workers` controls parallelism — increase on multi-core CI runners.
- `chord-sanity --summary` is faster for large directories but less detailed.
- Cache the installed toolchain between CI runs to speed up pipelines.

## Advanced Topics

- [Testing Guide](testing.md) — golden files and batch testing
- [Performance Testing Guide](performance-testing.md) — load testing in CI
- [Publishing Guide](publishing.md) — distributing packages

## See Also

- Related CLI commands: `chord-sanity`, `chord test`, `chord-test-all`, `chorais validate-chord`
- Related guides: [Testing](testing.md), [Getting Started](getting-started.md)
- Reference: [chord-sanity](../cli/chord-sanity/index.md), [chord-test-all](../cli/chord-test-all/index.md)
- Examples: [Testing Guide](testing.md)
