# Performance Testing

Measuring and load-testing Chord programs — running performance-focused test suites with `chord-test-all` and profiling execution with `chorais profile`.

## Quick Start

```bash
# Run only performance tests (name them perf_*)
chord-test-all --pattern "perf_*"

# Run the full suite in parallel
chord-test-all --max-workers 8

# Profile a single execution from a saved envelope
chorais profile --envelope-file /tmp/execution.json --format table
```

## Concepts

**Performance testing** verifies that a program meets its performance requirements — acceptable runtime, memory usage, and throughput. It complements functional testing: functional tests check *what* a program does; performance tests check *how well* it does it.

Chorais provides two complementary tools:

- **`chord-test-all`** — the parallel test runner. It discovers and runs tests across a directory, so you can organize performance tests into their own files and run them selectively with `--pattern`.
- **`chorais profile`** — the **Profiler v1** analyzer. It analyzes a recorded execution envelope and reports function timings, memory usage, CPU metrics, and bottlenecks.

The workflow is: run a program to produce an execution envelope, then profile it. For load testing, run many executions (or performance-focused test files) and compare profiles against a baseline.

## Prerequisites

- The toolchain installed
- A Chord program to test
- An execution envelope to profile (produced by `chorais run --envelope-out`)
- Understanding of the Chord language (see [Getting Started](getting-started.md))

## Step-by-Step Workflow

### 1. Organize performance tests

Name performance test files with a recognizable prefix so you can select them with `--pattern`:

```bash
tests/perf_ingest.chord
tests/perf_transform.chord
tests/perf_output.chord
```

### 2. Run only the performance tests

```bash
chord-test-all --pattern "perf_*"
```

This runs only files matching the `perf_*` glob, keeping performance runs separate from the full functional suite.

### 3. Tune parallelism

```bash
chord-test-all --pattern "perf_*" --max-workers 8
```

Increase `--max-workers` on multi-core machines to run tests concurrently. Note that for load testing, high parallelism can skew timing results — see Performance Considerations.

### 4. Capture results

```bash
# Machine-readable JSON report
chord-test-all --pattern "perf_*" --json

# Write results to a file
chord-test-all --pattern "perf_*" --json --output perf-results.json

# Verbose output with details
chord-test-all --pattern "perf_*" --verbose

# Show only failures
chord-test-all --pattern "perf_*" --only-failures
```

### 5. Produce an execution envelope to profile

```bash
chorais run program.chord --envelope-out /tmp/execution.json
```

### 6. Profile the execution

```bash
chorais profile --envelope-file /tmp/execution.json
```

This prints the profile as JSON (the default format). For a human-readable view:

```bash
chorais profile --envelope-file /tmp/execution.json --format table
```

The table output shows total duration, peak memory, CPU usage, and the top functions by duration:

```
Execution Profile
=================

Total Duration: 145ms
Peak Memory: 256 MB
CPU Usage: 87%

Top Functions by Duration:
  1. process_input (58ms, 40%)
  2. transform_data (45ms, 31%)
  3. validate_output (25ms, 17%)
```

### 7. Compare against a baseline

```bash
chorais profile \
  --envelope-file /tmp/execution-new.json \
  --reference-envelope-file /tmp/execution-baseline.json \
  --format json
```

This diffs the current profile against a baseline, which is how you detect performance regressions.

### 8. Focus the profile

```bash
# Profile a specific domain only
chorais profile --envelope-file /tmp/execution.json --domain runtime --format table

# Limit to error surfaces
chorais profile --envelope-file /tmp/execution.json --error
```

## Example: Detecting a Performance Regression

```bash
# 1. Run the current version and save its envelope
chorais run program.chord --envelope-out /tmp/execution-new.json

# 2. Compare against a stored baseline
chorais profile \
  --envelope-file /tmp/execution-new.json \
  --reference-envelope-file /tmp/execution-baseline.json \
  --format table
```

If the profile shows a large increase in duration or memory for a function, you've found a regression. Use the function name to locate the code responsible.

## Best Practices

- **Name performance tests with a prefix** — e.g. `perf_*` — so you can select them with `--pattern`.
- **Keep a baseline envelope** — store a known-good profile to diff against.
- **Profile from saved envelopes** — use `chorais run --envelope-out`, then profile, rather than profiling inline.
- **Use `--format table` for exploration** — it is the most readable for interactive work.
- **Use `--format json` for automation** — pipe to `jq` for CI/CD integration.
- **Run performance tests separately** — don't mix them into the functional suite; use `--pattern` to isolate them.
- **Use `--only-failures` for triage** — focus on what regressed.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| No tests matched `--pattern` | Check the glob matches your test file names (e.g. `perf_*`) |
| Test directory not found | Pass `--test-dir` to `chord-test-all` |
| "Failed to load envelope" | Verify the envelope file exists and is valid JSON |
| Profile is empty | The envelope may lack profiling data; check it was produced by `chorais run` |
| Timing results vary between runs | Run multiple times and compare; see Performance Considerations |

## Performance Considerations

- **Parallelism skews timing** — `--max-workers` speeds up the suite but can distort per-test timings under load. For accurate measurements, run with `--max-workers 1` or a low value.
- **Profile from envelopes, not live runs** — profiling a saved envelope is deterministic and repeatable.
- **Use filters to reduce analysis** — `--domain`/`--kind`/`--lane` narrow the profile to relevant surfaces.
- **Prefer `--format json`/`ndjson` for batch processing** — table rendering is for humans.
- **Reuse saved envelopes** — don't re-run the program repeatedly when profiling.

## Advanced Topics

- [Profiling Guide](profiling.md) — deeper profiling and optimization
- [Performance Optimization Guide](performance-optimization.md) — optimizing Chord programs
- [Golden Files Guide](golden-files.md) — locking in expected output
- [CI/CD Guide](ci-cd.md) — running performance tests in pipelines

## See Also

- Related CLI commands: `chord-test-all`, `chorais profile`, `chorais run`
- Related guides: [Profiling](profiling.md), [Golden Files](golden-files.md), [CI/CD](ci-cd.md)
- Reference: [chord-test-all](../cli/chord-test-all/index.md), [chorais profile](../cli/chorais/profile.md)
- Examples: [Chord CLI](../cli/chord/index.md), [Chorais CLI](../cli/chorais/index.md)
