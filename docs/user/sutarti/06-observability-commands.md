# Observability Commands: Health and Event Monitoring

This guide covers observability commands: `health` and `observe`.

## Overview

Sutarti provides comprehensive monitoring and debugging capabilities:

- **`health`**: Detailed health check and system diagnostics
- **`observe`**: Stream and filter runtime events for debugging

---

## `sutarti health` - Detailed Health Check

Performs a comprehensive health check of the runtime and returns detailed diagnostics.

### Synopsis

```bash
sutarti [GLOBAL_OPTIONS] health
```

### Options

None (command-specific options)

### Global Options

Supports all [global options](01-getting-started.md#global-options):
- `--mode` (standalone|mesh)
- `--node-id` (string)
- `--mesh-id` (string)
- `--output` (text|json|yaml)

### Return Value (JSON)

```json
{
  "health_status": "HEALTHY",
  "node_id": "node-abc123",
  "timestamp": "2026-08-26T10:50:00.123456Z",
  "uptime_seconds": 600.123,
  "checks": {
    "chorais_integration": {
      "status": "PASS",
      "message": "Chorais runtime hub operational",
      "latency_ms": 2.3
    },
    "local_registry": {
      "status": "PASS",
      "message": "Local registry accessible",
      "entries": 42
    },
    "distributed_registry": {
      "status": "PASS",
      "message": "Distributed registry operational",
      "convergence": "converged",
      "entries": 42
    },
    "observability": {
      "status": "PASS",
      "message": "Observability system operational",
      "event_count": 234
    },
    "mesh_connectivity": {
      "status": "PASS",
      "message": "Mesh cluster operational",
      "peer_count": 2,
      "unreachable_peers": 0
    },
    "resource_usage": {
      "status": "PASS",
      "message": "Resource usage within limits",
      "memory_usage_mb": 128.5,
      "cpu_usage_percent": 15.3,
      "active_executions": 2
    }
  },
  "summary": {
    "checks_passed": 6,
    "checks_failed": 0,
    "checks_warning": 0,
    "overall_health_score": 1.0
  },
  "recommendations": []
}
```

### Examples

#### Example 1: Basic Health Check (Text)

```bash
$ sutarti health
```

**Output**:
```
{'health_status': 'HEALTHY', 'node_id': 'node-xyz789', 'timestamp': '2026-08-26T10:50:00.123456Z', 'uptime_seconds': 600.123, 'checks': {'chorais_integration': {'status': 'PASS', 'message': 'Chorais runtime hub operational', 'latency_ms': 2.3}, ...}, 'summary': {'checks_passed': 6, 'checks_failed': 0, 'checks_warning': 0, 'overall_health_score': 1.0}, 'recommendations': []}
```

#### Example 2: Health Check with JSON Output

```bash
$ sutarti --output json health
```

**Output**:
```json
{
  "checks": {
    "chorais_integration": {
      "latency_ms": 2.3,
      "message": "Chorais runtime hub operational",
      "status": "PASS"
    },
    "distributed_registry": {
      "convergence": "converged",
      "entries": 42,
      "message": "Distributed registry operational",
      "status": "PASS"
    },
    "local_registry": {
      "entries": 42,
      "message": "Local registry accessible",
      "status": "PASS"
    },
    "mesh_connectivity": {
      "message": "Mesh cluster operational",
      "peer_count": 2,
      "status": "PASS",
      "unreachable_peers": 0
    },
    "observability": {
      "event_count": 234,
      "message": "Observability system operational",
      "status": "PASS"
    },
    "resource_usage": {
      "active_executions": 2,
      "cpu_usage_percent": 15.3,
      "memory_usage_mb": 128.5,
      "message": "Resource usage within limits",
      "status": "PASS"
    }
  },
  "health_status": "HEALTHY",
  "node_id": "node-xyz789",
  "recommendations": [],
  "summary": {
    "checks_failed": 0,
    "checks_passed": 6,
    "checks_warning": 0,
    "overall_health_score": 1.0
  },
  "timestamp": "2026-08-26T10:50:00.123456Z",
  "uptime_seconds": 600.123
}
```

#### Example 3: Health Check in Mesh Mode

```bash
$ sutarti --mode mesh --node-id worker-1 --output json health
```

**Output**:
```json
{
  "checks": {
    "chorais_integration": {
      "latency_ms": 3.2,
      "message": "Chorais runtime hub operational",
      "status": "PASS"
    },
    "distributed_registry": {
      "convergence": "converged",
      "entries": 127,
      "message": "Distributed registry operational",
      "propagation_lag_ms": 45,
      "status": "PASS"
    },
    "local_registry": {
      "entries": 127,
      "message": "Local registry accessible",
      "status": "PASS"
    },
    "mesh_connectivity": {
      "last_sync": "2026-08-26T10:49:55.000000Z",
      "message": "Mesh cluster operational",
      "peer_count": 2,
      "peer_health": {
        "worker-2": "HEALTHY",
        "worker-3": "HEALTHY"
      },
      "status": "PASS",
      "unreachable_peers": 0
    },
    "observability": {
      "event_count": 1234,
      "message": "Observability system operational",
      "status": "PASS"
    },
    "resource_usage": {
      "active_executions": 5,
      "cpu_usage_percent": 42.7,
      "memory_usage_mb": 256.8,
      "message": "Resource usage within limits",
      "status": "PASS"
    }
  },
  "health_status": "HEALTHY",
  "node_id": "worker-1",
  "recommendations": [],
  "summary": {
    "checks_failed": 0,
    "checks_passed": 6,
    "checks_warning": 0,
    "overall_health_score": 1.0
  },
  "timestamp": "2026-08-26T10:50:00.123456Z",
  "uptime_seconds": 3600.5
}
```

#### Example 4: Health Check with Warnings (YAML)

```bash
$ sutarti --output yaml health
```

**Output (with warnings)**:
```yaml
checks:
  chorais_integration:
    latency_ms: 15.2
    message: Chorais runtime hub operational
    status: PASS
  distributed_registry:
    convergence: converging
    entries: 42
    message: Registry convergence in progress
    propagation_lag_ms: 234
    status: WARNING
  local_registry:
    entries: 42
    message: Local registry accessible
    status: PASS
  mesh_connectivity:
    message: Mesh cluster operational
    peer_count: 2
    status: PASS
    unreachable_peers: 0
  observability:
    event_count: 234
    message: Observability system operational
    status: PASS
  resource_usage:
    active_executions: 8
    cpu_usage_percent: 72.1
    memory_usage_mb: 512.3
    message: CPU usage elevated
    status: WARNING
health_status: DEGRADED
node_id: node-xyz789
recommendations:
  - Check if workload can be distributed across more nodes
  - Monitor registry convergence progress
timestamp: 2026-08-26T10:50:00.123456Z
uptime_seconds: 600.123
summary:
  checks_failed: 0
  checks_passed: 4
  checks_warning: 2
  overall_health_score: 0.85
```

### Health Status Values

| Status | Meaning | Action |
|--------|---------|--------|
| `HEALTHY` | All checks pass | Normal operation |
| `DEGRADED` | Some non-critical issues | Monitor and investigate |
| `UNHEALTHY` | Critical issues | Immediate investigation required |

### Typical Health Checks

1. **Chorais Integration**: Connectivity to Chorais runtime hub
2. **Local Registry**: Accessibility of local registry
3. **Distributed Registry**: Mesh registry operational status and convergence
4. **Observability**: Event logging system operational
5. **Mesh Connectivity**: Peer connectivity and heartbeat status
6. **Resource Usage**: CPU, memory, and active execution limits

### Error Cases

| Error | Cause | Resolution |
|-------|-------|-----------|
| `Runtime not running` | No active runtime | Start runtime first with `sutarti start` |

---

## `sutarti observe` - Monitor Events

Streams and filters runtime events for debugging, monitoring, and troubleshooting.

### Synopsis

```bash
sutarti [GLOBAL_OPTIONS] observe [OPTIONS]
```

### Options

| Option | Value | Required | Default | Description |
|--------|-------|----------|---------|-------------|
| `--tail` | integer | No | 50 | Number of recent events to show |
| `--filter` | string | No | None | Filter events by type (substring match) |

### Global Options

Supports `--output` (text|json|yaml) for output format.

### Return Value (JSON)

```json
{
  "node_id": "node-abc123",
  "event_count": 5,
  "events": [
    {
      "timestamp": "2026-08-26T10:50:30.123456Z",
      "event_type": "startup",
      "component": "runtime",
      "level": "INFO",
      "message": "Runtime initialization started",
      "context": {
        "mode": "STANDALONE"
      }
    },
    {
      "timestamp": "2026-08-26T10:50:31.234567Z",
      "event_type": "registry_sync",
      "component": "distributed_registry",
      "level": "INFO",
      "message": "Registry synchronized",
      "context": {
        "entries_synced": 42
      }
    },
    {
      "timestamp": "2026-08-26T10:50:45.345678Z",
      "event_type": "execution_start",
      "component": "runtime",
      "level": "INFO",
      "message": "Chord execution started",
      "context": {
        "exec_id": "exec-001",
        "chord_file": "examples/hello.chord"
      }
    },
    {
      "timestamp": "2026-08-26T10:50:46.456789Z",
      "event_type": "execution_complete",
      "component": "runtime",
      "level": "INFO",
      "message": "Chord execution completed",
      "context": {
        "exec_id": "exec-001",
        "duration_ms": 1110
      }
    },
    {
      "timestamp": "2026-08-26T10:50:50.567890Z",
      "event_type": "health_check",
      "component": "runtime",
      "level": "INFO",
      "message": "Health check passed",
      "context": {
        "status": "HEALTHY"
      }
    }
  ]
}
```

### Examples

#### Example 1: Show Last 50 Events (Default)

```bash
$ sutarti observe
```

**Output** (text format):
```
{'node_id': 'node-xyz789', 'event_count': 50, 'events': [{...}, {...}, ...]}
```

#### Example 2: Show Last 10 Events (JSON)

```bash
$ sutarti --output json observe --tail 10
```

**Output**:
```json
{
  "event_count": 10,
  "events": [
    {
      "component": "runtime",
      "context": {
        "mode": "STANDALONE"
      },
      "event_type": "startup",
      "level": "INFO",
      "message": "Runtime initialization started",
      "timestamp": "2026-08-26T10:50:30.123456Z"
    },
    {
      "component": "distributed_registry",
      "context": {
        "entries_synced": 42
      },
      "event_type": "registry_sync",
      "level": "INFO",
      "message": "Registry synchronized",
      "timestamp": "2026-08-26T10:50:31.234567Z"
    },
    {
      "component": "runtime",
      "context": {
        "chord_file": "examples/hello.chord",
        "exec_id": "exec-001"
      },
      "event_type": "execution_start",
      "level": "INFO",
      "message": "Chord execution started",
      "timestamp": "2026-08-26T10:50:45.345678Z"
    }
  ],
  "node_id": "node-xyz789"
}
```

#### Example 3: Filter for Execution Events

```bash
$ sutarti --output json observe --filter execution --tail 20
```

**Output**:
```json
{
  "event_count": 4,
  "events": [
    {
      "component": "runtime",
      "context": {
        "chord_file": "examples/hello.chord",
        "exec_id": "exec-001"
      },
      "event_type": "execution_start",
      "level": "INFO",
      "message": "Chord execution started",
      "timestamp": "2026-08-26T10:50:45.345678Z"
    },
    {
      "component": "runtime",
      "context": {
        "duration_ms": 1110,
        "exec_id": "exec-001"
      },
      "event_type": "execution_complete",
      "level": "INFO",
      "message": "Chord execution completed",
      "timestamp": "2026-08-26T10:50:46.456789Z"
    },
    {
      "component": "runtime",
      "context": {
        "chord_file": "examples/data-analysis.chord",
        "exec_id": "exec-002"
      },
      "event_type": "execution_start",
      "level": "INFO",
      "message": "Chord execution started",
      "timestamp": "2026-08-26T10:50:48.123456Z"
    },
    {
      "component": "runtime",
      "context": {
        "duration_ms": 2340,
        "exec_id": "exec-002"
      },
      "event_type": "execution_complete",
      "level": "INFO",
      "message": "Chord execution completed",
      "timestamp": "2026-08-26T10:50:50.456789Z"
    }
  ],
  "node_id": "node-xyz789"
}
```

#### Example 4: Filter for Mesh Events

```bash
$ sutarti --mode mesh --node-id worker-1 --output json observe --filter mesh --tail 15
```

**Output**:
```json
{
  "event_count": 5,
  "events": [
    {
      "component": "mesh",
      "context": {
        "peer_node_id": "worker-2"
      },
      "event_type": "mesh_join",
      "level": "INFO",
      "message": "Peer node joined cluster",
      "timestamp": "2026-08-26T10:40:00.000000Z"
    },
    {
      "component": "mesh",
      "context": {
        "cluster_members": 2,
        "entries_merged": 42
      },
      "event_type": "mesh_sync",
      "level": "INFO",
      "message": "Mesh registry synchronized",
      "timestamp": "2026-08-26T10:40:01.000000Z"
    },
    {
      "component": "mesh",
      "context": {
        "cluster_members": 3,
        "peer_node_id": "worker-3"
      },
      "event_type": "mesh_join",
      "level": "INFO",
      "message": "Peer node joined cluster",
      "timestamp": "2026-08-26T10:40:15.000000Z"
    },
    {
      "component": "mesh",
      "context": {
        "peer_node_id": "worker-3"
      },
      "event_type": "mesh_heartbeat",
      "level": "DEBUG",
      "message": "Received heartbeat from peer",
      "timestamp": "2026-08-26T10:50:00.000000Z"
    },
    {
      "component": "mesh",
      "context": {
        "convergence_status": "converged"
      },
      "event_type": "mesh_convergence",
      "level": "INFO",
      "message": "Mesh registry converged",
      "timestamp": "2026-08-26T10:50:05.000000Z"
    }
  ],
  "node_id": "worker-1"
}
```

#### Example 5: Filter for Registry Events (YAML)

```bash
$ sutarti --output yaml observe --filter registry --tail 10
```

**Output**:
```yaml
event_count: 3
events:
  - component: distributed_registry
    context:
      entries_synced: 42
    event_type: registry_sync
    level: INFO
    message: Registry synchronized
    timestamp: 2026-08-26T10:50:31.234567Z
  - component: distributed_registry
    context:
      conflict_detected: false
      entries_merged: 5
    event_type: registry_merge
    level: INFO
    message: Registry merge completed
    timestamp: 2026-08-26T10:50:45.000000Z
  - component: distributed_registry
    context:
      convergence_status: converged
      propagation_lag_ms: 23
    event_type: registry_convergence
    level: INFO
    message: Registry convergence verified
    timestamp: 2026-08-26T10:50:50.000000Z
node_id: node-xyz789
```

#### Example 6: Monitor Errors Only

```bash
$ sutarti --output json observe --filter ERROR --tail 20
```

**Output**:
```json
{
  "event_count": 2,
  "events": [
    {
      "component": "runtime",
      "context": {
        "error": "Chord file not found",
        "exec_id": "exec-005"
      },
      "event_type": "execution_error",
      "level": "ERROR",
      "message": "Chord execution failed",
      "timestamp": "2026-08-26T10:51:00.123456Z"
    },
    {
      "component": "mesh",
      "context": {
        "peer_node_id": "worker-4",
        "reason": "connection timeout"
      },
      "event_type": "mesh_peer_unreachable",
      "level": "ERROR",
      "message": "Peer node unreachable",
      "timestamp": "2026-08-26T10:51:15.456789Z"
    }
  ],
  "node_id": "worker-1"
}
```

### Event Types

| Event Type | Component | Description |
|------------|-----------|-------------|
| `startup` | runtime | Runtime starting up |
| `shutdown` | runtime | Runtime shutting down |
| `execution_start` | runtime | Chord execution started |
| `execution_complete` | runtime | Chord execution completed |
| `execution_error` | runtime | Chord execution failed |
| `registry_sync` | distributed_registry | Registry synchronized |
| `registry_merge` | distributed_registry | Registry merge operation |
| `registry_convergence` | distributed_registry | Registry convergence verified |
| `mesh_join` | mesh | Peer joined cluster |
| `mesh_leave` | mesh | Peer left cluster |
| `mesh_sync` | mesh | Mesh registry synchronized |
| `mesh_heartbeat` | mesh | Heartbeat from peer |
| `mesh_peer_unreachable` | mesh | Peer unreachable |
| `health_check` | runtime | Health check completed |

### Event Levels

| Level | Meaning |
|-------|---------|
| `DEBUG` | Detailed debug information |
| `INFO` | General informational message |
| `WARNING` | Warning, potential issue |
| `ERROR` | Error condition |
| `CRITICAL` | Critical error |

### Filter Examples

```bash
# Execution events
sutarti observe --filter execution

# Mesh events
sutarti observe --filter mesh

# Errors
sutarti observe --filter ERROR

# Heartbeats
sutarti observe --filter heartbeat

# Registry
sutarti observe --filter registry

# Convergence
sutarti observe --filter convergence

# Startup/shutdown
sutarti observe --filter startup
sutarti observe --filter shutdown
```

### Error Cases

| Error | Cause | Resolution |
|-------|-------|-----------|
| `Runtime not running` | No active runtime | Start runtime first with `sutarti start` |
| `No events available` | Event log is empty | Run some operations first |

---

## Observability Workflows

### Workflow 1: Troubleshoot Execution Failure

```bash
#!/bin/bash

# View recent events
sutarti observe --tail 50 | grep -i error

# Get full output
sutarti --output json observe --filter execution
```

### Workflow 2: Monitor Mesh Convergence

```bash
#!/bin/bash

# Follow mesh events
while true; do
  clear
  echo "=== Mesh Status ==="
  sutarti status | grep -A 10 mesh
  echo ""
  echo "=== Recent Mesh Events ==="
  sutarti observe --filter mesh --tail 10
  sleep 5
done
```

### Workflow 3: Performance Diagnostics

```bash
#!/bin/bash

# Get health score
echo "=== Health Status ==="
sutarti health | grep overall_health_score

# Monitor resource usage
echo "=== Resource Usage ==="
sutarti health | grep -A 5 resource_usage

# View execution timeline
echo "=== Execution Events ==="
sutarti observe --filter execution --tail 20
```

---

## See Also

- [Getting Started](01-getting-started.md)
- [Runtime Commands](02-runtime-commands.md)
- [Cluster Commands](05-cluster-commands.md)
- [Command Reference](07-reference.md)
