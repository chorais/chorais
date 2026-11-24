# sutarti start

Start the Sutarti runtime server with health gates and initialization.

## Synopsis

```bash
sutarti start [--cert <FILE>] [--key <FILE>] [--generate-cert] [OPTIONS]
```

## Description

`sutarti start` boots the Sutarti distributed runtime as a persistent HTTP(S) server. It initializes the runtime with Chorais integration, prints a startup banner, and blocks while serving requests. The active endpoint is saved to `~/.sutarti/endpoint` so subsequent client commands can discover the running server.

Key features:
- Starts a persistent HTTP(S) server
- Initializes the runtime with Chorais registries
- Supports HTTPS via provided or auto-generated certificates
- Saves the active endpoint for client discovery
- Enforces authentication and WS-3 route-level authorisation for governed routes
- Honors the global `--mode`, `--node-id`, `--mesh-id`, and `--endpoint` options

Operator credentials are established with `POST /auth/login` (cookie `session_id`, plus `X-CSRF-Token` for mutating requests) or with `sutarti login` (governed CLI API token, AL3-WP-3 Stream A). See the [authentication note](./index.md#authentication).

## Options

- `--cert <FILE>` — Path to SSL certificate file (`.crt`) for HTTPS
- `--key <FILE>` — Path to SSL private key file (`.key`) for HTTPS
- `--generate-cert` — Auto-generate a self-signed certificate for local testing

When serving HTTPS, you must provide `--cert` and `--key` together, or use `--generate-cert`. If an HTTPS endpoint is requested without any of these, startup fails.

## Examples

### Start a standalone node

```bash
sutarti start
```

### Start a mesh node

```bash
sutarti start --mode mesh --mesh-id cluster1 --node-id node1
```

### Start with HTTPS using provided certificates

```bash
sutarti start --cert /etc/sutarti/server.crt --key /etc/sutarti/server.key
```

### Start with an auto-generated self-signed certificate

```bash
sutarti start --generate-cert
```

### Start on a custom endpoint

```bash
sutarti start --endpoint http://127.0.0.1:9090
```

## Output Format

On successful startup, `sutarti start` prints a colored startup banner showing the mode, node ID, endpoint, and protocol, then blocks serving requests until interrupted.

## Environment Variables

- `NO_COLOR` — Disable ANSI color output

## Error Codes

- `0` — Success (server started and served until shutdown)
- `1` — Startup error (e.g. missing certificate files, failed certificate generation, runtime startup failure)

## Related Commands

- [`sutarti stop`](./stop.md) — Gracefully shut down the runtime
- [`sutarti status`](./status.md) — Show runtime status
- [`sutarti exec`](./exec.md) — Execute a Chord file on the running server

## See Also

- [sutarti index](./index.md) — Distributed runtime and mesh management
- [Distributed Execution Guide](../../guides/distributed-execution.md)
- [Mesh Configuration](../../guides/mesh-configuration.md)
