# Debugging Chord Programs

A practical guide to debugging Chord programs and runtime issues using the deterministic debugger and related observability tools.

## Quick Start

```bash
# Start an interactive debugger session
chorais debug program.chord

# Run a single debugger command and exit (non-interactive)
chorais debug program.chord --cmd "step-to-error"

# Debug with JSON output
chorais debug program.chord --format json

# Replay a saved trace for alignment
chorais debug program.chord --replay-trace run.trace.json
```

## Concepts

Chorais debugging is built on **deterministic execution**. Every run produces an execution envelope — a complete, replayable record. The debugger (`chorais debug`) steps through that execution deterministically, so you can reproduce and inspect a failure exactly as it happened.

The debugger operates on an **assembly or chorus** (a `.chord` file, `.json` artifact, or raw Chord source). It supports:

- **Stepping** — move through execution stage by stage
- **Breakpoints** — pause at specific points
- **Snapshots** — inspect state at a moment in time
- **Replay** — align a debug session with a saved trace
- **Distributed** — debug across nodes in a mesh

Because execution is deterministic, the same input always produces the same trace — which is what makes debugging reproducible.

## Prerequisites

- The toolchain installed
- A Chord program (or a saved envelope/trace to replay)
- For replay: a trace saved with `chorais run --trace-output` or `chorais debug --trace-output`

## Step-by-Step Workflow

### 1. Start a debugger session

```bash
chorais debug program.chord
```

This opens an interactive session. Use the debugger's stepping commands to move through execution.

### 2. Run a single command non-interactively

```bash
chorais debug program.chord --cmd "step-to-error"
```

This runs one command and exits — useful for scripting and CI.

### 3. Choose an output format

```bash
# Table (default, human-readable)
chorais debug program.chord --format table

# JSON (machine-readable)
chorais debug program.chord --format json

# NDJSON (streaming)
chorais debug program.chord --format ndjson
```

### 4. Save a trace from the session

```bash
chorais debug program.chord --trace-output debug.trace.json
```

### 5. Replay a saved trace

```bash
chorais debug program.chord --replay-trace debug.trace.json
```

This aligns the debugger with a previously captured trace.

## Example: Debugging a Failure

```bash
# 1. Run the program and save an envelope
chorais run program.chord --envelope-out run.envelope.json

# 2. Debug to the error deterministically
chorais debug program.chord --cmd "step-to-error" --format json

# 3. Inspect the failing stage in the trace
chorais trace inspect --envelope-file run.envelope.json --error
```

## Best Practices

- **Save envelopes for production runs** — `chorais run --envelope-out` lets you replay and debug later.
- **Debug deterministically** — always debug against a saved envelope or trace, not a live run.
- **Use `--cmd` for automation** — non-interactive mode is ideal for CI and scripts.
- **Combine with trace** — use `chorais trace` to see the big picture, then `chorais debug` to zoom into a failing stage.
- **Check determinism first** — if a program is non-deterministic, debug results may not reproduce.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Debug session doesn't reproduce | Verify determinism with `chorais determinism` |
| Can't find the failing stage | Use `chorais trace timeline` to locate it, then debug that stage |
| Replay alignment fails | Ensure the trace was saved from the same program version |
| Interactive session hangs | Use `--cmd` for a single non-interactive command |

## Performance Considerations

- Debugging adds overhead; use it for investigation, not routine runs.
- `--format ndjson` is efficient for large sessions and streaming.
- Save traces selectively — they add I/O overhead.

## Advanced Topics

- [Trace Analysis Guide](trace-analysis.md) — interpreting traces
- [Determinism Guide](determinism.md) — making programs deterministic
- [Distributed Debugging Guide](distributed-debugging.md) — debugging meshes
- [Observability Guide](observability.md) — the full toolset

## See Also

- Related CLI commands: `chorais debug`, `chorais trace`, `chorais determinism`
- Related guides: [Observability](observability.md), [Trace Analysis](trace-analysis.md), [Determinism](determinism.md)
- Reference: [Runtime Debugger CLI Guide](../user/runtime-debugger-cli-guide.md), [Debugging Guide](../user/debugging.md)
- Examples: [Chorais CLI](../cli/chorais/index.md)
