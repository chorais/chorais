# sutarti observe

Display runtime observability and event log.

## Synopsis

```bash
sutarti observe [--tail <N>] [--filter <TYPE>] [OPTIONS]
```

## Description

`sutarti observe` retrieves recent observability events from the running Sutarti server and displays them. It targets the active endpoint (the one saved by the last `sutarti start`, or the global `--endpoint` if provided). If no server is running, the command reports an error.

## Options

- `--tail <N>` — Number of recent events to show (default: `50`)
- `--filter <TYPE>` — Filter events by type (startup, execution, mesh, etc.)

## Examples

### Show the 50 most recent events

```bash
sutarti observe
```

### Show the 100 most recent events

```bash
sutarti observe --tail 100
```

### Filter events by type

```bash
sutarti observe --filter execution
```

### Combine tail and filter

```bash
sutarti observe --tail 20 --filter mesh
```

## Output Format

The observability events are printed in the format selected by `--output` (text, JSON, or YAML).

## Environment Variables

- `NO_COLOR` — Disable ANSI color output

## Error Codes

- `0` — Success
- `1` — Runtime not running, or error observing events

## Related Commands

- [`sutarti start`](./start.md) — Start the runtime server
- [`sutarti status`](./status.md) — Show runtime status
- [`sutarti health`](./health.md) — Detailed health check and diagnostics

## See Also

- [sutarti index](./index.md) — Distributed runtime and mesh management
- [Monitoring & Observability](../../guides/observability.md)
