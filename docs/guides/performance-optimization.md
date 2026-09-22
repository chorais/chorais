# Performance Optimization

Optimizing Chord programs by profiling execution and visualizing artifacts to find and remove bottlenecks.

## Quick Start

```bash
# Profile an execution envelope saved from a run
chorais profile --envelope-file execution.json

# Visualize the IR of an exported artifact as a Mermaid diagram
chord visualise ir.json --type ir --output ir.mmd
```

## Concepts

**Performance optimization** in Chorais is a two-step loop: **measure** with the profiler, then **understand** with visualization.

- **Profiling** — analyzing execution performance and resource usage. The profiler (`chorais profile`) reports function timings, memory usage, and CPU metrics from an execution envelope.
- **Envelope** — the deterministic JSON payload produced by a run. The profiler consumes an envelope, either passed inline as a JSON string or loaded from disk with `--envelope-file`.
- **Reference envelope** — an optional second envelope used for deterministic diffing, so you can compare two runs.
- **Visualization** — generating Mermaid diagrams from Chord artifacts (scena, IR, or runtime) to see structure and spot inefficiencies.
- **Artifact type** — the kind of artifact being visualized: `scena`, `ir`, `runtime`, or `auto` (auto-detected).

The profiler and visualizer are deterministic: given the same envelope, they produce the same output, which makes them safe to use in CI and for before/after comparisons.

## Prerequisites

- The toolchain installed
- An execution envelope to profile (from `chorais run --envelope-out` or `--trace-output`)
- A JSON artifact to visualize (exported IR/scena from a previous run)
- Familiarity with the [Profiling Guide](profiling.md)

## Step-by-Step Workflow

### 1. Capture an execution envelope

```bash
chorais run program.chord --envelope-out execution.json
```

The profiler needs an envelope. Save one during a run so you can profile it later.

### 2. Profile the execution

```bash
chorais profile --envelope-file execution.json
```

Reports function timings, memory usage, and CPU metrics. Use `--format table` for a readable view or `--format ndjson` for streaming/scripting.

### 3. Filter the profile

```bash
# Focus on a specific domain
chorais profile --envelope-file execution.json --domain my_domain

# Focus on a specific kind of event
chorais profile --envelope-file execution.json --kind function_call

# Limit to error/drift surfaces
chorais profile --envelope-file execution.json --error
```

The profiler supports repeatable filters: `--domain`, `--kind`, `--name`, `--lane`, and `--mismatch-domain`.

### 4. Compare against a reference

```bash
chorais profile --envelope-file execution.json --reference-envelope-file baseline.json
```

Pass a reference envelope to diff two runs deterministically — useful for measuring the impact of a change.

### 5. Export an artifact for visualization

```bash
chorais run program.chord --envelope-out execution.json
```

To visualize a `.chord` file, first export its IR/scena to JSON, then visualize the JSON. The visualizer does not parse `.chord` source directly.

### 6. Visualize the artifact

```bash
chord visualise ir.json --type ir --output ir.mmd
```

Generates a Mermaid diagram. Use `--type {scena|ir|runtime|auto}` to select the artifact type (default `auto`), and `--output` to write to a file instead of stdout.

## Example: Profile-and-Visualize Loop

```bash
# 1. Run and capture an envelope
chorais run program.chord --envelope-out execution.json

# 2. Profile the run
chorais profile --envelope-file execution.json --format table

# 3. Export the IR to JSON for visualization
chorais run program.chord --envelope-out execution.json

# 4. Visualize the IR
chord visualise execution.json --type ir --output ir.mmd
```

## Best Practices

- **Profile before optimizing** — measure first, then change. Never guess where the bottleneck is.
- **Save envelopes from runs** — use `--envelope-out` so you can profile and replay later.
- **Use a reference envelope** — diff against a baseline to prove a change helped.
- **Visualize the IR** — a Mermaid diagram of the IR often reveals redundant transitions or dead paths.
- **Filter before reading** — large profiles are noisy; use `--domain`/`--kind` to focus.
- **Keep artifacts deterministic** — deterministic output makes before/after comparisons trustworthy.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Profiler shows no data | Ensure you passed a valid envelope via `--envelope-file` or inline JSON |
| Can't visualize a `.chord` file | Export its IR/scena to JSON first, then run `chord visualise` on the JSON |
| Wrong diagram generated | Specify `--type {scena|ir|runtime}` instead of relying on `auto` |
| Profile too noisy | Add `--domain`/`--kind`/`--name` filters |
| Comparing two runs | Pass `--reference-envelope-file` to diff deterministically |

## Performance Considerations

- Profiling reads the whole envelope into memory — keep envelopes small or filter early.
- `--format table` is human-friendly but slower on large outputs; use `--format json`/`ndjson` for automation.
- Visualization is deterministic and cheap; run it in CI to catch structural regressions.
- Filtering (`--domain`, `--kind`) reduces work and output — apply filters before analysis.

## Advanced Topics

- [Profiling Guide](profiling.md) — CPU, memory, and I/O profiling in depth
- [Mermaid Visualization Guide](mermaid-visualization.md) — generating diagrams
- [Performance Testing Guide](performance-testing.md) — load and performance testing

## See Also

- Related CLI commands: `chorais profile`, `chorais run --envelope-out`, `chord visualise`
- Related guides: [Profiling](profiling.md), [Mermaid Visualization](mermaid-visualization.md), [Performance Testing](performance-testing.md)
- Reference: [Chorais CLI](../cli/chorais/index.md), [Chord CLI](../cli/chord/index.md)
- Examples: [Profile Commands](../cli/chorais/profile.md), [Visualise Commands](../cli/chord/visualise/index.md)
