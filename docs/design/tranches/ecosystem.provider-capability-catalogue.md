# Tranche Design: ecosystem.provider-capability-catalogue

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Status: Proposed (Prompt A)
Lifecycle: Fast-lane semantic tranche
Type: Ecosystem/documentation/tooling/governance only
Date: 2026-05-31

## Tranche Intent

Create the first official Provider and Capability Catalogue for Chorais/Chord.

The catalogue is:

- ecosystem-level
- documentation-only
- deterministic
- governed
- versioned
- agent-ingestible
- blueprint-integrated
- pattern-library-integrated
- audit-integrated

It is not a runtime registry and must not modify runtime/compiler surfaces.

The catalogue provides:

- curated provider entries
- curated capability entries
- provider to capability mapping entries
- metadata schemas
- lifecycle rules
- governance rules
- determinism rules
- examples
- ingestion bundles for agents

## Scope

In scope:

- create `ecosystem/provider-capability-catalogue/`
- add catalogue categories:
  - `providers/`
  - `capabilities/`
  - `provider-capability-map/`
  - `metadata/`
  - `governance/`
  - `lifecycle/`
  - `examples/`
- add catalogue index, taxonomy, usage guide, and maintenance guide
- add catalogue diagram
- add catalogue ADR
- add golden/dark/fastlane tests
- expand audit surfaces to include catalogue validation
- integrate with:
  - scena-pattern-library
  - agent-context-bundles
  - blueprints

Out of scope:

- no changes to chord or chorais
- no scena/IR/EffectiveIR changes
- no runtime/compiler changes
- no provider execution logic
- no capability execution logic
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
- must expand audit surfaces to include catalogue validation

## Integration Points

This tranche interacts with:

- ecosystem/blueprints
- ecosystem/scena-pattern-library
- ecosystem/agent-context-bundles
- ecosystem/blueprints/audit
- docs/spec
- docs/governance
- docs/design
- editors/vscode/chord
- editors/zed/chord
- chord CLI (explain/inspect/test)

It must not modify:

- chord
- chorais
- scena
- IR
- EffectiveIR

## Acceptance Criteria

### A. Catalogue Directory Structure

Create:

- `ecosystem/provider-capability-catalogue/providers/`
- `ecosystem/provider-capability-catalogue/capabilities/`
- `ecosystem/provider-capability-catalogue/provider-capability-map/`
- `ecosystem/provider-capability-catalogue/metadata/`
- `ecosystem/provider-capability-catalogue/governance/`
- `ecosystem/provider-capability-catalogue/lifecycle/`
- `ecosystem/provider-capability-catalogue/examples/`

Each directory must contain:

- `catalogue.md` (canonical description)
- `entries/`
- `README.md`
- usage examples
- cross-links

### B. Catalogue Content Requirements

Providers:

- provider metadata
- version
- lane
- endpoint rules
- timeout/retry rules
- determinism rules
- governance rules

Capabilities:

- capability metadata
- version
- lane
- persona binding rules
- provider binding rules
- determinism rules
- governance rules

Provider-capability map:

- provider ID
- capability ID
- compatibility rules
- version constraints
- determinism rules

Metadata:

- provider metadata schema
- capability metadata schema
- mapping metadata schema
- determinism markers
- governance markers

Governance:

- catalogue governance rules
- versioning rules
- lifecycle rules
- deprecation rules
- compatibility rules

Lifecycle:

- provider lifecycle
- capability lifecycle
- mapping lifecycle
- deprecation workflow
- removal workflow

Examples:

- simple provider catalogue example
- capability catalogue example
- provider to capability mapping example

### C. Catalogue Documentation

Add:

- `ecosystem/provider-capability-catalogue/README.md`
- `ecosystem/provider-capability-catalogue/taxonomy.md`
- `ecosystem/provider-capability-catalogue/usage.md`
- `ecosystem/provider-capability-catalogue/maintenance.md`

### D. Catalogue Diagrams

Add:

- `docs/design/diagrams/provider-capability-catalogue/overview.mmd`

Diagram must show:

- provider entries
- capability entries
- mapping entries
- metadata flow
- governance boundaries
- lifecycle flow
- audit integration
- ingestion flow for agents

### E. Catalogue ADR

Add:

- `docs/adr/0068-provider-capability-catalogue.md`

### F. Audit Surface Expansion

Update:

- `ecosystem/blueprints/audit/prompt-d-blueprints-audit.md`

Add:

- catalogue structural checks
- catalogue determinism checks
- catalogue governance checks
- catalogue metadata schema checks
- catalogue cross-link checks
- catalogue lifecycle checks

Audit expansion must remain deterministic, minimal, non-invasive, and docs-only.

### G. Tests (Mandatory)

Add:

- `tests/provider-capability-catalogue/golden/`
- `tests/provider-capability-catalogue/dark/`
- `tests/provider-capability-catalogue/fastlane/`

Golden tests validate:

- catalogue completeness
- catalogue determinism
- catalogue structure
- catalogue cross-links
- catalogue governance alignment
- metadata schema correctness

Dark tests validate:

- missing entries
- broken references
- invalid metadata
- invalid provider/capability IDs
- invalid mapping rules
- non-deterministic content

Fastlane tests validate:

- minimal catalogue presence
- structural smoke tests
- ingestion readiness
- deterministic file discovery

## Implementation Plan (Prompt B)

### 6.1 Scaffold catalogue directory structure

- create all catalogue directories
- add `catalogue.md` and `README.md`

### 6.2 Populate catalogue content

- providers
- capabilities
- provider-capability-map
- metadata
- governance
- lifecycle
- examples

### 6.3 Add catalogue documentation

- index
- taxonomy
- usage
- maintenance

### 6.4 Add diagrams

- metadata flow
- governance boundaries
- lifecycle flow
- audit integration

### 6.5 Add ADR

- context
- decision
- consequences
- alternatives
- governance notes

### 6.6 Expand audit surfaces

- update Prompt D to include catalogue validation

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
- ecosystem/agent-context-bundles/README.md

## Non-Goals

- no provider execution logic
- no capability execution logic
- no scena pattern integration into CLI
- no distributed runtime work
- no contract suite
- no IDE integration beyond links

## Governance Notes

This tranche is the ecosystem extensibility gate.

It ensures:

- providers and capabilities are versioned
- mappings are governed
- metadata is deterministic
- lifecycle is defined
- audit surfaces expand
- tests mirror acceptance criteria

## Design Artefacts

- tranche design: `docs/design/tranches/ecosystem.provider-capability-catalogue.md`
- ADR: `docs/adr/0068-provider-capability-catalogue.md`
- diagram: `docs/design/diagrams/provider-capability-catalogue/overview.mmd`
- contributor notes: `docs/contributing/provider-capability-catalogue.md`

## Prompt B Readiness

Prompt B is ready when:

- catalogue scaffolding and entries are complete
- metadata/governance/lifecycle definitions are present
- audit-surface expansion includes catalogue checks
- mandatory golden/dark/fastlane suites exist and validate
- docs cross-links are updated across required surfaces
