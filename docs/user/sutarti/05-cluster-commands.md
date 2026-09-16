# Cluster Commands: Mesh Management

This guide covers cluster management commands: `cluster join` and `cluster leave`.

## Overview

Sutarti's mesh clustering allows multiple nodes to coordinate and share registry state. The cluster commands manage node membership in the mesh.

- **`cluster join`**: Add this node to an existing mesh cluster
- **`cluster leave`**: Remove this node from the mesh cluster

---

## `sutarti cluster join` - Join Mesh Cluster

Joins an existing mesh cluster by connecting to a peer node.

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

Must include `--mode mesh` and `--mesh-id` to work properly:
- `--mode` (must be `mesh`)
- `--mesh-id` (cluster ID to join)
- `--node-id` (optional, auto-generated if not provided)
- `--output` (text|json|yaml)

### Return Value (JSON)

```json
{
  "status": "joined",
  "node_id": "node-abc123",
  "peer_node_id": "node-xyz789",
  "peer_endpoint": "http://192.168.1.100:8000",
  "mesh_id": "production-cluster",
  "cluster_members": 3,
  "join_timestamp": "2026-08-26T10:40:00.123456Z",
  "registry_sync": {
    "entries_imported": 12,
    "sync_duration_ms": 456
  },
  "presence": {
    "node_id": "node-abc123",
    "health_status": "HEALTHY",
    "heartbeat_interval_seconds": 5
  }
}
```

### Examples

#### Example 1: Join Mesh Cluster (Basic)

```bash
$ sutarti --mode mesh --mesh-id production-cluster --node-id node-2 cluster join node-1 http://192.168.1.100:8000
```

**Prerequisites**:
- Peer node (node-1) must be running in mesh mode
- Both nodes must specify the same `--mesh-id`

**Output**:
```
{'status': 'joined', 'node_id': 'node-2', 'peer_node_id': 'node-1', 'peer_endpoint': 'http://192.168.1.100:8000', 'mesh_id': 'production-cluster', 'cluster_members': 2, 'join_timestamp': '2026-08-26T10:40:00.123456Z', 'registry_sync': {'entries_imported': 12, 'sync_duration_ms': 456}, 'presence': {'node_id': 'node-2', 'health_status': 'HEALTHY', 'heartbeat_interval_seconds': 5}}
```

#### Example 2: Join Mesh Cluster (JSON Output)

```bash
$ sutarti --mode mesh --mesh-id production-cluster --node-id worker-2 --output json cluster join worker-1 http://node1.example.com:9000
```

**Output**:
```json
{
  "cluster_members": 2,
  "join_timestamp": "2026-08-26T10:40:00.123456Z",
  "mesh_id": "production-cluster",
  "node_id": "worker-2",
  "peer_endpoint": "http://node1.example.com:9000",
  "peer_node_id": "worker-1",
  "presence": {
    "health_status": "HEALTHY",
    "heartbeat_interval_seconds": 5,
    "node_id": "worker-2"
  },
  "registry_sync": {
    "entries_imported": 12,
    "sync_duration_ms": 456
  },
  "status": "joined"
}
```

#### Example 3: Join Existing 3-Node Cluster

```bash
$ sutarti --mode mesh --mesh-id production-cluster --node-id worker-3 --endpoint http://worker3.internal:9000 --output json cluster join worker-1 http://worker1.internal:9000
```

**Output**:
```json
{
  "cluster_members": 3,
  "join_timestamp": "2026-08-26T10:40:15.234567Z",
  "mesh_id": "production-cluster",
  "node_id": "worker-3",
  "peer_endpoint": "http://worker1.internal:9000",
  "peer_node_id": "worker-1",
  "peer_discovery": {
    "discovered_peers": [
      {
        "health_status": "HEALTHY",
        "node_id": "worker-1",
        "last_heartbeat": "2026-08-26T10:40:14.000000Z"
      },
      {
        "health_status": "HEALTHY",
        "node_id": "worker-2",
        "last_heartbeat": "2026-08-26T10:40:13.500000Z"
      }
    ],
    "discovery_timestamp": "2026-08-26T10:40:15.100000Z"
  },
  "presence": {
    "health_status": "HEALTHY",
    "heartbeat_interval_seconds": 5,
    "node_id": "worker-3"
  },
  "registry_sync": {
    "entries_imported": 47,
    "sync_duration_ms": 1230
  },
  "status": "joined"
}
```

#### Example 4: Join with Custom Endpoint (YAML)

```bash
$ sutarti --mode mesh --mesh-id staging-cluster --node-id staging-worker-1 --endpoint http://staging-worker1.internal:8000 --output yaml cluster join bootstrap-node http://bootstrap-node.internal:8000
```

**Output**:
```yaml
cluster_members: 2
join_timestamp: 2026-08-26T10:40:00.123456Z
mesh_id: staging-cluster
node_id: staging-worker-1
peer_endpoint: http://bootstrap-node.internal:8000
peer_node_id: bootstrap-node
presence:
  health_status: HEALTHY
  heartbeat_interval_seconds: 5
  node_id: staging-worker-1
registry_sync:
  entries_imported: 8
  sync_duration_ms: 234
status: joined
```

### Join Process

1. **Handshake**: Establish connection with peer node
2. **Validation**: Verify mesh ID matches
3. **Discovery**: Get list of other cluster members
4. **Registry Sync**: Import registry entries from peer
5. **Presence Publication**: Announce self to cluster
6. **Convergence**: Wait for registry to converge

### Error Cases

