# Contributor Notes: Agent Bundle Publishing

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Status: Prompt A design guidance for ecosystem.agent-bundle-publishing

## Purpose

Define how contributors maintain deterministic, governed agent bundle publishing surfaces under `ecosystem/agent-bundle-publishing/`.

## Allowed Changes

Contributors may edit:

- section `publishing.md` files
- section entries and examples
- section `README.md` usage and cross-links
- top-level publishing docs (`README.md`, `taxonomy.md`, `usage.md`, `maintenance.md`)
- Prompt D agent-bundle publishing audit checks and expansion notes

Contributors must not edit:

- code under `chord/` or `chorais/`
- scena/IR/EffectiveIR semantic implementations
- runtime/compiler internals

## Required Section Surfaces

Every agent-bundle publishing section must include:

- `publishing.md`
- `entries/`
- `README.md`
- usage examples
- cross-links

## Publishing Safety and Governance Rules

Publishing surfaces must remain:

- deterministic
- versioned
- metadata-complete
- governance-aligned
- lifecycle-defined
- docs-site compatible

## Test Discipline (Mandatory)

Acceptance criteria must be mirrored with:

- golden tests
- dark tests
- fastlane tests

Coverage expectations:

- golden: completeness, determinism, structure, cross-links, governance, schema and versioning correctness
- dark: missing entries, broken references, invalid metadata/versioning/lifecycle rules, non-determinism
- fastlane: minimal presence, structural smoke, ingestion readiness, deterministic discovery

## Audit Expansion Discipline

When updating `ecosystem/blueprints/audit/prompt-d-blueprints-audit.md`, include:

- agent-bundle publishing structural checks
- agent-bundle publishing metadata checks
- agent-bundle publishing governance checks
- agent-bundle publishing versioning checks
- agent-bundle publishing lifecycle checks
- agent-bundle publishing cross-link checks

All additions must remain deterministic, minimal, non-invasive, and docs-only.

## Review Checklist

- no boundary violations into code/runtime surfaces
- required section surfaces exist and are complete
- deterministic and governance rules are explicit
- lifecycle and release gate rules are documented
- test mirror coverage exists across golden/dark/fastlane
- docs cross-links are updated where required
