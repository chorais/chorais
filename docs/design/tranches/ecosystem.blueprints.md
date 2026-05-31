# Tranche Design: ecosystem.blueprints

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Status: Proposed (Prompt A)
Lifecycle: Fast-lane semantic tranche
Type: Ecosystem/tooling/documentation only
Date: 2026-05-31

## Tranche Intent

Create the first official Chord/Chorais blueprint ecosystem, providing:

- starter project templates
- scena patterns
- persona patterns
- capability/provider patterns
- example projects
- best-practice project structures
- blueprint documentation
- blueprint diagrams
- blueprint ADRs

This tranche establishes the ecosystem layer developers rely on to build real systems.

This tranche does not modify compiler or runtime behavior.

## Scope

In scope:

- create `ecosystem/blueprints/`
- add blueprint templates for:
  - scena patterns
  - persona patterns
  - capability patterns
  - provider patterns
  - test patterns
  - full project starter templates
- add example projects:
  - simple scena
  - multi-persona scena
  - capability-rich scena
  - provider-integrated scena
- add blueprint documentation:
  - blueprint index
  - blueprint taxonomy
  - blueprint usage guide
  - blueprint maintenance guide
- add blueprint diagrams
- add blueprint ADR
- add cross-links to docs site, IDE extensions, and CLI

Out of scope:

- no changes to chord or chorais code
- no scena/IR/EffectiveIR changes
- no runtime/compiler changes
- no provider/capability registry integration in this tranche
- no scena pattern library integration into CLI in this tranche
- no distributed execution work

## Boundaries and Constraints

- must not modify code under chord or chorais
- must not modify scena, IR, EffectiveIR, or runtime internals
- must not introduce runtime dependencies
- must not break Beta freeze boundaries
- must not embed docs content directly (link only)
- must preserve deterministic behavior
- must not remove restored documents

## Integration Points

This tranche interacts with:

- docs/examples
- docs/spec
- docs/governance
- docs/design
- docs-site links only
- editors/vscode/chord
- editors/zed/chord
- chord CLI run/test/explain/inspect

It must not modify:

- chord
- chorais
- tests
- scena
- IR
- EffectiveIR

## Acceptance Criteria

A. Blueprint directory structure

Create target structure:

- ecosystem/blueprints/
  - scena/
  - persona/
  - capability/
  - provider/
  - tests/
  - project-templates/
  - examples/

Each subdirectory includes:

- templates
- README.md
- usage examples
- cross-links

B. Scena patterns

Provide patterns for:

- linear scena
- branching scena
- multi-persona scena
- capability-rich scena
- scena with external providers
- scena with replay/debug hooks

C. Persona patterns

Provide:

- basic persona
- multi-persona orchestration
- persona routing patterns

D. Capability patterns

Provide:

- simple capability
- multi-step capability
- capability with provider binding
- capability with persona routing

E. Provider patterns

Provide:

- simple provider
- provider with configuration
- provider with capability mapping

F. Project templates

Provide:

- minimal project
- multi-persona project
- capability-rich project
- provider-integrated project
- test-ready project

G. Example projects

Provide:

- simple scena example
- multi-persona example
- capability-rich example
- provider-integrated example

H. Blueprint documentation

Add:

- ecosystem/blueprints/README.md
- blueprint taxonomy
- blueprint usage guide
- blueprint maintenance guide

I. Blueprint diagrams

Add:

- docs/design/diagrams/blueprints/overview.mmd

Diagram shows:

- blueprint categories
- relationships
- usage flow
- integration with CLI and IDEs

J. Blueprint ADR

Add:

- docs/adr/0064-blueprints.md

Include:

- context
- decision
- consequences
- alternatives considered
- links to tranche design

K. Cross-links

Update:

- docs/index.md
- docs/for-developers.md
- docs/for-contributors.md
- docs/examples/README.md

## Implementation Plan (Prompt B)

### 6.1 Create blueprint directory structure

- scaffold ecosystem/blueprints
- add subdirectories for scena/persona/capability/provider/tests/project-templates/examples

### 6.2 Add scena patterns

- create scena pattern templates
- add README.md for each pattern area

### 6.3 Add persona patterns

- create persona templates
- add README.md

### 6.4 Add capability patterns

- create capability templates
- add README.md

### 6.5 Add provider patterns

- create provider templates
- add README.md

### 6.6 Add project templates

- minimal project
- multi-persona project
- capability-rich project
- provider-integrated project

### 6.7 Add example projects

- simple scena example
- multi-persona example
- capability-rich example
- provider-integrated example

### 6.8 Add blueprint documentation

- blueprint index
- blueprint taxonomy
- blueprint usage guide
- blueprint maintenance guide

### 6.9 Add blueprint diagrams

- create overview.mmd

### 6.10 Add blueprint ADR

- create 0064-blueprints.md

### 6.11 Update cross-links

- update docs/index.md
- update docs/for-developers.md
- update docs/for-contributors.md
- update docs/examples/README.md

## Non-Goals

- no provider/capability registry integration
- no scena pattern library integration into CLI
- no distributed runtime work
- no contract-suite expansion
- no IDE integration beyond links in this tranche

## Governance Notes

This tranche is the fifth major step in Path A.

It establishes the ecosystem layer developers rely on to build real systems and does not modify code or runtime behavior.

## Related Artefacts

- [Blueprint ADR](../../adr/0064-blueprints.md)
- [Blueprint diagram](../diagrams/blueprints/overview.mmd)
- [Blueprint contributor notes](../../contributing/blueprints.md)