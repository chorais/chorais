# chorais exec-scena

Execute scena from run_id or JSON spec and print the integration payload.

## Synopsis

```bash
chorais exec-scena <scena> [--json] [--pretty]
```

## Description

`chorais exec-scena` executes a scena identified by a run ID or a path to a scena spec JSON file, and prints the resulting integration payload. This complements `chorais run` by allowing scena to be executed directly from a run ID or a JSON specification.

Key features:
- Executes scena from a run ID or JSON spec
- Prints the integration payload
- JSON output with optional pretty-printing

## Arguments

- `<scena>` — Run ID or path to scena spec JSON file (required)

## Options

- `--json` — Output the result as JSON
- `--pretty` — Pretty-print the output

## Examples

### Execute a scena from a JSON spec

```bash
chorais exec-scena path/to/scena.json --json
```

### Execute a scena with pretty-printed output

```bash
chorais exec-scena path/to/scena.json --json --pretty
```

### Execute a scena from a run ID

```bash
chorais exec-scena <run_id> --json
```

## Related Commands

- [`chorais run`](./run.md) — Execute a Chord file through the runtime
- [`chorais validate-chord`](./validate-chord.md) — Transport chord validation payload
- [`chorais validate`](./validate.md) — Validate a chord file for runtime compatibility

## See Also

- [User Guide: Runtime Execution](../../user/sutarti/03-execution-commands.md)
- [CLI Architecture](../../design/architecture/README.md)
