# Chord Example Gallery (X.10.7)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Chord Documentation Site](./chord-docs-site.md)
- [Chord Docs Versioning](./chord-docs-versioning.md)
- [Chord Docs Navigation](./chord-docs-navigation.md)
- [Provider Registry (X.10.1)](./chord-provider-registry.md)
- [Persona Bundles (X.10.2)](./chord-persona-bundles.md)
- [Scena Library (X.10.3)](./chord-scena-library.md)
- [CLI Extensions (X.10.4)](./chord-cli-extensions.md)
- [LSP Server (X.10.5)](./chord-lsp-server.md)

## Gallery Scope
The X.10.7 gallery is versioned and deterministic. It demonstrates the frozen Chord lowering/runtime pipeline while showing additive ecosystem workflows:
- language basics and governance transitions
- provider and persona selection workflows
- scena library template/macro workflows
- CLI and LSP workflows

## Per-Example Explanations
- [Language Basic Syntax](./examples/chord-example-language-basic-syntax.md)
- [Language Governance Transitions](./examples/chord-example-language-governance-transitions.md)
- [Provider Selection Workflow](./examples/chord-example-provider-selection.md)
- [Persona Compatibility Workflow](./examples/chord-example-persona-compatibility.md)
- [Scena Template Two Stage](./examples/chord-example-scena-template-two-stage.md)
- [Scena Macro Strict Guard](./examples/chord-example-scena-macro-strict-guard.md)
- [CLI Workflow](./examples/chord-example-cli-workflow.md)
- [LSP Workflow](./examples/chord-example-lsp-workflow.md)

## Determinism Contract
All gallery examples include deterministic ordering metadata and stable source paths in:
- `ensemble/examples/index.json`
- per-example `example.json`

Each example source is a frozen-compatible Chord program that can be parsed, lowered, canonicalised, and executed without introducing new language/runtime constructs.
