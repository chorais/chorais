# sutarti

Distributed runtime and mesh management for Chorais.

## Synopsis

```bash
sutarti <subcommand> [OPTIONS]
```

## Description

`sutarti` manages the Sutarti distributed runtime, providing commands for node lifecycle management, execution, registry operations, cluster membership, health monitoring, and observability across distributed execution environments.

Key features:
- Node lifecycle management (start, stop, status)
- Chord file execution on a running server
- Distributed registry access (snapshot, merge, export)
- Mesh cluster membership (list, join, leave)
- Health monitoring and diagnostics
- Execution observation

## Authentication

The Sutarti server enforces authentication and route-level authorisation
(WS-3). Governed HTTP routes require an authenticated operator.

Two governed credential paths exist:

- **Browser session** — `POST /auth/login` issues a `session_id` cookie plus
  an `X-CSRF-Token` header value for mutating requests.
- **CLI API token** (AL3-WP-3 Stream A) — `sutarti login` exchanges operator
  credentials for a governed API token (`POST /auth/token`), stores it at
  `~/.sutarti/token` with owner-only permissions, and presents it as an
  `Authorization: Bearer` credential on subsequent commands. Roles are
  resolved once at issuance (Session Authority Principle) and RBAC is
  enforced identically for tokens and sessions.

The token can also be supplied via the `SUTARTI_TOKEN` environment variable,
which takes precedence over the stored token file. `sutarti logout` revokes
the token server-side and removes the local credential.

## Commands

### start

Start the Sutarti runtime server with health gates and initialization.

```bash
sutarti start [--cert <FILE>] [--key <FILE>] [--generate-cert]
```

**Options:**
- `--cert <FILE>` — Path to SSL certificate file (`.crt`) for HTTPS
- `--key <FILE>` — Path to SSL private key file (`.key`) for HTTPS
- `--generate-cert` — Auto-generate a self-signed certificate for local testing

**Example:**
```bash
# Standalone node
sutarti start

# Mesh node
sutarti start --mode mesh --mesh-id cluster1 --node-id node1

# HTTPS with auto-generated certificate
sutarti start --generate-cert
```

See [start](./start.md) for details.

---

### stop

Gracefully shut down the running Sutarti runtime.

```bash
sutarti stop
```

`sutarti stop` takes no command-specific options.

**Example:**
```bash
sutarti stop
```

See [stop](./stop.md) for details.

---

### status

Display the current runtime health and state.

```bash
sutarti status
```

`sutarti status` takes no command-specific options.

**Example:**
```bash
sutarti status --output json
```

See [status](./status.md) for details.

---

### exec

Execute a Chord file on the running Sutarti server.

```bash
sutarti exec <file> [--persona <NAME>] [--scenario <NAME>] [--query <TEXT>]
```

**Arguments:**
- `<file>` — Path to the `.chord` file to execute (required)

**Options:**
- `--persona <NAME>` — Persona to record for the execution (accepted and echoed in the result; not yet consumed by the runtime execution pathway)
- `--scenario <NAME>` — Scenario/scena to record for the execution (accepted and echoed in the result; not yet consumed by the runtime execution pathway)
- `--query <TEXT>` — Query or input for execution (passed to the executed Chord program)

**Example:**
```bash
sutarti exec program.chord --query "summarize the report"
```

See [exec](./exec.md) for details.

---

### registry

Manage local and distributed registries.

```bash
sutarti registry <subcommand> [OPTIONS]
```

**Subcommands:**
- `snapshot [--output-file <FILE>]` — Export a registry snapshot
- `merge <snapshot_file>` — Merge a distributed registry snapshot from a peer (currently reports `501 not_implemented`)
- `export [--object-type <TYPE>]` — Export the registry to distributed peers (currently reports `501 not_implemented`)

**Example:**
```bash
sutarti registry snapshot --output-file /tmp/registry.json
```

See [registry](./registry.md) for details.

---

### cluster

Manage mesh cluster membership.

```bash
sutarti cluster <subcommand> [OPTIONS]
```

**Subcommands:**
- `list` — List cluster members
- `join <peer_node> <peer_endpoint>` — Join a mesh cluster via a peer node
- `leave` — Leave the mesh cluster

**Example:**
```bash
sutarti cluster list
sutarti cluster join node2 http://127.0.0.1:9090
```

