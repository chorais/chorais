# Registry Management

Managing local and distributed registries — inspecting state, checking consistency, and sharing across mesh nodes.

## Quick Start

```bash
# Inspect local registry state
chorais registry inspect

# Check registry consistency
chorais registry check-consistency

# Show registry dependencies for a chord file
chorais registry dependencies program.chord

# Query registry entries
chorais registry query --name my_scena
```

## Concepts

The **registry** is a catalog of Chord artifacts — scenas, choruses, assemblies, personas, and their dependencies. It tracks what's available and how artifacts relate to each other.

Chorais provides two registry surfaces:

- **`chorais registry`** — local registry inspection, dependency analysis, consistency checking, and querying.
- **`sutarti registry`** — distributed registry management, including snapshotting and sharing across mesh nodes.

Key operations:

- **Inspect** — view the current registry state.
- **Dependencies** — see what a Chord file depends on.
- **Check consistency** — verify the registry is internally consistent.
- **Query** — find entries by filters.
- **Snapshot / merge / export** — share the registry across distributed nodes.

## Prerequisites

- The toolchain installed
- A registry populated with Chord artifacts
- For distributed: a mesh cluster (see [Mesh Configuration](mesh-configuration.md))

## Step-by-Step Workflow

### 1. Inspect the local registry

```bash
chorais registry inspect
```

This shows the current registry state.

### 2. Inspect distributed topology

```bash
chorais registry distributed-inspect
```

This shows the distributed registry topology across mesh nodes.

### 3. Show dependencies

```bash
chorais registry dependencies program.chord
```

This shows what `program.chord` depends on.

### 4. Check consistency

```bash
chorais registry check-consistency
```

This verifies the registry is internally consistent.

### 5. Query entries

```bash
# Query by name
chorais registry query --name my_scena

# Query by type
chorais registry query --type scena
```

### 6. Manage the distributed registry (Sutarti)

```bash
# Export a registry snapshot to distributed peers
sutarti registry export

# Merge a distributed registry from a peer
sutarti registry merge

# Export a registry snapshot
sutarti registry snapshot
```

## Example: Checking Registry Health

```bash
# 1. Inspect the local registry
chorais registry inspect

# 2. Check consistency
chorais registry check-consistency

# 3. If inconsistent, inspect distributed topology
chorais registry distributed-inspect
```

## Best Practices

- **Check consistency regularly** — `chorais registry check-consistency` catches corruption early.
- **Use `--name`/`--type` filters** — `chorais registry query` supports targeted lookups.
- **Snapshot before changes** — `sutarti registry snapshot` before merging or exporting.
- **Keep distributed registries in sync** — use `sutarti registry merge`/`export` to share across nodes.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Registry is inconsistent | Run `chorais registry check-consistency` to identify the issue |
| Missing dependencies | Use `chorais registry dependencies` to see what's required |
| Distributed registry out of sync | Use `sutarti registry merge`/`export` to reconcile |
| Can't find an entry | Query with `--name`/`--type` filters |

## Performance Considerations

- Registry queries are fast; use filters to narrow results.
- Distributed registry operations add network overhead — snapshot selectively.
- `chorais registry check-consistency` can be slow on large registries; run it in CI or off-peak.

## Advanced Topics

- [Distributed Execution Guide](distributed-execution.md) — running on meshes
- [Mesh Configuration Guide](mesh-configuration.md) — setting up clusters
- [Governance Guide](governance.md) — registry and governance

## See Also

- Related CLI commands: `chorais registry inspect/distributed-inspect/dependencies/check-consistency/query`, `sutarti registry snapshot/merge/export`
- Related guides: [Distributed Execution](distributed-execution.md), [Mesh Configuration](mesh-configuration.md)
- Reference: [Sutarti Registry Commands](../user/sutarti/04-registry-commands.md)
- Examples: [Chorais CLI](../cli/chorais/index.md), [Sutarti CLI](../cli/sutarti/index.md)
