# Tranche Design: developer-experience.agent-context-bundles

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Status: Proposed (Prompt A)
Lifecycle: Fast-lane semantic tranche
Type: Documentation/tooling/governance only
Date: 2026-05-31

## Tranche Intent

Create the first official Agent Context Bundles for Chorais/Chord.

Bundles provide curated, deterministic, persona-safe, ingestion-ready context packages for LLMs, agents, IDE copilots, and automated tooling.

Required bundles:

- scena bundle
- IR bundle
- EffectiveIR bundle
- capability bundle
- provider bundle
- persona bundle
- runtime contract bundle
- governance bundle
- blueprint bundle
- audit bundle

Every bundle must be:

- deterministic
- minimal
- safe for agent ingestion
- free of runtime/compiler code
- free of secrets
- free of non-deterministic content
- cross-linked to docs site
- validated by golden/dark/fastlane tests

This tranche does not modify compiler or runtime behavior.

## Scope

In scope:

- create `ecosystem/agent-context-bundles/`
- add categories:
  - `scena/`
  - `ir/`
  - `effective-ir/`
  - `persona/`
  - `capability/`
  - `provider/`
  - `runtime-contract/`
  - `governance/`
  - `blueprints/`
  - `audit/`
- add bundle index, taxonomy, usage guide, and maintenance guide
- add bundle architecture diagram
- add bundle ADR
- add golden/dark/fastlane test surfaces for bundle integrity
- expand audit surfaces to include bundle validation

Out of scope:

- no changes to chord or chorais
- no scena/IR/EffectiveIR changes
- no runtime/compiler changes
- no provider/capability registry work
- no scena pattern library integration
- no distributed execution

## Boundaries and Constraints

- must not modify any code under chord or chorais
- must not modify scena, IR, EffectiveIR, or runtime internals
- must not introduce runtime dependencies
- must not break Beta freeze
- must not embed docs content directly (link only)
- must preserve deterministic behavior
- must not remove restored documents
- must ensure all acceptance criteria are covered by:
  - golden tests
  - dark tests
  - fastlane tests

## Integration Points

This tranche interacts with:

- ecosystem/blueprints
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

### A. Bundle Directory Structure

Create:

- `ecosystem/agent-context-bundles/scena/`
- `ecosystem/agent-context-bundles/ir/`
- `ecosystem/agent-context-bundles/effective-ir/`
- `ecosystem/agent-context-bundles/persona/`
- `ecosystem/agent-context-bundles/capability/`
- `ecosystem/agent-context-bundles/provider/`
- `ecosystem/agent-context-bundles/runtime-contract/`
- `ecosystem/agent-context-bundles/governance/`
- `ecosystem/agent-context-bundles/blueprints/`
- `ecosystem/agent-context-bundles/audit/`

Each bundle directory must contain:

- `bundle.md`
- curated artefacts
- `README.md`
- usage examples
- cross-links

### B. Bundle Content Requirements

Scena bundle:

- scena syntax summary
- scena metadata rules
- scena lifecycle overview
- scena -> IR pipeline notes

IR bundle:

- IR structure summary
- IR field taxonomy
- IR determinism rules

EffectiveIR bundle:

- EffectiveIR structure summary
- transformation notes
- determinism rules

Persona bundle:

- persona syntax summary
- persona routing rules
- persona/capability binding rules

Capability/provider bundles:

- capability syntax summary
- provider syntax summary
- binding rules
- lane rules

Runtime-contract bundle:

- runtime invariants
- evaluator -> runtime contract
- persona enforcement rules

Governance bundle:

- governance invariants
- tranche rules
- ADR index
- determinism rules

Blueprints bundle:

- blueprint taxonomy
- blueprint usage
- blueprint audit summary

Audit bundle:

- audit prompt summary
- audit report template summary
- audit CI rules
- audit determinism rules

### C. Bundle Documentation

Add:

- `ecosystem/agent-context-bundles/README.md`
- `ecosystem/agent-context-bundles/taxonomy.md`
- `ecosystem/agent-context-bundles/usage.md`
- `ecosystem/agent-context-bundles/maintenance.md`

### D. Bundle Diagrams

Add:

- `docs/design/diagrams/agent-context-bundles/overview.mmd`

Diagram must show:

- bundle categories
- ingestion flow
- agent context boundaries
- governance boundaries
- audit integration

### E. Bundle ADR

Add:

- `docs/adr/0066-agent-context-bundles.md`

### F. Audit Surface Expansion

Update:

- `ecosystem/blueprints/audit/prompt-d-blueprints-audit.md`

Add checks for:

- bundle structural checks
- bundle determinism checks
- bundle governance checks

### G. Tests (Mandatory)

Add:

- `tests/agent-context-bundles/golden/`
- `tests/agent-context-bundles/dark/`
- `tests/agent-context-bundles/fastlane/`

Golden tests:

- bundle completeness
- bundle determinism
- bundle structure

Dark tests:

- missing artefacts
- broken references
- non-deterministic content

Fastlane tests:

- minimal bundle validation
- structural smoke tests

## Implementation Plan (Prompt B)

### 6.1 Scaffold bundle directory structure

- create all bundle category directories
- add `bundle.md` and `README.md` for each bundle

### 6.2 Populate bundle content

- scena bundle content
- IR bundle content
- EffectiveIR bundle content
- persona bundle content
- capability bundle content
- provider bundle content
- runtime-contract bundle content
- governance bundle content
- blueprints bundle content
- audit bundle content

### 6.3 Add bundle documentation

- bundle index (`README.md`)
- bundle taxonomy (`taxonomy.md`)
- usage guide (`usage.md`)
- maintenance guide (`maintenance.md`)

### 6.4 Add diagrams

- ingestion flow
- governance boundaries
- audit integration

### 6.5 Add ADR

- context
- decision
- consequences
- alternatives
- governance notes

### 6.6 Expand audit surfaces

- update blueprint audit Prompt D with bundle validation checks

### 6.7 Add tests

- golden tests
- dark tests
- fastlane tests

### 6.8 Update cross-links

- docs/index.md
- docs/for-developers.md
- docs/for-contributors.md
- ecosystem/blueprints/README.md

## Non-Goals

- no provider/capability registry
- no scena pattern library integration
- no distributed runtime work
- no contract suite
- no IDE integration beyond links

## Governance Notes

This tranche is the agent-readiness gate.

It ensures:

- agents ingest deterministic bundles
- bundles are safe, minimal, and governance-aligned
- audit surfaces expand to include bundles
- tests mirror acceptance criteria

## Design Artefacts

- tranche design: `docs/design/tranches/developer-experience.agent-context-bundles.md`
- ADR: `docs/adr/0066-agent-context-bundles.md`
- diagram: `docs/design/diagrams/agent-context-bundles/overview.mmd`
- contributor notes: `docs/contributing/agent-context-bundles.md`

## Prompt B Readiness

Prompt B is ready when:

- all bundle directories and docs are scaffolded
- audit Prompt D includes bundle checks
- mandatory golden/dark/fastlane tests are added
- cross-links are updated
- boundary and governance constraints remain intact
