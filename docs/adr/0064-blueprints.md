# ADR-0064: Chord/Chorais Blueprint Ecosystem

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Proposed
Date: 2026-05-31
Links:
- [Tranche design](../design/tranches/ecosystem.blueprints.md)
- [Blueprint architecture diagram](../design/diagrams/blueprints/overview.mmd)
- [Blueprint contributor notes](../contributing/blueprints.md)

## Context

The repository has strong language, runtime, and governance foundations, but no canonical ecosystem blueprint layer for starter projects and repeatable composition patterns.

Developers and agentic workflows need deterministic project blueprints covering scena, persona, capability, provider, testing, and full project structures.

## Decision

Adopt a first-party blueprint ecosystem centered on `ecosystem/blueprints/` with:

- deterministic blueprint categories and template bundles
- curated starter project templates and example projects
- blueprint documentation, taxonomy, usage, and maintenance guides
- blueprint architecture diagrams and governance traceability
- explicit links to docs site, IDE extensions, and CLI surfaces

This decision is ecosystem/tooling/documentation only and does not modify compiler/runtime behavior.

## Consequences

Positive:

- repeatable onboarding and project bootstrapping
- stronger consistency across ecosystem patterns
- clearer governance and lifecycle ownership for reusable templates

Trade-offs:

- additional maintenance burden for blueprint quality and lifecycle
- stricter determinism constraints reduce dynamic template behavior

## Alternatives Considered

1. Continue with ad-hoc examples only.
- Rejected: weak discoverability and no deterministic template contract.

2. Integrate blueprint rendering directly into CLI now.
- Rejected: explicitly future scope; this tranche is ecosystem scaffolding first.

3. Build online blueprint distribution immediately.
- Rejected: violates offline-first and deterministic constraints for this tranche.

## Governance Notes

This ADR authorizes blueprint ecosystem scaffolding and documentation only. It does not authorize modifications to language, runtime, scena, IR, EffectiveIR, or CLI internals.