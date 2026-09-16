# Registry Commands: Snapshots, Merging, and Exports

This guide covers registry management commands: `registry snapshot`, `registry merge`, and `registry export`.

## Overview

Sutarti maintains a two-tier registry system:

1. **Local Registry**: Per-node, authoritative source of truth
2. **Distributed Registry**: Mesh-wide, synchronized across nodes

Registry commands allow you to:
- Export snapshots of your local registry
- Merge snapshots from peer nodes
- Export registry to cluster peers with governance filtering

---

## `sutarti registry snapshot` - Export Registry Snapshot

Exports the current state of the local and distributed registry as a snapshot, optionally saving to file.

### Synopsis

```bash
sutarti [GLOBAL_OPTIONS] registry snapshot [OPTIONS]
```

### Options

| Option | Value | Required | Description |
|--------|-------|----------|-------------|
| `--output-file` | file path | No | Save snapshot to file (if omitted, prints to stdout) |

### Global Options

Supports `--output` (text|json|yaml) for output format.

### Return Value (JSON)

```json
{
  "snapshot_id": "snap-abc123def456",
  "snapshot_timestamp": "2026-08-26T10:35:22.123456Z",
  "node_id": "node-abc123",
  "registry_type": "distributed",
  "entries": {
    "personas": {
      "data_analyst": {
        "version": 1,
        "definition": "..."
      },
      "ml_engineer": {
        "version": 1,
        "definition": "..."
      }
    },
    "scenas": {
      "daily_analysis": {
        "version": 1,
        "definition": "..."
      }
    },
    "providers": {
      "sql_database": {
        "version": 1,
        "definition": "..."
      }
    }
  },
  "propagation_history": [
    {
      "timestamp": "2026-08-26T10:30:45.000000Z",
      "operation": "import",
      "source_node": "node-xyz789",
      "entries_changed": 3
    }
  ],
  "content_hash": "sha256:a1b2c3d4e5f6...",
  "entry_count": 5
}
```

### Examples

#### Example 1: Export Snapshot to Stdout (Text)

```bash
$ sutarti registry snapshot
```

**Output**:
```
{'snapshot_id': 'snap-001', 'snapshot_timestamp': '2026-08-26T10:35:22.123456Z', 'node_id': 'node-xyz789', 'registry_type': 'distributed', 'entries': {'personas': {...}, 'scenas': {...}}, 'propagation_history': [...], 'content_hash': 'sha256:a1b2c3d4e5f6...', 'entry_count': 5}
```

#### Example 2: Export Snapshot to File (JSON)

```bash
$ sutarti --output json registry snapshot --output-file registry-backup.json
```

**Output**:
```
Snapshot exported to registry-backup.json
```

**File Contents (registry-backup.json)**:
```json
{
  "content_hash": "sha256:a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6",
  "entries": {
    "personas": {
      "data_analyst": {
        "capabilities": ["data analysis", "reporting"],
        "definition": "Expert in data analysis and business intelligence",
        "version": 1
      },
      "ml_engineer": {
        "capabilities": ["model training", "inference"],
        "definition": "Machine learning specialist",
        "version": 2
      }
    },
    "providers": {
      "sql_database": {
        "definition": "PostgreSQL database provider",
        "endpoint": "postgresql://db.example.com:5432",
        "version": 1
      }
    },
    "scenas": {
      "daily_analysis": {
        "definition": "Daily data analysis workflow",
        "schedule": "0 6 * * *",
        "version": 1
      }
    }
  },
  "entry_count": 5,
  "node_id": "node-xyz789",
  "propagation_history": [
    {
      "entries_changed": 3,
      "operation": "import",
      "source_node": "node-abc123",
      "timestamp": "2026-08-26T10:30:45.000000Z"
    },
    {
      "entries_changed": 2,
      "operation": "export",
      "source_node": "node-xyz789",
      "timestamp": "2026-08-26T10:35:15.000000Z"
    }
  ],
  "registry_type": "distributed",
  "snapshot_id": "snap-001",
  "snapshot_timestamp": "2026-08-26T10:35:22.123456Z"
}
```

#### Example 3: Export Snapshot in YAML Format

```bash
$ sutarti --output yaml registry snapshot --output-file registry-backup.yaml
```

**Output**:
```
Snapshot exported to registry-backup.yaml
```

**File Contents (registry-backup.yaml)**:
```yaml
content_hash: sha256:a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6
entries:
  personas:
    data_analyst:
      capabilities:
        - data analysis
        - reporting
      definition: Expert in data analysis and business intelligence
      version: 1
    ml_engineer:
      capabilities:
        - model training
        - inference
      definition: Machine learning specialist
      version: 2
  providers:
    sql_database:
      definition: PostgreSQL database provider
      endpoint: postgresql://db.example.com:5432
      version: 1
  scenas:
    daily_analysis:
      definition: Daily data analysis workflow
      schedule: 0 6 * * *
      version: 1
entry_count: 5
node_id: node-xyz789
propagation_history:
  - entries_changed: 3
    operation: import
    source_node: node-abc123
    timestamp: 2026-08-26T10:30:45.000000Z
  - entries_changed: 2
    operation: export
    source_node: node-xyz789
    timestamp: 2026-08-26T10:35:15.000000Z
registry_type: distributed
snapshot_id: snap-001
snapshot_timestamp: 2026-08-26T10:35:22.123456Z
```

