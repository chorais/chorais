# Tranche Design: developer-experience.docs-index-refinement

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Status: Proposed (Prompt A)
Lifecycle: Fast-lane semantic tranche
Type: Documentation and governance only
Date: 2026-05-31

## Intent

Refine the documentation index and navigation structure across the docs tree so that developers, contributors, and code-based agents can locate architecture, contracts, governance, examples, and workflow guidance quickly and predictably.

This tranche does not change technical implementation. It reorganizes documentation access and knowledge surfacing only.

## Scope

In scope:

- Restructure docs/index.md into a multi-section navigation index.
- Add landing pages for:
  - docs/adr/
  - docs/spec/
  - docs/governance/
  - docs/design/architecture/
  - docs/design/diagrams/
  - docs/design/tranches/
  - docs/examples/
  - docs/contributing/
- Add Start Here, For Developers, For Contributors, and For Agents navigation sections.
- Add curated agent context bundles.
- Normalize headings and metadata where needed for navigation clarity.
- Add cross-links between ADRs, specs, governance docs, architecture docs, diagrams, tranches, examples, and contributor guidance.
- Add documentation taxonomy and governance artefacts.

Out of scope:

- No code changes.
- No runtime/compiler/scena/IR/EffectiveIR changes.
- No CLI/test changes.
- No docs site generation.
- No provider/capability registry surfacing beyond navigation.

## Boundaries and Constraints

- Must not modify code under chord/ or chorais/.
- Must not alter technical content semantics except for structure/navigation framing.
- Must preserve archival integrity and restored Fugue artefacts.
- Must maintain deterministic documentation structure.
- Must not remove restored documents.
- Must not introduce dependencies.

## Architectural Position

This tranche sits above the reintegrated knowledge layer and defines the navigation topology for the mainline documentation system.

Knowledge layers:

1. Source artefacts: ADRs, specs, governance docs, design docs, examples, contributor notes
2. Navigation layer: docs/index.md and category landing pages
3. Consumption personas:
  - developers
  - contributors
  - code agents / LLMs
  - future tranche planners and governance readers

## Integration Points

Allowed surfaces:

- docs/index.md
- docs/adr/
- docs/spec/
- docs/governance/
- docs/design/
- docs/examples/
- docs/contributing/

Forbidden surfaces:

- chord/
- chorais/
- tests/
- runtime/scena/IR/effective-IR implementation files

## Acceptance Criteria

A. Documentation index

- docs/index.md becomes structured and multi-section.
- Includes:
  - Start Here
  - Developer Guide
  - Contributor Guide
  - Architecture
  - Specs
  - Governance
  - ADRs
  - Tranches
  - Examples
  - Diagrams
  - Agent Context Bundles

B. Category landing pages

- Landing pages exist for each major documentation directory.
- Each explains purpose, major contents, and related links.

C. Cross-linking

- ADRs link to related specs/governance where relevant.
- Specs link to scena/IR/EffectiveIR docs and runtime contracts where relevant.
- Architecture docs link to diagrams.
- Tranche docs link to ADRs/specs/governance anchors where appropriate.

D. Onboarding

- Start Here section exists and points to Chorais overview, Chord overview, pipeline understanding, example running, diagnostics, and artifact reading paths.

E. Agent bundles

- For Agents section exists with curated entry bundles:
  - language contract bundle
  - runtime contract bundle
  - governance bundle
  - scena/IR/EffectiveIR bundle
  - CLI + diagnostics bundle

F. Documentation taxonomy diagram

- Mermaid diagram documents category hierarchy and navigation flow.

G. Documentation governance ADR

- New ADR defines taxonomy, lifecycle, and documentation governance rules.

## Current Observations

Current docs/index.md is a flat list and does not provide:

- persona-based entrypaths
- category explanations
- navigation sequencing
- curated agent ingestion bundles
- cross-links across reintegrated documentation domains

This tranche addresses that structural gap without rewriting technical substance.

## Taxonomy Model

Primary documentation categories:

- ADRs: authoritative decision lineage
- Specs: contract and invariant surfaces
- Governance: policy, conformance, and oversight context
- Architecture: decomposition, boundaries, and system shape
- Diagrams: conceptual graph and navigation surfaces
- Tranches: implementation-planning and change-history design artefacts
- Examples: runnable and conceptual usage cases
- Contributing: workflow, methodology, and maintenance guidance

## Diagram

```mermaid
flowchart TD
    A[docs/index.md] --> B[Start Here]
    A --> C[For Developers]
    A --> D[For Contributors]
    A --> E[For Agents]
    A --> F[Reference Categories]

    F --> G[docs/adr]
    F --> H[docs/spec]
    F --> I[docs/governance]
    F --> J[docs/design/architecture]
    F --> K[docs/design/diagrams]
    F --> L[docs/design/tranches]
    F --> M[docs/examples]
    F --> N[docs/contributing]

    C --> M
    C --> H
    C --> K

    D --> G
    D --> I
    D --> J
    D --> N

    E --> H
    E --> G
    E --> I
    E --> J
```

## Rationale

- Restored Fugue-era knowledge is now broad enough that a flat index is insufficient.
- Human contributors and code agents need different entry paths into the same knowledge graph.
- A structured taxonomy reduces repeated orientation cost and improves retrieval quality.
- Landing pages let categories evolve without forcing all knowledge into a single mega-index.

## Alternatives Considered

1. Keep docs/index.md as a flat list.
- Rejected: weak onboarding and poor discoverability.

2. Create a generated docs site first.
- Rejected: future tranche; too much scope.

3. Collapse all docs into fewer directories.
- Rejected: harms lineage and category clarity.

## Implementation Plan (Prompt B)

### 1. Restructure docs/index.md

- Replace flat list with sections:
  - Start Here
  - For Developers
  - For Contributors
  - For Agents
  - Reference Categories
- Add concise category descriptions and entry links.

### 2. Add category landing pages

Create:

- docs/adr/README.md
- docs/spec/README.md
- docs/governance/README.md
- docs/design/architecture/README.md
- docs/design/diagrams/README.md
- docs/design/tranches/README.md
- docs/examples/README.md
- docs/contributing/README.md

Each landing page will include:

- purpose
- how to use the category
- important documents
- related categories

### 3. Normalize headings

- Ensure landing pages and navigation docs have clear H1 headings.
- Add short metadata/status lines where needed.
- Avoid semantic rewrites of technical documents.

### 4. Add cross-links

- Insert navigation-only links in landing pages and index.
- Add selected top-level cross-links among ADR/spec/governance/architecture/tranche entry documents.

### 5. Add documentation taxonomy diagram

- Create Mermaid diagram under docs/design/diagrams/docs-index-refinement/overview.mmd.
- Link it from docs/index.md and relevant landing pages.

### 6. Add documentation governance ADR

- Define taxonomy, lifecycle, contribution rules, and agent-consumption guidance.
- Cross-link to reintegration ADR and landing pages.

### 7. Validation checklist

- No code/test/runtime files modified.
- All new links are relative and valid.
- Restored docs remain intact.
- Index is deterministic and readable.

## Non-Goals

- No technical contract rewrites.
- No site generator or search layer.
- No automatic bundle generation.
- No platform feature work.

## Related Artefacts

- [Documentation governance ADR](../../adr/0061-docs-index-refinement.md)
- [Taxonomy diagram](../diagrams/docs-index-refinement/overview.mmd)
- [Contributor notes](../../contributing/docs-index-refinement.md)
- [Fugue reintegration ADR](../../adr/0060-fugue-knowledge-reintegration.md)
