# Sutarti CLI: Getting Started

## Overview

Sutarti is a distributed runtime system for managing and executing Chord files across single-node and multi-node environments. The Sutarti CLI provides a comprehensive command-line interface for controlling, monitoring, and managing the runtime.

## Installation

Sutarti is part of the Chorais project. Once Chorais is installed, you can access the Sutarti CLI via:

```bash
sutarti [OPTIONS] COMMAND [ARGS]
```

## Global Options

All Sutarti commands support the following global options:

| Option | Values | Default | Description |
|--------|--------|---------|-------------|
| `--mode` | `standalone`, `mesh` | `standalone` | Runtime mode: single-node or distributed mesh |
| `--node-id` | string | Auto-generated | Unique identifier for this node |
| `--mesh-id` | string | None | Mesh cluster ID (required for mesh mode) |
| `--output` | `text`, `json`, `yaml` | `text` | Output format for command results |

### Mode Explanation

- **`standalone`**: Single-node mode. The runtime operates independently without mesh clustering.
- **`mesh`**: Multi-node distributed mode. The runtime participates in a mesh cluster with other nodes.

### Output Formats

- **`text`**: Human-readable text format (default)
- **`json`**: Machine-readable JSON format (deterministic, sorted keys)
- **`yaml`**: YAML-like structured output

## Basic Usage

### Start the Runtime

```bash
sutarti start
```

This initializes the runtime with default options (standalone mode, auto-generated node ID).

### Start in Mesh Mode

```bash
sutarti --mode mesh --mesh-id cluster-1 --node-id node-1 start
```

This starts the runtime in mesh mode, joining a cluster with ID `cluster-1`.

### Stop the Runtime

```bash
sutarti stop
```

Gracefully shut down the running runtime: active executions are stopped, the shutdown response is returned, and the server process then exits (AL5-WP2, R-02).

### Check Runtime Status

```bash
sutarti status
```

Display the current health and state of the runtime.

## Command Categories

Sutarti commands are organized into the following categories:

1. **Runtime Commands**: `start`, `stop`, `status`
   - Manage runtime lifecycle

2. **Execution Commands**: `exec`
   - Execute Chord files

3. **Registry Commands**: `registry snapshot`, `registry merge`, `registry export`
   - Manage local and distributed registries

4. **Cluster Commands**: `cluster join`, `cluster leave`
   - Manage mesh cluster membership

5. **Observability Commands**: `health`, `observe`
   - Monitor runtime health and events

## Output Examples

### Text Output (Default)

```bash
$ sutarti status
{
  'health_status': 'HEALTHY',
  'node_id': 'node-abc123',
  'uptime_seconds': 45.3,
  'converged': True
}
```

### JSON Output

```bash
$ sutarti --output json status
{
  "converged": true,
  "health_status": "HEALTHY",
  "node_id": "node-abc123",
  "uptime_seconds": 45.3
}
```

### YAML Output

```bash
$ sutarti --output yaml status
converged: true
health_status: HEALTHY
node_id: node-abc123
uptime_seconds: 45.3
```

## Common Workflows

### Workflow 1: Single-Node Execution

```bash
# Start runtime
sutarti start

# Execute a Chord file
sutarti exec examples/my-chord.chord --persona data_analyst

# Check status
sutarti status

# Stop runtime
sutarti stop
```

### Workflow 2: Multi-Node Mesh Clustering

```bash
# Node 1: Start in mesh mode
sutarti --mode mesh --mesh-id cluster-1 --node-id node-1 start --endpoint http://localhost:8000

# Node 2: Start and join the mesh
sutarti --mode mesh --mesh-id cluster-1 --node-id node-2 start --endpoint http://localhost:8001
sutarti cluster join node-1 http://localhost:8000

# Both nodes: Check convergence
sutarti status

# Node 2: Export registry to cluster
# (currently reports 501 not_implemented — truthful absence,
# AD-DEMO-AL2-COMPOSITE-01 Q4; see docs/cli/sutarti/registry.md)
sutarti registry export

# Node 1: View events
sutarti observe --tail 20

# Node 2: Leave the mesh
sutarti cluster leave

# Both nodes: Stop
sutarti stop
```

### Workflow 3: Registry Management

```bash
# Start runtime
sutarti start

# Export registry snapshot
sutarti registry snapshot --output-file snapshot.json

# Stop runtime
sutarti stop

# Start runtime on another node
sutarti --node-id node-2 start

# Merge snapshot from first node
# (currently reports 501 not_implemented — truthful absence,
# AD-DEMO-AL2-COMPOSITE-01 Q4; see docs/cli/sutarti/registry.md)
sutarti registry merge snapshot.json

# Verify convergence
sutarti status
```

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Command executed successfully |
| 1 | Command failed (error details printed to stderr) |

## Troubleshooting

### Runtime Not Running

**Error**: `Runtime not running`

**Solution**: Start the runtime first with `sutarti start`

### File Not Found

**Error**: `File not found: path/to/file`

**Solution**: Verify the file path is correct and the file exists

### Mesh Join Failed

**Error**: `Error joining cluster: Connection refused`

**Solution**: Verify the peer endpoint is correct and the peer node is running

## Next Steps

- [Runtime Commands](02-runtime-commands.md) - Detailed guide to start, stop, and status
- [Execution Commands](03-execution-commands.md) - Running Chord files
- [Registry Commands](04-registry-commands.md) - Managing registries
- [Cluster Commands](05-cluster-commands.md) - Mesh clustering
- [Observability Commands](06-observability-commands.md) - Monitoring and debugging
- [Command Reference](07-reference.md) - Complete option and argument reference
