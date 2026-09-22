# sutarti health

Check the health of the running Sutarti runtime.

## Synopsis

```bash
sutarti health [OPTIONS]
```

## Description

`sutarti health` performs a detailed health check against the running Sutarti server and reports diagnostics. It targets the active endpoint (the one saved by the last `sutarti start`, or the global `--endpoint` if provided). If no server is running, the command reports an error.

`sutarti health` takes no command-specific options; it uses the global options for endpoint selection and output formatting.

## Options

`sutarti health` has no command-specific options. It inherits the global options, notably:

- `--endpoint <URL>` — HTTP endpoint of the running server (default: `http://127.0.0.1:8080`, or the stored active endpoint)
- `--insecure` — Skip SSL certificate verification (for self-signed certs)
- `--output {text|json|yaml}` — Output format (default: `text`)

## Examples

### Check runtime health

```bash
sutarti health
```

### Check health as JSON

```bash
sutarti health --output json
```

### Check health of a server on a custom endpoint

```bash
sutarti health --endpoint http://127.0.0.1:9090
```

## Output Format

The health report is printed in the format selected by `--output` (text, JSON, or YAML).

## Environment Variables

- `NO_COLOR` — Disable ANSI color output

## Error Codes

- `0` — Success
- `1` — Runtime not running, or error checking health

## Related Commands

- [`sutarti start`](./start.md) — Start the runtime server
- [`sutarti status`](./status.md) — Show runtime status
- [`sutarti observe`](./observe.md) — Show observability events

## See Also

- [sutarti index](./index.md) — Distributed runtime and mesh management
- [Monitoring & Observability](../../guides/observability.md)
