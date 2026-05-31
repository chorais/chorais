# Chord LSP Editor Integration (X.10.5)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Chord LSP Server](./chord-lsp-server.md)
- [Chord LSP Features](./chord-lsp-features.md)

## Usage Example (Programmatic)

```python
from ensemble.lsp.server import ChoraisLSPServer

server = ChoraisLSPServer()
uri = "file:///workspace/sample.chord"

server.did_open(uri, source_text)

diagnostics = server.handle_request("textDocument/diagnostic", {"uri": uri})
hover = server.handle_request("textDocument/hover", {"uri": uri, "line": 10, "character": 8})
definition = server.handle_request("textDocument/definition", {"uri": uri, "line": 12, "character": 9})
formatting = server.handle_request("textDocument/formatting", {"uri": uri})
completion = server.handle_request("textDocument/completion", {"uri": uri, "line": 0, "character": 0})
```

## Feature Examples
- Diagnostics: structured parse/validation issues.
- Hover: stage/scena/chorus metadata extracted from frozen pipeline artifacts.
- Definition: declaration resolution for stage and top-level symbols.
- Formatting: deterministic canonical source formatting.
- Workspace symbols: providers/personas/scena templates/macros from X.10 bundles.

## Optional VS Code Scaffold
A minimal additive scaffold is provided at:
- `ecosystem/lsp/vscode/extension.json`

This scaffold can be used to wire activation events and command routing in an editor integration layer.