See [cluster](./cluster.md) for details.

---

### health

Check the health of the running Sutarti runtime.

```bash
sutarti health
```

`sutarti health` takes no command-specific options.

**Example:**
```bash
sutarti health --output json
```

See [health](./health.md) for details.

---

### observe

Display runtime observability and event log.

```bash
sutarti observe [--tail <N>] [--filter <TYPE>]
```

**Options:**
- `--tail <N>` — Number of recent events to show (default: `50`)
- `--filter <TYPE>` — Filter events by type (startup, execution, mesh, etc.)

**Example:**
```bash
sutarti observe --tail 100 --filter execution
```

See [observe](./observe.md) for details.

---

### login

Authenticate and store a governed API token (AL3-WP-3 Stream A).

```bash
sutarti login [--username <USER>] [--password <PASS>]
```

**Options:**
- `--username <USER>` — Operator username (default: `admin`)
- `--password <PASS>` — Operator password (prompted interactively if omitted)

**Behaviour:**
- Exchanges credentials via `POST /auth/token` (the same authentication
  authority as `POST /auth/login` — no second identity plane)
- Stores the token at `~/.sutarti/token` with owner-only permissions (`0600`)
- Subsequent governed commands present the token as an
  `Authorization: Bearer` credential; RBAC is enforced identically to sessions

**Example:**
```bash
sutarti login
sutarti login --username admin
```

---

### logout

Revoke the stored governed API token.

```bash
sutarti logout
```

Revokes the token server-side (`POST /auth/token/revoke`) and removes the
local credential at `~/.sutarti/token`. The local credential is removed
even if the server reports the token as already invalid — a stale local
token never outlives a logout attempt.

---

## Global Options

Global options are accepted on the top-level `sutarti` parser, before the subcommand, and apply to all commands.

- `--mode {standalone|mesh}` — Runtime mode (default: `standalone`)
- `--node-id <ID>` — Unique node identifier (auto-generated if not provided)
- `--mesh-id <ID>` — Mesh cluster ID (required for mesh mode)
- `--endpoint <URL>` — HTTP endpoint for the Sutarti server (default: `http://127.0.0.1:8080`)
- `--insecure` — Skip SSL certificate verification (for self-signed certs)
- `--output {text|json|yaml}` — Output format (default: `text`)
- `--envelope-version {1,2}` — NatosEnvelope version (default: `1`)
- `--namespace <STR>` — Abyss namespace for versioned storage
- `--output-format {json|yaml|text}` — Output format for structured commands
- `--no-color` — Disable ANSI color output

## Examples

### Start a node and check its status

```bash
sutarti start --mode mesh --mesh-id cluster1 --node-id node1
sutarti status --output json
```

### Execute a program on the running server

```bash
sutarti exec program.chord --query "summarize the report"
```

### Snapshot the registry

```bash
sutarti registry snapshot --output-file /tmp/registry.json
```

`registry merge` and `registry export` currently report a truthful
`501 not_implemented` on the operator origin — see
[registry](./registry.md#runtime-status-summary).

### Manage cluster membership

```bash
sutarti cluster list
sutarti cluster join node2 http://127.0.0.1:9090
sutarti cluster leave
```

### Monitor health and events

```bash
sutarti health --output json
sutarti observe --tail 100 --filter execution
```

## Output Format

Output is controlled by the global `--output {text|json|yaml}` option (default: `text`).

### Text Format

Human-readable text output, e.g. for status and health.

### JSON Format

Structured JSON with all state and diagnostics.

### YAML Format

Structured YAML representation of the same data.

## Environment Variables

- `NO_COLOR` — Disable ANSI colors
- `OUTPUT_FORMAT` — Default output format for structured commands

## Error Codes

- `0` — Success
- `1` — Runtime not running, or error during the operation

## Related Commands

- [`chorais sutarti`](../chorais/index.md#sutarti) — From chorais CLI
- [`chorais distributed`](../chorais/distributed.md) — Distributed execution visualization
- [`chorais registry`](../chorais/registry.md) — Language-level registry operations

## See Also

- [Distributed Execution Guide](../../guides/distributed-execution.md)
- [Mesh Configuration](../../guides/mesh-configuration.md)
- [Monitoring & Observability](../../guides/observability.md)
- [Architecture: Distributed Runtime](../../design/architecture/README.md)
