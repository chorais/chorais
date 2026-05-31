# Tranche Design: ecosystem.runtime-contract-suite

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Status: Implemented (Prompt B)
Lifecycle: Fast-lane semantic tranche
Type: Ecosystem/tooling/governance only
Date: 2026-05-31

## Tranche Intent

Create the first official Runtime Contract Suite for Chorais/Chord.

This suite defines the governed, deterministic, persona-safe contracts between:

- scena -> evaluator
- evaluator -> runtime
- runtime -> provider
- runtime -> capability
- runtime -> persona enforcement
- runtime -> metadata surfaces
- runtime -> determinism surfaces

This tranche is documentation/tooling/governance only.

The contract suite provides:

- canonical contract definitions
- invariants
- lifecycle rules
- determinism rules
- metadata schemas
- persona enforcement rules
- provider/capability invocation rules
- error and fallback semantics
- replay/debug semantics
- audit integration

## Scope

In scope:

- create `ecosystem/runtime-contract-suite/`
- add contract categories:
  - `scena-evaluator/`
  - `evaluator-runtime/`
  - `runtime-provider/`
  - `runtime-capability/`
  - `persona-enforcement/`
  - `metadata/`
  - `determinism/`
  - `error-handling/`
  - `replay-debug/`
  - `governance/`
  - `examples/`
- add contract index, taxonomy, usage guide, and maintenance guide
- add runtime-contract-suite diagram
- add runtime-contract-suite ADR
- add golden/dark/fastlane tests
- expand audit surfaces to include runtime-contract-suite validation
- integrate with:
  - scena-pattern-library
  - provider-capability-catalogue
  - agent-context-bundles
  - blueprints
  - blueprints-publishing
  - docs-site automation

Out of scope:

- no changes to chord or chorais
- no scena/IR/EffectiveIR changes
- no evaluator changes
- no runtime changes
- no provider/capability execution logic
- no distributed execution

## Boundaries and Constraints

- must not modify any code under chord or chorais
- must not modify scena, IR, EffectiveIR, evaluator, or runtime internals
- must not introduce runtime dependencies
- must not break the Beta freeze
- must not embed docs content directly (link only)
- must preserve deterministic behavior
- must not remove any restored documents
- must mirror acceptance criteria with:
  - golden tests
  - dark tests
  - fastlane tests
- must expand audit surfaces to include runtime-contract-suite validation

## Integration Points

This tranche interacts with:

- ecosystem/scena-pattern-library
- ecosystem/provider-capability-catalogue
- ecosystem/agent-context-bundles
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
- evaluator
- runtime

## Acceptance Criteria

### A. Contract Suite Directory Structure

Create:

- `ecosystem/runtime-contract-suite/scena-evaluator/`
- `ecosystem/runtime-contract-suite/evaluator-runtime/`
- `ecosystem/runtime-contract-suite/runtime-provider/`
- `ecosystem/runtime-contract-suite/runtime-capability/`
- `ecosystem/runtime-contract-suite/persona-enforcement/`
- `ecosystem/runtime-contract-suite/metadata/`
- `ecosystem/runtime-contract-suite/determinism/`
- `ecosystem/runtime-contract-suite/error-handling/`
- `ecosystem/runtime-contract-suite/replay-debug/`
- `ecosystem/runtime-contract-suite/governance/`
- `ecosystem/runtime-contract-suite/examples/`

Each directory must contain:

- `contract.md` (canonical contract definition)
- `invariants.md`
- `metadata-schema.md` (where applicable)
- `README.md`
- usage examples
- cross-links

### B. Contract Content Requirements

scena-evaluator:

- scena -> evaluator request contract
- scena metadata invariants
- scena determinism markers
- scena routing rules

evaluator-runtime:

- evaluator -> runtime invocation contract
- persona enforcement rules
- capability binding rules
- provider binding rules
- determinism invariants

runtime-provider:

- provider invocation contract
- provider metadata schema
- provider determinism rules
- provider error semantics

runtime-capability:

- capability invocation contract
- capability metadata schema
- capability determinism rules
- capability error semantics

persona-enforcement:

- persona isolation rules
- persona metadata schema
- persona determinism rules
- persona routing invariants

metadata:

- metadata schemas for all contract surfaces
- determinism markers
- governance markers

determinism:

- determinism invariants
- stable ordering rules
- stable metadata rules
- stable persona enforcement rules
- stable provider/capability invocation rules

error-handling:

- error propagation rules
- fallback semantics
- retry semantics
- compensating action semantics

