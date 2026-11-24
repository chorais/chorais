# Cluster Commands: Mesh Management

This guide covers cluster management commands: `cluster join` and `cluster leave`.

## Overview

Sutarti's mesh clustering lets a node record membership of a mesh cluster and track its peers. The cluster commands manage node membership in the mesh.

- **`cluster join`**: Record a peer node in this node's mesh membership
- **`cluster leave`**: Clear mesh membership and return to a single-node membership

> **Authentication:** governed commands require an authenticated operator with the server — either a browser session (`POST /auth/login`) or a CLI API token acquired with `sutarti login` (see [CLI authentication](../../cli/sutarti/index.md#authentication)).

---

## `sutarti cluster join` - Join Mesh Cluster

Records a peer node in this node's mesh membership. The join is recorded locally: the peer is added to the node's `mesh_peers` registry and `cluster_membership` set, with a truthful `unknown` health state until real presence data is observed from the peer.

### Synopsis

```bash
sutarti [GLOBAL_OPTIONS] cluster join PEER_NODE PEER_ENDPOINT
```

### Arguments

| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `PEER_NODE` | string | Yes | Node ID of the peer (e.g., "node-1", "worker-1") |
| `PEER_ENDPOINT` | URL | Yes | HTTP endpoint of the peer (e.g., "http://192.168.1.100:8000") |

### Global Options

The node must be running in mesh mode:
- `--mode` (must be `mesh`)
- `--mesh-id` (cluster ID)
- `--node-id` (optional, auto-generated if not provided)
- `--output` (text|json|yaml)

### Return Value (JSON)

The join result reports the join status, the peer recorded, and the resulting local cluster size:

```json
{
  "status": "joined",
  "peer_node_id": "node-xyz789",
  "cluster_size": 2,
  "timestamp": "2026-08-26T10:40:00.123456"
}
```

The peer's health is recorded as `unknown` until the runtime observes real presence data from the peer.

### What join does and does not do

The current join pathway records the peer locally. It does **not**:

- contact the peer node or perform a join handshake;
- automatically synchronise registry entries with the peer;
- publish presence to the peer.

Registry sharing between nodes is performed explicitly with the registry commands (`registry snapshot`, `registry merge`, `registry export`) — see [Registry Commands](04-registry-commands.md).

### Examples

#### Join a mesh cluster

```bash
$ sutarti --mode mesh --mesh-id production-cluster --node-id node-2 cluster join node-1 http://192.168.1.100:8000
```

**Output**:
```
{'status': 'joined', 'peer_node_id': 'node-1', 'cluster_size': 2, 'timestamp': '2026-08-26T10:40:00.123456'}
```

#### Join (JSON output)

```bash
$ sutarti --mode mesh --mesh-id production-cluster --node-id worker-2 --output json cluster join worker-1 http://node1.example.com:9000
```

**Output**:
```json
{
  "status": "joined",
  "peer_node_id": "worker-1",
  "cluster_size": 2,
  "timestamp": "2026-08-26T10:40:00.123456"
}
```

### Error Cases

| Error | Cause | Resolution |
|-------|-------|-----------|
| `Runtime not running` | No server at the target endpoint | Start the server with `sutarti start` |
| `Not in mesh mode` (`status: error`) | Node not started in mesh mode | Start with `--mode mesh` and a `--mesh-id` |

---

## `sutarti cluster leave` - Leave Mesh Cluster

Clears this node's mesh membership: recorded peers are removed and the membership returns to this node only.

### Synopsis

```bash
sutarti [GLOBAL_OPTIONS] cluster leave
```

### Options

None (command-specific options)

### Global Options

Supports `--output` (text|json|yaml) for output format. The node must be in mesh mode.

### Return Value (JSON)

```json
{
  "status": "left",
  "node_id": "node-abc123",
  "timestamp": "2026-08-26T10:45:30.123456"
}
```

### What leave does and does not do

The current leave pathway clears local membership state. It does not broadcast a departure announcement to peers — peers retain their own recorded membership until they observe real departure (or their operators issue `cluster leave` / registry reconciliation).

### Examples

#### Leave the mesh cluster

```bash
$ sutarti --mode mesh --node-id worker-1 cluster leave
```

**Output**:
```
{'status': 'left', 'node_id': 'worker-1', 'timestamp': '2026-08-26T10:45:30.123456'}
```

#### Leave and immediately stop

```bash
$ sutarti --mode mesh --node-id worker-3 cluster leave && sutarti stop
```

### Error Cases

| Error | Cause | Resolution |
|-------|-------|-----------|
| `Runtime not running` | No server at the target endpoint | Start the server with `sutarti start` |
| `Not in mesh mode` (`status: error`) | Node not started in mesh mode | Start with `--mode mesh` and a `--mesh-id` |

---

## Cluster Operations Workflows

### Workflow 1: Bootstrap a New Cluster

```bash
#!/bin/bash

# Node 1: Start as first node in new cluster
echo "Starting bootstrap node..."
sutarti --mode mesh --mesh-id my-cluster --node-id bootstrap \
  --endpoint http://bootstrap.internal:8000 start

# Node 2: Start and record membership of the bootstrap node
echo "Starting worker node 1..."
sutarti --mode mesh --mesh-id my-cluster --node-id worker-1 \
  --endpoint http://worker1.internal:8000 start
sutarti --mode mesh --node-id worker-1 \
  cluster join bootstrap http://bootstrap.internal:8000

# Share registry state explicitly (registry sharing is a separate step)
sutarti --mode mesh --node-id bootstrap registry snapshot --output-file bootstrap-snap.json
sutarti --mode mesh --node-id worker-1 registry merge bootstrap-snap.json

# Verify cluster status
echo "Checking cluster status..."
for node in bootstrap worker-1; do
  echo "=== $node ==="
  sutarti --mode mesh --node-id $node status
done
```

### Workflow 2: Rolling Cluster Updates

```bash
#!/bin/bash

CLUSTER_ID="production-cluster"
NODES=("worker-1" "worker-2" "worker-3")

for NODE in "${NODES[@]}"; do
  echo "Updating $NODE..."
  
  # Leave cluster
  sutarti --mode mesh --node-id $NODE cluster leave
  
  # Stop old version
  sutarti --node-id $NODE stop
  
  # Update node (e.g., deploy new code)
  # ... deployment steps ...
  
  # Start new version
  sutarti --mode mesh --mesh-id $CLUSTER_ID --node-id $NODE start
  
  # Rejoin cluster
  sutarti --mode mesh --node-id $NODE \
    cluster join worker-1 http://worker-1.internal:8000
  
  sutarti --node-id $NODE status
done
```

### Workflow 3: Planned Cluster Decommission

```bash
#!/bin/bash

NODES=("stage-1" "stage-2" "stage-3")

# Gracefully shut down each node
for NODE in "${NODES[@]}"; do
  echo "Decommissioning $NODE..."
  sutarti --mode mesh --node-id $NODE cluster leave
  sutarti --node-id $NODE stop
  sleep 2
done

echo "Cluster decommissioned"
```

---

## Cluster Monitoring

### Check Cluster Membership

```bash
# From any node in cluster
$ sutarti status
```

### Observe Mesh Events

```bash
# Observe mesh events (joins and departures are recorded as events)
$ sutarti observe --filter "mesh" --tail 20
```

### Verify Registry Convergence

```bash
#!/bin/bash

# Take snapshots from all nodes
for node in worker-1 worker-2 worker-3; do
  sutarti --node-id $node registry snapshot --output-file $node-snap.json
done

# Compare hashes
echo "Registry hashes:"
for node in worker-1 worker-2 worker-3; do
  echo -n "$node: "
  grep '"content_hash"' $node-snap.json
done
```

---

## See Also

- [Getting Started](01-getting-started.md)
- [Runtime Commands](02-runtime-commands.md)
- [Registry Commands](04-registry-commands.md)
- [Observability Commands](06-observability-commands.md)
- [Command Reference](07-reference.md)
