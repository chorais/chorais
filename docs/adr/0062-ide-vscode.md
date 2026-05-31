# ADR-0062: Official VS Code Extension for Chord

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Proposed
Date: 2026-05-31
Links:
- [Tranche design](../design/tranches/developer-experience.ide-vscode.md)
- [Docs index refinement ADR](0061-docs-index-refinement.md)

## Context

Chord now has a stable CLI surface for run, test, explain, and inspect, plus a restored documentation corpus covering language contracts, governance surfaces, examples, and developer guidance. However, there is no official editor integration for VS Code, which leaves developers without first-party syntax highlighting, snippets, hover documentation, command routing, or inline diagnostics.

The project needs an IDE entrypoint that improves day-to-day usability without altering frozen language or runtime behavior.

## Decision

Adopt a first-party VS Code extension under `editors/vscode/chord/` with these boundaries:

- use TextMate grammars for lexical syntax highlighting
- provide snippets for common Chord and scena authoring patterns
- provide static hover documentation sourced from durable docs
- route command palette actions through the existing CLI
- derive inline diagnostics from CLI explain/inspect output only
- include a minimal non-functional LSP scaffold for future extension

The extension is tooling-only. It does not own parsing, lowering, runtime execution, or governance logic.

## Consequences

Positive:

- first-party IDE experience for Chord in VS Code
- faster onboarding and authoring for developers
- better discoverability of docs and examples from inside the editor
- preserves existing compiler/runtime boundaries

Trade-offs:

- extension behavior depends on stable CLI output shapes
- hover content requires periodic synchronization with durable docs
- placeholder LSP scaffold adds a maintenance surface before semantic features exist

## Alternatives Considered

1. Implement a full language server immediately.
- Rejected: exceeds tranche scope and increases freeze risk.

2. Ship snippets and grammar only, with no CLI or diagnostics integration.
- Rejected: too shallow to count as an official IDE experience.

3. Modify CLI or runtime internals to better fit the extension.
- Rejected: this tranche must consume existing interfaces, not change them.

4. Rely on remote docs services for hover content.
- Rejected: violates offline and determinism constraints.

## Documentation Lifecycle Rules

- extension feature documentation belongs under the extension itself plus tranche and contributor notes in `docs/`
- hover content sources must trace back to durable docs in `docs/spec/`, `docs/governance/`, or `docs/examples/`
- docs-site links may be referenced but site content must not be embedded into the extension bundle as a replacement for local hover summaries
- future LSP tranches should supersede this ADR only when semantic editor capabilities are truly implemented

## Tooling Taxonomy Rules

- grammar files are lexical assets, not language-semantic authorities
- snippets are authoring helpers, not normative examples unless explicitly marked
- command integrations are adapters over the CLI, not duplicated execution logic
- diagnostics are CLI-derived and should not claim stronger semantic guarantees than their source surface provides

## Governance Notes

This ADR authorizes editor tooling and extension scaffolding only. It does not authorize language, runtime, scena, IR, EffectiveIR, or CLI behavior changes.