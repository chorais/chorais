# chorais distributed

Distributed Execution Visualiser v1 for analyzing multi-node coordination and message passing.

## Synopsis

```bash
chorais distributed <envelope> [--envelope-file <FILE>] [--reference-envelope <JSON>] [--reference-envelope-file <FILE>] [FILTER OPTIONS] [--format {json|table|ndjson}]
```

## Description

`chorais distributed` analyzes execution across distributed mesh nodes:
- Node coordination and handshakes
- Message passing and latency
- State synchronization
- Lane-specific event streams
- Deterministic cross-node comparison

## Arguments

- `<envelope>` — Envelope payload as JSON string (default: use `--envelope-file`)

## Options

### Input Options

- `--envelope-file <FILE>` — Load envelope from file
- `--reference-envelope <JSON>` — Reference envelope for comparison
- `--reference-envelope-file <FILE>` — Load reference envelope from file

### Filter Options (repeatable)

- `--domain <DOMAIN>` — Filter by domain
- `--kind <KIND>` — Filter by event kind
- `--stage-id <ID>` — Filter by stage
- `--source-identity <ID>` — Filter by source
- `--severity {debug|info|warning|error}` — Filter by severity
- `--lane <LANE>` — Filter by lane
- `--metadata-path <PATH>` — Filter by metadata path
- `--metadata-value <VALUE>` — Filter by metadata value
- `--error` — Show only error conditions

### Output Options

- `--format {json|table|ndjson}` — Output format (default: json)

## Examples

### Basic distributed analysis

```bash
chorais distributed --envelope-file /tmp/distributed-exec.json
```

### By lane

```bash
chorais distributed --envelope-file /tmp/distributed-exec.json --lane "handler-a" --format table
```

### Show only errors

```bash
chorais distributed --envelope-file /tmp/distributed-exec.json --error --format table
```

### Compare two distributed executions

```bash
chorais distributed \
  --envelope-file /tmp/exec1.json \
  --reference-envelope-file /tmp/exec2.json \
  --format json
```

## Output Format

### Table Format

```
Distributed Execution Lanes
===========================

Lane: handler-a
  Events: 12
  Duration: 145ms
  Status: OK

Lane: handler-b
  Events: 8
  Duration: 92ms
  Status: OK

Messages:
  handler-a → handler-b: 3 messages, 1.2ms avg latency
  handler-b → handler-a: 2 messages, 0.8ms avg latency

Synchronization:
  State sync: OK (2 rounds)
  Convergence: 145ms
  Deterministic: YES
```

### JSON Format

Detailed JSON with all lanes, messages, and coordination details.

## Error Codes

- `0` — Success
- `1` — Envelope parsing error
- `2` — Invalid filter specification
- `3` — File not found
- `4` — Distributed data missing

## Related Commands

- [`chorais trace`](./trace.md) — Timeline analysis
- [`chorais profile`](./profile.md) — Performance profiling
- [`chorais determinism`](./determinism.md) — Determinism analysis

## See Also

- [Distributed Execution Guide](../../guides/distributed-execution.md)
- [Mesh Configuration](../../guides/mesh-configuration.md)
