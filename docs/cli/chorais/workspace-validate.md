# chorais workspace-validate

Validate workspace asset manifests.

## Synopsis

```bash
chorais workspace-validate [--workspace-root <PATH>]
```

## Description

`chorais workspace-validate` validates the asset manifests present in a Chorais workspace. It checks that discovered workspace assets conform to their expected manifest structure and reports any validation issues.

Key features:
- Validates workspace asset manifests
- Reports validation results
- Workspace-root aware

## Options

- `--workspace-root <PATH>` — Workspace root directory to validate (default: `.`)

## Examples

### Validate the current workspace

```bash
chorais workspace-validate
```

### Validate a specific workspace

```bash
chorais workspace-validate --workspace-root .
```

### Validate an explicit workspace path

```bash
chorais workspace-validate --workspace-root /path/to/workspace
```

## Related Commands

- [`chorais workspace-list`](./workspace-list.md) — List discovered workspace assets
- [`chorais workspace-overlays`](./workspace-overlays.md) — Show workspace overlays in runtime hub
- [`chorais registry`](./registry.md) — Registry operations

## See Also

- [User Guide: Runtime & Observability](../../user/runtime/)
- [CLI Architecture](../../design/architecture/README.md)
