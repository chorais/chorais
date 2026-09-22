# chorais lineage

Lineage Debugger v1 for inspecting data flow and execution dependencies.

## Synopsis

```bash
chorais lineage <envelope> [--envelope-file <FILE>] [--reference-envelope <JSON>] [--reference-envelope-file <FILE>] [FILTER OPTIONS] [--format {json|table|ndjson}]
```

## Description

`chorais lineage` provides data flow analysis:
- Inspect data lineage from source to output
- Trace through transformations
- Show execution dependencies
- Identify data sources
- Analyze intermediate steps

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

### Analyze data lineage

```bash
chorais lineage --envelope-file /tmp/execution.json --format table
```

### Show lineage as JSON

```bash
chorais lineage --envelope-file /tmp/execution.json --format json | jq '.lineage'
```

### Trace specific variable

```bash
chorais lineage --envelope-file /tmp/execution.json \
  --metadata-path "variable.name" \
  --metadata-value "user_id" \
  --format table
```

## Output Format

### Table Format

```
Data Lineage
============

Output: { "user_id": 42, "status": "active" }

Lineage for 'user_id':
  Source: input.user_id
    ↓ [step 1] load_user
    ↓ [step 2] validate_id
    ↓ [step 3] format_output
  Output: output.user_id

Lineage for 'status':
  Source: computed
    ↓ [step 1] check_status
    ↓ [step 2] cache_lookup
    ↓ [step 3] format_output
  Output: output.status

Dependencies:
  • check_status depends on: input.user_id, cache
  • format_output depends on: validated_id, computed_status
```

## Error Codes

- `0` — Success
- `1` — Lineage parsing error
- `2` — File not found
- `3` — Lineage data missing

## Related Commands

- [`chorais trace`](./trace.md) — Timeline analysis
- [`chorais profile`](./profile.md) — Performance profiling
- [`chorais debug`](./debug.md) — Interactive debugging

## See Also

- [Data Lineage Guide](../../guides/data-lineage.md)
- [Debugging Guide](../../user/debugging.md)
