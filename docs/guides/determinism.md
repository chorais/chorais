# Determinism

Understanding and verifying deterministic execution — comparing trace hashes and event sequences to detect non-deterministic behavior.

## Quick Start

```bash
# Analyze determinism of an envelope
chorais determinism --envelope-file run.envelope.json

# Compare two envelopes for divergence
chorais determinism --envelope-file run.envelope.json \
  --reference-envelope-file reference.envelope.json

# Filter to error/drift surfaces
chorais determinism --envelope-file run.envelope.json --error
```

## Concepts

**Determinism** means a program produces identical output for identical input, every time. Chorais is designed around deterministic execution — this is what makes debugging, replay, and lineage reproducible.

The determinism analyzer (`chorais determinism`) verifies this by comparing **trace hashes** and **event sequences** across runs. It detects:

- **Non-deterministic behavior** — where two runs of the same program diverge.
- **Sources of divergence** — which domains, kinds, or lanes drifted.

Common sources of non-determinism include:

- Timestamps and clocks
- Random number generation
- Hash iteration order
- Environment-dependent values
- Concurrent execution order

## Prerequisites

- The toolchain installed
- An execution envelope (save with `chorais run --envelope-out`)
- For comparison: a reference envelope from a known-good run

## Step-by-Step Workflow

### 1. Save an envelope

```bash
chorais run program.chord --envelope-out run.envelope.json
```

### 2. Analyze determinism

```bash
chorais determinism --envelope-file run.envelope.json
```

This compares trace hashes and event sequences to detect non-determinism.

### 3. Compare against a reference

```bash
chorais determinism --envelope-file run.envelope.json \
  --reference-envelope-file reference.envelope.json
```

This diffs two runs to find exactly where they diverge.

### 4. Filter the analysis

```bash
# Filter by domain
chorais determinism --envelope-file run.envelope.json --domain my_domain

# Filter by kind
chorais determinism --envelope-file run.envelope.json --kind event

# Filter by lane
chorais determinism --envelope-file run.envelope.json --lane main

# Limit to error/drift surfaces
chorais determinism --envelope-file run.envelope.json --error
```

### 5. Choose an output format

```bash
# JSON (default, machine-readable)
chorais determinism --envelope-file run.envelope.json --format json

# Table (human-readable)
chorais determinism --envelope-file run.envelope.json --format table

# NDJSON (streaming)
chorais determinism --envelope-file run.envelope.json --format ndjson
```

## Example: Verifying Determinism

```bash
# 1. Run the program twice, saving both envelopes
chorais run program.chord --envelope-out run1.envelope.json
chorais run program.chord --envelope-out run2.envelope.json

# 2. Compare them for divergence
chorais determinism --envelope-file run1.envelope.json \
  --reference-envelope-file run2.envelope.json

# 3. If they match, the program is deterministic
# If they differ, filter to find the source of divergence
```

## Best Practices

- **Check determinism before debugging** — non-deterministic programs can't be reliably debugged or replayed.
- **Save a reference envelope** — a known-good run is the baseline for comparison.
- **Use `--error` to find drift fast** — filter to error/drift surfaces first.
- **Fix non-determinism at the source** — remove timestamps, randomness, and environment-dependent values.
- **Verify in CI** — add a determinism check to catch regressions.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Program is non-deterministic | Find and remove sources of randomness (timestamps, hashes, env vars) |
| Two runs diverge | Use `--reference-envelope-file` to find the exact divergence point |
| Can't identify the source | Filter by `--domain`, `--kind`, or `--lane` to narrow down |
| Determinism check fails in CI | Fix the non-deterministic source, then re-verify |

## Performance Considerations

- Determinism analysis compares hashes and sequences — it's fast and safe to run frequently.
- Comparing large envelopes takes more time; filter with `--domain`/`--kind` to speed it up.
- Save envelopes selectively to manage disk usage.

## Advanced Topics

- [Replay & Determinism Guide](replay-determinism.md) — replay analysis
- [Debugging Guide](debugging.md) — debugging deterministic executions
- [Trace Analysis Guide](trace-analysis.md) — comparing traces

## See Also

- Related CLI commands: `chorais determinism`, `chorais replay`, `chorais trace`
- Related guides: [Observability](observability.md), [Trace Analysis](trace-analysis.md), [Debugging](debugging.md)
- Reference: [Debugging Guide](../user/debugging.md)
- Examples: [Chorais CLI](../cli/chorais/index.md)
