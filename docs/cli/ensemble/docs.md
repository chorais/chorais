# ensemble docs

Build a deterministic ecosystem docs site.

## Synopsis

```bash
ensemble docs [--project-root <PATH>] [--output-dir <PATH>] [OPTIONS]
```

## Description

`ensemble docs` builds a deterministic ecosystem documentation site from the project. The build result is wrapped in a NatosEnvelope and printed as JSON.

Key features:
- Builds the ecosystem docs site
- Deterministic output
- Configurable project root and output directory

## Options

- `--project-root <PATH>` — Project root used to locate the docs source (default: current directory)
- `--output-dir <PATH>` — Directory where the built site is written (default: derived from the project)

### Global Options

- `--envelope-version {1,2}` — NatosEnvelope version (default: 1)
- `--namespace <STR>` — Abyss namespace for versioned storage
- `--output-format {text|json|yaml}` — Output format
- `--no-color` — Disable ANSI color output

## Examples

### Build the docs site

```bash
ensemble docs
```

### Build the docs site to a specific directory

```bash
ensemble docs --output-dir ./site
```

### Build the docs site for a specific project

```bash
ensemble docs --project-root /path/to/project --output-dir ./site
```

## Output Format

Output is a JSON NatosEnvelope with the build result:

```json
{
  "envelope_version": 1,
  "envelope_type": "ensemble.docs",
  "execution_id": "...",
  "namespace": "...",
  "trace_id": "...",
  "runtime_result": {...},
  "metadata": {
    "version": 1,
    "namespace": "..."
  }
}
```

## Environment Variables

- `CHORAIS_OUTPUT_FORMAT` — Default output format
- `NO_COLOR` — Disable ANSI colors

## Error Codes

- `0` — Success
- `1` — Command error

## Related Commands

- [`ensemble onboard`](./onboard.md) — Print the onboarding walkthrough
- [`ensemble examples`](./examples.md) — Print example gallery metadata
- [`ensemble workspace`](./workspace.md) — Inspect workspace asset ingestion

## See Also

- [ensemble index](./index.md)
