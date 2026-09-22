# Workspace

Configuring and managing Chorais workspaces — discovering assets, validating manifests, and materializing overlays.

## Quick Start

```bash
# List discovered workspace assets
chorais workspace-list --workspace-root .

# Validate workspace asset manifests
chorais workspace-validate --workspace-root .

# Show workspace overlays materialized into the runtime hub
chorais workspace-overlays --workspace-root .

# Inspect workspace asset ingestion with ensemble
ensemble workspace --workspace-root . --onboard
```

## Concepts

A **workspace** is a directory that contains Chorais assets — personas, pipes, clusters, and other registry entries. Chorais provides three workspace commands plus an Ensemble surface:

- **`chorais workspace-list`** — discovers and lists the assets present in a workspace root.
- **`chorais workspace-validate`** — validates the workspace asset manifests.
- **`chorais workspace-overlays`** — shows the workspace overlays materialized into the runtime hub.
- **`ensemble workspace`** — inspects workspace asset ingestion for ensemble loaders.

Key concepts:

- **Workspace root** — the directory to scan. All three `chorais` commands take `--workspace-root` (default `.`).
- **Asset** — a registered entity in the workspace (persona, pipe, cluster, etc.).
- **Manifest** — the metadata describing workspace assets; validated by `workspace-validate`.
- **Overlay** — a workspace layer materialized into the runtime registry hub.
- **Onboarding hint** — `ensemble workspace --onboard` adds a hint pointing to `chorais workspace-overlays` for verifying runtime materialization.

## Prerequisites

- The toolchain installed
- A workspace directory containing registered assets
- Familiarity with the [Registry Guide](registry.md)

## Step-by-Step Workflow

### 1. List workspace assets

```bash
chorais workspace-list --workspace-root .
```

Discovers and lists the assets in the workspace root. Use an explicit path to scan a different workspace:

```bash
chorais workspace-list --workspace-root /path/to/workspace
```

### 2. Validate the manifests

```bash
chorais workspace-validate --workspace-root .
```

Validates the workspace asset manifests and reports a summary with status `ok` on success.

### 3. Show materialized overlays

```bash
chorais workspace-overlays --workspace-root .
```

Shows the workspace overlays materialized into the runtime hub, including the hub categories and the workspace registry snapshot.

### 4. Inspect with Ensemble

```bash
ensemble workspace --workspace-root .
```

Inspects workspace asset ingestion for ensemble loaders. Add `--onboard` to include an onboarding hint:

```bash
ensemble workspace --workspace-root . --onboard
```

The hint suggests verifying runtime overlay materialization with `chorais workspace-overlays`.

## Example: Workspace Verification

```bash
# 1. List the assets in the workspace
chorais workspace-list --workspace-root .

# 2. Validate the manifests
chorais workspace-validate --workspace-root .

# 3. Confirm overlays materialize into the runtime hub
chorais workspace-overlays --workspace-root .

# 4. Inspect ingestion with ensemble and an onboarding hint
ensemble workspace --workspace-root . --onboard
```

## Best Practices

- **Always pass `--workspace-root`** — be explicit about which workspace you're operating on.
- **Validate after changes** — run `chorais workspace-validate` after adding or editing assets.
- **Verify overlays** — after onboarding, confirm assets materialize with `chorais workspace-overlays`.
- **Use `--onboard` for new workspaces** — it adds a helpful hint pointing to overlay verification.
- **Combine with registry tooling** — use `chorais registry` to inspect the full registry state.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| No assets listed | Verify `--workspace-root` points at a workspace with registered assets |
| Validation fails | Run `chorais workspace-validate` to see which manifests are invalid |
| Overlays not materialized | Confirm assets are registered and re-run `chorais workspace-overlays` |
| Ensemble shows no assets | Check `--workspace-root` and that assets are registered for ensemble loaders |

## Performance Considerations

- Workspace commands scan the workspace root — keep large asset trees organized to speed discovery.
- `workspace-list` and `workspace-validate` are lightweight and safe to run frequently.
- `workspace-overlays` builds the runtime hub; run it when you need to verify materialization.

## Advanced Topics

- [Registry Guide](registry.md) — registry operations and consistency
- [Publishing Guide](publishing.md) — distributing programs with Ensemble
- [Namespace Organization Guide](namespace-organization.md) — organizing workspaces

## See Also

- Related CLI commands: `chorais workspace-list/workspace-validate/workspace-overlays`, `ensemble workspace`
- Related guides: [Registry](registry.md), [Publishing](publishing.md), [Namespace Organization](namespace-organization.md)
- Reference: [Chorais CLI](../cli/chorais/index.md), [Ensemble CLI](../cli/ensemble/index.md)
- Examples: [Workspace Commands](../cli/chorais/workspace-list.md), [Ensemble Workspace](../cli/ensemble/workspace.md)
