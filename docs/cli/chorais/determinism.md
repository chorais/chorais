# chorais determinism

Determinism Visualiser v1 for analyzing reproducibility and detecting non-deterministic behavior.

## Synopsis

```bash
chorais determinism <envelope> [--envelope-file <FILE>] [--reference-envelope <JSON>] [--reference-envelope-file <FILE>] [FILTER OPTIONS] [--format {json|table|ndjson}]
```

## Description

`chorais determinism` provides determinism analysis:
- Compare trace hashes across runs
- Detect non-deterministic behavior
- Identify sources of divergence
- Verify reproducibility
- Multi-run consistency checking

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

### Check determinism between two runs

```bash
chorais run program.chord --trace-output /tmp/run1.json
chorais run program.chord --trace-output /tmp/run2.json

chorais determinism \
  --envelope-file /tmp/run1.json \
  --reference-envelope-file /tmp/run2.json \
  --format table
```

### Show determinism surfaces

```bash
chorais determinism --envelope-file /tmp/execution.json --format json | jq '.surfaces'
```

## Output Format

### Table Format

```
Determinism Analysis
====================

Semantic Digest:    abc123... ✓ Match
Ordering Digest:    def456... ✓ Match
Metadata Digest:    ghi789... ✗ Different
Transition Vector:  jkl012... ✓ Match

Overall Determinism: ✗ NOT DETERMINISTIC

Differences Found:
  • Metadata digest differs (expected: ghi789, got: xyz234)
  • Possible causes: timestamps, random seeds, external state

Recommendations:
  • Check for timestamp-based outputs
  • Verify random number generation
  • Check external system dependencies
```

## Error Codes

- `0` — Success (fully deterministic)
- `1` — Non-determinism detected
- `2` — Envelope parsing error
- `3` — File not found

## Related Commands

- [`chorais replay`](./replay.md) — Replay analysis
- [`chorais trace`](./trace.md) — Timeline analysis
- [`chorais debug`](./debug.md) — Interactive debugging

## See Also

- [Determinism Guide](../../guides/determinism.md)
- [Testing Best Practices](../../guides/testing.md)
