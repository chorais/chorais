# Tranche Design: developer-experience.docs-site-automation

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Status: Implemented (Prompt B)
Lifecycle: Fast-lane semantic tranche
Type: Ecosystem/tooling/governance only
Date: 2026-05-31

## Tranche Intent

Create the first official Automated Documentation Site System for Chorais/Chord.

This system provides:

- automated docs generation
- automated navigation
- automated cross-linking
- automated versioning
- automated publishing
- automated diagrams
- automated indexing of:
  - blueprints
  - scena patterns
  - provider/capability catalogue
  - agent context bundles
  - blueprint publishing metadata
- audit integration
- deterministic output rules
- governance alignment

This tranche does not modify compiler or runtime behavior.

## Scope

In scope:

- create `docs/site-automation/`
- add automation surfaces:
  - `navigation/`
  - `indexing/`
  - `cross-linking/`
  - `versioning/`
  - `publishing/`
  - `diagrams/`
  - `metadata/`
  - `governance/`
  - `examples/`
- add docs-site automation index, taxonomy, usage guide, and maintenance guide
- add docs-site automation diagram
- add docs-site automation ADR
- add golden/dark/fastlane tests
- expand audit surfaces to include docs-site automation validation
- integrate with:
  - blueprints
  - scena-pattern-library
  - provider-capability-catalogue
  - agent-context-bundles
  - blueprints-publishing
  - docs site

Out of scope:

- no changes to chord or chorais
- no scena/IR/EffectiveIR changes
- no runtime/compiler changes
- no docs-site engine code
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
- must expand audit surfaces to include docs-site automation validation

## Integration Points

This tranche interacts with:

- ecosystem/blueprints
- ecosystem/scena-pattern-library
- ecosystem/provider-capability-catalogue
- ecosystem/agent-context-bundles
- ecosystem/blueprints/publishing
- ecosystem/blueprints/audit
- docs/spec
- docs/governance
- docs/design
- docs-site

It must not modify:

- chord
- chorais
- scena
- IR
- EffectiveIR

## Acceptance Criteria

### A. Docs Automation Directory Structure

Create:

- `docs/site-automation/navigation/`
- `docs/site-automation/indexing/`
- `docs/site-automation/cross-linking/`
- `docs/site-automation/versioning/`
- `docs/site-automation/publishing/`
- `docs/site-automation/diagrams/`
- `docs/site-automation/metadata/`
- `docs/site-automation/governance/`
- `docs/site-automation/examples/`

Each directory must contain:

- `automation.md` (canonical description)
- `entries/`
- `README.md`
- usage examples
- cross-links

### B. Automation Content Requirements

navigation:

- automated navigation generation rules
- deterministic ordering
- category grouping rules
- cross-surface navigation (blueprints, patterns, catalogue, bundles)

indexing:

- automated index generation
- index metadata schema
- index determinism rules
- index governance rules

cross-linking:

- automated cross-link generation
- cross-link validation rules
- cross-link determinism rules

versioning:

- docs-site versioning rules
- version negotiation rules
- version metadata schema
- compatibility rules

publishing:

- docs-site publishing workflow
- publishing metadata schema
- publishing determinism rules
- publishing governance rules

diagrams:

- automated diagram generation rules
- diagram metadata schema
- diagram determinism rules

metadata:

- docs-site metadata schema
- determinism markers
- governance markers

governance:

- docs-site governance rules
- review rules
- approval rules
- release gate rules
- audit integration rules

examples:

- example navigation tree
- example index
- example cross-links
- example versioned docs site

### C. Docs Automation Documentation

Add:

- `docs/site-automation/README.md`
- `docs/site-automation/taxonomy.md`
- `docs/site-automation/usage.md`
- `docs/site-automation/maintenance.md`

### D. Docs Automation Diagrams

Add:

- `docs/design/diagrams/docs-site-automation/overview.mmd`

Diagram must show:

- navigation flow
- indexing flow
- cross-linking flow
- versioning flow
- publishing flow
- governance boundaries
- audit integration
- docs-site integration

### E. Docs Automation ADR

Add:

- `docs/adr/0070-docs-site-automation.md`

### F. Audit Surface Expansion

Update:

- `ecosystem/blueprints/audit/prompt-d-blueprints-audit.md`

Add:

- docs-site automation structural checks
- docs-site automation metadata checks
- docs-site automation governance checks
- docs-site automation versioning checks
- docs-site automation cross-link checks
- docs-site automation index checks

Audit expansion must remain deterministic, minimal, non-invasive, and docs-only.

### G. Tests (Mandatory)

Add:

- `tests/docs-site-automation/golden/`
- `tests/docs-site-automation/dark/`
- `tests/docs-site-automation/fastlane/`

Golden tests validate:

- automation completeness
- automation determinism
- automation structure
- automation cross-links
- automation governance alignment
- metadata schema correctness
- versioning correctness

Dark tests validate:

- missing entries
- broken references
- invalid metadata
- invalid versioning
- invalid cross-links
- non-deterministic content

Fastlane tests validate:

- minimal automation presence
- structural smoke tests
- ingestion readiness
- deterministic file discovery

All tests must be deterministic and must not execute runtime/compiler code beyond CLI explain/inspect/test.

## Implementation Plan (Prompt B)

### 6.1 Scaffold automation directory structure

- create all automation directories
- add `automation.md` and `README.md`

### 6.2 Populate automation content

- navigation
- indexing
- cross-linking
- versioning
- publishing
- diagrams
- metadata
- governance
- examples

### 6.3 Add automation documentation

- index
- taxonomy
- usage
- maintenance

### 6.4 Add diagrams

- navigation flow
- indexing flow
- cross-linking flow
- versioning flow
- publishing flow
- governance boundaries
- audit integration
- docs-site integration

### 6.5 Add ADR

- context
- decision
- consequences
- alternatives
- governance notes
- determinism rules
- audit integration notes

### 6.6 Expand audit surfaces

- update Prompt D to include docs-site automation validation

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
- ecosystem/blueprints/publishing/README.md

## Non-Goals

- no docs-site engine code
- no runtime/compiler changes
- no scena pattern integration into CLI
- no distributed runtime work
- no contract suite
- no IDE integration beyond links

## Governance Notes

This tranche is the docs-site automation gate.

It ensures:

- docs are versioned
- navigation is deterministic
- indexing is deterministic
- cross-links are deterministic
- publishing is governed
- audit surfaces expand
- tests mirror acceptance criteria

## Design Artefacts

- tranche design: `docs/design/tranches/developer-experience.docs-site-automation.md`
- ADR: `docs/adr/0070-docs-site-automation.md`
- diagram: `docs/design/diagrams/docs-site-automation/overview.mmd`
- contributor notes: `docs/contributing/docs-site-automation.md`

## Prompt B Readiness

Prompt B is ready when:

- docs-site automation surfaces and entries are scaffolded
- navigation/indexing/cross-linking/versioning/publishing/diagrams/metadata/governance/examples surfaces are complete
- audit-surface expansion includes docs-site automation validation checks
- mandatory golden/dark/fastlane test suites exist and validate
- required docs and ecosystem cross-links are updated
