# ADR-0061: Documentation Index Refinement and Taxonomy Governance

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Proposed
Date: 2026-05-31
Links:
- [Tranche design](../design/tranches/developer-experience.docs-index-refinement.md)
- [Fugue reintegration ADR](0060-fugue-knowledge-reintegration.md)

## Context

The docs tree now contains a significant volume of reintegrated ADRs, specs, governance documents, architecture material, diagrams, examples, and contributor notes. The current top-level index is a flat directory list and does not provide structured navigation for different reader types.

This reduces discoverability for:

- developers seeking examples, CLI guidance, and practical contracts
- contributors seeking architecture and governance entrypoints
- agents seeking stable, curated context bundles

## Decision

Adopt a taxonomy-governed documentation navigation model with:

- a structured docs/index.md
- category landing pages for each major documentation namespace
- explicit Start Here, For Developers, For Contributors, and For Agents sections
- cross-links across ADR/spec/governance/architecture/tranche/example domains
- a documentation taxonomy diagram

Documentation governance rules:

- ADRs record durable decisions
- specs record contracts and invariants
- governance docs record policy and oversight
- architecture docs record system decomposition and boundaries
- diagrams remain conceptual support assets, preferably Mermaid
- tranche docs record planning and change-intent, not runtime code behavior
- contributor docs explain maintenance and workflow
- examples provide runnable or conceptual usage entrypoints

## Consequences

Positive:

- better onboarding and retrieval quality
- clearer documentation lifecycle and categorization
- improved agent-context predictability
- stronger preservation of restored knowledge through navigable structure

Trade-offs:

- some maintenance overhead for landing pages and cross-links
- documentation authors must classify new material more deliberately

## Alternatives Considered

1. Leave index flat and rely on directory browsing.
- Rejected: insufficient for the current documentation scale.

2. Add search/site generation first.
- Rejected: future tranche and unnecessary to solve taxonomy issues.

3. Fold categories together into fewer directories.
- Rejected: obscures durable lineage and purpose separation.

## Governance Notes

This ADR governs documentation taxonomy and navigation only. It does not authorize code, runtime, or contract-surface changes.

Future tranches should update this ADR if documentation category rules or landing-page conventions change materially.
