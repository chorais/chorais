# Tranche Design: ecosystem.blueprints-publishing

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Status: Implemented (Prompt B)
Lifecycle: Fast-lane semantic tranche
Type: Ecosystem/tooling/governance only
Date: 2026-05-31

## Tranche Intent

Create the first official Blueprint Publishing Workflow for Chorais/Chord.

This workflow provides:

- versioning rules for blueprints
- publishing rules
- release notes
- changelog rules
- compatibility rules
- governance rules
- determinism rules
- publishing metadata schema
- publishing lifecycle
- docs-site integration
- catalogue integration
- audit integration
- agent-bundle integration

This tranche does not modify compiler or runtime behavior.

## Scope

In scope:

- create `ecosystem/blueprints/publishing/`
- add publishing surfaces:
  - `versioning/`
  - `metadata/`
  - `governance/`
  - `lifecycle/`
  - `release-notes/`
  - `changelogs/`
  - `publishing-rules/`
  - `examples/`
- add publishing index, taxonomy, usage guide, and maintenance guide
- add publishing diagram
- add publishing ADR
- add golden/dark/fastlane tests
- expand audit surfaces to include publishing validation
- integrate with:
  - scena-pattern-library
  - provider-capability-catalogue
  - agent-context-bundles
  - docs site

Out of scope:

- no changes to chord or chorais
- no scena/IR/EffectiveIR changes
- no runtime/compiler changes
- no blueprint content changes
- no distributed execution

## Boundaries and Constraints

- must not modify any code under chord or chorais
- must not modify scena, IR, EffectiveIR, or runtime internals
- must not introduce runtime dependencies
- must not break the Beta freeze
- must not embed docs content directly (link only)
- must preserve deterministic behavior
- must not remove any restored documents
- must mirror acceptance criteria with:
  - golden tests
  - dark tests
  - fastlane tests
- must expand audit surfaces to include publishing validation

## Integration Points

This tranche interacts with:

- ecosystem/blueprints
- ecosystem/scena-pattern-library
- ecosystem/provider-capability-catalogue
- ecosystem/agent-context-bundles
- ecosystem/blueprints/audit
- docs/spec
- docs/governance
- docs/design
- editors/vscode/chord
- editors/zed/chord
- docs-site

It must not modify:

- chord
- chorais
- scena
- IR
- EffectiveIR

## Acceptance Criteria

### A. Publishing Directory Structure

Create:

- `ecosystem/blueprints/publishing/versioning/`
- `ecosystem/blueprints/publishing/metadata/`
- `ecosystem/blueprints/publishing/governance/`
- `ecosystem/blueprints/publishing/lifecycle/`
- `ecosystem/blueprints/publishing/release-notes/`
- `ecosystem/blueprints/publishing/changelogs/`
- `ecosystem/blueprints/publishing/publishing-rules/`
- `ecosystem/blueprints/publishing/examples/`

Each directory must contain:

- `publishing.md` (canonical description)
- `entries/`
- `README.md`
- usage examples
- cross-links

### B. Publishing Content Requirements

Versioning:

- semantic versioning rules for blueprints
- compatibility rules
- breaking-change rules
- deprecation rules
- version negotiation rules

Metadata:

- publishing metadata schema
- determinism markers
- governance markers
- compatibility markers

Governance:

- publishing governance rules
- review rules
- approval rules
- release gate rules
- audit integration rules

Lifecycle:

- blueprint lifecycle
- publishing workflow
- deprecation workflow
- removal workflow
- long-term support rules

Release-notes:

- release note structure
- release note metadata
- release note examples

Changelogs:

- changelog format
- changelog metadata
- changelog examples

Publishing-rules:

- publishing workflow
- publishing checks
- publishing metadata validation
- publishing determinism rules
- publishing governance rules

Examples:

- example release
- example changelog
- example publishing metadata

### C. Publishing Documentation

Add:

- `ecosystem/blueprints/publishing/README.md`
- `ecosystem/blueprints/publishing/taxonomy.md`
- `ecosystem/blueprints/publishing/usage.md`
- `ecosystem/blueprints/publishing/maintenance.md`

### D. Publishing Diagrams

Add:

- `docs/design/diagrams/blueprints-publishing/overview.mmd`

Diagram must show:

- versioning flow
- publishing flow
- governance boundaries
- lifecycle flow
- audit integration
- docs-site integration
- agent-bundle integration

### E. Publishing ADR

Add:

- `docs/adr/0069-blueprints-publishing.md`

### F. Audit Surface Expansion

Update:

- `ecosystem/blueprints/audit/prompt-d-blueprints-audit.md`

Add:

- publishing structural checks
- publishing metadata checks
- publishing governance checks
- publishing versioning checks
- publishing lifecycle checks
- publishing cross-link checks

Audit expansion must remain deterministic, minimal, non-invasive, and docs-only.

### G. Tests (Mandatory)

Add:

- `tests/blueprints-publishing/golden/`
- `tests/blueprints-publishing/dark/`
- `tests/blueprints-publishing/fastlane/`

Golden tests validate:

- publishing completeness
- publishing determinism
- publishing structure
- publishing cross-links
- publishing governance alignment
- metadata schema correctness
- versioning correctness

Dark tests validate:

- missing entries
- broken references
- invalid metadata
- invalid versioning
- invalid lifecycle rules
- non-deterministic content

Fastlane tests validate:

- minimal publishing presence
- structural smoke tests
- ingestion readiness
- deterministic file discovery

## Implementation Plan (Prompt B)

### 6.1 Scaffold publishing directory structure

- create all publishing directories
- add `publishing.md` and `README.md`

### 6.2 Populate publishing content

- versioning
- metadata
- governance
- lifecycle
- release-notes
- changelogs
- publishing-rules
- examples

### 6.3 Add publishing documentation

- index
- taxonomy
- usage
- maintenance

### 6.4 Add diagrams

- versioning flow
- governance boundaries
- lifecycle flow
- audit integration
- docs-site integration

### 6.5 Add ADR

- context
- decision
- consequences
- alternatives
- governance notes

### 6.6 Expand audit surfaces

- update Prompt D to include publishing validation

### 6.7 Add tests

- golden tests
- dark tests
- fastlane tests

### 6.8 Update cross-links

- docs/index.md
- docs/for-developers.md
- docs/for-contributors.md
- ecosystem/blueprints/README.md
- ecosystem/scena-pattern-library/README.md
- ecosystem/provider-capability-catalogue/README.md
- ecosystem/agent-context-bundles/README.md

## Non-Goals

- no blueprint content changes
- no scena pattern integration into CLI
- no distributed runtime work
- no contract suite
- no IDE integration beyond links

## Governance Notes

This tranche is the blueprint release gate.

It ensures:

- blueprints are versioned
- publishing is governed
- metadata is deterministic
- lifecycle is defined
- audit surfaces expand
- tests mirror acceptance criteria

## Design Artefacts

- tranche design: `docs/design/tranches/ecosystem.blueprints-publishing.md`
- ADR: `docs/adr/0069-blueprints-publishing.md`
- diagram: `docs/design/diagrams/blueprints-publishing/overview.mmd`
- contributor notes: `docs/contributing/blueprints-publishing.md`

## Prompt B Readiness

Prompt B is ready when:

- publishing surfaces and entries are scaffolded
- versioning/metadata/governance/lifecycle surfaces are complete
- audit-surface expansion includes publishing validation checks
- mandatory golden/dark/fastlane test suites exist and validate
- required docs and ecosystem cross-links are updated
