# chorais run

Execute a Chord file through the runtime and print canonical JSON output.

## Synopsis

```bash
chorais run <file> [--encoding <ENCODING>] [--envelope-out <FILE>] [--trace-output <FILE>] [OPTIONS]
```

## Description

`chorais run` executes a Chord source file through the Chorais runtime pipeline, producing canonical JSON output. This complements `chord run` by using the Chorais distributed runtime with full observability support.

Key features:
- Reads and executes `.chord` source files
- Produces deterministic JSON output
- Saves execution envelopes for debugging/replay
- Full execution tracing capability
- Workspace-aware execution

## Arguments

- `<file>` — Path to the `.chord` source file (required)

## Options

### Input/Output

- `--encoding <ENCODING>` — File encoding for reading source (default: `utf-8`)
- `--envelope-out <FILE>` — Save execution envelope JSON to file (for debugging/replay)
- `--trace-output <FILE>` — Save execution trace as deterministic JSON

### Output Formatting

- `--output-format {text|json|yaml}` — Output format
- `--no-color` — Disable ANSI color output

### Versioning

- `--envelope-version {1,2}` — NatosEnvelope version (default: 1)
- `--namespace <STR>` — Abyss namespace for versioned storage

## Examples

### Basic execution

```bash
chorais run program.chord
```

Output: Canonical JSON representation of program execution

### Save execution envelope for debugging

```bash
chorais run program.chord --envelope-out /tmp/execution.json
```

Saves full execution envelope including:
- Input/output values
- Execution trace
- Metadata
- Performance metrics

### Save trace for replay analysis

```bash
chorais run program.chord --trace-output /tmp/trace.json
```

Saves deterministic trace that can be used with `chorais trace` or `chorais debug`.

### Execute with envelope versioning

```bash
chorais run program.chord --envelope-version 2 --namespace team/project/execution
```

Uses NatosEnvelope v2 with namespace for better organization.

### Verbose execution with custom encoding

```bash
chorais run program.chord --encoding iso-8859-1 --output-format json --no-color
```

### Save both envelope and trace

```bash
chorais run program.chord --envelope-out /tmp/env.json --trace-output /tmp/trace.json
```

Can then analyze with:
```bash
chorais debug program.chord --replay-trace /tmp/trace.json
chorais trace timeline --envelope-file /tmp/env.json
```

## Output Format

### Default (JSON)

```json
{
  "status": "success",
  "scena": "DefaultScena",
  "output": {
    "result": "value",
    "state": "final"
  },
  "metadata": {
    "execution_id": "exec_abc123",
    "duration_ms": 145,
    "deterministic": true
  }
}
```

### Text Format

```
Execution Result
================

Status: Success
Scena: DefaultScena
Duration: 145ms

Output:
  result: value
  state: final
```

### YAML Format

```yaml
status: success
scena: DefaultScena
output:
  result: value
  state: final
metadata:
  execution_id: exec_abc123
  duration_ms: 145
  deterministic: true
```

## Execution Envelope

When using `--envelope-out`, saved envelope includes:

```json
{
  "execution_id": "exec_abc123",
  "status": "success",
  "scena_evaluator": {...},
  "evaluator_runtime": {...},
  "trace": [...],
  "metadata": {...},
  "performance": {
    "duration_ms": 145,
    "peak_memory_mb": 42
  }
}
```

## Environment Variables

- `CHORAIS_OUTPUT_FORMAT` — Default output format
- `NO_COLOR` — Disable ANSI colors
- `CHORAIS_STD_DIR` — Standard library directory
- `CHORD_TIMEOUT` — Default timeout in seconds

## Error Codes

- `0` — Success
- `1` — Syntax error
- `2` — Runtime error
- `3` — Validation error
- `4` — Timeout
- `5` — File not found

## Related Commands

- [`chord run`](../chord/run/index.md) — Execute via language pipeline
- [`chorais debug`](./debug.md) — Debug with interactive replay
- [`chorais trace`](./trace.md) — Analyze execution trace
- [`chorais exec-scena`](./index.md#exec-scena) — Execute scena directly

## See Also

- [User Guide: Runtime Execution](../../user/sutarti/03-execution-commands.md)
- [Debugging Guide](../../user/debugging.md)
- [Envelope Format](../../runtime/envelopes.md)
