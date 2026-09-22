# chorais sutarti

Sutarti embedded runtime operations.

## Synopsis

```bash
chorais sutarti <subcommand> [OPTIONS]
```

## Description

`chorais sutarti` provides embedded Sutarti runtime operations from within the `chorais` CLI. It exposes the Sutarti distributed runtime as a subcommand, with the `start` subcommand launching an embedded runtime instance.

## Subcommands

### start

Start Sutarti with the embedded Chorais runtime.

```bash
chorais sutarti start [--host <HOST>] [--port <PORT>] [--workers <N>]
```

**Options:**
- `--host <HOST>` — Host to bind to (default: `localhost`)
- `--port <PORT>` — Port to bind to (default: `9999`)
- `--workers <N>` — Number of workers (default: `4`)

**Example:**
```bash
chorais sutarti start --port 9999 --workers 8
```

## Examples

### Start with defaults

```bash
chorais sutarti start
```

### Start on a custom port with more workers

```bash
chorais sutarti start --port 9999 --workers 8
```

### Start bound to a specific host

```bash
chorais sutarti start --host 0.0.0.0 --port 9999
```

## Related Commands

- [`chorais web`](./web.md) — Start embedded web server
- [`chorais presence`](./presence.md) — Start Presence Admin UI
- [`sutarti`](../sutarti/index.md) — Standalone Sutarti distributed runtime CLI

## See Also

- [User Guide: Runtime & Observability](../../user/runtime/)
- [CLI Architecture](../../design/architecture/README.md)
