# chorais-web

Web server for Chorais runtime dashboards and observability (deprecated).

## Synopsis

```bash
chorais-web [--config <FILE>] [--host <HOST>] [--port <PORT>] [--reload] [OPTIONS]
```

## ⚠️ Deprecation Notice

**`chorais-web` is deprecated as of CEIT-2.8.4.**

Use `chorais web` instead:
```bash
chorais web --port 8080 --reload
```

This documentation is kept for backwards compatibility. New projects should use the `chorais web` subcommand.

## Description

`chorais-web` starts an embedded web server providing:
- Runtime dashboards with live execution monitoring
- Observability UI with trace/profile visualization
- Workspace management interface
- Configuration console
- Historical analytics

## Arguments

None. All configuration via options.

## Options

### Server Configuration

- `--config <FILE>` — Path to chorais.yaml config file
- `--host <HOST>` — Host to bind to (default: 0.0.0.0)
- `--port <PORT>` — Port to listen on (default: 8080)
- `--reload` — Enable auto-reload for development (default: false)

### Output Options

- `--no-color` — Disable ANSI colors
- `--verbose` — Verbose logging

## Examples

### Start web server on default port

```bash
chorais-web
```

Server available at `http://localhost:8080`

### Custom port and host

```bash
chorais-web --host 127.0.0.1 --port 8000
```

### With auto-reload for development

```bash
chorais-web --reload --verbose
```

### With custom configuration

```bash
chorais-web --config ~/.chorais/web-config.yaml --port 9000
```

## Configuration File

`chorais.yaml`:
```yaml
server:
  host: 0.0.0.0
  port: 8080
  reload: false

ui:
  theme: dark
  refresh_interval: 5000

observability:
  enable_tracing: true
  enable_profiling: true
  enable_distributed: true

storage:
  backend: abyss
  namespace: observability/dashboards
```

## Migration Guide

### Old way (deprecated)
```bash
chorais-web --port 8080 --reload
```

### New way (recommended)
```bash
chorais web --port 8080 --reload
```

Both commands are identical in functionality, but `chorais web` is the official interface.

## Environment Variables

- `CHORAIS_WEB_PORT` — Default port (default: 8080)
- `CHORAIS_WEB_HOST` — Default host (default: 0.0.0.0)
- `CHORAIS_CONFIG` — Configuration file path
- `NO_COLOR` — Disable ANSI colors

## Error Codes

- `0` — Success
- `1` — Server startup error
- `2` — Port already in use
- `3` — Configuration error
- `4` — File not found

## Related Commands

- [`chorais web`](./index.md#web) — **Recommended**: Use this instead
- [`chorais presence`](./index.md#presence) — Dedicated UI for observability dashboards
- [`sutarti start`](../sutarti/index.md#start) — Start runtime nodes

## See Also

- [Web UI Guide](../../guides/web-ui.md)
- [Observability Setup](../../guides/observability.md)
- [Configuration Reference](../../guides/configuration.md)
