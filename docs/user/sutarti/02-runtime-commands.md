# Runtime Commands: Start, Stop, Status

This guide covers the fundamental runtime lifecycle commands: `start`, `stop`, and `status`.

## `sutarti start` - Start the Runtime

Initializes and starts the Sutarti runtime with health checks and initialization.

### Synopsis

```bash
sutarti [GLOBAL_OPTIONS] start [OPTIONS]
```

### Options

| Option | Value | Required | Description |
|--------|-------|----------|-------------|
| `--endpoint` | `http://host:port` | No | HTTP endpoint for REST API and mesh discovery |

### Global Options

Supports all [global options](01-getting-started.md#global-options):
- `--mode` (standalone|mesh)
- `--node-id` (string)
- `--mesh-id` (string, required for mesh mode)
- `--output` (text|json|yaml)

### Return Value (JSON)

```json
{
  "status": "started",
  "node_id": "node-abc123",
  "runtime_mode": "STANDALONE",
  "health_status": "HEALTHY",
  "startup_time": "2026-08-26T10:30:45.123456Z",
  "endpoints": {
    "http": "http://localhost:8000"
  }
}
```

### Examples

#### Example 1: Start in Standalone Mode (Default)

```bash
$ sutarti start
```

**Output**:
```
{'status': 'started', 'node_id': 'node-xyz789', 'runtime_mode': 'STANDALONE', 'health_status': 'HEALTHY', 'startup_time': '2026-08-26T10:30:45.123456Z', 'endpoints': {'http': 'http://localhost:8000'}}
```

#### Example 2: Start in Standalone Mode with Custom Endpoint (JSON Output)

```bash
$ sutarti --output json start --endpoint http://localhost:8080
```

**Output**:
```json
{
  "endpoints": {
    "http": "http://localhost:8080"
  },
  "health_status": "HEALTHY",
  "node_id": "node-xyz789",
  "runtime_mode": "STANDALONE",
  "startup_time": "2026-08-26T10:30:45.123456Z",
  "status": "started"
}
```

#### Example 3: Start in Mesh Mode with Custom Node ID

```bash
$ sutarti --mode mesh --mesh-id production-cluster --node-id worker-1 --output json start --endpoint http://192.168.1.100:9000
```

**Output**:
```json
{
  "endpoints": {
    "http": "http://192.168.1.100:9000"
  },
  "health_status": "HEALTHY",
  "mesh_id": "production-cluster",
  "node_id": "worker-1",
  "runtime_mode": "MESH",
  "startup_time": "2026-08-26T10:30:45.123456Z",
  "status": "started"
}
```

#### Example 4: Start with YAML Output

```bash
$ sutarti --output yaml start --endpoint http://localhost:8080
```

**Output**:
```yaml
endpoints:
  http: http://localhost:8080
health_status: HEALTHY
node_id: node-xyz789
runtime_mode: STANDALONE
startup_time: 2026-08-26T10:30:45.123456Z
status: started
```

### Health Gates

The runtime validates the following conditions before starting:

1. **Chorais Available**: Chorais runtime hub must be initialized
2. **Registry Initialized**: Local registry must be accessible
3. **Observability Enabled**: Event logging system must be ready

If any health gate fails, the startup returns with `health_status: DEGRADED` or `UNHEALTHY`.

### Error Cases

| Error | Cause | Resolution |
|-------|-------|-----------|
| `Error starting runtime: Chorais not available` | Chorais runtime not initialized | Ensure Chorais is installed and initialized |
| `Error starting runtime: Registry initialization failed` | Registry system failed | Check registry configuration and permissions |
| `Error starting runtime: --mesh-id required for mesh mode` | Mesh mode without mesh ID | Provide `--mesh-id` when using `--mode mesh` |

---

## `sutarti stop` - Stop the Runtime

Gracefully shuts down the runtime, flushing all pending operations.

### Synopsis

```bash
sutarti [GLOBAL_OPTIONS] stop
```

### Options

None (command-specific options)

### Global Options

Supports `--output` (text|json|yaml) for controlling output format.

### Return Value (JSON)

```json
{
  "status": "stopped",
  "node_id": "node-abc123",
  "runtime_mode": "STANDALONE",
  "uptime_seconds": 123.45,
  "executions_completed": 5,
  "observability_events_flushed": 42
}
```

### Examples

#### Example 1: Stop Runtime (Text Output)

```bash
$ sutarti stop
```

**Output**:
```
{'status': 'stopped', 'node_id': 'node-xyz789', 'runtime_mode': 'STANDALONE', 'uptime_seconds': 123.45, 'executions_completed': 5, 'observability_events_flushed': 42}
```

#### Example 2: Stop Runtime (JSON Output)

```bash
$ sutarti --output json stop
```

**Output**:
```json
{
  "executions_completed": 5,
  "node_id": "node-xyz789",
  "observability_events_flushed": 42,
  "runtime_mode": "STANDALONE",
  "status": "stopped",
  "uptime_seconds": 123.45
}
```

#### Example 3: Stop Runtime in Mesh Mode

```bash
$ sutarti --mode mesh --node-id worker-1 --output json stop
```

**Output**:
```json
{
  "executions_completed": 12,
  "mesh_announcement": "node-worker-1 leaving cluster",
  "node_id": "worker-1",
  "observability_events_flushed": 156,
  "runtime_mode": "MESH",
  "status": "stopped",
  "uptime_seconds": 456.78
}
```

### Behavior

1. Stops accepting new execution requests
2. Waits for in-flight executions to complete (with timeout)
3. Flushes observability log
4. In mesh mode: Announces departure to cluster
5. Releases all resources

### Error Cases

| Error | Cause | Resolution |
|-------|-------|-----------|
| `Runtime not running` | No active runtime | Start runtime first with `sutarti start` |
| `Error stopping runtime: Timeout waiting for executions` | Executions taking too long | Wait longer or force kill |

---

## `sutarti status` - Check Runtime Status

Displays the current health, state, and convergence status of the runtime.

### Synopsis

```bash
sutarti [GLOBAL_OPTIONS] status
```

### Options

None (command-specific options)

### Global Options

Supports `--output` (text|json|yaml) for controlling output format.

### Return Value (JSON)

```json
{
  "node_id": "node-abc123",
  "health_status": "HEALTHY",
  "runtime_mode": "STANDALONE",
  "uptime_seconds": 234.56,
  "started_at": "2026-08-26T10:30:45.123456Z",
  "active_executions": 2,
  "completed_executions": 15,
  "registry": {
    "local_entries": 42,
    "distributed_entries": 42,
    "convergence_status": "converged"
  },
  "observability": {
    "event_count": 127,
    "last_event_timestamp": "2026-08-26T10:35:22.654321Z"
  },
  "mesh": {
    "cluster_members": 1,
    "mesh_id": null,
    "peer_nodes": []
  }
}
```

### Examples

#### Example 1: Check Status (Text Output)

```bash
$ sutarti status
```

**Output**:
```
{'node_id': 'node-xyz789', 'health_status': 'HEALTHY', 'runtime_mode': 'STANDALONE', 'uptime_seconds': 234.56, 'started_at': '2026-08-26T10:30:45.123456Z', 'active_executions': 0, 'completed_executions': 15, 'registry': {'local_entries': 42, 'distributed_entries': 42, 'convergence_status': 'converged'}, 'observability': {'event_count': 127, 'last_event_timestamp': '2026-08-26T10:35:22.654321Z'}, 'mesh': {'cluster_members': 1, 'mesh_id': None, 'peer_nodes': []}}
```

#### Example 2: Check Status (JSON Output)

```bash
$ sutarti --output json status
```

**Output**:
```json
{
  "active_executions": 0,
  "completed_executions": 15,
  "health_status": "HEALTHY",
  "mesh": {
    "cluster_members": 1,
    "mesh_id": null,
    "peer_nodes": []
  },
  "node_id": "node-xyz789",
  "observability": {
    "event_count": 127,
    "last_event_timestamp": "2026-08-26T10:35:22.654321Z"
  },
  "registry": {
    "convergence_status": "converged",
    "distributed_entries": 42,
    "local_entries": 42
  },
  "runtime_mode": "STANDALONE",
  "started_at": "2026-08-26T10:30:45.123456Z",
  "uptime_seconds": 234.56
}
```

#### Example 3: Check Status in Mesh Mode

```bash
$ sutarti --mode mesh --node-id worker-1 --mesh-id production-cluster --output json status
```

**Output**:
```json
{
  "active_executions": 3,
  "completed_executions": 47,
  "health_status": "HEALTHY",
  "mesh": {
    "cluster_members": 3,
    "mesh_id": "production-cluster",
    "peer_nodes": [
      {
        "node_id": "worker-2",
        "health_status": "HEALTHY",
        "last_heartbeat": "2026-08-26T10:35:20.123456Z"
      },
      {
        "node_id": "worker-3",
        "health_status": "HEALTHY",
        "last_heartbeat": "2026-08-26T10:35:21.987654Z"
      }
    ]
  },
  "node_id": "worker-1",
  "observability": {
    "event_count": 453,
    "last_event_timestamp": "2026-08-26T10:35:22.654321Z"
  },
  "registry": {
    "convergence_status": "converged",
    "distributed_entries": 127,
    "local_entries": 127,
    "propagation_lag_ms": 45
  },
  "runtime_mode": "MESH",
  "started_at": "2026-08-26T10:30:00.000000Z",
  "uptime_seconds": 342.78
}
```

#### Example 4: Check Status (YAML Output)

```bash
$ sutarti --output yaml status
```

**Output**:
```yaml
active_executions: 0
completed_executions: 15
health_status: HEALTHY
mesh:
  cluster_members: 1
  mesh_id: null
  peer_nodes: []
node_id: node-xyz789
observability:
  event_count: 127
  last_event_timestamp: 2026-08-26T10:35:22.654321Z
registry:
  convergence_status: converged
  distributed_entries: 42
  local_entries: 42
runtime_mode: STANDALONE
started_at: 2026-08-26T10:30:45.123456Z
uptime_seconds: 234.56
```

### Health Status Values

| Status | Meaning |
|--------|---------|
| `INITIALIZING` | Runtime is starting up |
| `HEALTHY` | All systems operational, no issues |
| `DEGRADED` | Some systems have issues but runtime is still functional |
| `UNHEALTHY` | Critical issues, runtime may not function properly |
| `SHUTTING_DOWN` | Runtime is being stopped |

### Convergence Status

In mesh mode, the registry may report:
- `converged`: All mesh nodes have synchronized registries
- `converging`: Registry synchronization in progress
- `diverged`: Registry differences detected (eventual consistency will resolve)

### Error Cases

| Error | Cause | Resolution |
|-------|-------|-----------|
| `Runtime not running` | No active runtime | Start runtime first with `sutarti start` |

---

## See Also

- [Getting Started](01-getting-started.md)
- [Execution Commands](03-execution-commands.md)
- [Observability Commands](06-observability-commands.md)
- [Command Reference](07-reference.md)