#### Example 4: Export Snapshot in Mesh Mode

```bash
$ sutarti --mode mesh --node-id worker-1 --mesh-id production-cluster --output json registry snapshot --output-file worker-1-backup.json
```

**Output**:
```
Snapshot exported to worker-1-backup.json
```

---

## `sutarti registry merge` - Merge Peer Snapshot

Merges a registry snapshot from a peer node into the local registry, using governance-aware conflict resolution.

### Synopsis

```bash
sutarti [GLOBAL_OPTIONS] registry merge SNAPSHOT_FILE
```

### Arguments

| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `SNAPSHOT_FILE` | file path | Yes | Snapshot file to merge (typically from `registry snapshot`) |

### Options

None (command-specific options)

### Global Options

Supports `--output` (text|json|yaml) for output format.

### Return Value (JSON)

```json
{
  "status": "merged",
  "node_id": "node-abc123",
  "snapshot_file": "registry-backup.json",
  "entries_merged": 5,
  "entries_updated": 2,
  "entries_added": 3,
  "conflicts_resolved": 1,
  "conflict_resolution_strategy": "LAST_WRITE_WINS",
  "merge_timestamp": "2026-08-26T10:36:00.123456Z",
  "source_node": "node-xyz789"
}
```

### Examples

#### Example 1: Merge Snapshot (JSON Output)

```bash
$ sutarti --output json registry merge registry-backup.json
```

**Output**:
```json
{
  "conflict_resolution_strategy": "LAST_WRITE_WINS",
  "conflicts_resolved": 1,
  "entries_added": 3,
  "entries_merged": 5,
  "entries_updated": 2,
  "merge_timestamp": "2026-08-26T10:36:00.123456Z",
  "node_id": "node-xyz789",
  "snapshot_file": "registry-backup.json",
  "source_node": "node-xyz789",
  "status": "merged"
}
```

#### Example 2: Merge Snapshot from Peer in Mesh

```bash
$ sutarti --mode mesh --node-id worker-1 --output json registry merge worker-2-backup.json
```

**Output**:
```json
{
  "conflict_resolution_strategy": "LAST_WRITE_WINS",
  "conflicts_resolved": 0,
  "entries_added": 2,
  "entries_merged": 2,
  "entries_updated": 0,
  "merge_timestamp": "2026-08-26T10:36:00.123456Z",
  "node_id": "worker-1",
  "snapshot_file": "worker-2-backup.json",
  "source_node": "worker-2",
  "status": "merged"
}
```

#### Example 3: Merge with Conflicts (YAML Output)

```bash
$ sutarti --output yaml registry merge conflicted-backup.json
```

**Output**:
```yaml
conflict_resolution_strategy: MERGE
conflicts_resolved: 3
entries_added: 1
entries_merged: 4
entries_updated: 3
merge_timestamp: 2026-08-26T10:36:00.123456Z
node_id: node-xyz789
snapshot_file: conflicted-backup.json
source_node: node-abc123
status: merged
```

#### Example 4: Merge Multiple Snapshots Sequentially

```bash
#!/bin/bash

# Start runtime
sutarti start

# Merge multiple peer snapshots
sutarti --output json registry merge peer-1-snapshot.json
sutarti --output json registry merge peer-2-snapshot.json
sutarti --output json registry merge peer-3-snapshot.json

# Verify convergence
sutarti status

# Stop runtime
sutarti stop
```

### Governance Enforcement

During merge, the system enforces governance constraints:

- **export_allowed**: Only entries with `export_allowed=true` are imported
- **visibility**: CLUSTER and GLOBAL entries are imported; LOCAL entries are skipped
- **mutability**: IMMUTABLE entries may not be updated; APPEND_ONLY entries accumulate; MUTABLE entries may be replaced
- **conflict_policy**: Merge strategy determined by entry's `conflict_policy`:
  - `LAST_WRITE_WINS`: Entry with latest timestamp wins
  - `MERGE`: Entry fields are merged (deep merge)
  - `REJECT`: Conflicting entries are rejected if not identical

### Error Cases

| Error | Cause | Resolution |
|-------|-------|-----------|
| `Snapshot file not found: path/to/file` | File doesn't exist | Verify file path is correct |
| `Error merging snapshot: Invalid JSON` | File is corrupted or not valid JSON | Regenerate snapshot from source |
| `Runtime not running` | No active runtime | Start runtime first with `sutarti start` |

---

## `sutarti registry export` - Export Registry to Mesh Peers

Exports the local registry to distributed peers, respecting governance constraints.

### Synopsis

```bash
sutarti [GLOBAL_OPTIONS] registry export [OPTIONS]
```

