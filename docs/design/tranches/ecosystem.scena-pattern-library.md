# Tranche Design: ecosystem.scena-pattern-library

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Status: Proposed (Prompt A)
Lifecycle: Fast-lane semantic tranche
Type: Ecosystem/tooling/governance only
Date: 2026-05-31

## Tranche Intent

Create the first official Scena Pattern Library for Chorais/Chord.

This library provides reusable, deterministic, governance-aligned scena patterns that developers and agents can compose into larger orchestrations.

Pattern categories must include:

- conversational
- retrieval
- planning
- multi-persona
- tool-use
- multi-agent
- provider-integrated
- replay-debug
- error-handling
- branching

Each pattern must be:

- deterministic
- minimal
- composable
- persona-safe
- capability-safe
- provider-safe
- blueprint-compatible
- audit-validated
- test-mirrored (golden/dark/fastlane)

This tranche does not modify compiler or runtime behavior.

## Scope

In scope:

- create `ecosystem/scena-pattern-library/`
- add pattern categories:
  - `conversational/`
  - `retrieval/`
  - `planning/`
  - `multi-persona/`
  - `tool-use/`
  - `multi-agent/`
  - `provider-integrated/`
  - `replay-debug/`
  - `error-handling/`
  - `branching/`
- add pattern index, taxonomy, usage guide, and maintenance guide
- add pattern diagram
- add pattern ADR
- add golden/dark/fastlane tests
- expand audit surfaces for pattern-library validation

Out of scope:

- no changes to chord or chorais
- no scena/IR/EffectiveIR changes
- no runtime/compiler changes
- no provider/capability registry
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
- must expand audit surfaces to include pattern-library validation

## Integration Points

This tranche interacts with:

- ecosystem/blueprints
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

### A. Pattern Library Directory Structure

Create:

- `ecosystem/scena-pattern-library/conversational/`
- `ecosystem/scena-pattern-library/retrieval/`
- `ecosystem/scena-pattern-library/planning/`
- `ecosystem/scena-pattern-library/multi-persona/`
- `ecosystem/scena-pattern-library/tool-use/`
- `ecosystem/scena-pattern-library/multi-agent/`
- `ecosystem/scena-pattern-library/provider-integrated/`
- `ecosystem/scena-pattern-library/replay-debug/`
- `ecosystem/scena-pattern-library/error-handling/`
- `ecosystem/scena-pattern-library/branching/`

Each directory must contain:

- `pattern.md` (canonical pattern description)
- `templates/`
- `examples/`
- `README.md`
- usage examples
- cross-links

### B. Pattern Content Requirements

Conversational patterns:

- turn-taking scena
- summarisation scena
- persona-mediated conversation scena

Retrieval patterns:

- RAG scena
- multi-source retrieval scena
- retrieval and validation scena

Planning patterns:

- plan to execute scena
- iterative refinement scena
- persona-separated planning scena

Multi-persona patterns:

- planner/executor scena
- router scena
- multi-role scena

Tool-use patterns:

- capability invocation scena
- provider invocation scena
- hybrid tool-use scena

Multi-agent patterns:

- agent-to-agent scena
- agent arbitration scena
- agent delegation scena

Provider-integrated patterns:

- provider call scena
- provider fallback scena
- provider retry scena

Replay-debug patterns:

- replay scena
- snapshot scena
- trace scena

Error-handling patterns:

- try/catch scena
- fallback scena
- compensating action scena

Branching patterns:

- conditional scena
- multi-branch scena
- decision-tree scena

### C. Pattern Documentation

Add:

- `ecosystem/scena-pattern-library/README.md`
- `ecosystem/scena-pattern-library/taxonomy.md`
- `ecosystem/scena-pattern-library/usage.md`
- `ecosystem/scena-pattern-library/maintenance.md`

### D. Pattern Diagrams

Add:

- `docs/design/diagrams/scena-pattern-library/overview.mmd`

Diagram must show:

- pattern categories
- composition flow
- persona/capability/provider boundaries
- governance boundaries
- audit integration

### E. Pattern ADR

Add:

- `docs/adr/0067-scena-pattern-library.md`

### F. Audit Surface Expansion

Update:

- `ecosystem/blueprints/audit/prompt-d-blueprints-audit.md`

Add:

- pattern-library structural checks
- pattern-library determinism checks
- pattern-library governance checks

### G. Tests (Mandatory)

Add:

- `tests/scena-pattern-library/golden/`
- `tests/scena-pattern-library/dark/`
- `tests/scena-pattern-library/fastlane/`

Golden tests validate:

- pattern completeness
- pattern determinism
- pattern structure
- pattern cross-links
- pattern governance alignment

Dark tests validate:

- missing artefacts
- broken references
- invalid scena syntax
- invalid metadata
- invalid persona/capability/provider references

Fastlane tests validate:

- minimal pattern presence
- structural smoke tests
- ingestion readiness

## Implementation Plan (Prompt B)

### 6.1 Scaffold pattern library directory structure

- create all pattern category directories
- add `pattern.md` and `README.md` for each category

### 6.2 Populate pattern content

- conversational
- retrieval
- planning
- multi-persona
- tool-use
- multi-agent
- provider-integrated
- replay-debug
- error-handling
- branching

Each category receives templates, examples, usage notes, and cross-links.

### 6.3 Add pattern documentation

- pattern index (`README.md`)
- taxonomy (`taxonomy.md`)
- usage guide (`usage.md`)
- maintenance guide (`maintenance.md`)

### 6.4 Add diagrams

- composition flow
- governance boundaries
- audit integration

### 6.5 Add ADR

- context
- decision
- consequences
- alternatives
- governance notes

### 6.6 Expand audit surfaces

- update Prompt D to include pattern-library validation

### 6.7 Add tests

- golden tests
- dark tests
- fastlane tests

### 6.8 Update cross-links

- docs/index.md
- docs/for-developers.md
- docs/for-contributors.md
- ecosystem/blueprints/README.md
- ecosystem/agent-context-bundles/README.md

## Non-Goals

- no provider/capability registry
- no scena pattern integration into CLI
- no distributed runtime work
- no contract suite
- no IDE integration beyond links

## Governance Notes

This tranche is the scena expressiveness gate.

It ensures:

- scena patterns are reusable
- patterns are deterministic
- patterns are governance-aligned
- audit surfaces expand
- tests mirror acceptance criteria

## Design Artefacts

- tranche design: `docs/design/tranches/ecosystem.scena-pattern-library.md`
- ADR: `docs/adr/0067-scena-pattern-library.md`
- diagram: `docs/design/diagrams/scena-pattern-library/overview.mmd`
- contributor notes: `docs/contributing/scena-pattern-library.md`

## Prompt B Readiness

Prompt B is ready when:

- all pattern categories are scaffolded with required files
- pattern docs and cross-links are complete
- audit surface expansion for pattern-library checks is in place
- mandatory golden/dark/fastlane tests exist and pass
