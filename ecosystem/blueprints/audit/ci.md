# Blueprint Audit CI Guide (Docs-Only)

Status: Guidance document for integrating Prompt D audit into CI policy.

## CI Objectives

- run audit checks on blueprint changes
- enforce deterministic output rules
- block merges on audit failure
- generate and retain audit reports

## Recommended CI Trigger

Run on pull requests that touch:

- `ecosystem/blueprints/**`
- `docs/design/tranches/ecosystem.blueprints-audit-prompt.md`
- `docs/adr/0065-blueprints-audit.md`
- `docs/design/diagrams/blueprints-audit/**`
- `docs/contributing/blueprints-audit.md`

## CI Steps (Documentation Contract)

1. Checkout repository and compute changed files.
2. If no blueprint/audit surface changed, mark audit step as skipped.
3. Execute Prompt D workflow over `ecosystem/blueprints/`.
4. Capture machine-readable output payload.
5. Render report using [report-template.md](report-template.md).
6. Publish report as CI artefact.
7. Fail CI job if `summary.status` is `fail`.

## Determinism Enforcement

CI must assert:

- lexical and stable artefact discovery order
- stable severity taxonomy (`error`, `warning`, `info`)
- stable output key ordering for JSON payload
- no non-deterministic timestamps inside finding IDs
- identical verdict when re-run on unchanged commit

## Merge Blocking Rules

Block merge when any condition is true:

- structural pass status is `fail`
- compiler pass status is `fail`
- behavioural pass status is `fail`
- determinism findings status is `fail`
- governance findings status is `fail`

Allow merge only when final summary status is `pass`.

## Report Generation Notes

- use one report per CI run
- include run metadata, commit SHA, and auditor identity
- include all pass sections even if a prior pass fails
- include remediation actions for each blocking finding

## Governance and Boundary Notes

This CI guide is documentation only and does not authorize changes to:

- `chord/`
- `chorais/`
- scena/IR/EffectiveIR/runtime semantics
