# Contributing To The Chord Zed Extension

This extension is a tooling adapter and must not change Chord or Chorais runtime behavior.

## Scope Rules

Allowed:

- extension manifest and metadata updates
- syntax grammar updates
- snippets
- hover mapping data
- command definitions and output routing
- diagnostics parser configuration
- LSP placeholder maintenance
- extension documentation

Forbidden in this tranche:

- changes under `chord/` or `chorais/`
- changes to runtime/compiler/scena/IR/EffectiveIR semantics
- full LSP implementation

## Maintenance Workflow

1. Update extension files under `editors/zed/chord/`.
2. Keep command and diagnostics behavior routed through existing CLI surfaces.
3. Keep hover summaries aligned with durable docs in `docs/spec/` and `docs/governance/`.
4. Keep snippets deterministic and minimal.
5. Update `CHANGELOG.md` for user-visible changes.

## Diagnostics Guidance

- Prefer structured JSON parsing from explain/inspect output.
- Emit inline diagnostics only when source span confidence is sufficient.
- Route ambiguous failures to command output surfaces.

## LSP Placeholder Guidance

`lsp/config.json` is intentionally non-functional in this tranche. Do not advertise semantic LSP capabilities until a dedicated future tranche implements a real server.