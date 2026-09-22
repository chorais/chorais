# Web UI

Using the Chorais web dashboards — the embedded web server via `chorais web` and the standalone Presence Admin UI via `chorais presence`.

## Quick Start

```bash
# Start the embedded web server on the default port
chorais web

# Start on a custom port with auto-reload for development
chorais web --port 8080 --reload

# Start the standalone Presence Admin UI against a runtime
chorais presence --endpoint http://localhost:8080
```

## Concepts

Chorais provides two web surfaces for dashboards and observability:

- **`chorais web`** — the embedded web server. It serves the Chorais runtime over HTTP, with runtime dashboards, observability UI, workspace management, a configuration console, and historical analytics. This is the **recommended** interface.
- **`chorais presence`** — the standalone **Presence Admin UI**. A dedicated frontend webserver that serves live observability dashboards backed by a Sutarti runtime endpoint.

There is also a legacy **`chorais-web`** command. It is **deprecated** as of CEIT-2.8.4 — use `chorais web` instead. The two are functionally identical, but `chorais web` is the official interface.

Key concepts:

- **Endpoint** — the backend URL a UI connects to for data. For `chorais presence`, this is the Sutarti runtime endpoint (default `http://localhost:8080`).
- **Host / port** — where the UI binds and listens.
- **Mode** — for `chorais presence`, `dev` (SvelteKit dev server) or `preview` (static server).

## Prerequisites

- The toolchain installed
- For `chorais presence`: a running Sutarti runtime to connect to (see [Distributed Execution](distributed-execution.md))
- Understanding of the Chord language (see [Getting Started](getting-started.md))

## Step-by-Step Workflow

### 1. Start the embedded web server

```bash
chorais web
```

This starts the embedded Chorais web server on the default host (`0.0.0.0`) and port (`8080`). The server is available at `http://localhost:8080`.

### 2. Configure the server

```bash
# Bind to a specific host and port
chorais web --host 127.0.0.1 --port 8000

# Load a configuration file
chorais web --config chorais.yaml

# Enable auto-reload for development
chorais web --reload
```

The `--config` flag loads a `chorais.yaml` config file. The `--reload` flag enables auto-reload, which is useful during development.

### 3. Start the Presence Admin UI

```bash
chorais presence
```

This starts the standalone Presence Admin UI on the default host (`127.0.0.1`) and port (`5173`), connecting to the default backend endpoint (`http://localhost:8080`).

### 4. Configure the Presence UI

```bash
# Point at a specific runtime endpoint
chorais presence --endpoint http://localhost:8080

# Run in dev mode (SvelteKit dev server)
chorais presence --mode dev

# Run in preview mode (static server)
chorais presence --mode preview

# Bind to a specific host and port
chorais presence --host 127.0.0.1 --port 5173
```

The `--mode` flag selects `dev` (SvelteKit dev) or `preview` (static). The default is `preview`.

### 5. Migrate from the deprecated chorais-web

```bash
# Old way (deprecated)
chorais-web --port 8080 --reload

# New way (recommended)
chorais web --port 8080 --reload
```

Both commands are identical in functionality, but `chorais web` is the official interface.

## Example: Running the Dashboards

```bash
# 1. Start the embedded web server
chorais web --port 8080

# 2. In another terminal, start the Presence Admin UI against it
chorais presence --endpoint http://localhost:8080 --mode preview

# 3. Open the dashboards in your browser
#    Embedded server:  http://localhost:8080
#    Presence UI:      http://127.0.0.1:5173
```

## Best Practices

- **Use `chorais web`, not `chorais-web`** — the standalone command is deprecated.
- **Use `--reload` only in development** — auto-reload is not intended for production.
- **Bind to `127.0.0.1` for local work** — avoid exposing the server on all interfaces unless needed.
- **Point `chorais presence` at the right endpoint** — verify the Sutarti runtime is reachable at the `--endpoint` you specify.
- **Use `--mode preview` for production-like serving** — `dev` mode is for development.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Port already in use | Choose a different port with `--port` |
| Presence UI can't reach the runtime | Verify the `--endpoint` is correct and the runtime is running |
| Server won't start | Check the `--config` file is valid `chorais.yaml` |
| `chorais-web` not found | Use `chorais web` instead — the standalone command is deprecated |

## Performance Considerations

- The embedded web server and Presence UI are lightweight; they add minimal overhead.
- `--reload` watches for file changes and restarts — disable it in production to avoid overhead.
- For live dashboards, ensure the backend endpoint (`--endpoint`) is responsive; a slow backend makes the UI appear slow.

## Advanced Topics

- [Distributed Execution Guide](distributed-execution.md) — running Sutarti runtimes
- [Observability Guide](observability.md) — the full set of observability tools
- [Registry Guide](registry.md) — inspecting registry state from the UI
- [Configuration Guide](configuration.md) — configuring the web server

## See Also

- Related CLI commands: `chorais web`, `chorais presence`, `chorais-web` (deprecated)
- Related guides: [Distributed Execution](distributed-execution.md), [Observability](observability.md), [Registry](registry.md)
- Reference: [chorais web](../cli/chorais/web.md), [chorais presence](../cli/chorais/presence.md), [chorais-web (deprecated)](../cli/chorais-web/index.md)
- Examples: [Chorais CLI](../cli/chorais/index.md)
