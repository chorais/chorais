# Contributor Notes: Agent Context Bundles

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Status: Prompt A design guidance for developer-experience.agent-context-bundles

## Purpose

Define how contributors maintain deterministic, ingestion-safe bundle surfaces under `ecosystem/agent-context-bundles/`.

## Ownership Boundaries

Contributors may update:

- bundle descriptions and curated artefact links
- bundle taxonomy and usage docs
- bundle maintenance docs
- bundle architecture diagrams and ADR links
- audit prompt bundle validation design notes
- bundle test taxonomy for golden/dark/fastlane

Contributors must not update:

- implementation code in `chord/` or `chorais/`
- scena/IR/EffectiveIR semantics
- runtime/compiler internals

## Bundle Safety Rules

Every bundle must remain:

- deterministic
- minimal
- persona-safe
- free of secrets
- free of runtime/compiler code
- link-oriented to canonical docs (no embedded docs-site content)

## Required Bundle Surfaces

- `scena/`
- `ir/`
- `effective-ir/`
- `persona/`
- `capability/`
- `provider/`
- `runtime-contract/`
- `governance/`
- `blueprints/`
- `audit/`

Each surface must include `bundle.md`, `README.md`, usage examples, curated artefacts, and cross-links.

## Test Discipline (Mandatory)

Acceptance criteria must be mapped to:

- golden tests: completeness, determinism, structure
- dark tests: missing artefacts, broken refs, non-determinism
- fastlane tests: minimal validation and structural smoke

Do not declare a bundle complete without all three test classes represented.

## Audit Expansion Discipline

When updating `ecosystem/blueprints/audit/prompt-d-blueprints-audit.md`, ensure bundle checks include:

- structural checks
- determinism checks
- governance checks

Audit updates must preserve deterministic output shape and pass ordering.

## Review Checklist

- no boundary violations into code/runtime surfaces
- all bundle categories present and documented
- deterministic and safety rules explicitly represented
- golden/dark/fastlane coverage mapped to acceptance criteria
- docs cross-links updated where required
