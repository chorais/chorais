# ensemble workspace

Inspect workspace asset ingestion for ensemble loaders.

## Synopsis

```bash
ensemble workspace [--workspace-root <PATH>] [--onboard] [OPTIONS]
```

## Description

`ensemble workspace` inspects workspace asset ingestion for ensemble loaders. It loads the workspace assets from the given root and prints a summary of what was ingested.

Key features:
- Loads workspace assets via the workspace asset loader
- Prints a deterministic summary of ingested assets
- Optional onboarding hint

## Options

- `--workspace-root <PATH>` — Workspace root to inspect (default: `.`)
- `--onboard` — Add an onboarding hint to the output

### Global Options

- `--envelope-version {1,2}` — NatosEnvelope version (default: 1)
- `--namespace <STR>` — Abyss namespace for versioned storage
- `--output-format {text|json|yaml}` — Output format
- `--no-color` — Disable ANSI color output

## Examples

### Inspect the current workspace

```bash
ensemble workspace
```

### Inspect a specific workspace root

```bash
ensemble workspace --workspace-root /path/to/workspace
```

### Inspect with an onboarding hint

```bash
ensemble workspace --onboard
```

## Output Format

Output is a JSON summary of the ingested workspace assets. Unlike `examples` and `docs`, the workspace output is **not** wrapped in a NatosEnvelope — it is a utility command.

## Environment Variables

- `CHORAIS_OUTPUT_FORMAT` — Default output format
- `NO_COLOR` — Disable ANSI colors

## Error Codes

- `0` — Success
- `1` — Command error
- `1` — Workspace asset validation error

## Related Commands

- [`ensemble onboard`](./onboard.md) — Print the onboarding walkthrough
- [`ensemble examples`](./examples.md) — Print example gallery metadata
- [`ensemble docs`](./docs.md) — Build the ecosystem docs site

## See Also

- [ensemble index](./index.md)
