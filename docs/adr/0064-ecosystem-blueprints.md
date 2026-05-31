# ADR-0064: Ecosystem Blueprints Canonical Framework

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Proposed
Date: 2026-05-31
Links:
- [Tranche design](../design/tranches/ecosystem.blueprints.md)
- [IDE Zed ADR](0063-ide-zed.md)

## Context

Reusable ecosystem patterns currently exist across examples and contributor materials, but they are not standardized as deterministic blueprint bundles with clear governance and lifecycle controls.

As ecosystem adoption grows, contributors and agents need predictable starter blueprints with explicit compatibility, provenance, and rendering constraints.

## Decision

Adopt a canonical ecosystem blueprint framework with:

- deterministic blueprint manifests
- category-based blueprint taxonomy
- governed lifecycle states (draft to retired)
- explicit provenance and compatibility metadata
- deterministic rendering constraints and conflict rules

The framework is tooling and packaging only. It does not change language/runtime semantics.

## Consequences

Positive:

- repeatable starter patterns for developers and agents
- better onboarding and consistency across ecosystem artifacts
- improved governance traceability and deprecation handling

Trade-offs:

- blueprint maintenance introduces new review and lifecycle overhead
- stricter determinism constraints reduce dynamic template flexibility

## Alternatives Considered

1. Continue using ad-hoc examples as implicit blueprints.
- Rejected: weak governance and poor discoverability.

2. Build an online blueprint registry immediately.
- Rejected: out of scope and conflicts with offline determinism goals.

3. Place blueprint logic in runtime surfaces.
- Rejected: violates tooling-only boundary and freeze constraints.

## Blueprint Governance Rules

- every blueprint must declare provenance and compatibility
- every blueprint must include deterministic render constraints
- stable blueprints require traceability to durable docs contracts
- deprecation requires replacement guidance when applicable
- retired blueprints remain archived for lineage but are excluded from default recommendations

## Documentation Lifecycle Rules

- blueprint docs live in ecosystem and supporting docs hubs
- ADR/spec/governance links are required for stable blueprints
- contributor docs define add/update/deprecate workflow and review checklist

## Governance Notes

This ADR authorizes ecosystem blueprint scaffolding and documentation only. It does not authorize modifications to language, runtime, scena, IR, EffectiveIR, or CLI internals.