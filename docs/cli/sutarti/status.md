# sutarti status

Display the current runtime health and state.

## Synopsis

```bash
sutarti status [OPTIONS]
```

## Description

`sutarti status` queries the running Sutarti server and displays its current health and state. It targets the active endpoint (the one saved by the last `sutarti start`, or the global `--endpoint` if provided). If no server is running, the command reports an error.

`sutarti status` takes no command-specific options; it uses the global options for endpoint selection and output formatting.

## Options

`sutarti status` has no command-specific options. It inherits the global options, notably:

- `--endpoint <URL>` — HTTP endpoint of the running server (default: `http://127.0.0.1:8080`, or the stored active endpoint)
- `--insecure` — Skip SSL certificate verification (for self-signed certs)
- `--output {text|json|yaml}` — Output format (default: `text`)

## Examples

### Show runtime status

```bash
sutarti status
```

### Show status as JSON

```bash
sutarti status --output json
```

### Show status of a server on a custom endpoint

```bash
sutarti status --endpoint http://127.0.0.1:9090
```

## Output Format

The status result is printed in the format selected by `--output` (text, JSON, or YAML).

## Environment Variables

- `NO_COLOR` — Disable ANSI color output

## Error Codes

- `0` — Success
- `1` — Runtime not running, or error retrieving status

## Related Commands

- [`sutarti start`](./start.md) — Start the runtime server
- [`sutarti health`](./health.md) — Detailed health check and diagnostics
- [`sutarti observe`](./observe.md) — Show observability events

## See Also

- [sutarti index](./index.md) — Distributed runtime and mesh management
- [Monitoring & Observability](../../guides/observability.md)
