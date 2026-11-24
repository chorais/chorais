# chord run

Execute a Chord source file through the unified ingestion and runtime pipeline.

## Synopsis

```bash
chord run <file> [OPTIONS]
```

## Description

`chord run` executes a Chord source file through the canonical staged pipeline, producing deterministic JSON output representing the program's execution.

This command:
- Reads the `.chord` source file
- Parses and validates the syntax
- Builds the IR (intermediate representation)
- Applies expansion passes (defaults, inheritance, resolution)
- Generates the EffectiveIR
- Executes the program
- Persists run evidence (see [Run Evidence](#run-evidence))
- Outputs canonical JSON representation

## Arguments

- `<file>` — Path to the `.chord` source file (required)

## Options

- `--encoding <ENCODING>` — File encoding for reading source (default: `utf-8`)
- `--no-color` — Disable ANSI color output
- `--output {text|json|yaml}` — Reserved. Not consumed by `chord run` — run output is canonical runtime JSON

Global options (see [`chord`](../index.md)) also apply: `--envelope-version`, `--namespace`, `--output-format`.

## Run Evidence

Every `chord run` persists a DPI-aligned evidence artefact (AL3-WP-3 Stream B) to the shared trace corpus:

```text
outputs/traces/<execution_id>.json
```

The artefact records:

- `artefact_kind: chord_run_trace`, `execution_id`, `created_at`
- `actor_type: chord_program`, `actor_reference` (the executed source file)
- `trace_hashes.runtime_canonical_digest` — SHA-256 over the canonicalised runtime result (the same digest the replay stage computes)
- the full canonical runtime result, including the runtime trace event list

Artefacts in this corpus are exposed through the governance provenance surfaces (`/api/provenance/traces`), so chord execution evidence is inspectable alongside cognition run traces. A run whose status is `error` still persists evidence — evidence of failure is evidence. If the artefact cannot be written, a warning is emitted to stderr and the run outcome is unchanged.

## Examples

### Basic execution

```bash
chord run program.chord
```

Output: canonical JSON representation of the program

### Custom encoding

```bash
chord run program.chord --encoding iso-8859-1
```

### Using Abyss namespace

```bash
chord run program.chord --namespace team/project --envelope-version 2
```

## Output Format

The default output is the canonical runtime JSON result (status, final stage, accumulated outputs, trace summary and metadata), rendered by the configured output format (`--output-format` / `CHORAIS_OUTPUT_FORMAT`).

## Environment Variables

- `CHORAIS_OUTPUT_FORMAT` — Default output format (text, json, yaml)
- `NO_COLOR` — Disable ANSI colors when set

## Error Codes

- `0` — Success
- `1` — Execution error (parse, validation, or runtime error)

## Related Commands

- [`chord test`](../test/index.md) — Validation pipeline with golden-file comparison
