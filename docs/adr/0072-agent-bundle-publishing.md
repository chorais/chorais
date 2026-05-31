# ADR-0072: Agent Bundle Publishing Workflow

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Accepted
Date: 2026-05-31
Links:
- [Tranche design](../design/tranches/ecosystem.agent-bundle-publishing.md)
- [Publishing diagram](../design/diagrams/agent-bundle-publishing/overview.mmd)
- [Contributor notes](../contributing/agent-bundle-publishing.md)

## Context

The ecosystem has deterministic agent-context bundle, pattern-library, provider catalogue, blueprint, blueprint publishing, docs-site automation, and runtime contract governance surfaces, but lacks a first-party publishing workflow dedicated to agent bundles.

Without this workflow, bundle release metadata, compatibility policy, changelog discipline, and governance controls can drift across releases.

## Decision

Adopt a first-party Agent Bundle Publishing Workflow under `ecosystem/agent-bundle-publishing/` with versioning, metadata, governance, lifecycle, release-notes, changelogs, publishing-rules, and examples surfaces.

This workflow is documentation-only and does not modify runtime or compiler behavior.

This ADR also approves Prompt D audit expansion with agent-bundle publishing structural, metadata, governance, versioning, lifecycle, and cross-link checks.

## Consequences

Positive:

- consistent governed release workflows for agent bundles
- deterministic publishing metadata and compatibility signaling
- stronger release traceability through changelog and audit surfaces

Trade-offs:

- increased maintenance burden for publishing docs and metadata surfaces
- stricter release gate requirements before publishing approvals

## Alternatives Considered

1. Keep agent bundle publishing conventions informal across contributor notes.
- Rejected: weak determinism and inconsistent governance coverage.

2. Implement bundle publishing behavior in runtime execution surfaces.
- Rejected: out of scope; this tranche is ecosystem/tooling/governance only.

3. Delay bundle publishing workflow until distributed publishing infrastructure exists.
- Rejected: deterministic governance contracts are immediate prerequisites.

## Governance Notes

This ADR establishes the agent bundle release gate and requires:

- no changes under `chord/` or `chorais/`
- no scena/IR/EffectiveIR/runtime/compiler semantic changes
- deterministic, governed, and metadata-backed publishing surfaces
- mandatory golden/dark/fastlane test mirroring for acceptance criteria

## Determinism Rules

1. Publishing entries and references use stable lexical ordering.
2. Versioning, compatibility, release-note, and changelog metadata avoid non-deterministic fields.
3. Lifecycle and governance transitions are explicit and deterministic.
4. Audit and test outputs emit stable machine-readable outcomes.

## Audit Integration Notes

- Prompt D must include agent-bundle publishing structural, metadata, governance, versioning, lifecycle, and cross-link checks.
- Audit expansion remains deterministic, minimal, non-invasive, and docs-only.
- Golden/dark/fastlane test outputs feed agent bundle release gate decisions.
