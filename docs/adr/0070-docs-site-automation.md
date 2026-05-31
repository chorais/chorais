# ADR-0070: Docs-Site Automation System

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Accepted
Date: 2026-05-31
Links:
- [Tranche design](../design/tranches/developer-experience.docs-site-automation.md)
- [Automation diagram](../design/diagrams/docs-site-automation/overview.mmd)
- [Contributor notes](../contributing/docs-site-automation.md)

## Context

The ecosystem currently has deterministic documentation surfaces for blueprints, scena patterns, provider/capability catalogue, agent bundles, and blueprint publishing, but lacks a first-party docs-site automation contract.

Without an official automation system, navigation/indexing/cross-link/versioning/publishing behavior can drift and produce non-deterministic docs outcomes.

## Decision

Adopt a first-party Docs-Site Automation System under `docs/site-automation/` with navigation, indexing, cross-linking, versioning, publishing, diagrams, metadata, governance, and examples surfaces.

This system is documentation-only and does not modify compiler or runtime behavior.

This ADR also approves Prompt D audit expansion with docs-site automation structural, metadata, governance, versioning, cross-link, and index checks.

## Consequences

Positive:

- deterministic docs navigation and indexing contracts
- stronger governance and auditability for docs publishing workflows
- consistent cross-links and version compatibility expectations across ecosystem surfaces

Trade-offs:

- additional maintenance burden for automation metadata and governance docs
- stricter release gate requirements for docs-site publish readiness

## Alternatives Considered

1. Keep docs-site automation conventions informal in contributor notes.
- Rejected: weak determinism and inconsistent governance coverage.

2. Implement docs-site automation logic directly in runtime/compiler surfaces.
- Rejected: out of scope; this tranche is ecosystem/tooling/governance only.

3. Delay automation until distributed docs execution infrastructure exists.
- Rejected: deterministic governance and audit contracts are immediate prerequisites.

## Governance Notes

This ADR establishes the docs-site automation gate and requires:

- no changes under `chord/` or `chorais/`
- no scena/IR/EffectiveIR/runtime/compiler semantic changes
- deterministic, governed, and versioned docs-site automation surfaces
- mandatory golden/dark/fastlane test mirroring for acceptance criteria

## Determinism Rules

1. Navigation and index outputs must use stable lexical ordering.
2. Cross-link resolution and validation rules must produce stable outcomes.
3. Versioning and publishing metadata must avoid non-deterministic fields.
4. Audit and test outputs must emit stable machine-readable results.

## Audit Integration Notes

- Prompt D must include docs-site automation structural, metadata, governance, versioning, cross-link, and index checks.
- Audit expansion remains deterministic, minimal, non-invasive, and docs-only.
- Golden/dark/fastlane test outputs feed docs-site release gate decisions.