| Error | Cause | Resolution |
|-------|-------|-----------|
| `--mode mesh not specified` | Not in mesh mode | Use `--mode mesh` when joining |
| `--mesh-id not provided` | Mesh ID missing | Provide `--mesh-id cluster-name` |
| `Connection refused to peer_endpoint` | Peer not reachable | Verify peer is running and endpoint is correct |
| `Mesh ID mismatch` | Peer has different mesh ID | Ensure both nodes use same `--mesh-id` |
| `Error joining cluster: Timeout` | Sync took too long | Check network connectivity and peer health |

---

## `sutarti cluster leave` - Leave Mesh Cluster

Removes this node from the mesh cluster gracefully.

### Synopsis

```bash
sutarti [GLOBAL_OPTIONS] cluster leave
```

### Options

None (command-specific options)

### Global Options

Supports `--output` (text|json|yaml) for output format. Node must be in mesh mode and currently in cluster.

### Return Value (JSON)

```json
{
  "status": "left",
  "node_id": "node-abc123",
  "mesh_id": "production-cluster",
  "remaining_cluster_members": 2,
  "leave_timestamp": "2026-08-26T10:45:30.123456Z",
  "departure_announcement": "node-abc123 left cluster production-cluster",
  "registry_state": {
    "local_entries": 47,
    "distributed_entries": 47
  }
}
```

### Examples

#### Example 1: Leave Mesh Cluster (Text)

```bash
$ sutarti --mode mesh --node-id worker-1 cluster leave
```

**Output**:
```
{'status': 'left', 'node_id': 'worker-1', 'mesh_id': 'production-cluster', 'remaining_cluster_members': 2, 'leave_timestamp': '2026-08-26T10:45:30.123456Z', 'departure_announcement': 'worker-1 left cluster production-cluster', 'registry_state': {'local_entries': 47, 'distributed_entries': 47}}
```

#### Example 2: Leave Mesh Cluster (JSON)

```bash
$ sutarti --mode mesh --node-id worker-1 --output json cluster leave
```

**Output**:
```json
{
  "departure_announcement": "worker-1 left cluster production-cluster",
  "leave_timestamp": "2026-08-26T10:45:30.123456Z",
  "mesh_id": "production-cluster",
  "node_id": "worker-1",
  "registry_state": {
    "distributed_entries": 47,
    "local_entries": 47
  },
  "remaining_cluster_members": 2,
  "status": "left"
}
```

#### Example 3: Leave Mesh Cluster (YAML)

```bash
$ sutarti --mode mesh --node-id worker-2 --output yaml cluster leave
```

**Output**:
```yaml
departure_announcement: worker-2 left cluster production-cluster
leave_timestamp: 2026-08-26T10:45:35.654321Z
mesh_id: production-cluster
node_id: worker-2
registry_state:
  distributed_entries: 47
  local_entries: 47
remaining_cluster_members: 1
status: left
```

#### Example 4: Leave and Immediately Stop

```bash
$ sutarti --mode mesh --node-id worker-3 cluster leave && sutarti stop
```

**Output**:
```
{'status': 'left', ...}
{'status': 'stopped', ...}
```

### Leave Process

1. **Announcement**: Broadcast departure to cluster
2. **Cleanup**: Clear distributed registry entries (optional)
3. **Shutdown**: Disconnect from mesh
4. **Confirmation**: Return status

### Error Cases

| Error | Cause | Resolution |
|-------|-------|-----------|
| `Runtime not in mesh mode` | Node not in mesh | Must start with `--mode mesh` |
| `Not currently in cluster` | Node not joined to any cluster | Join cluster first with `cluster join` |
| `Error leaving cluster: Timeout` | Announcement didn't complete | Wait a moment and try again |

---

## Cluster Operations Workflows

### Workflow 1: Bootstrap a New Cluster

```bash
#!/bin/bash

# Node 1: Start as first node in new cluster
echo "Starting bootstrap node..."
sutarti --mode mesh --mesh-id my-cluster --node-id bootstrap \
  --endpoint http://bootstrap.internal:8000 start

# Node 2: Join the cluster
echo "Starting worker node 1..."
sutarti --mode mesh --mesh-id my-cluster --node-id worker-1 \
  --endpoint http://worker1.internal:8000 start
sutarti --mode mesh --node-id worker-1 \
  cluster join bootstrap http://bootstrap.internal:8000

# Node 3: Join the cluster
echo "Starting worker node 2..."
sutarti --mode mesh --mesh-id my-cluster --node-id worker-2 \
  --endpoint http://worker2.internal:8000 start
sutarti --mode mesh --node-id worker-2 \
  cluster join bootstrap http://bootstrap.internal:8000

# Verify convergence
echo "Checking cluster status..."
for node in bootstrap worker-1 worker-2; do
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
  
  # Wait for convergence
  sleep 5
  sutarti --node-id $NODE status
done
```

### Workflow 3: Planned Cluster Decommission

```bash
#!/bin/bash

CLUSTER_ID="staging-cluster"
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

### Workflow 4: Dynamic Node Discovery

```bash
#!/bin/bash

# Start first node
node1="node-1"
ep1="http://node-1.internal:8000"

sutarti --mode mesh --mesh-id prod --node-id $node1 \
  --endpoint $ep1 start

# Join with second node
node2="node-2"
ep2="http://node-2.internal:8000"

sutarti --mode mesh --mesh-id prod --node-id $node2 \
  --endpoint $ep2 start
sutarti --mode mesh --node-id $node2 cluster join $node1 $ep1

# Check what nodes discovered
sutarti --mode mesh --node-id $node2 status | grep peer_nodes
```

---

## Cluster Monitoring

### Check Cluster Membership

```bash
# From any node in cluster
$ sutarti status | grep -A 10 '"mesh"'
```

### Monitor Heartbeat

```bash
# Observe heartbeat events
$ sutarti observe --filter "heartbeat" --tail 20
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
