# chorais profile

Profiler v1 for analyzing execution performance, resource usage, and optimization opportunities.

## Synopsis

```bash
chorais profile <envelope> [--envelope-file <FILE>] [--reference-envelope <JSON>] [--reference-envelope-file <FILE>] [FILTER OPTIONS] [--format {json|table|ndjson}]
```

## Description

`chorais profile` analyzes execution performance with detailed metrics:
- Function/handler execution times
- Memory allocation and peak usage
- CPU usage per stage
- I/O operations and latency
- Resource contention
- Performance bottlenecks

## Arguments

- `<envelope>` — Envelope payload as JSON string (default: use `--envelope-file`)

## Options

### Input Options

- `--envelope-file <FILE>` — Load envelope from file instead of command line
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

### Basic profiling

```bash
chorais profile --envelope-file /tmp/execution.json
```

Output:
```
Execution Profile
=================

Total Duration: 145ms
Peak Memory: 256 MB
CPU Usage: 87%

Top Functions by Duration:
  1. process_input (58ms, 40%)
  2. transform_data (45ms, 31%)
  3. validate_output (25ms, 17%)

Memory Allocations:
  Heap: 156 MB
  Stack: 2 MB
  External: 98 MB

Bottlenecks:
  • process_input has highest memory allocation
  • transform_data CPU-bound (87% CPU)
```

### Table format profiling

```bash
chorais profile --envelope-file /tmp/execution.json --format table
```

### Compare two executions for performance regression

```bash
chorais profile \
  --envelope-file /tmp/execution-new.json \
  --reference-envelope-file /tmp/execution-baseline.json \
  --format json
```

### Profile specific domain only

```bash
chorais profile --envelope-file /tmp/execution.json --domain runtime --format table
```

### Memory analysis

```bash
chorais profile --envelope-file /tmp/execution.json \
  --metadata-path "memory.*" \
  --format json | jq '.memory'
```

### CPU analysis

```bash
chorais profile --envelope-file /tmp/execution.json \
  --metadata-path "cpu.*" \
  --format table
```

## Output Format

### JSON Format

```json
{
  "profile": {
    "total_duration_ms": 145,
    "peak_memory_mb": 256,
    "cpu_usage_percent": 87,
    "functions": [
      {
        "name": "process_input",
        "duration_ms": 58,
        "percent_of_total": 40,
        "calls": 1,
        "memory_mb": 120,
        "cpu_percent": 82
      },
      {
        "name": "transform_data",
        "duration_ms": 45,
        "percent_of_total": 31,
        "calls": 3,
        "memory_mb": 98,
        "cpu_percent": 87
      }
    ],
    "memory": {
      "heap_mb": 156,
      "stack_mb": 2,
      "external_mb": 98,
      "peak_mb": 256
    },
    "bottlenecks": [
      {
        "type": "memory",
        "function": "process_input",
        "severity": "warning",
        "suggestion": "Consider streaming processing"
      }
    ]
  }
}
```

### Table Format

```
Function Profiling
===================

Function               Duration   % Total   Calls   Memory (MB)   CPU %
process_input          58ms       40%       1       120           82
transform_data         45ms       31%       3       98            87
validate_output        25ms       17%       2       32            45
format_result          12ms       8%        1       8             22
other                  5ms        4%        5       2             18

Memory Analysis
===============

Heap:     156 MB
Stack:    2 MB
External: 98 MB
Peak:     256 MB

Performance Metrics
===================

Total Duration: 145ms
Average Function Time: 22.8ms
Parallelism: 1.2x
Memory Efficiency: 67%
```

### NDJSON Format

Each profiling record as separate JSON line:
```
{"type":"function","name":"process_input","duration_ms":58}
{"type":"memory","peak_mb":256,"heap_mb":156}
{"type":"bottleneck","type":"memory","severity":"warning"}
```

## Environment Variables

- `CHORAIS_OUTPUT_FORMAT` — Default output format
- `NO_COLOR` — Disable ANSI colors

## Error Codes

- `0` — Success
- `1` — Envelope parsing error
- `2` — Invalid filter specification
- `3` — File not found
- `4` — Profiling data missing

## Related Commands

- [`chorais trace`](./trace.md) — Event timeline analysis
- [`chorais determinism`](./determinism.md) — Determinism verification
- [`chorais distributed`](./distributed.md) — Distributed execution analysis
- [`chorais debug`](./debug.md) — Interactive debugging

## See Also

- [Performance Optimization Guide](../../guides/performance-optimization.md)
- [Profiling Best Practices](../../guides/profiling.md)
- [Observability Overview](../../guides/observability.md)
