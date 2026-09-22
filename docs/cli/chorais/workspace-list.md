# chorais workspace-list

List discovered workspace assets.

## Synopsis

```bash
chorais workspace-list [--workspace-root <PATH>]
```

## Description

`chorais workspace-list` discovers and lists the assets present in a Chorais workspace. It scans the workspace root for registered assets (such as personas, pipes, clusters, and other registry entries) and reports what was found.

Key features:
- Discovers workspace assets from the given root
- Reports discovered assets in a structured listing
- Workspace-root aware

## Options

- `--workspace-root <PATH>` — Workspace root directory to scan (default: `.`)

## Examples

### List assets in the current directory

```bash
chorais workspace-list
```

### List assets in a specific workspace

```bash
chorais workspace-list --workspace-root .
```

### List assets in an explicit workspace path

```bash
chorais workspace-list --workspace-root /path/to/workspace
```

## Related Commands

- [`chorais workspace-validate`](./workspace-validate.md) — Validate workspace asset manifests
- [`chorais workspace-overlays`](./workspace-overlays.md) — Show workspace overlays in runtime hub
- [`chorais registry`](./registry.md) — Registry operations

## See Also

- [User Guide: Runtime & Observability](../../user/runtime/)
- [CLI Architecture](../../design/architecture/README.md)
