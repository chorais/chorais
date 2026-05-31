# Chord LSP Server (X.10.5)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Chord LSP Features](./chord-lsp-features.md)
- [Chord LSP Editor Integration](./chord-lsp-editor-integration.md)
- [Chord CLI Extensions (X.10.4)](./chord-cli-extensions.md)
- [Chord CLI (X.M.6 baseline)](./chord-cli.md)

## Purpose
X.10.5 adds a first-class additive LSP server for Chord/Chorais without changing frozen grammar, semantics, IR/scena contracts, or runtime behavior.

## Implementation Surface
- `ecosystem/lsp/server.py`
- `ecosystem/lsp/syntax_tokeniser.py`
- `ecosystem/lsp/diagnostics_adapter.py`
- `ecosystem/lsp/metadata_extractors.py`
- `ecosystem/lsp/resolvers.py`
- `ecosystem/lsp/completion_provider.py`
- `ecosystem/lsp/document_store.py`

## Deterministic Guarantees
- Deterministic request dispatch.
- Deterministic diagnostics ordering from frozen lint/validation paths.
- Deterministic symbol/completion/workspace ordering.
- Deterministic text-only outputs for non-graphical editor features.

## Pipeline Usage
LSP handlers are read-only wrappers over the frozen pipeline:
- parse
- IR build
- effective IR build
- scena AST
- validation
- expansion
- canonicalisation

No handler mutates grammar, lowering, semantics, or runtime contracts.
