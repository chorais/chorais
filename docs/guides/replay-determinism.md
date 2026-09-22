# Replay & Determinism

Replaying recorded executions and verifying that Chord programs produce identical results across runs, using `chorais replay` and `chorais determinism`.

## Quick Start

```bash
# Run a program twice, saving each execution envelope
chorais run program.chord --envelope-out /tmp/run1.json
chorais run program.chord --envelope-out /tmp/run2.json

# Check determinism between the two runs
chorais determinism \
  --envelope-file /tmp/run1.json \
  --reference-envelope-file /tmp/run2.json \
  --format table

# Replay the first run and compare against the second
chorais replay \
  --envelope-file /tmp/run1.json \
  --reference-envelope-file /tmp/run2.json
```

## Concepts

**Replay** is the process of re-analyzing a recorded execution from its envelope, and comparing it against a reference to detect divergence. **Determinism** is the property that a program produces identical output given identical input — no dependence on timestamps, random seeds, or external state.

Chorais provides two analyzers for this:

- **`chorais replay`** — the **Replay Inspector v1**. Replays a recorded execution, compares it against a reference envelope, and reports alignment, divergence points, and root causes.
- **`chorais determinism`** — the **Determinism Visualiser v1**. Compares trace hashes and event sequences across runs to detect non-deterministic behavior and identify sources of divergence.

Both commands read an **execution envelope** — the deterministic JSON payload produced by a run. You can pass the envelope directly as a JSON string, or load it from disk with `--envelope-file`. A **reference envelope** (via `--reference-envelope` or `--reference-envelope-file`) provides the baseline to compare against.

Both analyzers support the same **filtering** options as the other observability tools (`--domain`, `--kind`, `--name`, `--lane`, `--mismatch-domain`, `--error`) and the same output formats (`--format {json|table|ndjson}`).

## Prerequisites

- The toolchain installed
- At least one execution envelope (two, if you want to compare runs)
- Understanding of the Chord language (see [Getting Started](getting-started.md))
- Familiarity with execution envelopes and traces (see [Trace Analysis](trace-analysis.md))

## Step-by-Step Workflow

### 1. Produce execution envelopes

```bash
chorais run program.chord --envelope-out /tmp/run1.json
chorais run program.chord --envelope-out /tmp/run2.json
```

Run the program multiple times, saving each envelope. For a determinism check, run it at least twice.

### 2. Verify determinism

```bash
chorais determinism \
  --envelope-file /tmp/run1.json \
  --reference-envelope-file /tmp/run2.json \
  --format table
```

The table output shows the semantic, ordering, metadata, and transition digests, and whether they match:

```
Determinism Analysis
====================

Semantic Digest:    abc123... ✓ Match
Ordering Digest:    def456... ✓ Match
Metadata Digest:    ghi789... ✗ Different
Transition Vector:  jkl012... ✓ Match

Overall Determinism: ✗ NOT DETERMINISTIC

Differences Found:
  • Metadata digest differs (expected: ghi789, got: xyz234)
  • Possible causes: timestamps, random seeds, external state

Recommendations:
  • Check for timestamp-based outputs
  • Verify random number generation
  • Check external system dependencies
```

### 3. Replay and compare

```bash
chorais replay \
  --envelope-file /tmp/run1.json \
  --reference-envelope-file /tmp/run2.json
```

This replays the recorded execution and reports alignment and any divergence points.

### 4. Focus on divergence

```bash
chorais replay \
  --envelope-file /tmp/run1.json \
  --reference-envelope-file /tmp/run2.json \
  --error \
  --format table
```

The `--error` flag limits output to error/drift surfaces, which is useful when hunting for the source of divergence.

### 5. Filter the analysis

```bash
# Only analyze a specific domain
chorais determinism \
  --envelope-file /tmp/run1.json \
  --reference-envelope-file /tmp/run2.json \
  --domain my_domain

# Only analyze a specific kind
chorais replay \
  --envelope-file /tmp/run1.json \
  --reference-envelope-file /tmp/run2.json \
  --kind transform
```

## Example: Verifying a Program Is Deterministic

```bash
# 1. Run the program twice
chorais run program.chord --envelope-out /tmp/run1.json
chorais run program.chord --envelope-out /tmp/run2.json

# 2. Check determinism
chorais determinism \
  --envelope-file /tmp/run1.json \
  --reference-envelope-file /tmp/run2.json \
  --format table
```

If the output shows `Overall Determinism: ✓ DETERMINISTIC`, the program is reproducible. If not, use `chorais replay --error` to locate the divergence.

## Best Practices

- **Run programs multiple times** — a single run can't prove determinism; compare at least two runs.
- **Save envelopes with `--envelope-out`** — this lets you replay and verify without re-running.
- **Keep a baseline envelope** — store a known-good envelope as your reference for regression checks.
- **Use `--format table` for exploration** — it is the most readable for interactive work.
- **Use `--format json` for automation** — pipe to `jq` for CI/CD integration.
- **Check `--error` surfaces first** — when debugging non-determinism, focus on error/drift surfaces.
- **Add determinism checks to CI** — run `chorais determinism` on every build to catch regressions early.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| "Failed to load envelope" | Verify the envelope file exists and is valid JSON |
| Both runs differ | Use `chorais replay --error` to find the divergence point |
| Metadata digest differs | Look for timestamps, random seeds, or external state in the output |
| Ordering digest differs | Check for non-deterministic ordering (e.g. iteration over unordered collections) |
| Invalid envelope error | Pass a valid envelope JSON string or use `--envelope-file` |

## Performance Considerations

- Determinism and replay analysis are deterministic and fast on small envelopes.
- Comparing two large envelopes takes proportionally longer; use filters to narrow the analysis.
- Prefer `--format json` or `--format ndjson` for batch processing.
- Reuse saved envelopes instead of re-running the program repeatedly.

## Advanced Topics

- [Data Lineage Guide](data-lineage.md) — tracking data flow through programs
- [Trace Analysis Guide](trace-analysis.md) — understanding execution traces
- [Testing Guide](testing.md) — using determinism in your test suite
- [Observability Guide](observability.md) — the full set of observability tools

## See Also

- Related CLI commands: `chorais replay`, `chorais determinism`, `chorais run`
- Related guides: [Data Lineage](data-lineage.md), [Trace Analysis](trace-analysis.md), [Testing](testing.md)
- Reference: [chorais replay](../cli/chorais/replay.md), [chorais determinism](../cli/chorais/determinism.md)
- Examples: [Chorais CLI](../cli/chorais/index.md)
