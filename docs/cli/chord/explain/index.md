# chord explain

Show stage-by-stage diagnostics summary for all pipeline stages.

## Synopsis

```bash
chord explain <file> [--stage {load|scena|ir|effective-ir|all}] [--detailed] [--output {text|json|yaml}] [OPTIONS]
```

## Description

`chord explain` provides a structured diagnostics summary showing what happened at each stage of the Chord compilation and execution pipeline. It's designed to help understand the flow of data transformation and identify where issues occur.

Pipeline stages:
1. **Load** — Source parsing and validation
2. **Scena** — Canonical state machine construction  
3. **IR** — Intermediate representation building
4. **Effective IR** — Final IR with optimizations and inheritance applied
5. **Runtime** — Execution diagnostics

This command:
- Runs through all pipeline stages
- Captures diagnostics at each stage
- Summarizes errors, warnings, and informational messages
- Organizes output by severity and source
- Supports filtering by stage and detail level

## Arguments

- `<file>` — Path to the `.chord` source file (required)

## Options

### Filtering Options

- `--stage {load|scena|ir|effective-ir|all}` — Show diagnostics for specific stage (default: `all`)
- `--detailed` — Show full diagnostic details instead of summary
- `--errors-only` — Show only error-level diagnostics
- `--warnings-only` — Show only warning-level diagnostics

### Output Options

- `--output {text|json|yaml}` — Output format (default: based on `CHORAIS_OUTPUT_FORMAT` or `text`)
- `--no-color` — Disable ANSI color output
- `--encoding <ENCODING>` — File encoding (default: `utf-8`)

### Advanced Options

- `--include-context` — Include source code context for diagnostics
- `--max-message-length <N>` — Truncate messages to N characters (default: unlimited)
- `--group-by {severity|stage|source}` — Organize output by severity, stage, or source

## Examples

### Basic diagnostics for all stages

```bash
chord explain program.chord
```

Output (text format):
```
chord explain - Diagnostics Summary
====================================

File: program.chord

LOAD STAGE (1 diagnostic)
  ℹ️  info: Parsed 145 lines, found 3 personas

SCENA STAGE (2 diagnostics)
  ⚠️  warning: Persona 'Handler' defined but not used
  ℹ️  info: Built scena with 8 states and 12 transitions

IR STAGE (0 diagnostics)
  ✓ No issues

EFFECTIVE-IR STAGE (1 diagnostic)
  ⚠️  warning: Optimization removed dead code in state 'Idle'

OVERALL STATUS: ⚠️  3 warnings, 0 errors
```

### Show only errors

```bash
chord explain program.chord --errors-only
```

### Get detailed diagnostics for scena stage

```bash
chord explain program.chord --stage scena --detailed
```

Output:
```
SCENA STAGE - Detailed Diagnostics
===================================

[SCENA-001] Undefined persona reference
  Severity: error
  Location: line 42, column 15
  Message: Persona 'UnknownHandler' referenced but never defined
  Context:
    41: persona Main {
    42:   extends UnknownHandler
              ^
    43: }
  Suggestion: Define persona 'UnknownHandler' or fix the reference

[SCENA-002] Unused persona
  Severity: warning
  Location: line 15
  Message: Persona 'HelperHandler' is defined but never used
  Suggestion: Remove if unused, or add to scena extends clause
```

### JSON format with context

```bash
chord explain program.chord --output json --include-context
```

Output:
```json
{
  "file": "program.chord",
  "timestamp": "2026-09-18T14:30:00Z",
  "stages": {
    "load": {
      "status": "success",
      "diagnostics": [
        {
          "code": "LOAD-001",
          "severity": "info",
          "message": "Parsed 145 lines",
          "location": null
        }
      ]
    },
    "scena": {
      "status": "success",
      "diagnostics": [
        {
          "code": "SCENA-001",
          "severity": "warning",
          "message": "Persona 'Handler' defined but not used",
          "location": {
            "line": 15,
            "column": 1,
            "context": "persona Handler { ... }"
          }
        }
      ]
    },
    "ir": {
      "status": "success",
      "diagnostics": []
    },
    "effective_ir": {
      "status": "success",
      "diagnostics": []
    }
  },
  "summary": {
    "total_diagnostics": 2,
    "errors": 0,
    "warnings": 1,
    "infos": 1,
    "overall_status": "success_with_warnings"
  }
}
```

### Warnings only in YAML format

```bash
chord explain program.chord --warnings-only --output yaml
```

Output:
```yaml
file: program.chord
stages:
  scena:
    - code: SCENA-001
      severity: warning
      message: Persona 'Handler' defined but not used
      line: 15
  effective_ir:
    - code: EIR-042
      severity: warning
      message: Dead code optimization removed 3 unused transitions
```

### Group diagnostics by source

```bash
chord explain program.chord --group-by source
```

Output:
```
Diagnostics grouped by source:

source=stdlib/core:
  [IR-001] warning: Type mismatch in invoke

source=workspace/common:
  [SCENA-005] info: Persona merged from base

source=user:
  [SCENA-002] warning: Unused persona Handler
  [EIR-042] warning: Dead code removed
```

### IR stage only with source context

```bash
chord explain program.chord --stage ir --include-context
```

### Detailed error analysis with truncation

```bash
chord explain program.chord --errors-only --detailed --max-message-length 200
```

### Full diagnostics pipeline with no colors

```bash
chord explain program.chord --detailed --no-color | tee diagnostics.txt
```

## Output Format

### Text Format (default)

```
chord explain - Diagnostics Summary
====================================

File: program.chord
Timestamp: 2026-09-18T14:30:00Z

LOAD STAGE (1 diagnostic)
  ✓ info: Successfully parsed source

SCENA STAGE (3 diagnostics)
  ⚠️  warning (line 15): Persona 'Handler' defined but not used
  ⚠️  warning (line 28): Duplicate state name 'Idle'
  ℹ️  info: Built state machine with 8 states

IR STAGE (0 diagnostics)
  ✓ No issues

EFFECTIVE-IR STAGE (1 diagnostic)
  ⚠️  warning: Optimization reduced transition table size by 15%

RUNTIME STAGE (0 diagnostics)
  ✓ No issues

SUMMARY
=======
Total Diagnostics: 4
  Errors: 0
  Warnings: 3
  Info: 1

Overall Status: ⚠️  Success (with warnings)
```

### JSON Format

Structured JSON with all diagnostic details, locations, and suggestions.

### YAML Format

Human-friendly YAML with clear hierarchy of stages and diagnostics.

## Environment Variables

- `CHORAIS_OUTPUT_FORMAT` — Default output format (text, json, yaml)
- `NO_COLOR` — Disable ANSI colors when set
- `CHORD_DIAGNOSTICS_LEVEL` — Filter by level (error, warning, info)

## Error Codes

- `0` — Success (no errors)
- `1` — Success with warnings
- `2` — Errors found (compilation failed)
- `3` — File not found
- `4` — File read error
- `5` — Invalid option specified

## Related Commands

- [`chord inspect`](../inspect/index.md) — Detailed inspection of raw artifacts
- [`chord visualise`](../visualise/index.md) — Generate diagrams from artifacts
- [`chord run`](../run/index.md) — Execute and get runtime output
- [`chord test`](../test/index.md) — Validate with golden files

## See Also

- [Error Handling Guide](../../../runtime/errors.md)
- [Diagnostics Reference](../../../runtime/errors.md)
- [Chord Language Guide](../../../user/chord/01-getting-started.md)
- [CLI Architecture](../../../design/architecture/README.md)
