# chorais workspace-overlays

Show workspace overlays materialized into the runtime hub.

## Synopsis

```bash
chorais workspace-overlays [--workspace-root <PATH>]
```

## Description

`chorais workspace-overlays` shows the workspace overlays that have been materialized into the runtime hub. Overlays represent workspace-level customizations applied on top of the base runtime, and this command reports which ones are currently active.

Key features:
- Shows materialized workspace overlays
- Reports overlay state in the runtime hub
- Workspace-root aware

## Options

- `--workspace-root <PATH>` — Workspace root directory to inspect (default: `.`)

## Examples

### Show overlays for the current workspace

```bash
chorais workspace-overlays
```

### Show overlays for a specific workspace

```bash
chorais workspace-overlays --workspace-root .
```

### Show overlays for an explicit workspace path

```bash
chorais workspace-overlays --workspace-root /path/to/workspace
```

## Related Commands

- [`chorais workspace-list`](./workspace-list.md) — List discovered workspace assets
- [`chorais workspace-validate`](./workspace-validate.md) — Validate workspace asset manifests
- [`chorais registry`](./registry.md) — Registry operations

## See Also

- [User Guide: Runtime & Observability](../../user/runtime/)
- [CLI Architecture](../../design/architecture/README.md)
