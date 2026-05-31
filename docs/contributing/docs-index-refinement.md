# Contributor Notes: Docs Index Refinement

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Status: Prompt A design guidance for developer-experience.docs-index-refinement

## Purpose

This guidance explains how the documentation tree should be navigated and maintained after index refinement.

The goal is to keep docs readable for humans and predictable for code-based agents.

## Documentation Structure

The documentation tree is organized into these primary categories:

- docs/adr/ for durable decisions and rationale
- docs/spec/ for contracts and invariants
- docs/governance/ for policy and oversight
- docs/design/architecture/ for decomposition and boundaries
- docs/design/diagrams/ for conceptual diagrams and navigation maps
- docs/design/tranches/ for tranche-level design intent and planning
- docs/examples/ for usage examples
- docs/contributing/ for contributor workflow guidance

The top-level docs/index.md should act as a navigation hub, not as a content dump.

## How Contributors Should Add New Docs

When adding a document:

1. classify it by purpose first
2. place it in the narrowest correct category
3. update the category landing page if the document is a notable entrypoint
4. add cross-links only where they improve navigation clarity
5. avoid duplicating technical content across categories

Use these rules:

- decisions -> ADRs
- contracts/invariants -> specs
- policy/process rules -> governance
- system shape/boundaries -> architecture
- visual support -> diagrams
- planning/change intent -> tranches
- practical usage -> examples
- contributor workflow -> contributing

## How Agents Should Consume Docs

Recommended agent entry order:

1. docs/index.md for route selection
2. category landing page
3. ADR/spec/governance/architecture primary sources
4. examples and contributor notes for operational context

Curated bundles should be maintained for:

- language contracts
- runtime contracts
- governance model
- scena/IR/effective-IR understanding
- CLI and diagnostics context

## Documentation Hygiene for Future Tranches

Future documentation tranches should:

- preserve stable H1 headings
- keep landing pages current
- avoid mixing archival and durable navigation content
- prefer Mermaid for new diagrams
- update docs/index.md only when category-level navigation changes
- avoid rewriting technical substance when only navigation is needed
