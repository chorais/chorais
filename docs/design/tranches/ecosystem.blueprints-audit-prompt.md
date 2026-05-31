# Tranche Design: ecosystem.blueprints-audit-prompt

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Status: Proposed (Prompt A)
Lifecycle: Fast-lane semantic tranche
Type: Ecosystem audit/tooling/governance only
Date: 2026-05-31

## Tranche Intent

Create the full multi-pass audit suite for the blueprint ecosystem.

The audit suite validates all blueprint domains:

- scena patterns
- persona patterns
- capability patterns
- provider patterns
- test patterns
- project templates
- example projects

The audit suite ensures every blueprint artefact is:

- syntactically valid
- loadable
- explainable
- inspectable (scena/IR/EffectiveIR)
- testable
- deterministic
- governance-aligned
- metadata-correct
- reference-correct
- persona/capability/provider binding-correct

This tranche does not modify compiler or runtime behavior.

## Scope

In scope:

- create new Prompt D blueprint audit prompt
- add multi-pass workflow
  - Pass 1: Structural Audit
  - Pass 2: Compiler Pipeline Audit
  - Pass 3: Behavioural Audit
- add blueprint audit ADR
- add blueprint audit diagram
- add blueprint audit report template
- add blueprint audit README
- add docs-only CI integration guide
- add cross-links to docs site, IDE extensions, and blueprint index

Out of scope:

- no changes to chord or chorais code
- no scena/IR/EffectiveIR changes
- no runtime/compiler changes
- no provider/capability registry integration
- no scena pattern library CLI integration
- no distributed execution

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

- ecosystem/blueprints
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

### A. Multi-Pass Audit Prompt (Prompt D)

Create full Prompt D with three passes.

#### Pass 1 - Structural Audit

- directory structure validation
- file presence validation
- naming conventions
- metadata correctness
- persona/capability/provider reference validation
- determinism markers
- README presence
- cross-link presence

#### Pass 2 - Compiler Pipeline Audit

For every blueprint artefact:

- chord explain
- chord inspect scena
- chord inspect ir
- chord inspect effective-ir
- scena -> IR -> EffectiveIR pipeline validation
- error and warning capture
- governance rule checks

#### Pass 3 - Behavioural Audit

For every project template and example project:

- chord test
- persona routing correctness
- capability/provider binding correctness
- provider lane correctness
- replay/debug correctness
- metadata compliance
- determinism checks

### B. Blueprint Audit ADR

Add `docs/adr/0065-blueprints-audit.md`.

### C. Blueprint Audit Diagram

Add `docs/design/diagrams/blueprints-audit/overview.mmd`.

Diagram must show:

- Pass 1 -> Pass 2 -> Pass 3 flow
- scena/persona/capability/provider/test/project/example artefact flow
- CLI integration
- governance checks

### D. Blueprint Audit Report Template

Add `ecosystem/blueprints/audit/report-template.md`.

Template includes:

- structural findings
- compiler findings
- behavioural findings
- determinism findings
- governance findings
- summary with pass/fail

### E. Blueprint Audit README

Add `ecosystem/blueprints/audit/README.md`.

### F. CI Script (docs-only)

Add `ecosystem/blueprints/audit/ci.md`.

### G. Cross-links

Update:

- docs/index.md
- docs/for-developers.md
- docs/for-contributors.md
- ecosystem/blueprints/README.md

## Prompt D Contract (Design Only)

Prompt D is a deterministic audit prompt that emits a single structured report.

### Inputs

- blueprint root inventory
- expected category map
- expected template/example matrix
- governance reference links
- deterministic policy checklist

### Execution Model

1. Discover artefacts in deterministic lexical order.
2. Execute Pass 1 for all artefacts.
3. Execute Pass 2 for all artefacts that pass Pass 1.
4. Execute Pass 3 for all project templates and examples that pass Pass 2.
5. Emit aggregate report with pass/fail, violations, and remediation links.

### Output Structure

- audit-run metadata
- pass-1 structural section
- pass-2 compiler section
- pass-3 behavioural section
- determinism section
- governance section
- overall verdict
- follow-up actions

## Implementation Plan (Prompt B)

### 6.1 Create Audit Directory

- create `ecosystem/blueprints/audit/`

### 6.2 Create Prompt D - Blueprint Audit Prompt

- define multi-pass audit logic
- define structural checks
- define compiler pipeline checks
- define behavioural checks
- define determinism checks
- define governance checks
- define structured output format

### 6.3 Create Blueprint Audit ADR

- context
- decision
- consequences
- alternatives considered
- links to tranche design

### 6.4 Create Blueprint Audit Diagram

- Pass 1 -> Pass 2 -> Pass 3
- artefact flow
- CLI integration
- governance checks

### 6.5 Create Blueprint Audit Report Template

- structural findings
- compiler findings
- behavioural findings
- determinism findings
- governance findings
- summary

### 6.6 Create Blueprint Audit README

- how to run audit
- how to interpret results
- how to fix failures

### 6.7 Create CI Script (docs-only)

- how to integrate audit into CI
- how to run audit locally
- how to enforce determinism

### 6.8 Update Cross-links

- docs/index.md
- docs/for-developers.md
- docs/for-contributors.md
- ecosystem/blueprints/README.md

## Non-Goals

- no provider/capability registry
- no scena pattern library integration into CLI
- no distributed runtime work
- no contract suite
- no IDE integration beyond links

## Governance Notes

This tranche is the ecosystem integrity gate.

It ensures:

- every blueprint is valid
- every example is runnable
- every template is deterministic
- every artefact is governance-aligned

This tranche is required before:

- publishing blueprints
- enabling agent bundles
- enabling scena pattern library
- enabling provider/capability registry

## Design Artefacts

- tranche design: `docs/design/tranches/ecosystem.blueprints-audit-prompt.md`
- ADR: `docs/adr/0065-blueprints-audit.md`
- diagram: `docs/design/diagrams/blueprints-audit/overview.mmd`
- contributor notes: `docs/contributing/blueprints-audit.md`

## Prompt B Readiness

Prompt A design is complete when:

- all four design artefacts are present
- Prompt D contract is defined
- implementation plan (6.1 through 6.8) is complete
- scope and non-goals are explicitly captured
