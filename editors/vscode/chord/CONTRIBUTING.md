# Contributing To The Chord VS Code Extension

This extension is a tooling surface and must not change Chord or Chorais runtime behavior.

## Scope Rules

Allowed:

- grammar updates
- snippets
- hover tables
- command wiring to existing CLI commands
- diagnostics parsing improvements
- extension documentation
- placeholder LSP scaffold maintenance

Forbidden in this extension tranche:

- changes under `chord/` or `chorais/`
- changes to compiler/runtime/scena/IR/EffectiveIR semantics
- full LSP feature implementation

## Development Workflow

1. Update extension files under `editors/vscode/chord/`.
2. Run `npm install` and `npm run compile` inside this extension folder.
3. Validate command behavior against local `chord` CLI.
4. Keep hover summaries consistent with `docs/spec/` and `docs/governance/`.
5. Update `CHANGELOG.md` for user-visible changes.

## Diagnostics Guidance

- Prefer structured JSON parsing for CLI explain/inspect output.
- Emit diagnostics only when location data is trustworthy.
- Route ambiguous failures to output channel text instead of speculative editor markers.

## LSP Placeholder Guidance

The `client/` folder is intentionally minimal and non-functional in this tranche. Do not advertise semantic LSP features until implemented in a dedicated future tranche.