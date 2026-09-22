# ensemble onboard

Print a deterministic first-run onboarding walkthrough.

## Synopsis

```bash
ensemble onboard [--example <NAME>] [--show-commands] [OPTIONS]
```

## Description

`ensemble onboard` prints a deterministic first-run onboarding walkthrough for the ecosystem. It is designed to guide a new user through the initial setup steps in a stable, reproducible way.

Key features:
- Deterministic walkthrough output (stable across runs)
- Optional example selection
- Optional display of the underlying commands

## Options

- `--example <NAME>` — Select a specific example to feature in the walkthrough (e.g. `example1_basic`)
- `--show-commands` — Also print the underlying commands that the walkthrough describes

### Global Options

- `--envelope-version {1,2}` — NatosEnvelope version (default: 1)
- `--namespace <STR>` — Abyss namespace for versioned storage
- `--output-format {text|json|yaml}` — Output format
- `--no-color` — Disable ANSI color output

## Examples

### Basic onboarding walkthrough

```bash
ensemble onboard
```

Prints the deterministic first-run onboarding walkthrough.

### Onboard with a specific example

```bash
ensemble onboard --example example1_basic
```

### Show the underlying commands

```bash
ensemble onboard --show-commands
```

## Output Format

`onboard` prints the walkthrough as plain text to stdout.

## Environment Variables

- `CHORAIS_OUTPUT_FORMAT` — Default output format
- `NO_COLOR` — Disable ANSI colors

## Error Codes

- `0` — Success
- `1` — Command error

## Related Commands

- [`ensemble examples`](./examples.md) — Print example gallery metadata
- [`ensemble docs`](./docs.md) — Build the ecosystem docs site
- [`ensemble workspace`](./workspace.md) — Inspect workspace asset ingestion

## See Also

- [ensemble index](./index.md)
