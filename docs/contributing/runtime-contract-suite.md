# Contributor Notes: Runtime Contract Suite

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Status: Prompt A design guidance for ecosystem.runtime-contract-suite

## Purpose

Define how contributors maintain deterministic, governed runtime contract suite surfaces under `ecosystem/runtime-contract-suite/`.

## Allowed Changes

Contributors may edit:

- category `contract.md` files
- category `invariants.md` files
- category `metadata-schema.md` files (where applicable)
- category `README.md` usage and cross-links
- category examples and references
- top-level contract suite docs (`README.md`, `taxonomy.md`, `usage.md`, `maintenance.md`)
- Prompt D runtime-contract-suite audit checks and expansion notes

Contributors must not edit:

- code under `chord/` or `chorais/`
- scena/IR/EffectiveIR/evaluator/runtime semantic implementations
- provider/capability execution internals

## Required Category Surfaces

Every runtime-contract-suite category must include:

- `contract.md`
- `invariants.md`
- `metadata-schema.md` (where applicable)
- `README.md`
- usage examples
- cross-links

## Contract Safety and Governance Rules

Contract-suite surfaces must remain:

- deterministic
- metadata-complete
- governance-aligned
- persona-safe
- invocation-contract explicit
- replay/debug traceable

## Test Discipline (Mandatory)

Acceptance criteria must be mirrored with:

- golden tests
- dark tests
- fastlane tests

Coverage expectations:

- golden: completeness, determinism, structure, cross-links, governance, schema and persona enforcement correctness
- dark: missing entries, broken references, invalid metadata, invalid persona rules, invalid invocation rules, non-determinism
- fastlane: minimal presence, structural smoke, ingestion readiness, deterministic discovery

## Audit Expansion Discipline

When updating `ecosystem/blueprints/audit/prompt-d-blueprints-audit.md`, include:

- runtime-contract-suite structural checks
- runtime-contract-suite metadata checks
- runtime-contract-suite governance checks
- runtime-contract-suite determinism checks
- runtime-contract-suite cross-link checks

All additions must remain deterministic, minimal, non-invasive, and docs-only.

## Review Checklist

- no boundary violations into code/runtime/evaluator surfaces
- required category surfaces exist and are complete
- deterministic and governance rules are explicit
- persona enforcement and invocation contracts are explicit
- test mirror coverage exists across golden/dark/fastlane
- docs cross-links are updated where required
