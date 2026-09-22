# Versioning

Versioning strategies for Abyss storage, namespaces, and execution artifacts.

## Quick Start

```bash
# Store an object (auto-versioned)
chorais abyss store program.chord --namespace team/project

# Retrieve the latest version
chorais abyss get abyss://team/project/default/object/program.chord

# Retrieve a specific version
chorais abyss get abyss://team/project/default/object/program.chord --version 2
```

## Concepts

**Versioning** is the practice of tracking successive states of an object so you can retrieve, compare, and roll back to any historical state.

In Chorais, versioning is provided by **Abyss** storage:

- Every `chorais abyss store` operation creates a new version of the object.
- Versions are referenced by an **AbyssRef** URI: `abyss://namespace/folder/type/name@vN`.
- The `@vN` suffix identifies the version; omitting it retrieves the latest.
- Namespaces scope where objects (and their versions) live.

## Prerequisites

- The toolchain installed
- A namespace to store objects in
- Understanding of [Abyss storage](abyss-storage.md) and [namespace organization](namespace-organization.md)

## Step-by-Step Workflow

### 1. Store an object

```bash
chorais abyss store program.chord --namespace team/project --name my_scena
```

This creates version `v1` and returns an AbyssRef.

### 2. Store a new version

```bash
chorais abyss store program.chord --namespace team/project --name my_scena
```

Storing the same name again creates `v2`; the previous version is preserved.

### 3. List versions

```bash
chorais abyss list team/project --name my_scena
```

### 4. Retrieve a specific version

```bash
chorais abyss get abyss://team/project/default/object/my_scena@v1
```

### 5. Use namespaces for versioned execution

```bash
chorais run program.chord --namespace team/project
```

Execution artifacts are stored under the namespace with their own versioning.

## Best Practices

- **Use meaningful namespaces** — `team/project` keeps versions organized.
- **Name objects explicitly** — `--name` makes versions discoverable and stable.
- **Retrieve by version** — use `--version` for reproducible, historical retrieval.
- **Prune old versions** — versioned storage grows over time; remove versions you no longer need.
- **Document your convention** — share the namespace and versioning layout with your team.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Wrong version retrieved | Specify `--version` explicitly |
| Object not found | Verify the AbyssRef URI and namespace are correct |
| Storage growing too large | Prune old versions and set retention policies |
| Can't find a version | Use `chorais abyss list --recursive` to search subfolders |

## Performance Considerations

- Versioned storage grows over time — prune old versions when they're no longer needed.
- Retrieval is fast; use `--output` to write large objects to disk instead of stdout.
- Shallow namespaces are faster to list than deeply nested ones.

## Advanced Topics

- [Abyss Storage Guide](abyss-storage.md) — storing and retrieving objects
- [Namespace Organization Guide](namespace-organization.md) — organizing namespaces
- [Registry Guide](registry.md) — registry and storage

## See Also

- Related CLI commands: `chorais abyss store/get/list`, `chorais run --namespace`
- Related guides: [Abyss Storage](abyss-storage.md), [Namespace Organization](namespace-organization.md)
- Reference: [Chorais CLI](../cli/chorais/index.md)
- Examples: [Abyss Commands](../cli/chorais/abyss.md)
