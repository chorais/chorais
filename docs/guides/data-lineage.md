# Data Lineage

Tracking how data flows through a Chord program — from source inputs, through transformations, to final outputs — using the `chorais lineage` analyzer.

## Quick Start

```bash
# Run a program and save its execution envelope
chorais run program.chord --envelope-out /tmp/execution.json

# Inspect data lineage from the saved envelope
chorais lineage --envelope-file /tmp/execution.json --format table
```

## Concepts

**Data lineage** is the record of how each piece of data in a program's output was produced: which source input it came from, which transformations it passed through, and which other values it depends on.

The `chorais lineage` command runs the **Lineage Debugger v1** analyzer. It reads an **execution envelope** — the deterministic JSON payload produced by a run — and reconstructs the data flow graph:

- **Source inputs** — the original values read into the program.
- **Intermediate steps** — the transformations applied along the way.
- **Final outputs** — the values that leave the program.
- **Dependencies** — which steps depend on which other values.

An **envelope** is the unit of analysis. You can pass it directly as a JSON string, or load it from disk with `--envelope-file`. Envelopes are produced by `chorais run` (with `--envelope-out`) and by `chorais debug` (with `--trace-output`).

The analyzer supports **filtering** to narrow the lineage view to specific domains, kinds, names, lanes, or mismatch domains, and **reference envelopes** for comparing two executions.

## Prerequisites

- The toolchain installed
- A Chord program that has been run to produce an execution envelope
- Understanding of the Chord language (see [Getting Started](getting-started.md))
- Familiarity with execution envelopes and traces (see [Trace Analysis](trace-analysis.md))

## Step-by-Step Workflow

### 1. Produce an execution envelope

```bash
chorais run program.chord --envelope-out /tmp/execution.json
```

This runs `program.chord` and saves its execution envelope to `/tmp/execution.json`.

### 2. Inspect lineage

```bash
chorais lineage --envelope-file /tmp/execution.json
```

This prints the lineage analysis as JSON (the default format).

### 3. Choose an output format

```bash
# Human-readable table
chorais lineage --envelope-file /tmp/execution.json --format table

# Newline-delimited JSON for streaming/processing
chorais lineage --envelope-file /tmp/execution.json --format ndjson
```

### 4. Filter the lineage view

The analyzer accepts repeatable filter flags to focus on specific surfaces:

```bash
# Only lineage for a specific domain
chorais lineage --envelope-file /tmp/execution.json --domain my_domain

# Only lineage for a specific kind
chorais lineage --envelope-file /tmp/execution.json --kind transform

# Only lineage for a specific lane
chorais lineage --envelope-file /tmp/execution.json --lane main

# Only error/drift surfaces
chorais lineage --envelope-file /tmp/execution.json --error
```

Filters are repeatable, so you can combine them:

```bash
chorais lineage --envelope-file /tmp/execution.json \
  --domain my_domain --kind transform --format table
```

### 5. Compare against a reference envelope

```bash
chorais lineage \
  --envelope-file /tmp/execution-new.json \
  --reference-envelope-file /tmp/execution-baseline.json \
  --format table
```

This diffs the current lineage against a baseline, highlighting what changed.

## Example: Tracing a Value Through a Program

```bash
# 1. Run the program and save the envelope
chorais run program.chord --envelope-out /tmp/execution.json

# 2. Show lineage as a table
chorais lineage --envelope-file /tmp/execution.json --format table
```

The table output shows each output value, its source, the steps it passed through, and the dependencies involved:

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

## Best Practices

- **Always save envelopes** — use `chorais run --envelope-out` so you can analyze lineage later without re-running.
- **Use `--format table` for exploration** — it is the most readable for interactive work.
- **Use `--format json` for automation** — pipe to `jq` or other tools for programmatic analysis.
- **Filter before you read** — large programs produce large lineage graphs; use `--domain`/`--kind`/`--lane` to focus.
- **Keep a baseline envelope** — store a reference envelope so you can diff lineage across versions.
- **Check `--error` surfaces** — when debugging, limit output to error/drift surfaces first.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| "Failed to load envelope" | Verify the envelope file exists and is valid JSON |
| Empty lineage output | The envelope may not contain lineage data; check it was produced by `chorais run` |
| Lineage too large to read | Add `--domain`/`--kind`/`--lane` filters to narrow the view |
| No data for a filter | Confirm the domain/kind/lane value exists in the envelope |
| Invalid envelope error | Pass a valid envelope JSON string or use `--envelope-file` |

## Performance Considerations

- Lineage analysis is deterministic and fast on small envelopes; large envelopes take proportionally longer.
- Use filters to reduce the amount of data analyzed and rendered.
- Prefer `--format json` or `--format ndjson` over `--format table` when processing many envelopes, since table rendering is for humans.
- Save envelopes to disk once and reuse them, rather than re-running the program repeatedly.

## Advanced Topics

- [Replay & Determinism Guide](replay-determinism.md) — comparing executions and verifying reproducibility
- [Trace Analysis Guide](trace-analysis.md) — understanding execution traces
- [Debugging Guide](debugging.md) — using lineage to find bugs
- [Observability Guide](observability.md) — the full set of observability tools

## See Also

- Related CLI commands: `chorais lineage`, `chorais run`, `chorais debug`
- Related guides: [Replay & Determinism](replay-determinism.md), [Trace Analysis](trace-analysis.md), [Debugging](debugging.md)
- Reference: [chorais lineage](../cli/chorais/lineage.md), [chorais run](../cli/chorais/run.md)
- Examples: [Chorais CLI](../cli/chorais/index.md)
