# sutarti cluster

Manage mesh cluster membership.

## Synopsis

```bash
sutarti cluster <subcommand> [OPTIONS]
```

## Description

`sutarti cluster` manages membership in a Sutarti mesh cluster. All subcommands operate against the running Sutarti server (the active endpoint, or the global `--endpoint` if provided). If no server is running, the command reports an error and suggests running `sutarti start`.

## Subcommands

### list

List cluster members.

```bash
sutarti cluster list
```

**Example:**
```bash
sutarti cluster list
```

---

### join

Join a mesh cluster via a peer node.

```bash
sutarti cluster join <peer_node> <peer_endpoint>
```

**Arguments:**
- `<peer_node>` — Peer node ID (required)
- `<peer_endpoint>` — Peer HTTP endpoint (required)

**Example:**
```bash
sutarti cluster join node2 http://127.0.0.1:9090
```

---

### leave

Leave the mesh cluster.

```bash
sutarti cluster leave
```

**Example:**
```bash
sutarti cluster leave
```

## Output Format

The result of each subcommand is printed in the format selected by `--output` (text, JSON, or YAML).

## Environment Variables

- `NO_COLOR` — Disable ANSI color output

## Error Codes

- `0` — Success
- `1` — Runtime not running, missing/unknown cluster command, or error during the operation

## Related Commands

- [`sutarti start`](./start.md) — Start the runtime server
- [`sutarti registry`](./registry.md) — Manage local and distributed registries
- [`sutarti status`](./status.md) — Show runtime status

## See Also

- [sutarti index](./index.md) — Distributed runtime and mesh management
- [Distributed Execution Guide](../../guides/distributed-execution.md)
- [Mesh Configuration](../../guides/mesh-configuration.md)
