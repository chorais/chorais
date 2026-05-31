# Contributor Notes: Scena Pattern Library

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Status: Prompt A design guidance for ecosystem.scena-pattern-library

## Purpose

Define how contributors maintain reusable, deterministic scena patterns under `ecosystem/scena-pattern-library/`.

## Allowed Changes

Contributors may edit:

- category `pattern.md` files
- pattern templates and examples
- category `README.md` guidance and cross-links
- top-level pattern index/taxonomy/usage/maintenance docs
- audit-expansion notes and links for pattern-library validation

Contributors must not edit:

- code under `chord/` or `chorais/`
- scena/IR/EffectiveIR semantic implementations
- runtime/compiler internals

## Required Category Surfaces

Every category must include:

- `pattern.md`
- `templates/`
- `examples/`
- `README.md`
- usage examples
- cross-links

## Pattern Safety Rules

Patterns must remain:

- deterministic
- minimal
- composable
- persona-safe
- capability-safe
- provider-safe
- blueprint-compatible
- audit-validated

## Test Discipline (Mandatory)

Acceptance criteria must be mirrored with:

- golden tests
- dark tests
- fastlane tests

Coverage expectations:

- golden: completeness, determinism, structure, cross-links, governance alignment
- dark: missing artefacts, broken references, invalid syntax/metadata/references
- fastlane: minimal presence, structural smoke, ingestion readiness

## Audit Expansion Discipline

When updating `ecosystem/blueprints/audit/prompt-d-blueprints-audit.md`, include:

- pattern-library structural checks
- pattern-library determinism checks
- pattern-library governance checks

All additions must remain deterministic, minimal, non-invasive, and docs-only.

## Review Checklist

- no boundary violations into code/runtime surfaces
- required category surfaces exist
- deterministic and governance rules are explicit
- test mirror coverage exists across golden/dark/fastlane
- docs cross-links are updated where needed
