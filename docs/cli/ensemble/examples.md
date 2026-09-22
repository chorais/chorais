# ensemble examples

Print deterministic example gallery metadata.

## Synopsis

```bash
ensemble examples [--project-root <PATH>] [OPTIONS]
```

## Description

`ensemble examples` loads the example gallery index and prints deterministic metadata about the available examples, including the gallery identifier, version, domain count, example count, and the list of example IDs.

Key features:
- Loads the example gallery index
- Prints deterministic gallery metadata
- Output wrapped in a NatosEnvelope

## Options

- `--project-root <PATH>` — Project root used to locate the example gallery (default: current directory)

### Global Options

- `--envelope-version {1,2}` — NatosEnvelope version (default: 1)
- `--namespace <STR>` — Abyss namespace for versioned storage
- `--output-format {text|json|yaml}` — Output format
- `--no-color` — Disable ANSI color output

## Examples

### Print example gallery metadata

```bash
ensemble examples
```

### Print gallery metadata for a specific project

```bash
ensemble examples --project-root /path/to/project
```

## Output Format

Output is a JSON NatosEnvelope with the gallery metadata:

```json
{
  "envelope_version": 1,
  "envelope_type": "ensemble.examples",
  "execution_id": "...",
  "namespace": "...",
  "trace_id": "...",
  "runtime_result": {
    "gallery_id": "...",
    "version": "...",
    "domain_count": 3,
    "example_count": 12,
    "example_ids": ["..."]
  },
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
- [`ensemble docs`](./docs.md) — Build the ecosystem docs site
- [`ensemble workspace`](./workspace.md) — Inspect workspace asset ingestion

## See Also

- [ensemble index](./index.md)
