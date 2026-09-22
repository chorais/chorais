# chorais debug

Interactive debugging with deterministic replay and step-by-step execution.

## Synopsis

```bash
chorais debug <file> [--format {table|json|ndjson}] [--cmd <COMMAND>] [--replay-trace <FILE>] [--trace-output <FILE>] [OPTIONS]
```

## Description

`chorais debug` runs the deterministic Runtime Debugger v1 CLI session. It provides interactive stepping, breakpoints, snapshots, replay analysis, and distributed execution inspection.

Key features:
- Interactive step-by-step execution
- Breakpoint management
- Snapshot capture/restore
- Replay alignment for determinism verification
- Distributed execution inspection
- Multiple output formats
- Non-interactive command mode

## Arguments

- `<file>` — Path to `.chord/.json` artifacts or raw chord source (required)

## Options

### Output Options

- `--format {table|json|ndjson}` — Debugger output format (default: table)
- `--no-color` — Disable ANSI colors

### Session Options

- `--cmd <COMMAND>` — Run one debugger command and exit (non-interactive mode)
- `--replay-trace <FILE>` — Path to replay trace JSON for alignment surfaces
- `--trace-output <FILE>` — Save execution trace as JSON

### Versioning

- `--envelope-version {1,2}` — NatosEnvelope version
- `--namespace <STR>` — Abyss namespace

## Interactive Commands

### Stepping

- `step` — Execute one step
- `step-in` — Step into function/call
- `step-out` — Step out of current function
- `step-over` — Step over function call
- `step-to-evaluator` — Jump to evaluator stage
- `step-to-runtime` — Jump to runtime stage
- `step-to-distributed` — Jump to distributed execution
- `step-to-error` — Jump to error event

### Breakpoints

- `break list` — Show all breakpoints
- `break add <location>` — Add breakpoint at location
- `break remove <id>` — Remove breakpoint by ID
- `break clear` — Remove all breakpoints

### State Management

- `snapshot list` — Show all snapshots
- `snapshot capture [<name>]` — Capture current state
- `snapshot show <id>` — Display snapshot
- `snapshot restore <id>` — Restore to snapshot

### Execution Inspection

- `replay align <trace.json>` — Align with replay trace
- `replay compare` — Compare against reference
- `determinism show` — Show determinism surfaces
- `distributed lanes` — Show distributed lanes
- `distributed events` — Show distributed events
- `inspect envelope` — Inspect execution envelope
- `inspect metadata` — Inspect metadata

### General

- `help` — Show available commands
- `exit` / `quit` — Exit debugger
- `continue` — Continue execution
- `back` — Go to previous state

## Examples

### Interactive debugging session

```bash
chorais debug program.chord
```

Enters interactive mode:
```
Chorais Debugger v1
===================

File: program.chord
Status: Ready

Commands: step, step-in, step-out, step-over, break, snapshot, replay, distributed, inspect, help

chorais-debug> step
Executed 1 step.

Current State:
  Frame: main
  Line: 10
  State: active

chorais-debug> step-to-error
Jumped to error event.
```

### Run single debug command (non-interactive)

```bash
chorais debug program.chord --cmd "step-to-error" --format json
```

Output:
```json
{
  "command": "step-to-error",
  "status": "success",
  "execution_state": {
    "line": 25,
    "frame": "error_handler",
    "error": "RuntimeError: Invalid state"
  }
}
```

### Debug with output table format

```bash
chorais debug program.chord --format table
```

### Set breakpoint and analyze

```bash
chorais debug program.chord --cmd "break add line 15"
chorais debug program.chord --cmd "continue; inspect envelope"
```

### Capture and restore snapshots

```bash
# In interactive session
chorais-debug> snapshot capture before_transition
Snapshot captured: snap_123

chorais-debug> step
...

chorais-debug> snapshot restore snap_123
Restored to snapshot snap_123
```

### Replay trace alignment for determinism

```bash
chorais run program.chord --trace-output /tmp/trace1.json
# ... make changes ...
chorais run program.chord --trace-output /tmp/trace2.json

# Check for divergence
chorais debug program.chord --replay-trace /tmp/trace1.json --cmd "replay align /tmp/trace2.json" --format json
```

### Full distributed execution inspection

```bash
chorais debug distributed_program.chord
```

Then in debugger:
```
chorais-debug> distributed lanes
Lane: handler-a
  Events: 12
  Duration: 145ms

Lane: handler-b
  Events: 8
  Duration: 92ms

chorais-debug> step-to-distributed
Jumped to distributed execution.

chorais-debug> inspect envelope
{
  "distributed": {
    "lanes": {...},
    "messages": {...},
    "coordination": {...}
  }
}
```

### Debug with NDJSON output (for streaming)

```bash
chorais debug program.chord --format ndjson --cmd "step; inspect metadata"
```

Output:
```
{"type":"step_result","state":{"line":5}}
{"type":"metadata","data":{"execution_id":"exec_123"}}
```

### Detailed determinism analysis

```bash
chorais debug program.chord --cmd "determinism show" --format json
```

Output:
```json
{
  "determinism": {
    "semantic_digest": "abc123...",
    "ordering_digest": "def456...",
    "metadata_digest": "ghi789...",
    "transition_vector_digest": "jkl012...",
    "all_present": true
  }
}
```

### Debug with envelope and trace saving

```bash
chorais debug program.chord --trace-output /tmp/debug.json --format json
```

## Output Format

### Table Format (default)

```
Chorais Debugger v1
===================

Current Execution State
  Frame: main
  Function: process
  Line: 15
  Column: 8
  State: active

Variables:
  x = 42
  y = "hello"
  result = undefined

Breakpoints: 0
Snapshots: 0

Next> (enter command or press Enter to step)
```

### JSON Format

```json
{
  "status": "success",
  "execution_state": {
    "frame": "main",
    "function": "process",
    "line": 15,
    "column": 8,
    "state": "active"
  },
  "variables": {
    "x": 42,
    "y": "hello",
    "result": null
  },
  "metadata": {
    "execution_id": "exec_abc123",
    "step_count": 5
  }
}
```

### NDJSON Format

Each command result on its own line:
```
{"type":"state","data":{...}}
{"type":"breakpoint","data":{...}}
{"type":"snapshot","data":{...}}
```

## Environment Variables

- `CHORAIS_DEBUG_FORMAT` — Default debug output format
- `NO_COLOR` — Disable ANSI colors
- `EDITOR` — Editor for editing breakpoint conditions

## Error Codes

- `0` — Success / session completed
- `1` — Debugger error
- `2` — Invalid command
- `3` — File not found
- `4` — Breakpoint error
- `5` — Snapshot error

## Related Commands

- [`chorais run`](./run.md) — Execute without debugging
- [`chorais trace`](./trace.md) — Analyze trace timeline
- [`chorais replay`](./replay.md) — Replay analysis
- [`chorais determinism`](./determinism.md) — Determinism analysis

## See Also

- [Debugging Guide](../../user/debugging.md)
- [Replay and Determinism](../../guides/replay-determinism.md)
- [Distributed Debugging](../../guides/distributed-debugging.md)
