# Sutarti CLI Documentation

Welcome to the comprehensive Sutarti CLI documentation. This guide covers all commands, options, and workflows for the Sutarti distributed runtime system.

## Quick Navigation

### 📖 Learn the Basics

- **[Getting Started](01-getting-started.md)** - Overview, installation, basic usage, and common workflows
  - Global options explained
  - Output formats (text, JSON, YAML)
  - Basic usage examples
  - Common workflows

### 🚀 Command Guides

- **[Runtime Commands](02-runtime-commands.md)** - `start`, `stop`, `status`
  - Starting the runtime (standalone and mesh modes)
  - Stopping gracefully
  - Checking health and status
  - Examples for each command

- **[Execution Commands](03-execution-commands.md)** - `exec`
  - Running Chord files
  - Using personas, scenarios, and queries
  - Distributed execution in mesh mode
  - Performance considerations

- **[Registry Commands](04-registry-commands.md)** - `registry snapshot|merge|export`
  - Exporting and backing up registries
  - Merging snapshots from peers
  - Exporting to mesh with governance
  - Synchronization workflows

- **[Cluster Commands](05-cluster-commands.md)** - `cluster join|leave`
  - Joining mesh clusters
  - Bootstrap and scaling workflows
  - Leaving clusters gracefully
  - Dynamic discovery

- **[Observability Commands](06-observability-commands.md)** - `health`, `observe`
  - Detailed health checks
  - Event monitoring and filtering
  - Troubleshooting and diagnostics
  - Performance monitoring

### 📚 Complete Reference

- **[Command Reference](07-reference.md)** - Complete syntax, options, and arguments for all commands
  - All global options documented
  - All commands summarized
  - Exit codes
  - Environment variables
  - Shell completion

## Common Use Cases

### Single-Node Execution

```bash
# Start runtime
sutarti start

# Execute a Chord file
sutarti exec my-workflow.chord

# Check status
sutarti status

# Stop runtime
sutarti stop
```

**Documentation**: [Runtime Commands](02-runtime-commands.md) → [Execution Commands](03-execution-commands.md)

---

### Multi-Node Clustering

```bash
# Node 1: Start bootstrap node
sutarti --mode mesh --mesh-id my-cluster --node-id bootstrap \
  --endpoint http://bootstrap:8000 start

# Node 2: Start and join
sutarti --mode mesh --mesh-id my-cluster --node-id worker-1 \
  --endpoint http://worker-1:8000 start
sutarti cluster join bootstrap http://bootstrap:8000

# All nodes: Verify convergence
sutarti status
```

**Documentation**: [Cluster Commands](05-cluster-commands.md)

---

### Registry Backup and Restore

```bash
# Backup registry
sutarti registry snapshot --output-file backup.json

# Restore on another node
sutarti registry merge backup.json

# Verify
sutarti status
```

**Documentation**: [Registry Commands](04-registry-commands.md)

---

### Monitoring and Debugging

```bash
# Check health
sutarti health

# View recent events
sutarti observe --tail 20

# Filter for errors
sutarti observe --filter ERROR

# Monitor mesh
sutarti observe --filter mesh
```

**Documentation**: [Observability Commands](06-observability-commands.md)

---

## Key Concepts

### Runtime Modes

- **Standalone**: Single-node execution without clustering
- **Mesh**: Multi-node distributed execution with registry synchronization

### Global Options

Every command supports these global options:
- `--mode` (standalone|mesh) - Runtime mode
- `--node-id` - Node identifier
- `--mesh-id` - Cluster identifier (mesh mode)
- `--output` (text|json|yaml) - Output format

### Registry System

Sutarti uses a two-tier registry:
1. **Local Registry**: Per-node, authoritative
2. **Distributed Registry**: Mesh-wide, synchronized

Registry entries are governed by:
- `export_allowed` - Can entry be propagated?
- `visibility` - LOCAL, CLUSTER, or GLOBAL scope
- `mutability` - IMMUTABLE, APPEND_ONLY, or MUTABLE
- `conflict_policy` - LAST_WRITE_WINS, MERGE, or REJECT

### Output Formats

All commands support three output formats:
- **text** (default): Human-readable
- **json**: Machine-readable (deterministic, sorted keys)
- **yaml**: Structured, readable

---

## Command Cheat Sheet

| Task | Command |
|------|---------|
| Start runtime | `sutarti start` |
| Stop runtime | `sutarti stop` |
| Check status | `sutarti status` |
| Execute Chord file | `sutarti exec file.chord` |
| Backup registry | `sutarti registry snapshot --output-file backup.json` |
| Restore registry | `sutarti registry merge backup.json` |
| Join mesh | `sutarti cluster join peer-node http://peer:port` |
| Leave mesh | `sutarti cluster leave` |
| Check health | `sutarti health` |
| View events | `sutarti observe` |
| Filter events | `sutarti observe --filter TYPE --tail N` |

---

## Examples by Scenario

### Scenario 1: Data Pipeline Execution

```bash
# Start
sutarti start

# Extract data
sutarti exec pipelines/extract.chord

# Transform data
sutarti exec pipelines/transform.chord --persona data_engineer

# Load data
sutarti exec pipelines/load.chord --persona data_engineer

# Verify
sutarti status
sutarti observe --filter execution
```

**See**: [Execution Commands](03-execution-commands.md)

---

### Scenario 2: Production Mesh Cluster

