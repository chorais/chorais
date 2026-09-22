# cognition-ui

Cognition terminal visualisation tools — render persona, cluster, and trace views in the terminal.

## Synopsis

```bash
cognition-ui [--persona <REF>] [--cluster <REF>] [--trace <FILE>] [--timeline] [--summary] [--query <TEXT>] [--subsystem <NAME>] [--stage <NAME>] [--output {text|json|yaml}] [--no-color]
```

## Description

`cognition-ui` renders terminal visualisations for the Cognition engine. It can display a persona view, a cluster view, and a trace timeline. At least one of `--persona`, `--cluster`, or `--trace` must be provided; otherwise the help text is printed and the command exits with code `2`.

Key features:
- Persona view with prompt preview
- Cluster view
- Trace timeline rendering
- Summary tables (compact) vs. full timeline output
- Unified output formatting (text, JSON, YAML)

## Options

- `--persona <REF>` — Persona bundle reference or path
- `--cluster <REF>` — Cluster fixture reference or path
- `--trace <FILE>` — Trace JSON file path
- `--timeline` — Render timeline output for traces
- `--summary` — Render summary tables (compact output)
- `--query <TEXT>` — Query used for the visual inspection dry run (default: `Visual inspection dry run`)
- `--subsystem <NAME>` — Subsystem filter for trace rendering
- `--stage <NAME>` — Stage filter for trace rendering
- `--output {text|json|yaml}` — Output format (default: `text`)
- `--no-color` — Disable ANSI color output

## Examples

### Render a persona view

```bash
cognition-ui --persona analyst@1.0
```

### Render a cluster view

```bash
cognition-ui --cluster arbiter@1.0
```

### Render a trace timeline

```bash
cognition-ui --trace /tmp/trace.json --timeline
```

### Render a compact summary

```bash
cognition-ui --persona analyst@1.0 --summary
```

### JSON output

```bash
cognition-ui --persona analyst@1.0 --output json
```

## Output Format

- **text** — Human-readable terminal rendering (default)
- **json** — Machine-readable JSON
- **yaml** — YAML format

## Error Codes

- `0` — Success
- `1` — Rendering error
- `2` — No view requested (no `--persona`/`--cluster`/`--trace`)

## Related Commands

- [`cognition`](./index.md) — Cognition engine execution
- [`chorais`](../chorais/index.md) — Runtime tooling

## See Also

- [Cognition CLI](./index.md)
- [User Guide: Cognition](../../user/cognition/)
