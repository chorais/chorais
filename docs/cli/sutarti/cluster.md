# sutarti cluster

Manage mesh cluster membership.

## Synopsis

```bash
sutarti cluster <subcommand> [OPTIONS]
```

## Description

`sutarti cluster` manages membership in a Sutarti mesh cluster. All subcommands operate against the running Sutarti server (the active endpoint, or the global `--endpoint` if provided). If no server is running, the command reports an error and suggests running `sutarti start`.

See the [authentication note](./index.md#authentication) — governed commands require an authenticated operator (session or `sutarti login` API token).

### Join semantics

`sutarti cluster join` records the peer in the local runtime's mesh membership (`mesh_peers` and `cluster_membership`) with a truthful `unknown` health state until real presence data arrives from the peer. It does not perform a multi-step join handshake with the peer node. The join result reports `status`, `peer_node_id`, `cluster_size`, and `timestamp`.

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

The join records the peer locally; peer health renders as `unknown` until the runtime observes real presence data from the peer.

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
