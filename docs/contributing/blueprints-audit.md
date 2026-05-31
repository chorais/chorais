# Contributor Notes: Blueprint Audit

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Status: Prompt A design guidance for ecosystem.blueprints-audit-prompt

## Purpose

Define how contributors maintain the blueprint multi-pass audit gate under `ecosystem/blueprints/audit/` without changing compiler/runtime behavior.

## Allowed Changes

Contributors may edit:

- audit prompt content and pass definitions
- audit report template content
- CI guidance documentation (docs-only)
- cross-links from docs and blueprint index pages

Contributors must not edit:

- implementation code under chord or chorais
- scena/IR/EffectiveIR semantics
- runtime/compiler internals

## Required Audit Passes

### Pass 1 - Structural Audit

- verify category directories and required files
- verify naming conventions and metadata fields
- verify persona/capability/provider references
- verify determinism markers
- verify README and cross-links

### Pass 2 - Compiler Pipeline Audit

For every blueprint artefact, document expected outcomes for:

- `chord explain`
- `chord inspect scena`
- `chord inspect ir`
- `chord inspect effective-ir`

Also capture warnings/errors and governance rule results.

### Pass 3 - Behavioural Audit

For every project template and example project, document expected outcomes for:

- `chord test`
- persona routing correctness
- capability/provider binding correctness
- provider lane correctness
- replay/debug correctness
- determinism checks

## Report Discipline

Each audit run must produce:

- structural findings section
- compiler findings section
- behavioural findings section
- determinism findings section
- governance findings section
- summary verdict with pass/fail

Use `ecosystem/blueprints/audit/report-template.md` as the canonical format.

## CI Documentation Discipline

`ecosystem/blueprints/audit/ci.md` must remain docs-only and include:

- local run procedure
- CI pipeline integration notes
- determinism enforcement notes
- remediation workflow links

## Review Checklist

- no changes under `chord/` or `chorais/`
- no runtime/compiler/scena/IR/EffectiveIR semantic changes
- pass definitions are complete and deterministic
- governance checks are explicitly documented
- required docs cross-links are present
