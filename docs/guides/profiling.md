# Profiling

Performance profiling and optimization — analyzing function timings, memory usage, and CPU metrics to find bottlenecks.

## Quick Start

```bash
# Profile an execution envelope
chorais profile --envelope-file run.envelope.json

# Compare against a reference for drift
chorais profile --envelope-file run.envelope.json \
  --reference-envelope-file reference.envelope.json

# Filter to error/drift surfaces
chorais profile --envelope-file run.envelope.json --error
```

## Concepts

**Profiling** measures how a program uses resources during execution. The profiler (`chorais profile`) analyzes an execution envelope and reports:

- **Function timings** — how long each stage or function took.
- **Memory usage** — how much memory each stage consumed.
- **CPU metrics** — CPU utilization per stage.

Profiling helps you find **bottlenecks** — stages that take disproportionately long or consume excessive resources. Because execution is deterministic, profile results are reproducible, so you can compare runs and measure the impact of optimizations.

## Prerequisites

- The toolchain installed
- An execution envelope (save with `chorais run --envelope-out`)
- For comparison: a reference envelope from a baseline run

## Step-by-Step Workflow

### 1. Save an envelope

```bash
chorais run program.chord --envelope-out run.envelope.json
```

### 2. Profile the execution

```bash
chorais profile --envelope-file run.envelope.json
```

This reports function timings, memory usage, and CPU metrics.

### 3. Compare against a baseline

```bash
chorais profile --envelope-file run.envelope.json \
  --reference-envelope-file baseline.envelope.json
```

This diffs two runs to measure the impact of changes.

### 4. Filter the analysis

```bash
# Filter by domain
chorais profile --envelope-file run.envelope.json --domain my_domain

# Filter by kind
chorais profile --envelope-file run.envelope.json --kind function

# Filter by lane
chorais profile --envelope-file run.envelope.json --lane main

# Limit to error/drift surfaces
chorais profile --envelope-file run.envelope.json --error
```

### 5. Choose an output format

```bash
# JSON (default, machine-readable)
chorais profile --envelope-file run.envelope.json --format json

# Table (human-readable)
chorais profile --envelope-file run.envelope.json --format table

# NDJSON (streaming)
chorais profile --envelope-file run.envelope.json --format ndjson
```

## Example: Finding a Bottleneck

```bash
# 1. Save the envelope
chorais run program.chord --envelope-out run.envelope.json

# 2. Profile to see per-stage timings
chorais profile --envelope-file run.envelope.json --format table

# 3. Identify the slowest stage
# 4. Optimize that stage, re-run, and compare
chorais run program.chord --envelope-out optimized.envelope.json
chorais profile --envelope-file optimized.envelope.json \
  --reference-envelope-file run.envelope.json
```

## Best Practices

- **Establish a baseline** — save a reference envelope before optimizing so you can measure impact.
- **Profile after changes** — compare against the baseline to confirm improvements.
- **Use `--format table` for humans, `--format json` for automation** — tables are readable, JSON is scriptable.
- **Filter to the hot path** — use `--domain`/`--kind`/`--lane` to focus on the stages that matter.
- **Profile in CI** — add a profile check to catch performance regressions.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| No profile data | Ensure the envelope was saved with `--envelope-out` |
| A stage is unexpectedly slow | Inspect its tool invocations and memory operations |
| Can't measure improvement | Compare against a baseline with `--reference-envelope-file` |
| Profile is noisy | Filter to the hot path with `--domain`/`--kind`/`--lane` |

## Performance Considerations

- Profiling is the most expensive observability tool — use it only when investigating performance.
- `--format ndjson` is efficient for large profiles and streaming.
- Save envelopes selectively; profile data adds I/O overhead.

## Advanced Topics

- [Performance Optimization Guide](performance-optimization.md) — optimizing programs
- [Performance Testing Guide](performance-testing.md) — load and performance testing
- [Observability Guide](observability.md) — the full toolset

## See Also

- Related CLI commands: `chorais profile`, `chorais trace`, `chorais determinism`
- Related guides: [Observability](observability.md), [Performance Optimization](performance-optimization.md), [Performance Testing](performance-testing.md)
- Reference: [Debugging Guide](../user/debugging.md)
- Examples: [Chorais CLI](../cli/chorais/index.md)
