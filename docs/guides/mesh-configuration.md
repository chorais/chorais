# Mesh Configuration

Configuring Sutarti mesh networks — node setup, cluster formation, and network topology.

## Quick Start

```bash
# Start a mesh node
sutarti start --mode mesh --mesh-id my-cluster --node-id node-1

# List cluster members
sutarti cluster list

# Join a peer
sutarti cluster join node-2 http://node-2-host:8080

# Leave the mesh
sutarti cluster leave
```

## Concepts

A **mesh** is a cluster of Sutarti runtime nodes that cooperate to execute Chord programs. Mesh configuration covers:

- **Node identity** — each node has a unique `--node-id`.
- **Cluster identity** — all nodes in a mesh share the same `--mesh-id`.
- **Network topology** — nodes connect to each other over HTTP/HTTPS endpoints.
- **Membership** — nodes join and leave the cluster via `sutarti cluster`.

Mesh mode is enabled with `--mode mesh`. In mesh mode, nodes discover each other, share registries, and coordinate execution.

## Prerequisites

- The toolchain installed
- Multiple machines (or containers) that can reach each other over HTTP/HTTPS
- A shared `--mesh-id` for the cluster
- For HTTPS: certificates (or `--generate-cert` for local testing)

## Step-by-Step Workflow

### 1. Start the first mesh node

```bash
sutarti start --mode mesh --mesh-id my-cluster --node-id node-1
```

### 2. Start additional nodes

```bash
# On another machine
sutarti start --mode mesh --mesh-id my-cluster --node-id node-2 \
  --endpoint http://node-2-host:8080
```

### 3. List cluster members

```bash
sutarti cluster list
```

This shows all nodes currently in the mesh.

### 4. Join a peer

```bash
sutarti cluster join node-2 http://node-2-host:8080
```

This adds a peer to the cluster.

### 5. Leave the mesh

```bash
sutarti cluster leave
```

This removes the current node from the cluster.

### 6. Secure the mesh (HTTPS)

```bash
# With existing certificates
sutarti start --mode mesh --mesh-id my-cluster --node-id node-1 \
  --cert server.crt --key server.key

# Auto-generate a self-signed cert for local testing
sutarti start --mode mesh --mesh-id my-cluster --node-id node-1 --generate-cert
```

## Example: Two-Node Mesh

```bash
# Node 1
sutarti start --mode mesh --mesh-id demo --node-id node-1

# Node 2
sutarti start --mode mesh --mesh-id demo --node-id node-2 \
  --endpoint http://192.168.1.20:8080

# From node 1, join node 2
sutarti cluster join node-2 http://192.168.1.20:8080

# Verify membership
sutarti cluster list
```

## Best Practices

- **Use stable node IDs** — `--node-id` should be consistent across restarts for reliable membership.
- **Use a shared mesh ID** — all nodes must use the same `--mesh-id` to form a cluster.
- **Secure with HTTPS** — use `--cert`/`--key` in production; `--generate-cert` only for local testing.
- **Use `--insecure` carefully** — it skips SSL verification; only use with self-signed certs you trust.
- **Monitor membership** — run `sutarti cluster list` and `sutarti health` regularly.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Nodes can't form a cluster | Verify all nodes share the same `--mesh-id` |
| Join fails | Check the peer endpoint is reachable over HTTP/HTTPS |
| SSL errors | Use `--cert`/`--key`, or `--insecure` for trusted self-signed certs |
| Node drops from cluster | Check network connectivity and `sutarti health` |

## Performance Considerations

- Mesh mode adds network overhead — size the cluster to your workload.
- Use `--output-format json` for machine-readable cluster status.
- Monitor `sutarti observe --filter mesh` for mesh-related events.

## Advanced Topics

- [Distributed Execution Guide](distributed-execution.md) — running workloads on meshes
- [Registry Guide](registry.md) — sharing registries across nodes
- [Observability Guide](observability.md) — monitoring mesh health

## See Also

- Related CLI commands: `sutarti start --mode mesh`, `sutarti cluster list/join/leave`, `sutarti health`
- Related guides: [Distributed Execution](distributed-execution.md), [Registry](registry.md)
- Reference: [Sutarti Cluster Commands](../user/sutarti/05-cluster-commands.md), [Sutarti Runtime Commands](../user/sutarti/02-runtime-commands.md)
- Examples: [Sutarti CLI](../cli/sutarti/index.md)
