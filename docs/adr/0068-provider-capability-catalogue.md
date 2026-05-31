# ADR-0068: Provider and Capability Catalogue

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Proposed
Date: 2026-05-31
Links:
- [Tranche design](../design/tranches/ecosystem.provider-capability-catalogue.md)
- [Catalogue diagram](../design/diagrams/provider-capability-catalogue/overview.mmd)
- [Contributor notes](../contributing/provider-capability-catalogue.md)

## Context

The ecosystem now has blueprints, audit contracts, agent-context bundles, and scena pattern libraries, but lacks a canonical catalogue for provider and capability metadata and deterministic compatibility mappings.

Without a first-party catalogue, provider/capability references remain fragmented and difficult to validate for versioning, governance alignment, and ingestion safety.

## Decision

Adopt a first-party Provider and Capability Catalogue under `ecosystem/provider-capability-catalogue/` with sections for providers, capabilities, provider-capability mappings, metadata schemas, governance rules, lifecycle rules, and examples.

The catalogue is documentation-only and not a runtime registry.

This ADR also approves audit-surface expansion in Prompt D to validate catalogue structure, determinism, governance, metadata schema consistency, cross-links, and lifecycle contracts.

## Consequences

Positive:

- deterministic and versioned provider/capability references
- improved compatibility visibility between providers and capabilities
- stronger governance and ingestion safety across ecosystem surfaces

Trade-offs:

- added curation burden for metadata and lifecycle maintenance
- stricter review discipline required for versioning and compatibility entries

## Alternatives Considered

1. Keep provider/capability references only in blueprints and examples.
- Rejected: weak schema discipline and fragmented governance.

2. Implement runtime registry first.
- Rejected: out of scope; this tranche is documentation/tooling/governance only.

3. Delay catalogue until execution logic work.
- Rejected: deterministic documentation and governance are prerequisites.

## Governance Notes

This ADR establishes the ecosystem extensibility gate and requires:

- no changes under `chord/` or `chorais/`
- no scena/IR/EffectiveIR/runtime/compiler semantic changes
- deterministic, versioned, and governed catalogue entries
- mandatory golden/dark/fastlane test mirroring for acceptance criteria

## Determinism Rules

1. Catalogue entries and index references are maintained in stable lexical order.
2. Metadata schemas must avoid non-deterministic fields and ephemeral payload markers.
3. Mapping constraints and lifecycle states must use deterministic, versioned identifiers.
4. Tests and audit expansion checks must produce stable machine-readable outcomes.

## Audit Integration Notes

- Prompt D must include catalogue structural, determinism, governance, metadata schema, cross-link, and lifecycle checks.
- Audit expansion remains deterministic, minimal, non-invasive, and docs-only.
- Golden/dark/fastlane suites mirror acceptance criteria and feed final audit gating.