replay-debug:

- replay contract
- snapshot contract
- trace contract
- determinism rules for replay/debug

governance:

- contract governance rules
- review rules
- approval rules
- release gate rules
- audit integration rules

examples:

- scena -> evaluator example
- evaluator -> runtime example
- runtime -> provider example
- runtime -> capability example
- persona enforcement example
- replay/debug example

### C. Contract Suite Documentation

Add:

- `ecosystem/runtime-contract-suite/README.md`
- `ecosystem/runtime-contract-suite/taxonomy.md`
- `ecosystem/runtime-contract-suite/usage.md`
- `ecosystem/runtime-contract-suite/maintenance.md`

### D. Contract Suite Diagrams

Add:

- `docs/design/diagrams/runtime-contract-suite/overview.mmd`

Diagram must show:

- scena -> evaluator flow
- evaluator -> runtime flow
- runtime -> provider flow
- runtime -> capability flow
- persona enforcement
- metadata flow
- determinism flow
- error-handling flow
- replay/debug flow
- governance boundaries
- audit integration

### E. Contract Suite ADR

Add:

- `docs/adr/0071-runtime-contract-suite.md`

### F. Audit Surface Expansion

Update:

- `ecosystem/blueprints/audit/prompt-d-blueprints-audit.md`

Add:

- runtime-contract-suite structural checks
- runtime-contract-suite metadata checks
- runtime-contract-suite governance checks
- runtime-contract-suite determinism checks
- runtime-contract-suite cross-link checks

Audit expansion must remain deterministic, minimal, non-invasive, and docs-only.

### G. Tests (Mandatory)

Add:

- `tests/runtime-contract-suite/golden/`
- `tests/runtime-contract-suite/dark/`
- `tests/runtime-contract-suite/fastlane/`

Golden tests validate:

- contract completeness
- contract determinism
- contract structure
- contract cross-links
- contract governance alignment
- metadata schema correctness
- persona enforcement correctness

Dark tests validate:

- missing entries
- broken references
- invalid metadata
- invalid persona enforcement rules
- invalid provider/capability invocation rules
- non-deterministic content

Fastlane tests validate:

- minimal contract presence
- structural smoke tests
- ingestion readiness
- deterministic file discovery

All tests must be deterministic and must not execute runtime/compiler code beyond CLI explain/inspect/test.

## Implementation Plan (Prompt B)

### 6.1 Scaffold contract suite directory structure

- create all contract directories
- add `contract.md`, `invariants.md`, and `README.md`

### 6.2 Populate contract content

- scena-evaluator
- evaluator-runtime
- runtime-provider
- runtime-capability
- persona-enforcement
- metadata
- determinism
- error-handling
- replay-debug
- governance
- examples

### 6.3 Add contract suite documentation

- index
- taxonomy
- usage
- maintenance

### 6.4 Add diagrams

- scena -> evaluator
- evaluator -> runtime
- runtime -> provider
- runtime -> capability
- persona enforcement
- metadata flow
- determinism flow
- error-handling flow
- replay/debug flow
- governance boundaries
- audit integration

### 6.5 Add ADR

- context
- decision
- consequences
- alternatives
- governance notes
- determinism rules
- audit integration notes

### 6.6 Expand audit surfaces

- update Prompt D to include runtime-contract-suite validation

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

- no runtime changes
- no evaluator changes
- no scena/IR/EffectiveIR changes
- no provider/capability execution logic
- no distributed runtime work
- no IDE integration beyond links

## Governance Notes

This tranche is the runtime contract governance gate.

It ensures:

- scena -> evaluator -> runtime -> provider/capability flows are governed
- persona enforcement is explicit
- determinism is explicit
- metadata schemas are explicit
- error-handling is explicit
- replay/debug is explicit
- audit surfaces expand
- tests mirror acceptance criteria

## Design Artefacts

- tranche design: `docs/design/tranches/ecosystem.runtime-contract-suite.md`
- ADR: `docs/adr/0071-runtime-contract-suite.md`
- diagram: `docs/design/diagrams/runtime-contract-suite/overview.mmd`
- contributor notes: `docs/contributing/runtime-contract-suite.md`

## Prompt B Readiness

Prompt B is ready when:

- runtime-contract-suite surfaces and entries are scaffolded
- all contract categories are populated with contract/invariants/schema and examples
- audit-surface expansion includes runtime-contract-suite validation checks
- mandatory golden/dark/fastlane test suites exist and validate
- required docs and ecosystem cross-links are updated
