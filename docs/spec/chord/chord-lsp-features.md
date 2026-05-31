# Chord LSP Features (X.10.5)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Chord LSP Server](./chord-lsp-server.md)
- [Chord LSP Editor Integration](./chord-lsp-editor-integration.md)

## Supported Features
1. Syntax tokenization/highlighting (`textDocument/semanticTokens/full`)
2. Diagnostics (`textDocument/diagnostic`)
3. Hover (`textDocument/hover`)
4. Go-to definition (`textDocument/definition`)
5. Code actions (`textDocument/codeAction`)
6. Document formatting (`textDocument/formatting`)
7. Document symbols (`textDocument/documentSymbol`)
8. Workspace symbols (`workspace/symbol`)
9. Completions (`textDocument/completion`)

## Completion Sources
Completion items include deterministic lists from:
- Chord keywords
- Scena templates from X.10.3
- Providers from X.10.1
- Personas from X.10.2

## Diagnostics Source
Diagnostics are adapted from frozen lint diagnostics and scena validation surfaces through additive adapters; no new diagnostic semantics are introduced.

## Formatting Source
Formatting uses the deterministic formatter introduced in X.10.4 (`format_chord_source`).
