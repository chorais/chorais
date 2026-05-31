# Chord Zed Extension

Official Zed extension scaffold for Chord language authoring and diagnostics.

## Features

- Syntax highlighting for:
  - Chord/scena source
  - IR files (`*.ir.json`)
  - EffectiveIR files (`*.effective-ir.json`)
- Snippets for scena, persona, capability, provider, test, and basic scena patterns
- Static hover documentation for key terms with docs-site links
- Command actions:
  - `Chord: Run`
  - `Chord: Test`
  - `Chord: Explain`
  - `Chord: Inspect Scena`
  - `Chord: Inspect IR`
  - `Chord: Inspect EffectiveIR`
- Inline diagnostics derived from CLI explain/inspect output
- Minimal Zed-native LSP configuration stub (placeholder only)

## Command and Diagnostic Routing

Commands shell out to the configured CLI executable (default `chord`) and capture stdout/stderr for Zed output surfaces.

Diagnostics pipeline:

1. `chord explain <file> --json`
2. `chord inspect ir <file> --json`
3. deterministic fallback regex parsing for known text diagnostics

## Settings

- `chord.cli_path`: CLI binary path
- `chord.docs_site_base`: docs-site base URL used for hover links

## Screenshots

Screenshot placeholders:

- `docs/screenshots/zed-chord-syntax.png` (placeholder)
- `docs/screenshots/zed-chord-diagnostics.png` (placeholder)

## Constraints

- No runtime/compiler/language semantic changes are implemented in this extension.
- LSP is placeholder-only in this tranche.
- No network dependency is required for extension operation.

## Related Docs

- [IDE Zed tranche design](../../../docs/design/tranches/developer-experience.ide-zed.md)
- [IDE Zed ADR](../../../docs/adr/0063-ide-zed.md)
- [IDE Zed diagram](../../../docs/design/diagrams/ide-zed/overview.mmd)
- [IDE Zed contributor notes](../../../docs/contributing/ide-zed.md)