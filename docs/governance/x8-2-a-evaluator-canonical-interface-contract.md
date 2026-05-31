# X.8.2.A — Evaluator Canonical Interface Contract

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)
Status: Accepted
Date: 2026-04-15
Depends on: X.8.2.0, X.8.1.A through X.8.1.N, ADR-0058

## Objective
Define the canonical interface, invariants, input model, output model, and diagnostic model for all X.8.2 evaluators.

This contract applies to:
- governance evaluator
- security evaluator
- precedence evaluator
- federation evaluator
- compatibility evaluator
- replay sealing evaluator

## Scope
In scope:
- evaluator interface shape
- invocation semantics
- invariants
- immutable input model
- deterministic output model
- diagnostic/error model
- purity and side-effect constraints

Out of scope:
- evaluator-specific policy logic (X.8.2.C through X.8.2.H)
- evaluator ordering contract (X.8.2.B)
- hub integration implementation (X.8.2.I)
- caching/performance rules (X.8.2.M)
- cross-interaction policy (X.8.2.L)

## Canonical Interface
All evaluators implement:

```python
class BaseEvaluator(Protocol):
    evaluator_name: ClassVar[str]

    def evaluate(
        self,
        *,
        subject: EvaluatorSubject,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        ...
```

Interface reference implementation:
- [chorais/execution/evaluators/contract.py](../../chorais/execution/evaluators/contract.py)

## Input Model
- `EvaluatorSubject`: immutable subject under evaluation (entry, scena, envelope, binding/persistence request)
- `EvaluatorMetadata`: read-only evaluator-relevant metadata map set
- `EvaluatorContext`: immutable runtime posture/workspace/federation/hash context

All input containers are read-only projections in the canonical contract implementation.

## Output Model
`EvaluatorResult` contains:
- `allowed: bool`
- `diagnostics: tuple[EvaluatorDiagnostic, ...]`
- `transformed_subject: EvaluatorSubject | None`

`transformed_subject` is optional and must represent a refined copy, never an in-place mutation.

## Invariants
1. Determinism: identical inputs produce identical outputs.
2. Immutability: evaluators do not mutate subject/metadata/context.
3. Purity: no I/O, no lifecycle/storage mutation, no registry mutation.
4. Replay safety: output is serializable and hash-stable.
5. Diagnostic coverage: violations are never silent.
6. No side effects: evaluator is read/validate/block only.

## Diagnostic Contract
Evaluators emit structured diagnostics with:
- stable code
- severity (`INFO`, `WARN`, `ERROR`, `BLOCK`)
- evaluator provenance (`evaluator_name`)
- boundary/category/entry_id context
- detail payload

Diagnostic model remains aligned with X.8.1.F canonical diagnostic contract surfaces.

## Invocation Semantics
- Evaluators are invoked in the order defined by X.8.2.B.
- Inputs passed to evaluators are immutable and not rewritten in-place.
- Evaluators must not self-reorder, short-circuit others, or depend on side effects.

## Test Requirements
Unit tests must validate:
- determinism
- immutability
- purity
- diagnostic model conformance
- blocking behavior

Integration tests (later tickets) must validate invocation at:
- registry resolution
- scena ingestion
- scena persistence/retrieval
- execution envelope construction

## Acceptance Criteria
X.8.2.A is complete when:
1. canonical evaluator interface exists in code
2. immutable input/output models exist in code
3. invariants are codified and test-covered
4. diagnostic model is codified
5. invocation semantics are defined and documented
6. subsequent X.8.2 tickets reference this contract
7. GC acknowledges this ticket as foundational evaluator contract

## References
- [docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md](x8-2-0-evaluator-framework-tranche-framing-mandate.md)
- [docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md](x8-2-b-evaluator-invocation-pipeline-ordering-contract.md)
- [docs/governance/x8-2-c-governance-evaluator-canonicalization.md](x8-2-c-governance-evaluator-canonicalization.md)
- [docs/governance/x8-2-d-security-evaluator-canonicalization.md](x8-2-d-security-evaluator-canonicalization.md)
- [docs/governance/x8-2-e-precedence-evaluator-canonicalization.md](x8-2-e-precedence-evaluator-canonicalization.md)
- [docs/governance/x8-2-f-federation-evaluator-canonicalization.md](x8-2-f-federation-evaluator-canonicalization.md)
- [docs/governance/x8-2-g-compatibility-evaluator-canonicalization.md](x8-2-g-compatibility-evaluator-canonicalization.md)
- [docs/governance/x8-2-h-replay-sealing-evaluator-canonicalization.md](x8-2-h-replay-sealing-evaluator-canonicalization.md)
- [chorais/execution/evaluators/contract.py](../../chorais/execution/evaluators/contract.py)
- [tests/unit/test_evaluator_contract_x82a.py](../../tests/unit/test_evaluator_contract_x82a.py)
