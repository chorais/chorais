# sutarti stop

Gracefully shut down the running Sutarti runtime.

## Synopsis

```bash
sutarti stop [OPTIONS]
```

## Description

`sutarti stop` connects to the running Sutarti server and issues a graceful shutdown request. It targets the active endpoint (the one saved by the last `sutarti start`, or the global `--endpoint` if provided). If no server is running, the command reports an error.

`sutarti stop` takes no command-specific options; it uses the global options for endpoint selection and output formatting.

## Options

`sutarti stop` has no command-specific options. It inherits the global options, notably:

- `--endpoint <URL>` — HTTP endpoint of the running server (default: `http://127.0.0.1:8080`, or the stored active endpoint)
- `--insecure` — Skip SSL certificate verification (for self-signed certs)
- `--output {text|json|yaml}` — Output format (default: `text`)

## Examples

### Stop the runtime

```bash
sutarti stop
```

### Stop a server on a custom endpoint

```bash
sutarti stop --endpoint http://127.0.0.1:9090
```

### Stop an HTTPS server with a self-signed certificate

```bash
sutarti stop --insecure
```

## Output Format

The shutdown result is printed in the format selected by `--output` (text, JSON, or YAML).

## Environment Variables

- `NO_COLOR` — Disable ANSI color output

## Error Codes

- `0` — Success (shutdown request accepted)
- `1` — Runtime not running, or error issuing shutdown

## Related Commands

- [`sutarti start`](./start.md) — Start the runtime server
- [`sutarti status`](./status.md) — Show runtime status

## See Also

- [sutarti index](./index.md) — Distributed runtime and mesh management
