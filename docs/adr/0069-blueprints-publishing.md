# ADR-0069: Blueprints Publishing Workflow

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Accepted
Date: 2026-05-31
Links:
- [Tranche design](../design/tranches/ecosystem.blueprints-publishing.md)
- [Publishing diagram](../design/diagrams/blueprints-publishing/overview.mmd)
- [Contributor notes](../contributing/blueprints-publishing.md)

## Context

The ecosystem has blueprint templates, audits, scena patterns, agent bundles, and provider-capability catalogue surfaces, but lacks a canonical publishing workflow for blueprint releases.

Without first-party publishing rules, release notes/changelog quality, metadata consistency, and compatibility governance can drift between releases.

## Decision

Adopt a first-party Blueprint Publishing Workflow under `ecosystem/blueprints/publishing/` with versioning, metadata, governance, lifecycle, release-notes, changelogs, publishing-rules, and examples surfaces.

This workflow is documentation-only and does not modify blueprint runtime behavior.

This ADR also approves Prompt D audit expansion with publishing structural, metadata, governance, versioning, lifecycle, and cross-link checks.

## Consequences

Positive:

- consistent release governance across blueprint publishing
- deterministic metadata and changelog discipline
- stronger compatibility traceability for blueprint consumers

Trade-offs:

- increased maintenance burden for release and changelog surfaces
- stricter publishing gate requirements before release approval

## Alternatives Considered

1. Keep publishing details ad hoc in release PR descriptions.
- Rejected: weak determinism and poor governance traceability.

2. Build publishing behavior into runtime surfaces.
- Rejected: out of scope; this tranche is ecosystem/tooling/governance only.

3. Delay publishing workflow until distributed release infrastructure exists.
- Rejected: deterministic workflow and governance are immediate prerequisites.

## Governance Notes

This ADR establishes the blueprint release gate and requires:

- no changes under `chord/` or `chorais/`
- no scena/IR/EffectiveIR/runtime/compiler semantic changes
- deterministic, governed, and versioned publishing surfaces
- mandatory golden/dark/fastlane test mirroring for acceptance criteria

## Determinism Rules

1. Publishing entries and references use stable lexical ordering.
2. Versioning, compatibility, and changelog metadata avoid non-deterministic fields.
3. Lifecycle and release gates use explicit, deterministic state transitions.
4. Tests and audit checks emit stable machine-readable outcomes.

## Audit Integration Notes

- Prompt D must include publishing structural, metadata, governance, versioning, lifecycle, and cross-link checks.
- Audit expansion remains deterministic, minimal, non-invasive, and docs-only.
- Golden/dark/fastlane test outputs feed publishing release gate decisions.
