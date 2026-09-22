# cognition

Run the cognition engine with a selected LLM provider.

## Synopsis

```bash
cognition [--provider {openai|azure|local|gemini|claude|ollama|vllm}] [--persona <REF>]... [--cluster <REF>] [--query <TEXT>] [--config-provider <NAME>] [OPTIONS]
```

## Description

`cognition` runs the cognition engine with a selected LLM provider. It resolves persona and cluster references, executes the cognition pipeline, builds a persona prompt, and generates output through the configured provider.

Key features:
- Single-command execution of the cognition engine
- Multiple supported LLM providers
- Persona and cluster reference resolution
- Output truncation detection

## Options

- `--provider {openai|azure|local|gemini|claude|ollama|vllm}` — LLM provider to use
- `--persona <REF>` — Persona reference (repeatable). Formats: `name@version`, `namespace/name@version`, `stdlib:`, `workspace:`, `plugin:`, `path:`. Defaults to `analyst@1.0` and `core/researcher@1.0` when omitted.
- `--cluster <REF>` — Cluster reference. Formats: `name@version`, `namespace/name@version`, `stdlib:`, `workspace:`, `plugin:`, `path:`. Defaults to `arbiter@1.0` when omitted.
- `--query <TEXT>` — Query to run through the engine (default: `Assess deterministic cognition pipeline state`)
- `--config-provider <NAME>` — Fallback provider from config semantics

### Global Options

- `--envelope-version {1,2}` — NatosEnvelope version (default: 1)
- `--namespace <STR>` — Abyss namespace for versioned storage
- `--output-format {text|json|yaml}` — Output format
- `--no-color` — Disable ANSI color output

## Examples

### Run with default settings

```bash
cognition
```

Uses the default personas (`analyst@1.0`, `core/researcher@1.0`), the default cluster (`arbiter@1.0`), and the default query.

### Run with a specific provider and query

```bash
cognition --provider openai --query "Analyze the current state"
```

### Run with specific personas

```bash
cognition --persona analyst@1.0 --persona core/researcher@1.0
```

### Run with a specific cluster

```bash
cognition --cluster arbiter@1.0
```

### Run with a config fallback provider

```bash
cognition --config-provider local
```

## Output Format

The command prints key/value lines to stdout:

```
selected_persona=<persona_id>
llm_output=<generated text>
truncation_detected=<true|false>
truncation_reason=<reason>        # only when truncation detected
suggested_action=<action>         # only when truncation detected
trace_hash=<hash>
```

If output truncation is detected, a warning is written to stderr.

## Environment Variables

- `CHORAIS_OUTPUT_FORMAT` — Default output format
- `NO_COLOR` — Disable ANSI colors

## Error Codes

- `0` — Success
- `1` — Command error

## Related Commands

- [`chorais`](../chorais/index.md) — Runtime tools
- [`ensemble`](../ensemble/index.md) — Ecosystem-level tools

## See Also

- [Governance Guide](../../guides/governance.md)
- [Determinism Guide](../../guides/determinism.md)
