# Contributor Notes: IDE Zed

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Status: Prompt A design guidance for developer-experience.ide-zed

## Purpose

This guidance defines how contributors should maintain the first-party Zed extension for Chord without crossing frozen language/runtime boundaries.

## Extension Responsibility Boundaries

The extension may own:

- extension manifest and metadata
- syntax grammars
- snippets
- static hover lookup tables
- command palette mappings to CLI
- diagnostics parsing and inline publication logic
- Zed-native LSP config placeholder
- extension README, CHANGELOG, and CONTRIBUTING docs

The extension must not own:

- language semantics
- runtime semantics
- scena/IR/EffectiveIR behavior definitions
- compiler or runtime implementation logic
- provider/capability registry implementation

## Source of Truth Rules

- language and contract semantics come from `docs/spec/`
- governance semantics come from `docs/governance/`
- practical shape examples come from `docs/examples/`
- command semantics come from the existing CLI

If extension guidance conflicts with durable docs, durable docs win.

## Grammar Maintenance Guidance

- keep highlighting lexical and conservative
- avoid semantic claims beyond tokenization
- prefer explicit keyword and structure coverage over broad ambiguous rules
- document known grammar limitations

## Snippet Maintenance Guidance

- keep snippets minimal and deterministic
- prefer canonical key ordering where examples imply ordering
- mark snippets as templates, not full semantic guarantees

## Hover and Docs-Link Guidance

- hover entries should remain concise and stable
- each hover concept should map to durable docs sources
- docs-site links are outbound references only
- do not embed docs-site content directly in extension payloads

## Command and Diagnostics Guidance

- commands must shell out to CLI instead of duplicating execution behavior
- diagnostics should only be published inline when source spans are sufficiently trustworthy
- uncertain diagnostics should be routed to output surfaces instead of speculative inline markers

## LSP Placeholder Guidance

- keep LSP config explicitly non-functional in this tranche
- do not advertise unsupported language-server features
- reserve the surface for future semantic editor tranches

## Future Tranche Expectations

Likely follow-on work after this tranche:

- richer diagnostics schema alignment
- semantic hovers/completions once full LSP is implemented
- grammar coverage refinements from real-world examples
- expanded editor parity across VS Code and Zed