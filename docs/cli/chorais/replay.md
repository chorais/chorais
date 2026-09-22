# chorais replay

Replay Inspector v1 for analyzing recorded executions and detecting divergence.

## Synopsis

```bash
chorais replay <envelope> [--envelope-file <FILE>] [--reference-envelope <JSON>] [--reference-envelope-file <FILE>] [FILTER OPTIONS] [--format {json|table|ndjson}]
```

## Description

`chorais replay` provides recorded execution analysis:
- Replay execution from trace data
- Compare against reference envelopes
- Detect divergence and non-determinism
- Alignment analysis
- Root cause identification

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

### Analyze replay alignment

```bash
chorais replay --envelope-file /tmp/exec1.json --reference-envelope-file /tmp/exec2.json
```

### Show divergence points

```bash
chorais replay \
  --envelope-file /tmp/exec1.json \
  --reference-envelope-file /tmp/exec2.json \
  --error \
  --format table
```

## Output Format

Shows alignment report, divergence points, and root causes.

## Error Codes

- `0` — Success (fully aligned)
- `1` — Divergence detected
- `2` — Envelope parsing error
- `3` — File not found

## Related Commands

- [`chorais determinism`](./determinism.md) — Determinism verification
- [`chorais trace`](./trace.md) — Timeline analysis
- [`chorais debug`](./debug.md) — Interactive debugging

## See Also

- [Replay and Determinism Guide](../../guides/replay-determinism.md)
