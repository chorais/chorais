# Blueprint Audit README

Status: Canonical guide for the multi-pass blueprint audit workflow.

## Purpose

Define how to run and interpret the Prompt D audit for blueprint ecosystem integrity.

## Audit Artefacts

- [Prompt D](prompt-d-blueprints-audit.md)
- [Audit report template](report-template.md)
- [CI integration guide](ci.md)

## How To Run The Audit

1. Load Prompt D from [prompt-d-blueprints-audit.md](prompt-d-blueprints-audit.md).
2. Execute the audit in deterministic lexical order over `ecosystem/blueprints/`.
3. Run passes in order:
   - Pass 1: Structural
   - Pass 2: Compiler pipeline
   - Pass 3: Behavioural
4. Emit the final machine-readable JSON payload.
5. Record findings using [report-template.md](report-template.md).

## How To Interpret Results

- `structural_findings`: integrity of directory/file/metadata/link/reference/placeholder contracts
- `compiler_findings`: explain + inspect pipeline health and warnings/errors
- `behavioural_findings`: test outcomes and routing/binding/lane/replay correctness
- `determinism_findings`: stability across repeated runs and stable output ordering
- `governance_findings`: policy and boundary compliance
- `summary.status`: final gate verdict (`pass` or `fail`)

## How To Fix Failures

1. Prioritize all `error` severity findings.
2. Resolve structural blockers before pipeline or behavioural issues.
3. Re-run audit from Pass 1 after any correction.
4. Confirm determinism and governance sections are `pass`.
5. Update the report with remediation notes and final verdict.

## How To Integrate With CI

See [ci.md](ci.md) for docs-only CI integration guidance, merge blocking, and report publication.

## Related References

- [Blueprint audit ADR](../../../docs/adr/0065-blueprints-audit.md)
- [Blueprint audit diagram](../../../docs/design/diagrams/blueprints-audit/overview.mmd)
- [Blueprint ecosystem index](../README.md)
- Docs site: https://docs.chorais.dev/blueprints
