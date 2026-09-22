# chorais web

Start the embedded web server for Chorais.

## Synopsis

```bash
chorais web [--config <FILE>] [--host <HOST>] [--port <PORT>] [--reload]
```

## Description

`chorais web` starts the embedded web server for Chorais. It serves the Chorais runtime over HTTP, with optional configuration file loading and auto-reload for development.

Key features:
- Starts the embedded Chorais web server
- Loads configuration from a `chorais.yaml` file
- Configurable bind host and port
- Auto-reload for development

## Options

- `--config <FILE>` — Path to `chorais.yaml` config file
- `--host <HOST>` — Host to bind to (default: `0.0.0.0`)
- `--port <PORT>` — Port to listen on (default: `8080`)
- `--reload` — Enable auto-reload for development

## Examples

### Start with defaults

```bash
chorais web
```

### Start with a config file and reload

```bash
chorais web --config chorais.yaml --reload
```

### Start on a custom port

```bash
chorais web --port 8080 --reload
```

### Start bound to a specific host

```bash
chorais web --host 127.0.0.1 --port 8080
```

## Related Commands

- [`chorais sutarti`](./sutarti.md) — Sutarti embedded runtime operations
- [`chorais presence`](./presence.md) — Start Presence Admin UI
- [`chorais registry`](./registry.md) — Registry operations

## See Also

- [User Guide: Runtime & Observability](../../user/runtime/)
- [CLI Architecture](../../design/architecture/README.md)
