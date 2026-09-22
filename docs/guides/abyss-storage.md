# Abyss Storage

Storing, retrieving, and managing versioned objects in Abyss distributed storage.

## Quick Start

```bash
# Store an object in Abyss
chorais abyss store program.chord --namespace team/project

# Retrieve an object
chorais abyss get abyss://team/project/default/object/program.chord@v1

# List objects in a namespace
chorais abyss list team/project
```

## Concepts

**Abyss** is Chorais's distributed, versioned storage system. It stores objects (files, envelopes, artifacts) under namespaces, with versioning and canonical references.

Key concepts:

- **Namespace** — a storage scope, formatted as `prefix/identifier[/subpath]*` (e.g., `team/project`).
- **AbyssRef** — a canonical URI for a stored object: `abyss://namespace/folder/type/name@vN`.
- **Version** — each stored object is versioned; you can retrieve specific versions.
- **Folder** — a sub-scope within a namespace for organizing objects.
- **Type** — a classification of the object (e.g., `object`, `envelope`).

The `chorais abyss` command provides three operations: `store`, `get`, and `list`.

## Prerequisites

- The toolchain installed
- A namespace to store objects in
- For versioned retrieval: understanding of AbyssRef URIs

## Step-by-Step Workflow

### 1. Store an object

```bash
chorais abyss store program.chord --namespace team/project
```

This stores the file with versioning and generates a canonical AbyssRef URI.

Options:

```bash
# Specify an object type
chorais abyss store program.chord --namespace team/project --type scena

# Specify a custom name
chorais abyss store program.chord --namespace team/project --name my_scena

# Specify a folder
chorais abyss store program.chord --namespace team/project --folder releases
```

### 2. Retrieve an object

```bash
chorais abyss get abyss://team/project/default/object/program.chord@v1
```

Options:

```bash
# Retrieve a specific version
chorais abyss get abyss://team/project/default/object/program.chord --version 2

# Write to a file instead of stdout
chorais abyss get abyss://team/project/default/object/program.chord --output saved.chord

# Wrap output in a NatosEnvelope
chorais abyss get abyss://team/project/default/object/program.chord --envelope
```

### 3. List objects in a namespace

```bash
chorais abyss list team/project
```

Options:

```bash
# Filter by folder
chorais abyss list team/project --folder releases

# Filter by type
chorais abyss list team/project --type scena

# Recursively list subfolders
chorais abyss list team/project --recursive

# Machine-readable output
chorais abyss list team/project --format json
```

## Example: Versioned Storage Workflow

```bash
# 1. Store version 1
chorais abyss store program.chord --namespace team/project --name my_scena

# 2. Make changes and store version 2
chorais abyss store program.chord --namespace team/project --name my_scena

# 3. List all versions
chorais abyss list team/project --name my_scena

# 4. Retrieve a specific version
chorais abyss get abyss://team/project/default/object/my_scena@v1
```

## Best Practices

- **Use meaningful namespaces** — `team/project` structure keeps objects organized.
- **Use `--type` and `--folder`** — they make objects easier to find and filter.
- **Retrieve by version** — use `--version` to get a specific historical version.
- **Use `--format json` for automation** — machine-readable listing for scripts.
- **Use `--envelope` for envelopes** — wrap output in a NatosEnvelope when needed.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Object not found | Verify the AbyssRef URI and namespace are correct |
| Wrong version retrieved | Specify `--version` explicitly |
| Namespace doesn't exist | Create it by storing an object with `--namespace` |
| Can't find an object | Use `chorais abyss list --recursive` to search subfolders |

## Performance Considerations

- Versioned storage grows over time — prune old versions when they're no longer needed.
- `--recursive` listing is slower on large namespaces; use `--folder`/`--type` filters.
- Retrieval is fast; use `--output` to write large objects to disk instead of stdout.

## Advanced Topics

- [Namespace Organization Guide](namespace-organization.md) — organizing namespaces
- [Versioning Guide](versioning.md) — versioning strategies
- [Registry Guide](registry.md) — registry and storage

## See Also

- Related CLI commands: `chorais abyss store/get/list`
- Related guides: [Namespace Organization](namespace-organization.md), [Versioning](versioning.md)
- Reference: [Chorais CLI](../cli/chorais/index.md)
- Examples: [Abyss Commands](../cli/chorais/abyss.md)
