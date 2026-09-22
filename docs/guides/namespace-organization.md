# Namespace Organization

Organizing work with Abyss namespaces — team structure, environment segregation, and access control.

## Quick Start

```bash
# Store an object in a team namespace
chorais abyss store program.chord --namespace team/project

# List objects in a namespace
chorais abyss list team/project

# Use a namespace for versioned storage
chorais run program.chord --namespace team/project
```

## Concepts

A **namespace** is a storage scope in Abyss, formatted as `prefix/identifier[/subpath]*`. Namespaces organize objects by team, project, environment, or any other dimension.

Common namespace patterns:

- **Team-based** — `team/project` (e.g., `data/etl`, `ml/inference`).
- **Environment-based** — `dev/`, `staging/`, `prod/`.
- **User-based** — `user/username`.
- **System-based** — `system/component`.

Namespaces serve three purposes:

1. **Organization** — group related objects together.
2. **Segregation** — separate environments and teams.
3. **Access control** — scope permissions to a namespace.

## Prerequisites

- The toolchain installed
- Understanding of your team/project structure
- A naming convention for namespaces

## Step-by-Step Workflow

### 1. Choose a namespace structure

Decide on a convention. A common pattern is `team/project`:

```text
data/etl
data/analytics
ml/inference
ml/training
```

### 2. Store objects in namespaces

```bash
chorais abyss store program.chord --namespace data/etl
chorais abyss store model.chord --namespace ml/inference
```

### 3. List objects by namespace

```bash
chorais abyss list data/etl
chorais abyss list ml/inference --recursive
```

### 4. Use namespaces for versioned storage

```bash
chorais run program.chord --namespace data/etl
```

This stores the execution under the `data/etl` namespace.

### 5. Segregate environments

```text
dev/data/etl
staging/data/etl
prod/data/etl
```

```bash
chorais abyss store program.chord --namespace dev/data/etl
chorais abyss store program.chord --namespace prod/data/etl
```

## Example: Team Namespace Layout

```text
data/
  etl/
    ingest.chord
    transform.chord
  analytics/
    report.chord
ml/
  inference/
    model.chord
  training/
    train.chord
```

```bash
# Store each artifact in its namespace
chorais abyss store ingest.chord --namespace data/etl
chorais abyss store report.chord --namespace data/analytics
chorais abyss store model.chord --namespace ml/inference
```

## Best Practices

- **Use a consistent convention** — `team/project` is a good default.
- **Segregate environments** — separate `dev/`, `staging/`, `prod/` namespaces.
- **Keep namespaces shallow** — avoid deeply nested paths.
- **Use lowercase** — namespace identifiers are typically lowercase.
- **Document your convention** — share the namespace layout with your team.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Objects in the wrong namespace | Store with the correct `--namespace` |
| Can't find an object | Use `chorais abyss list --recursive` |
| Namespace too cluttered | Use `--folder` and `--type` filters |
| Access denied | Check namespace-level permissions |

## Performance Considerations

- Shallow namespaces are faster to list than deeply nested ones.
- Use `--folder`/`--type` filters to keep listings fast on large namespaces.
- Segregate by environment to keep production namespaces clean.

## Advanced Topics

- [Abyss Storage Guide](abyss-storage.md) — storing and retrieving objects
- [Versioning Guide](versioning.md) — versioning strategies
- [Security Guide](security.md) — access control

## See Also

- Related CLI commands: `chorais abyss store/get/list`, `chorais run --namespace`
- Related guides: [Abyss Storage](abyss-storage.md), [Versioning](versioning.md)
- Reference: [Chorais CLI](../cli/chorais/index.md)
- Examples: [Abyss Commands](../cli/chorais/abyss.md)
