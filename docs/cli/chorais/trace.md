# chorais trace

Trace Viewer v1 with deterministic timeline, stream, inspect, and filter views for execution analysis.

## Synopsis

```bash
chorais trace <subcommand> [<envelope>] [--envelope-file <FILE>] [--reference-envelope <JSON>] [--reference-envelope-file <FILE>] [FILTER OPTIONS] [OUTPUT OPTIONS]
```

## Description

`chorais trace` provides the Trace Viewer v1 for analyzing execution traces with deterministic views. It supports multiple visualization modes and powerful filtering to help understand execution flow.

Key features:
- Timeline view — Chronological execution flow
- Stream view — Event stream with filtering
- Inspect view — Detailed envelope inspection
- Filter view — Deterministic filtered results
- Reference comparison for deterministic analysis
- Multiple output formats (JSON, table, NDJSON)

## Subcommands

### trace timeline

Render deterministic trace timeline view showing chronological execution flow.

```bash
chorais trace timeline [<envelope>] [--envelope-file <FILE>] [FILTERS] [--format {json|table|ndjson}]
```

**Example:**
```bash
chorais trace timeline --envelope-file /tmp/execution.json --format table
```

**Output:**
```
Execution Timeline
==================

T+0ms    | evaluator  | SCENA_INIT
T+5ms    | evaluator  | STATE_ENTER (state: initial)
T+12ms   | runtime    | INVOKE (handler: process_input)
T+18ms   | runtime    | STATE_EXIT (state: initial)
T+20ms   | runtime    | STATE_ENTER (state: processing)
T+145ms  | evaluator  | SCENA_COMPLETE
T+146ms  | runtime    | STATE_EXIT (state: processing)
T+148ms  | runtime    | STATE_ENTER (state: done)
```

---

### trace stream

Render deterministic trace event stream view.

```bash
chorais trace stream [<envelope>] [--envelope-file <FILE>] [FILTERS] [--format {json|table|ndjson}]
```

**Example:**
```bash
chorais trace stream --envelope-file /tmp/execution.json --domain handler --format table
```

**Output:**
```
Event Stream
============

[EVALUATOR] scena_init @ 0ms
  message: "Scena initialization"
  
[RUNTIME] invoke @ 12ms
  handler: "process_input"
  args: {"input": "value"}
  result: {"output": "processed"}
  
[EVALUATOR] scena_complete @ 145ms
  message: "Scena completed successfully"
```

---

### trace inspect

Render deterministic trace envelope inspection.

```bash
chorais trace inspect [<envelope>] [--envelope-file <FILE>] [--format {json|table|ndjson}]
```

**Example:**
```bash
chorais trace inspect --envelope-file /tmp/execution.json --format json
```

---

### trace filter

Render deterministic filtered view with complex filtering.

```bash
chorais trace filter [<envelope>] [--envelope-file <FILE>] [FILTERS] [--format {json|table|ndjson}]
```

**Example:**
```bash
chorais trace filter --envelope-file /tmp/execution.json \
  --domain runtime \
  --severity error \
  --format table
```

---

## Filter Options (all subcommands)

All filter options are repeatable and support multiple values:

### Event Filtering

- `--domain <DOMAIN>` — Filter by domain (evaluator, runtime, distributed, etc.) *(repeatable)*
- `--kind <KIND>` — Filter by event kind (state_enter, invoke, etc.) *(repeatable)*
- `--stage-id <ID>` — Filter by stage ID *(repeatable)*
- `--source-identity <ID>` — Filter by source identity *(repeatable)*

### Severity Filtering

- `--severity {debug|info|warning|error}` — Filter by severity *(repeatable)*
- `--error` — Shortcut for `--severity error`

### Metadata Filtering

- `--lane <LANE>` — Filter by lane marker *(repeatable)*
- `--metadata-path <PATH>` — Filter by metadata path (dot notation)
- `--metadata-value <VALUE>` — Filter by metadata value for `--metadata-path`

## Output Options

- `--format {json|table|ndjson}` — Output format (default: json)
- `--reference-envelope <JSON>` — Reference envelope for deterministic diffing
- `--reference-envelope-file <FILE>` — Load reference envelope from file

## Examples

### Basic timeline view

```bash
chorais trace timeline --envelope-file /tmp/execution.json
```

### Event stream with filtering by domain

```bash
chorais trace stream --envelope-file /tmp/execution.json --domain runtime
```

### Multiple domain filters

```bash
chorais trace stream --envelope-file /tmp/execution.json \
  --domain runtime \
  --domain evaluator
```

### Filter errors only

```bash
chorais trace filter --envelope-file /tmp/execution.json --error --format table
```

### Complex filtering with metadata

```bash
chorais trace filter --envelope-file /tmp/execution.json \
  --domain handler \
  --severity warning \
  --metadata-path "handler.name" \
  --metadata-value "process_input"
```

### Compare two executions for determinism

```bash
chorais run program.chord --envelope-out /tmp/exec1.json
# ... make code changes ...
chorais run program.chord --envelope-out /tmp/exec2.json

# Compare for differences
chorais trace timeline \
  --envelope-file /tmp/exec1.json \
  --reference-envelope-file /tmp/exec2.json \
  --format json
```

### NDJSON streaming output

```bash
chorais trace stream --envelope-file /tmp/execution.json --format ndjson | \
  jq 'select(.severity == "error")'
```

### Inspect envelope structure

```bash
chorais trace inspect --envelope-file /tmp/execution.json --format json | jq '.metadata'
```

## Output Format

### Table Format

```
Timeline View
=============

T+0ms     | EVALUATOR | scena_init
          | Message: "Scena initialization"
          
T+12ms    | RUNTIME   | invoke
          | Handler: "process_input"
          | Args: {"input": "value"}
          | Result: {"output": "processed"}
```

### JSON Format

```json
{
  "view": "timeline",
  "events": [
    {
      "timestamp_ms": 0,
      "domain": "evaluator",
      "kind": "scena_init",
      "message": "Scena initialization"
    },
    {
      "timestamp_ms": 12,
      "domain": "runtime",
      "kind": "invoke",
      "handler": "process_input",
      "args": {"input": "value"},
      "result": {"output": "processed"}
    }
  ]
}
```

### NDJSON Format

Each event as separate JSON line:
```
{"timestamp_ms":0,"domain":"evaluator","kind":"scena_init"}
{"timestamp_ms":12,"domain":"runtime","kind":"invoke","handler":"process_input"}
```

## Environment Variables

- `CHORAIS_OUTPUT_FORMAT` — Default output format
- `NO_COLOR` — Disable ANSI colors

## Error Codes

- `0` — Success
- `1` — Envelope parsing error
- `2` — Invalid filter specification
- `3` — File not found
- `4` — Format error

## Related Commands

- [`chorais profile`](./profile.md) — Performance profiling
- [`chorais determinism`](./determinism.md) — Determinism analysis
- [`chorais debug`](./debug.md) — Interactive debugging
- [`chorais run`](./run.md) — Execute program

## See Also

- [Debugging Guide](../../user/debugging.md)
- [Trace Analysis](../../guides/trace-analysis.md)
- [Observability Overview](../../guides/observability.md)
