# ADR-0076: Scena Semantics v2

Category: ADRs
Related: docs/design/tranches/release-v1.0-path-b-b2.1-scena-semantics-v2-design.md | docs/design/diagrams/release-v1.0-path-b-b2.1-scena-semantics-v2.mmd | docs/audit/release-v1.0-path-b-sidas.md
Status: Proposed (Path B B2.1 Design)
Date: 2026-05-31

## Context

Path B lane B2 requires a formal Scena semantics v2 contract that is integrated with:

- frozen Chord language and lowering contracts (X.M.3)
- existing ScenaAST/Validated/Expanded/Canonical semantic pipeline
- evaluator-runtime and scena-evaluator contract boundaries
- deterministic replay/debug and error propagation obligations from B1 semantics

The current documentation set contains the required ingredients but no single ADR that formally binds Scena v2 semantic obligations across syntax, AST, lowering, determinism, and error boundaries.

## Decision

Adopt Scena Semantics v2 as the canonical Path B B2.1 semantic design baseline.

Scena Semantics v2 defines:

1. Scena language model v2 that preserves frozen syntax and tightens semantic constraints.
2. Scena AST model v2 with explicit node-family semantics and deterministic ordering obligations.
3. Scena to IR to EffectiveIR lowering contract with explicit metadata/persona/capability/distributed marker propagation rules.
4. Canonical Scena semantic error families and deterministic error envelope requirements.
5. Determinism and replay-safe semantic equivalence obligations.
6. SIDAS-B B2.1 expansion requirements for audit and test readiness.

## Scope and Boundaries

In scope:

- scena syntax-semantic contract clarifications
- AST and lowering semantic contract
- determinism and error-semantic contract
- contract integration with evaluator/runtime surfaces
- audit and test-plan obligations

Out of scope:

- implementation code changes in parser, IR, EffectiveIR, evaluator, runtime, or provider layers
- grammar mutation to frozen Chord declarations or tokens
- Path A lock changes
- ecosystem/network dependency introduction

## Consequences

Positive:

- unifies Scena semantic expectations across compiler and runtime boundaries
- reduces semantic drift risk in follow-on B2 implementation tranches
- strengthens deterministic replay, auditability, and persona/capability safety compliance

Trade-offs:

- tighter semantic obligations increase audit and test surface area
- follow-on implementation tranches must meet stricter contract evidence requirements

Risks:

- semantic overreach if B2 implementation attempts syntax expansion beyond frozen boundaries
- distributed-marker semantics could drift without explicit deterministic constraints

Mitigations:

- freeze B2.1 as design-only with explicit non-goals
- bind B2.1 to existing frozen contracts and B1 determinism/error semantics
- require SIDAS-B B2.1 audit expansion and deterministic evidence in follow-on tranches

## Alternatives Considered

1. Defer Scena semantics formalization until IR v2 implementation.
- Rejected: increases drift risk and weakens pre-implementation governance.

2. Extend B1 runtime ADRs without a dedicated Scena semantic ADR.
- Rejected: B2 language/compiler semantic obligations require a dedicated contract artifact.

3. Introduce new Scena syntax as part of v2 design.
- Rejected: conflicts with X.M.3 frozen syntax posture.

## Governance and Compliance Notes

- ADR-0076 is design-only and remains within Path B authority.
- No Path A surfaces are modified.
- No implementation behavior is changed.
- runtime-contract-suite remains normative for boundary contracts.

## Determinism Notes

Deterministic Scena semantics require:

- stable stage/invocation/transition ordering
- stable metadata canonicalization
- stable semantic digest and replay equivalence boundaries
- no time/random-based semantic branching

## SIDAS-B Integration Notes

This ADR introduces B2.1 SIDAS-B expansion requirements for:

- Scena v2 syntax and AST audit
- Scena v2 lowering audit
- Scena v2 determinism audit
- Scena v2 error-semantic audit
- Scena v2 contract-boundary integration audit

## Implementation Follow-on

B2.1 is design-only.

Implementation is deferred to subsequent B2 tranches (including IR v2 implementation and lowering enforcement work), which must preserve ADR-0076 invariants unless superseded by an approved ADR.
