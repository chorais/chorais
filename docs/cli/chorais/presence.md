# chorais presence

Start the standalone Presence Admin UI with live observability dashboards.

## Synopsis

```bash
chorais presence [--endpoint <URL>] [--host <HOST>] [--port <PORT>] [--mode {dev|preview}]
```

## Description

`chorais presence` starts a dedicated frontend webserver for the Presence Admin UI, serving live data from a Sutarti runtime. It provides live observability dashboards backed by a configurable backend endpoint.

Key features:
- Starts the Presence Admin UI frontend webserver
- Connects to a Sutarti runtime backend endpoint
- Configurable bind host and port
- Dev (SvelteKit dev) or preview (static) server mode

## Options

- `--endpoint <URL>` — Backend endpoint for the Sutarti runtime (default: `http://localhost:8080`)
- `--host <HOST>` — Host to bind the Presence Admin UI to (default: `127.0.0.1`)
- `--port <PORT>` — Port to listen on for the Presence UI (default: `5173`)
- `--mode {dev|preview}` — UI server mode: `dev` (SvelteKit dev) or `preview` (static) (default: `preview`)

## Examples

### Start with defaults

```bash
chorais presence
```

### Start in dev mode against a custom endpoint

```bash
chorais presence --endpoint http://localhost:8080 --mode dev
```

### Start on a custom port

```bash
chorais presence --port 5173
```

### Start bound to a specific host

```bash
chorais presence --host 127.0.0.1 --port 5173 --mode preview
```

## Related Commands

- [`chorais web`](./web.md) — Start embedded web server
- [`chorais sutarti`](./sutarti.md) — Sutarti embedded runtime operations
- [`chorais registry`](./registry.md) — Registry operations

## See Also

- [User Guide: Runtime & Observability](../../user/runtime/)
- [CLI Architecture](../../design/architecture/README.md)
