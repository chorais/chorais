# ADR-0067: Scena Pattern Library

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Proposed
Date: 2026-05-31
Links:
- [Tranche design](../design/tranches/ecosystem.scena-pattern-library.md)
- [Pattern library diagram](../design/diagrams/scena-pattern-library/overview.mmd)
- [Contributor notes](../contributing/scena-pattern-library.md)

## Context

The ecosystem currently has blueprint scaffolds and audit governance, but lacks a canonical library of reusable scena patterns with deterministic composition guidance.

Without a first-party pattern library, pattern usage remains ad hoc and difficult to validate for governance, determinism, and composition safety.

## Decision

Adopt a first-party Scena Pattern Library under `ecosystem/scena-pattern-library/` with ten pattern categories:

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

Each category will include canonical pattern docs, templates, examples, and cross-links.

This ADR also approves audit-surface expansion in Prompt D for pattern-library structural, determinism, and governance checks.

## Consequences

Positive:

- reusable and consistent scena composition patterns
- stronger determinism and governance traceability
- better onboarding for developers and agentic tooling

Trade-offs:

- additional curation and review burden for pattern evolution
- stricter formatting and metadata discipline for contributors

## Alternatives Considered

1. Keep patterns embedded only in examples and blueprints.
- Rejected: weak discoverability and incomplete governance coverage.

2. Integrate pattern library into CLI immediately.
- Rejected: out of scope for this tranche and violates non-goals.

3. Delay pattern library until provider/capability registry tranche.
- Rejected: pattern determinism and composition guidance are prerequisites.

## Governance Notes

This ADR establishes the scena expressiveness gate and requires:

- no changes under `chord/` or `chorais/`
- no scena/IR/EffectiveIR/runtime/compiler semantic changes
- deterministic and minimal pattern docs
- mandatory golden/dark/fastlane test mirroring for acceptance criteria

## Determinism Rules

1. Pattern categories and references are maintained in lexical order.
2. Pattern docs avoid non-deterministic payloads and ephemeral fields.
3. Audit expansion emits stable machine-readable checks for pattern-library surfaces.
4. Tests validate deterministic structure and links without runtime/compiler execution.

## Audit Integration Notes

- Prompt D must include scena-pattern-library structural, determinism, governance, cross-link, and template placeholder checks.
- Audit expansion remains deterministic, minimal, non-invasive, and docs-only.
- Golden/dark/fastlane suites mirror acceptance criteria and feed audit gating.
