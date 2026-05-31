# Contributor Notes: Docs-Site Automation

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Status: Prompt A design guidance for developer-experience.docs-site-automation

## Purpose

Define how contributors maintain deterministic, governed docs-site automation surfaces under `docs/site-automation/`.

## Allowed Changes

Contributors may edit:

- section `automation.md` files
- section entries and examples
- section `README.md` usage and cross-links
- top-level docs-site automation docs (`README.md`, `taxonomy.md`, `usage.md`, `maintenance.md`)
- Prompt D docs-site automation audit checks and expansion notes

Contributors must not edit:

- code under `chord/` or `chorais/`
- scena/IR/EffectiveIR semantic implementations
- runtime/compiler internals

## Required Section Surfaces

Every docs-site automation section must include:

- `automation.md`
- `entries/`
- `README.md`
- usage examples
- cross-links

## Automation Safety and Governance Rules

Docs-site automation surfaces must remain:

- deterministic
- versioned
- metadata-complete
- governance-aligned
- audit-integrated
- ecosystem cross-link compatible

## Test Discipline (Mandatory)

Acceptance criteria must be mirrored with:

- golden tests
- dark tests
- fastlane tests

Coverage expectations:

- golden: completeness, determinism, structure, cross-links, governance, schema and versioning correctness
- dark: missing entries, broken references, invalid metadata/versioning/cross-links, non-determinism
- fastlane: minimal presence, structural smoke, ingestion readiness, deterministic discovery

## Audit Expansion Discipline

When updating `ecosystem/blueprints/audit/prompt-d-blueprints-audit.md`, include:

- docs-site automation structural checks
- docs-site automation metadata checks
- docs-site automation governance checks
- docs-site automation versioning checks
- docs-site automation cross-link checks
- docs-site automation index checks

All additions must remain deterministic, minimal, non-invasive, and docs-only.

## Review Checklist

- no boundary violations into code/runtime surfaces
- required section surfaces exist and are complete
- deterministic and governance rules are explicit
- versioning and publishing gate rules are documented
- test mirror coverage exists across golden/dark/fastlane
- docs cross-links are updated where required