```bash
# Start 3-node cluster
for i in 1 2 3; do
  node="prod-node-$i"
  sutarti --mode mesh --mesh-id prod-cluster --node-id $node \
    --endpoint http/$node:8000 start &
done

# Nodes 2 & 3 join node 1
sutarti --mode mesh --node-id prod-node-2 cluster join prod-node-1 http://prod-node-1:8000
sutarti --mode mesh --node-id prod-node-3 cluster join prod-node-1 http://prod-node-1:8000

# Verify convergence
for i in 1 2 3; do
  sutarti --node-id prod-node-$i status
done
```

**See**: [Cluster Commands](05-cluster-commands.md)

---

### Scenario 3: Disaster Recovery

```bash
# Backup all nodes' registries
for node in node1 node2 node3; do
  sutarti --node-id $node registry snapshot --output-file $node.backup.json
done

# On recovery: Stop and restart all nodes
for node in node1 node2 node3; do
  sutarti --node-id $node stop
done

sleep 5

for node in node1 node2 node3; do
  sutarti --node-id $node start
done

# Restore registries
for backup in *.backup.json; do
  node=${backup%.backup.json}
  sutarti --node-id $node registry merge $backup
done

# Verify
for node in node1 node2 node3; do
  sutarti --node-id $node status
done
```

**See**: [Registry Commands](04-registry-commands.md)

---

### Scenario 4: Troubleshooting

```bash
# Check overall health
sutarti health

# View all recent events
sutarti --output json observe | jq '.events[]'

# Filter for errors
sutarti observe --filter ERROR

# Check mesh connectivity
sutarti observe --filter mesh

# Monitor registry convergence
sutarti observe --filter convergence --tail 20

# Detailed status
sutarti --output json status | jq '.registry'
```

**See**: [Observability Commands](06-observability-commands.md)

---

## Troubleshooting Guide

| Problem | Solution |
|---------|----------|
| "Runtime not running" | Start with `sutarti start` |
| "Mesh ID mismatch" | Ensure all nodes use same `--mesh-id` |
| "Connection refused" | Verify peer endpoint and that peer is running |
| "File not found" | Check Chord file path and that file exists |
| "Registry convergence slow" | Check network connectivity, monitor with `observe` |
| "Execution timeout" | Check Chord file complexity, monitor with `observe` |

**See**: [Command Reference](07-reference.md#common-issues-and-solutions)

---

## Performance Tuning

1. **Use JSON output for automation**
   ```bash
   sutarti --output json status | jq '.health_status'
   ```

2. **Limit event tail for large logs**
   ```bash
   sutarti observe --tail 50  # Instead of loading all events
   ```

3. **Filter events before processing**
   ```bash
   sutarti observe --filter execution  # Only execution events
   ```

4. **Monitor health periodically**
   ```bash
   while true; do sutarti health && sleep 60; done
   ```

---

## Advanced Topics

### Custom Node IDs and Mesh IDs

```bash
# Descriptive node names
sutarti --mode mesh --node-id kafka-consumer-1 start
sutarti --mode mesh --node-id stream-processor-2 start

# Organized mesh IDs
sutarti --mode mesh --mesh-id production-data-pipeline start
sutarti --mode mesh --mesh-id staging-analytics start
```

**See**: [Command Reference](07-reference.md#global-options)

---

### Bash Scripting

```bash
#!/bin/bash

# Check if runtime is healthy
if sutarti health | grep -q 'HEALTHY'; then
  echo "System healthy, proceeding..."
  sutarti exec task.chord
else
  echo "System not healthy, aborting"
  exit 1
fi
```

**See**: [Command Reference](07-reference.md#advanced-usage-patterns)

---

### Docker Integration

```dockerfile
FROM python:3.12

# Install Sutarti (part of Chorais)
RUN pip install chorais

# Start Sutarti in container
CMD ["sutarti", "--mode", "mesh", "--node-id", "docker-node", "start"]
```

---

## Related Documentation

- **Chorais Documentation**: [Getting started with Chorais runtime](https://chorais.dev/docs)
- **API Reference**: [HTTP API endpoints for Sutarti](../api/sutarti-api.md)
- **Architecture Guide**: [Sutarti distributed system architecture](../architecture/sutarti-arch.md)

---

## Getting Help

### Command Help

```bash
# Main help
sutarti --help

# Command-specific help
sutarti start --help
sutarti registry --help
sutarti cluster --help
```

### Debugging

```bash
# View recent events
sutarti observe --tail 50

# View errors only
sutarti observe --filter ERROR

# Health diagnostics
sutarti health
```

### Reporting Issues

When reporting issues, include:
1. Command run: `sutarti --version` (if available)
2. Output from: `sutarti health`
3. Recent events: `sutarti observe --tail 100`
4. Exact command that failed
5. Expected vs actual behavior

---

## Version History

- **v1.0** (2026-08-26): Initial release with 11 commands
  - Runtime lifecycle management
  - Execution support
  - Registry management
  - Mesh clustering
  - Observability

---

## License

Sutarti is part of the Chorais project and is available under the same license.

---

## Documentation Map

```
📚 Documentation
├── 📖 01-getting-started.md ............ Quick start guide
├── 🚀 02-runtime-commands.md .......... start, stop, status
├── ⚙️  03-execution-commands.md ....... exec command
├── 💾 04-registry-commands.md ........ registry operations
├── 🔗 05-cluster-commands.md ........ cluster join/leave
├── 📊 06-observability-commands.md .. health, observe
├── 📚 07-reference.md ............... complete reference
└── 🗂️  README.md .................... this file
```

---

**Last Updated**: 2026-08-26  
**Maintainer**: Sutarti Team  
**Status**: Complete and stable
