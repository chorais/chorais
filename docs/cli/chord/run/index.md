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
- Outputs canonical JSON representation

## Arguments

- `<file>` — Path to the `.chord` source file (required)

## Options

### Input/Output

- `--encoding <ENCODING>` — File encoding for reading source (default: `utf-8`)
- `--output-format {text|json|yaml}` — Output format
- `--no-color` — Disable ANSI color output

### Execution

- `--timeout <SECONDS>` — Maximum execution time in seconds (optional)
- `--dry-run` — Parse and validate without executing

### Debugging

- `--verbose` — Enable verbose output
- `--debug` — Enable debug mode with additional logging
- `--trace` — Enable execution tracing

### Envelope & Versioning

- `--envelope-version {1,2}` — NatosEnvelope version (1=legacy, 2=namespace-aware)
- `--namespace <STR>` — Abyss namespace for versioned storage

## Examples

### Basic execution

```bash
chord run program.chord
```

Output: Canonical JSON representation of the program

### Custom encoding

```bash
chord run program.chord --encoding iso-8859-1
```

### JSON output with no colors

```bash
chord run program.chord --output-format json --no-color
```

### Dry-run (validate without executing)

```bash
chord run program.chord --dry-run
```

### Verbose debugging

```bash
chord run program.chord --verbose --debug
```

### With timeout

```bash
chord run program.chord --timeout 30
```

### Using Abyss namespace

```bash
chord run program.chord --namespace team/project --envelope-version 2
```

## Output Format

### Default (JSON)

```json
{
  "execution_id": "...",
  "scena": "DefaultScena",
  "status": "success",
  "output": {...},
  "metadata": {...}
}
```

### YAML

```yaml
execution_id: "..."
scena: "DefaultScena"
status: "success"
output: {...}
metadata: {...}
```

### Text

Human-readable summary of execution result.

## Environment Variables

- `CHORAIS_OUTPUT_FORMAT` — Default output format (text, json, yaml)
- `NO_COLOR` — Disable ANSI colors when set
- `CHORD_TIMEOUT` — Default timeout in seconds

## Error Codes

- `0` — Success
- `1` — Syntax error
- `2` — Runtime error
- `3` — Validation error
- `4` — Timeout
- `5` — File not found

## Related Commands

- [`chord test`](../test/index.md) — Run tests with golden file comparison
- [`chord inspect`](../inspect/index.md) — Analyze artifacts
- [`chord visualise`](../visualise/index.md) — Generate diagrams
- [`chord explain`](../explain/index.md) — Show diagnostics

## See Also

- [Chord Language Guide](../../../user/chord/01-getting-started.md)
- [Error Handling](../../../runtime/errors.md)
- [Runtime Execution](../../../runtime/overview.md)
