# Chord VS Code Extension

Official VS Code extension scaffold for Chord language authoring and diagnostics.

## Features

- Syntax highlighting for:
  - Chord/scena source
  - IR files (`.ir.json`)
  - EffectiveIR files (`.effective-ir.json`)
- Snippets for scena, persona, capability, provider, and test patterns
- Static hover documentation for key language/runtime terms with docs-site links
- Command palette actions:
  - `Chord: Run`
  - `Chord: Test`
  - `Chord: Explain`
  - `Chord: Inspect Scena`
  - `Chord: Inspect IR`
  - `Chord: Inspect EffectiveIR`
- Inline diagnostics sourced from CLI explain/inspect output
- Minimal LSP client/server placeholder scaffold in `client/`

## Commands and CLI Integration

All commands shell out to the configured CLI executable (default: `chord`) and stream output to the `Chord CLI` output channel.

Configuration:

- `chord.cliPath`: path to CLI executable
- `chord.docsSiteBase`: docs-site base URL used in hover links
- `chord.enableDiagnostics`: enable/disable diagnostics refresh

## Diagnostics Behavior

Diagnostics run on save and after command execution.

The extension prefers structured JSON output from:

- `chord explain <file> --json`
- `chord inspect ir <file> --json`

If structured output is unavailable, it falls back to deterministic text-pattern parsing and publishes only confident diagnostics.

## Screenshots

Screenshot placeholders:

- `docs/screenshots/chord-syntax.png` (placeholder)
- `docs/screenshots/chord-diagnostics.png` (placeholder)

## Constraints

- No compiler/runtime/language semantics are implemented in this extension.
- LSP is placeholder-only in this tranche.
- No network access is required for extension operation.

## Related Docs

- [Tranche design](../../../docs/design/tranches/developer-experience.ide-vscode.md)
- [IDE ADR](../../../docs/adr/0062-ide-vscode.md)
- [IDE diagram](../../../docs/design/diagrams/ide-vscode/overview.mmd)
- [Contributor notes](../../../docs/contributing/ide-vscode.md)