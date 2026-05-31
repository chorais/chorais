# Contributor Notes: IDE VS Code

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Status: Prompt A design guidance for developer-experience.ide-vscode

## Purpose

This guidance defines how contributors should maintain the first-party VS Code extension for Chord without crossing frozen compiler, runtime, or language boundaries.

## Extension Responsibility Boundaries

The extension may own:

- grammar files
- snippets
- hover documentation lookup tables
- command palette wiring
- CLI shell-out adapters
- diagnostics mapping inside VS Code
- README, CHANGELOG, and extension-local contributing guidance
- placeholder LSP scaffold

The extension must not own:

- parsing authority
- lowering logic
- runtime execution logic
- scenario, IR, or EffectiveIR semantics
- provider or capability registry implementation

## Source of Truth Rules

- language and contract meaning comes from `docs/spec/`
- governance meaning comes from `docs/governance/`
- practical examples come from `docs/examples/`
- command behavior comes from the existing Chord CLI, not duplicated extension logic

When hover content, snippets, or README text would conflict with a spec or governance document, the durable docs win.

## Grammar Maintenance Guidance

- keep TextMate grammars lexical and conservative
- prefer under-highlighting to misleading semantic claims
- add representative examples before broadening match patterns
- document known limitations in the extension README

## Snippet Maintenance Guidance

- keep snippets minimal, readable, and deterministic
- prefer canonical field ordering where examples imply ordering
- mark illustrative snippets clearly if they are not full runnable programs

## Hover and Docs-Link Guidance

- hover entries should be concise summaries with stable terminology
- each hover family should map back to one or more durable docs pages
- docs-site links are allowed as outbound references only
- do not embed site content or require network access

## Command and Diagnostics Guidance

- commands must shell out to the CLI rather than reimplementing pipeline behavior
- diagnostics should only be emitted when source output can be mapped confidently
- ambiguous failures should go to an output channel instead of being forced into misleading editor spans

## LSP Placeholder Guidance

- keep the placeholder scaffold explicit and clearly non-functional
- do not advertise unsupported editor capabilities in manifest contributions
- reserve the folder structure for future semantic-editor tranches

## Future Tranche Expectations

Likely follow-on work after this tranche:

- richer structured diagnostics integration
- semantic hovers or completions via a real language server
- test coverage for grammar and snippet surfaces
- docs-site and editor-experience alignment refinements