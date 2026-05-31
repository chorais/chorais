# Contributor Notes: Provider Capability Catalogue

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Status: Prompt A design guidance for ecosystem.provider-capability-catalogue

## Purpose

Define how contributors maintain deterministic, versioned, governed catalogue surfaces under `ecosystem/provider-capability-catalogue/`.

## Allowed Changes

Contributors may edit:

- catalogue section `catalogue.md` files
- section entries and examples
- section `README.md` usage and cross-links
- top-level catalogue docs (`README.md`, `taxonomy.md`, `usage.md`, `maintenance.md`)
- audit-expansion notes and Prompt D catalogue checks

Contributors must not edit:

- code under `chord/` or `chorais/`
- scena/IR/EffectiveIR semantic implementations
- runtime/compiler internals

## Required Section Surfaces

Every catalogue section must include:

- `catalogue.md`
- `entries/`
- `README.md`
- usage examples
- cross-links

## Catalogue Safety and Governance Rules

Catalogue entries must remain:

- deterministic
- versioned
- metadata-complete
- governance-aligned
- lifecycle-defined
- agent-ingestible

## Test Discipline (Mandatory)

Acceptance criteria must be mirrored with:

- golden tests
- dark tests
- fastlane tests

Coverage expectations:

- golden: completeness, determinism, structure, cross-links, governance, schema correctness
- dark: missing entries, broken references, invalid metadata/IDs/mapping rules, non-determinism
- fastlane: minimal presence, structural smoke, ingestion readiness, deterministic discovery

## Audit Expansion Discipline

When updating `ecosystem/blueprints/audit/prompt-d-blueprints-audit.md`, include:

- catalogue structural checks
- catalogue determinism checks
- catalogue governance checks
- catalogue metadata schema checks
- catalogue cross-link checks
- catalogue lifecycle checks

All additions must remain deterministic, minimal, non-invasive, and docs-only.

## Review Checklist

- no boundary violations into code/runtime surfaces
- required section surfaces exist and are complete
- deterministic and governance rules are explicit
- lifecycle and versioning rules are documented
- test mirror coverage exists across golden/dark/fastlane
- docs cross-links are updated where required
