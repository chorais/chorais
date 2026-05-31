# ADR-0065: Blueprint Multi-Pass Audit Gate

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Proposed
Date: 2026-05-31
Links:
- [Tranche design](../design/tranches/ecosystem.blueprints-audit-prompt.md)
- [Audit architecture diagram](../design/diagrams/blueprints-audit/overview.mmd)
- [Contributor notes](../contributing/blueprints-audit.md)

## Context

The blueprint ecosystem now contains multiple categories of reusable artefacts (scena, persona, capability, provider, tests, project templates, examples), but there is no single authoritative audit gate that checks structural integrity, compiler pipeline validity, and behavioural correctness as one deterministic workflow.

Without a formal audit gate, regressions can pass silently in naming, metadata, references, determinism markers, pipeline inspectability, and persona/capability/provider bindings.

## Decision

Adopt a docs-governed, multi-pass blueprint audit gate with Prompt D as the canonical audit workflow:

- Pass 1: Structural Audit
- Pass 2: Compiler Pipeline Audit
- Pass 3: Behavioural Audit

The audit gate will be documented and operated through ecosystem artefacts only:

- `ecosystem/blueprints/audit/README.md`
- `ecosystem/blueprints/audit/report-template.md`
- `ecosystem/blueprints/audit/ci.md`

This ADR authorizes audit/tooling/governance documentation and cross-linking. It does not authorize language/runtime/compiler modifications.

## Consequences

Positive:

- consistent, repeatable audit process for all blueprint categories
- stronger determinism and governance traceability
- improved release confidence before publishing templates and examples

Trade-offs:

- added maintenance overhead for audit docs and report discipline
- stricter gates may temporarily slow blueprint updates

## Alternatives Considered

1. Single-pass audit only.
- Rejected: insufficient coverage across structure, pipeline, and behaviour.

2. Runtime-integrated audit execution.
- Rejected: out of scope; tranche is docs/tooling/governance only.

3. Defer audit until provider/capability registry exists.
- Rejected: audit gate is a prerequisite for that future tranche.

## Governance Notes

This ADR establishes the ecosystem integrity gate and is required before:

- blueprint publication workflows
- agent bundle enablement
- scena pattern library enablement
- provider/capability registry enablement

Non-negotiable boundaries:

- no changes under `chord/` or `chorais/`
- no scena/IR/EffectiveIR/runtime semantic changes
- no runtime dependency additions
- deterministic behaviour must be preserved

## Governance Rules

The blueprint audit gate enforces these policy rules:

1. Structural rule set must validate mandatory blueprint surfaces and references.
2. Compiler rule set must validate explain and inspect pipeline completeness.
3. Behavioural rule set must validate testability and binding/routing correctness.
4. Determinism rule set must require stable ordering and stable verdicts on repeat runs.
5. Boundary rule set must reject modifications to runtime/compiler/language internals.