### Options

| Option | Value | Required | Description |
|--------|-------|----------|-------------|
| `--object-type` | string | No | Filter export by object type (personas, scenas, providers, etc.) |

### Global Options

Supports `--output` (text|json|yaml) for output format. Best used with `--mode mesh`.

### Return Value (JSON)

```json
{
  "status": "exported",
  "node_id": "node-abc123",
  "object_type": null,
  "peer_count": 2,
  "entries_exported": 5,
  "entries_filtered_by_governance": 0,
  "export_timestamp": "2026-08-26T10:36:30.123456Z",
  "propagation_status": {
    "node-xyz789": "success",
    "node-abc456": "success"
  }
}
```

### Examples

#### Example 1: Export Full Registry in Mesh Mode (JSON)

```bash
$ sutarti --mode mesh --node-id worker-1 --mesh-id production-cluster --output json registry export
```

**Output**:
```json
{
  "entries_exported": 8,
  "entries_filtered_by_governance": 2,
  "export_timestamp": "2026-08-26T10:36:30.123456Z",
  "node_id": "worker-1",
  "object_type": null,
  "peer_count": 2,
  "propagation_status": {
    "node_id": "worker-2",
    "status": "success"
  },
  "status": "exported"
}
```

#### Example 2: Export Personas Only

```bash
$ sutarti --mode mesh --node-id worker-1 --mesh-id production-cluster --output json registry export --object-type personas
```

**Output**:
```json
{
  "entries_exported": 3,
  "entries_filtered_by_governance": 0,
  "export_timestamp": "2026-08-26T10:36:30.123456Z",
  "node_id": "worker-1",
  "object_type": "personas",
  "peer_count": 2,
  "propagation_status": {
    "worker-2": "success",
    "worker-3": "success"
  },
  "status": "exported"
}
```

#### Example 3: Export Scenas

```bash
$ sutarti --mode mesh --node-id worker-1 --output json registry export --object-type scenas
```

**Output**:
```json
{
  "entries_exported": 2,
  "entries_filtered_by_governance": 0,
  "export_timestamp": "2026-08-26T10:36:30.123456Z",
  "node_id": "worker-1",
  "object_type": "scenas",
  "peer_count": 2,
  "propagation_status": {
    "worker-2": "success",
    "worker-3": "success"
  },
  "status": "exported"
}
```

#### Example 4: Export with Governance Filtering (YAML)

```bash
$ sutarti --mode mesh --node-id worker-1 --mesh-id production-cluster --output yaml registry export
```

**Output**:
```yaml
entries_exported: 5
entries_filtered_by_governance: 3
export_timestamp: 2026-08-26T10:36:30.123456Z
node_id: worker-1
object_type: null
peer_count: 2
propagation_status:
  worker-2: success
  worker-3: success
status: exported
```

### Governance Filtering

Entries are exported only if:
- `export_allowed` is `true`
- `visibility` is `CLUSTER` or `GLOBAL` (LOCAL entries are not exported)

Entries filtered by governance are counted in `entries_filtered_by_governance` but not propagated.

### Error Cases

| Error | Cause | Resolution |
|-------|-------|-----------|
| `Runtime not in mesh mode` | Export only works in mesh mode | Use `--mode mesh` to enable mesh operations |
| `No peer nodes available` | No other nodes in cluster | Join mesh cluster first with `cluster join` |
| `Runtime not running` | No active runtime | Start runtime first with `sutarti start` |

---

## Registry Operations Workflow

### Workflow 1: Backup and Restore

```bash
# Node 1: Create backup
sutarti --output json registry snapshot --output-file backup-20260826.json

# Copy backup to Node 2
scp backup-20260826.json user@node2:/tmp/

# Node 2: Restore from backup
sutarti registry merge /tmp/backup-20260826.json

# Verify
sutarti status
```

### Workflow 2: Multi-Node Synchronization

```bash
# Node 1: Start and add data
sutarti start
sutarti exec examples/add-persona.chord --persona admin

# Node 1: Export snapshot
sutarti registry snapshot --output-file node1-state.json

# Node 2: Start and join mesh
sutarti --mode mesh --node-id node-2 start
sutarti cluster join node-1 http://node1:8000

# Node 2: Merge Node 1's state
sutarti registry merge node1-state.json

# Node 2: Export to mesh
sutarti registry export

# Verify convergence
sutarti status
```

### Workflow 3: Registry Verification

```bash
#!/bin/bash

# Snapshot each node's registry
for node in node1 node2 node3; do
  sutarti --node-id $node registry snapshot --output-file $node-snap.json
done

# Compare hashes
for node in node1 node2 node3; do
  echo "$node: $(grep 'content_hash' $node-snap.json)"
done
```

---

## See Also

- [Getting Started](01-getting-started.md)
- [Runtime Commands](02-runtime-commands.md)
- [Cluster Commands](05-cluster-commands.md)
- [Observability Commands](06-observability-commands.md)
- [Command Reference](07-reference.md)
