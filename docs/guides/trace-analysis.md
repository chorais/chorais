# Trace Analysis

Understanding and analyzing execution traces — timelines, event streams, envelope inspection, and filtered views.

## Quick Start

```bash
# Render a timeline view
chorais trace timeline '{}' --envelope-file run.envelope.json

# Render an event stream view
chorais trace stream '{}' --envelope-file run.envelope.json

# Inspect the envelope structure
chorais trace inspect --envelope-file run.envelope.json

# Filter to errors only
chorais trace filter '{}' --envelope-file run.envelope.json --error
```

## Concepts

A **trace** is a deterministic record of execution — every stage, transition, event, and tool invocation in order. The Trace Viewer (`chorais trace`) renders this record in four views:

- **Timeline** — a chronological view of stages and transitions.
- **Stream** — a flat event stream, useful for spotting patterns and anomalies.
- **Inspect** — a structural view of the envelope itself.
- **Filter** — a filtered subset of events matching your criteria.

Traces are loaded from an **envelope** (saved with `chorais run --envelope-out`) or passed directly as JSON. Because traces are deterministic, the same program always produces the same trace — so you can compare runs and identify exactly where behavior diverges.

## Prerequisites

- The toolchain installed
- An execution envelope (save with `chorais run --envelope-out`)
- Understanding of the program's stages and transitions

## Step-by-Step Workflow

### 1. Save an envelope

```bash
chorais run program.chord --envelope-out run.envelope.json
```

### 2. Render the timeline

```bash
chorais trace timeline '{}' --envelope-file run.envelope.json
```

This shows the chronological order of stages and transitions.

### 3. Render the event stream

```bash
chorais trace stream '{}' --envelope-file run.envelope.json
```

This shows the flat sequence of events.

### 4. Inspect the envelope structure

```bash
chorais trace inspect --envelope-file run.envelope.json
```

This shows the envelope's internal structure — useful for understanding what data is available.

### 5. Filter the trace

```bash
# Filter to a specific stage
chorais trace filter '{}' --envelope-file run.envelope.json --stage-id stage_Start

# Filter to errors only
chorais trace filter '{}' --envelope-file run.envelope.json --error

# Filter by domain
chorais trace filter '{}' --envelope-file run.envelope.json --domain my_domain

# Filter by severity
chorais trace filter '{}' --envelope-file run.envelope.json --severity error
```

### 6. Choose an output format

```bash
# Table (default, human-readable)
chorais trace timeline '{}' --envelope-file run.envelope.json --format table

# JSON (machine-readable)
chorais trace timeline '{}' --envelope-file run.envelope.json --format json

# NDJSON (streaming)
chorais trace timeline '{}' --envelope-file run.envelope.json --format ndjson
```

## Example: Finding a Failing Stage

```bash
# 1. Save the envelope
chorais run program.chord --envelope-out run.envelope.json

# 2. View the timeline to see the order
chorais trace timeline '{}' --envelope-file run.envelope.json

# 3. Filter to errors to find the failure
chorais trace filter '{}' --envelope-file run.envelope.json --error

# 4. Inspect the failing stage in detail
chorais trace inspect --envelope-file run.envelope.json --stage-id stage_End
```

## Best Practices

- **Save envelopes for every production run** — you can't analyze a trace you didn't capture.
- **Use `--error` to find failures fast** — filter to error surfaces first, then zoom in.
- **Use `--stage-id` to focus** — narrow to a specific stage when you know where the problem is.
- **Compare runs** — use `--reference-envelope-file` to diff two executions and find divergence.
- **Use JSON output for automation** — pipe to `jq` or other tools for further analysis.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Empty trace | Ensure the envelope was saved with `--envelope-out` |
| Can't find the failure | Filter with `--error` to surface error events |
| Trace too large | Use `--stage-id`, `--domain`, or `--severity` to narrow |
| Two runs differ | Use `--reference-envelope-file` to diff and find divergence |

## Performance Considerations

- `--format ndjson` is efficient for large traces and streaming.
- Filtering (`--stage-id`, `--domain`, `--severity`) reduces output and speeds analysis.
- Envelope files can be large; save them selectively.

## Advanced Topics

- [Debugging Guide](debugging.md) — stepping through execution
- [Determinism Guide](determinism.md) — comparing runs for divergence
- [Observability Guide](observability.md) — the full toolset

## See Also

- Related CLI commands: `chorais trace timeline`, `chorais trace stream`, `chorais trace inspect`, `chorais trace filter`
- Related guides: [Observability](observability.md), [Debugging](debugging.md), [Determinism](determinism.md)
- Reference: [Debugging Guide](../user/debugging.md)
- Examples: [Chorais CLI](../cli/chorais/index.md)
