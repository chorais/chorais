# Observability Guide

An overview of Chorais observability tools — traces, debugging, profiling, determinism, and lineage — and how to choose the right one for your task.

## Quick Start

```bash
# Trace execution with a timeline view
chorais trace program.chord

# Debug a failing program deterministically
chorais debug program.chord

# Profile execution for performance
chorais profile program.chord

# Check determinism
chorais determinism program.chord

# Analyze data flow
chorais lineage program.chord
```

## Concepts

Chorais observability is built around **deterministic execution**. Every run produces an **execution envelope** — a complete, replayable record of what happened. From that envelope, the observability tools derive different views:

- **Trace** — a timeline of stages, transitions, and tool invocations.
- **Debug** — an interactive, deterministic session that steps through execution.
- **Profile** — performance metrics (CPU, memory, I/O) per stage.
- **Determinism** — verifies that repeated runs produce identical results.
- **Lineage** — tracks how data flows through stages and where each value came from.

The tools share a common foundation: they all read the same execution envelope, so they're consistent with each other. This is what makes Chorais observability *reproducible* — you can debug a production failure exactly as it happened.

## Prerequisites

- The toolchain installed
- A Chord program to analyze
- For replay/debug: an execution envelope (save with `chorais run --envelope-out`)

## Step-by-Step Workflow

### 1. Trace execution

```bash
chorais trace program.chord
```

This shows a deterministic timeline of the execution — stages, transitions, and their order.

### 2. Debug a failure

```bash
chorais debug program.chord
```

The deterministic debugger steps through execution. Use it to find where a program diverges from expected behavior.

### 3. Profile performance

```bash
chorais profile program.chord
```

This reports per-stage performance metrics, helping you find bottlenecks.

### 4. Verify determinism

```bash
chorais determinism program.chord
```

This runs the program multiple times and checks that output is identical. Non-deterministic output is flagged.

### 5. Analyze data flow

```bash
chorais lineage program.chord
```

This shows how data flows through stages — where each value originated and how it was transformed.

### 6. Replay a saved envelope

```bash
# Save an envelope during a run
chorais run program.chord --envelope-out run.envelope.json

# Later, replay and inspect it
chorais replay run.envelope.json
```

## Example: Trace Output

```bash
$ chorais trace program.chord
Timeline:
  stage_Start        [1]  →  stage_End
  stage_End          [2]  (terminated: normal_no_transitions)
```

## Best Practices

- **Save envelopes for production runs** — `chorais run --envelope-out` lets you replay and debug later.
- **Use the right tool for the job** — trace for order, debug for failures, profile for performance, lineage for data flow.
- **Check determinism before debugging** — if a program is non-deterministic, debug results may not reproduce.
- **Combine tools** — trace to find the failing stage, then debug that stage in detail.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Trace shows unexpected order | Check transition definitions in the Chord file |
| Debug doesn't reproduce | Verify determinism first; non-deterministic programs can't be reliably debugged |
| Profile shows a slow stage | Inspect that stage's tool invocations and memory operations |
| Lineage is empty | Ensure the program has data flow between stages |

## Performance Considerations

- Observability tools add overhead. Save envelopes selectively, not for every run.
- `chorais profile` is the most expensive tool; use it only when investigating performance.
- Trace and lineage are lightweight and safe to run frequently.

## Advanced Topics

- [Debugging Guide](debugging.md) — detailed debugging workflows
- [Trace Analysis Guide](trace-analysis.md) — interpreting traces
- [Determinism Guide](determinism.md) — making programs deterministic
- [Profiling Guide](profiling.md) — performance optimization
- [Data Lineage Guide](data-lineage.md) — data flow analysis

## See Also

- Related CLI commands: `chorais trace`, `chorais debug`, `chorais profile`, `chorais determinism`, `chorais lineage`, `chorais replay`
- Related guides: [Getting Started](getting-started.md), [Debugging](debugging.md), [Trace Analysis](trace-analysis.md)
- Reference: [Chorais CLI](../cli/chorais/index.md)
- Examples: [Runtime Debugger Guide](../user/runtime-debugger-cli-guide.md)
