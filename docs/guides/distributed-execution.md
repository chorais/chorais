# Distributed Execution

Setting up and running distributed Chord execution with the Sutarti runtime — from standalone mode to mesh clusters.

## Quick Start

```bash
# Start the runtime in standalone mode
sutarti start

# Start in mesh mode
sutarti start --mode mesh --mesh-id my-cluster --node-id node-1

# Check runtime status
sutarti status

# Execute a Chord file
sutarti exec program.chord

# Check runtime health
sutarti health
```

## Concepts

**Distributed execution** runs Chord programs across multiple nodes in a **mesh**. The Sutarti runtime (`sutarti`) manages this:

- **Standalone mode** — a single node running locally. Good for development and testing.
- **Mesh mode** — multiple nodes cooperating as a cluster. Good for production and scale.

Key concepts:

- **Node** — a single Sutarti runtime instance, identified by `--node-id`.
- **Mesh** — a cluster of nodes, identified by `--mesh-id`.
- **Endpoint** — the HTTP address of a node (`--endpoint`, default `http://127.0.0.1:8080`).
- **Cluster membership** — nodes join and leave the mesh via `sutarti cluster`.

The runtime exposes a health-gated lifecycle: `start` runs health checks before initializing, and `status`/`health` report the current state.

## Prerequisites

- The toolchain installed
- For mesh mode: multiple nodes that can reach each other over HTTP
- Understanding of the Chord language (see [Getting Started](getting-started.md))

## Step-by-Step Workflow

### 1. Start the runtime (standalone)

```bash
sutarti start
```

This starts a single-node runtime with health gates and initialization.

### 2. Check status

```bash
sutarti status
```

This displays the current runtime health and state.

### 3. Execute a Chord file

```bash
sutarti exec program.chord
```

Options:

```bash
# Execute with a specific persona
sutarti exec program.chord --persona Analyst

# Execute a specific scenario/scena
sutarti exec program.chord --scenario my_scena

# Provide a query/input
sutarti exec program.chord --query "analyze the data"
```

### 4. Check health

```bash
sutarti health
```

This runs a detailed health check and diagnostics.

### 5. Start a mesh

```bash
# Node 1
sutarti start --mode mesh --mesh-id my-cluster --node-id node-1

# Node 2 (on another machine)
sutarti start --mode mesh --mesh-id my-cluster --node-id node-2 \
  --endpoint http://node-2-host:8080
```

### 6. Manage cluster membership

```bash
# List cluster members
sutarti cluster list

# Join a mesh cluster
sutarti cluster join node-2 http://node-2-host:8080

# Leave the mesh
sutarti cluster leave
```

### 7. Observe runtime events

```bash
# Show recent events
sutarti observe --tail 50

# Filter events by type
sutarti observe --filter execution
```

## Example: Standalone Execution

```bash
$ sutarti start
$ sutarti status
$ sutarti exec program.chord --persona Analyst
$ sutarti health
```

## Best Practices

- **Use standalone mode for development** — it's simpler and faster to iterate.
- **Use mesh mode for production** — it scales and provides redundancy.
- **Give nodes stable IDs** — `--node-id` should be stable across restarts for reliable cluster membership.
- **Use HTTPS in production** — pass `--cert`/`--key` to `sutarti start`, or use `--generate-cert` for local testing.
- **Monitor health** — run `sutarti health` and `sutarti observe` regularly.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Node won't start | Check `sutarti health` for failed health gates |
| Mesh nodes can't connect | Verify endpoints are reachable over HTTP/HTTPS |
| Cluster membership fails | Ensure all nodes share the same `--mesh-id` |
| Execution fails | Check `sutarti observe --filter execution` for errors |

## Performance Considerations

- Mesh mode adds network overhead — use it only when you need scale or redundancy.
- `sutarti observe --tail` limits output; use `--filter` to focus on relevant events.
- Use `--output-format json` for machine-readable status and health.

## Advanced Topics

- [Mesh Configuration Guide](mesh-configuration.md) — configuring mesh networks
- [Registry Guide](registry.md) — managing distributed registries
- [Observability Guide](observability.md) — monitoring execution

## See Also

- Related CLI commands: `sutarti start`, `sutarti stop`, `sutarti status`, `sutarti exec`, `sutarti cluster`, `sutarti health`, `sutarti observe`
- Related guides: [Mesh Configuration](mesh-configuration.md), [Registry](registry.md), [Getting Started](getting-started.md)
- Reference: [Sutarti Runtime Commands](../user/sutarti/02-runtime-commands.md), [Sutarti Execution Commands](../user/sutarti/03-execution-commands.md), [Sutarti Cluster Commands](../user/sutarti/05-cluster-commands.md)
- Examples: [Sutarti CLI](../cli/sutarti/index.md)
