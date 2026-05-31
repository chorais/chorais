# Example: LSP Workflow

Category: [Examples](README.md)
Related: [Start Here](../start-here.md) | [For Developers](../for-developers.md)

Source: `ensemble/examples/lsp/lsp_editor_workflow/source.chord`

This example demonstrates deterministic editor integration for:
- hover
- go-to definition
- completions
- document symbols
- workspace symbols

Expected ecosystem checks:
- repeated LSP requests return stable payloads
- symbols/completions are deterministic and include X.10 assets

See also:
- [LSP Server (X.10.5)](../chord-lsp-server.md)
