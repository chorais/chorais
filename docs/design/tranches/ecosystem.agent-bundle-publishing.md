# Tranche Design: ecosystem.agent-bundle-publishing

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Status: Implemented (Prompt B)
Lifecycle: Fast-lane semantic tranche
Type: Ecosystem/tooling/governance only
Date: 2026-05-31

## Tranche Intent

Create the first official Agent Bundle Publishing Workflow for Chorais/Chord.

This workflow provides:

- versioning rules for agent bundles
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

This tranche does not modify compiler or runtime behavior.

## Scope

In scope:

- create `ecosystem/agent-bundle-publishing/`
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
- expand audit surfaces to include agent-bundle publishing validation
- integrate with:
  - agent-context-bundles
  - scena-pattern-library
  - provider-capability-catalogue
  - blueprints
  - blueprints-publishing
  - docs-site automation

Out of scope:

- no changes to chord or chorais
- no scena/IR/EffectiveIR changes
- no runtime/compiler changes
- no agent execution logic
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
- must expand audit surfaces to include agent-bundle publishing validation

## Integration Points

This tranche interacts with:

- ecosystem/agent-context-bundles
- ecosystem/scena-pattern-library
- ecosystem/provider-capability-catalogue
- ecosystem/blueprints
- ecosystem/blueprints/publishing
- ecosystem/blueprints/audit
- docs/site-automation
- docs/spec
- docs/governance
- docs/design

It must not modify:

- chord
- chorais
- scena
- IR
- EffectiveIR

## Acceptance Criteria

### A. Publishing Directory Structure

Create:

- `ecosystem/agent-bundle-publishing/versioning/`
- `ecosystem/agent-bundle-publishing/metadata/`
- `ecosystem/agent-bundle-publishing/governance/`
- `ecosystem/agent-bundle-publishing/lifecycle/`
- `ecosystem/agent-bundle-publishing/release-notes/`
- `ecosystem/agent-bundle-publishing/changelogs/`
- `ecosystem/agent-bundle-publishing/publishing-rules/`
- `ecosystem/agent-bundle-publishing/examples/`

Each directory must contain:

- `publishing.md` (canonical description)
- `entries/`
- `README.md`
- usage examples
- cross-links

### B. Publishing Content Requirements

versioning:

- semantic versioning rules for agent bundles
- compatibility rules
- breaking-change rules
- deprecation rules
- version negotiation rules

metadata:

- publishing metadata schema
- determinism markers
- governance markers
- compatibility markers

governance:

- publishing governance rules
- review rules
- approval rules
- release gate rules
- audit integration rules

lifecycle:

- agent bundle lifecycle
- publishing workflow
- deprecation workflow
- removal workflow
- long-term support rules

release-notes:

- release note structure
- release note metadata
- release note examples

changelogs:

- changelog format
- changelog metadata
- changelog examples

publishing-rules:

- publishing workflow
- publishing checks
- publishing metadata validation
- publishing determinism rules
- publishing governance rules

examples:

- example agent bundle release
- example changelog
- example publishing metadata

### C. Publishing Documentation

Add:

- `ecosystem/agent-bundle-publishing/README.md`
- `ecosystem/agent-bundle-publishing/taxonomy.md`
- `ecosystem/agent-bundle-publishing/usage.md`
- `ecosystem/agent-bundle-publishing/maintenance.md`

### D. Publishing Diagrams

Add:

- `docs/design/diagrams/agent-bundle-publishing/overview.mmd`

Diagram must show:

- versioning flow
- publishing flow
- governance boundaries
- lifecycle flow
- audit integration
- docs-site integration
- agent-context-bundle integration

### E. Publishing ADR

Add:

- `docs/adr/0072-agent-bundle-publishing.md`

### F. Audit Surface Expansion

Update:

- `ecosystem/blueprints/audit/prompt-d-blueprints-audit.md`

Add:

- agent-bundle publishing structural checks
- agent-bundle publishing metadata checks
- agent-bundle publishing governance checks
- agent-bundle publishing versioning checks
- agent-bundle publishing lifecycle checks
- agent-bundle publishing cross-link checks

Audit expansion must remain deterministic, minimal, non-invasive, and docs-only.

### G. Tests (Mandatory)

Add:

- `tests/agent-bundle-publishing/golden/`
- `tests/agent-bundle-publishing/dark/`
- `tests/agent-bundle-publishing/fastlane/`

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

All tests must be deterministic and must not execute runtime/compiler code beyond CLI explain/inspect/test.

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
- agent-context-bundle integration

### 6.5 Add ADR

- context
- decision
- consequences
- alternatives
- governance notes
- determinism rules
- audit integration notes

### 6.6 Expand audit surfaces

- update Prompt D to include agent-bundle publishing validation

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
- docs/site-automation/README.md

## Non-Goals

- no agent execution logic
- no scena/IR/EffectiveIR changes
- no runtime/compiler changes
- no distributed runtime work
- no IDE integration beyond links

## Governance Notes

This tranche is the agent bundle release gate.

It ensures:

- agent bundles are versioned
- publishing is governed
- metadata is deterministic
- lifecycle is defined
- audit surfaces expand
- tests mirror acceptance criteria

## Design Artefacts

- tranche design: `docs/design/tranches/ecosystem.agent-bundle-publishing.md`
- ADR: `docs/adr/0072-agent-bundle-publishing.md`
- diagram: `docs/design/diagrams/agent-bundle-publishing/overview.mmd`
- contributor notes: `docs/contributing/agent-bundle-publishing.md`

## Prompt B Readiness

Prompt B is ready when:

- publishing surfaces and entries are scaffolded
- versioning/metadata/governance/lifecycle surfaces are complete
- audit-surface expansion includes agent-bundle publishing validation checks
- mandatory golden/dark/fastlane test suites exist and validate
- required docs and ecosystem cross-links are updated

## Prompt B Completion

Prompt B completion criteria satisfied:

- full scaffold implemented under `ecosystem/agent-bundle-publishing/`
- mandatory golden/dark/fastlane tests added under `tests/agent-bundle-publishing/`
- Prompt D expanded with agent-bundle publishing checks
- required docs and ecosystem cross-links updated
