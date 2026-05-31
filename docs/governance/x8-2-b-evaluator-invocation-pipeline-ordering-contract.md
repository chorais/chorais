# X.8.2.B — Evaluator Invocation Pipeline & Ordering Contract

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)
Status: Accepted
Date: 2026-04-15
Depends on: X.8.2.0, X.8.2.A, X.8.1.A through X.8.1.N, ADR-0058

## Objective
Define the canonical evaluator ordering, invocation semantics, blocking rules, diagnostic propagation, and determinism guarantees for all evaluator execution contexts.

## Scope
In scope:
- evaluator ordering
- evaluator invocation semantics
- short-circuit/blocking rules
- diagnostic propagation
- invocation contexts
- deterministic pipeline guarantees

Out of scope:
- evaluator interface contract details (X.8.2.A)
- evaluator-specific logic (X.8.2.C through X.8.2.H)
- hub integration implementation (X.8.2.I)
- caching/performance rules (X.8.2.M)
- cross-interaction policy beyond ordering contract (X.8.2.L)

## Canonical Ordering
Strict global order:
1. governance
2. security
3. precedence
4. federation
5. compatibility
6. replay_sealing

Reference implementation:
- [chorais/execution/evaluators/pipeline.py](../../chorais/execution/evaluators/pipeline.py)

## Ordering Rationale
- Governance first: determines what is allowed.
- Security second: determines what is safe after governance.
- Precedence third: resolves the correct subject only after allow/safety gates pass.
- Federation fourth: determines where execution may occur after subject selection.
- Compatibility fifth: validates runnability of the selected subject.
- Replay sealing last: seals final subject/metadata/context after all prior decisions.

## Invocation Semantics
Evaluators are invoked:
- sequentially
- synchronously
- with immutable subject, metadata, and context
- without reordering
- without skipping
- without parallelization

Inputs are not mutated in-place.
Only precedence may return `transformed_subject`, which becomes the input to later evaluators.

## Blocking Semantics
- `allowed=False` stops the pipeline immediately.
- Any `BLOCK` diagnostic stops the pipeline immediately.
- Soft diagnostics (`INFO`, `WARN`, `ERROR` without `allowed=False`) accumulate and pipeline continues.

## Diagnostic Propagation
Diagnostics:
- accumulate across executed evaluators
- preserve evaluator provenance
- preserve severity
- are returned in final `EvaluatorResult`

## Invocation Contexts
Defined canonical contexts:
- `registry_entry_resolution`
- `scena_creation`
- `scena_ingestion_materialization`
- `scena_persistence_retrieval`
- `scena_execution_envelope`
- `scena_replay_sealing`

Context-specific evaluator subsets are locked in code by `INVOCATION_CONTEXT_ORDER`.

## Determinism Guarantees
The pipeline is:
- order-deterministic
- input-deterministic
- posture-deterministic
- replay-deterministic

## Acceptance Criteria
X.8.2.B is complete when:
1. evaluator ordering is locked
2. invocation semantics are locked
3. blocking semantics are locked
4. diagnostic propagation is locked
5. invocation contexts are locked
6. determinism guarantees are codified and tested
7. GC acknowledges X.8.2.B as canonical evaluator pipeline contract

## References
- [docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md](x8-2-0-evaluator-framework-tranche-framing-mandate.md)
- [docs/governance/x8-2-a-evaluator-canonical-interface-contract.md](x8-2-a-evaluator-canonical-interface-contract.md)
- [docs/governance/x8-2-d-security-evaluator-canonicalization.md](x8-2-d-security-evaluator-canonicalization.md)
- [docs/governance/x8-2-e-precedence-evaluator-canonicalization.md](x8-2-e-precedence-evaluator-canonicalization.md)
- [chorais/execution/evaluators/pipeline.py](../../chorais/execution/evaluators/pipeline.py)
- [docs/governance/x8-2-f-federation-evaluator-canonicalization.md](x8-2-f-federation-evaluator-canonicalization.md)
- [docs/governance/x8-2-g-compatibility-evaluator-canonicalization.md](x8-2-g-compatibility-evaluator-canonicalization.md)
- [docs/governance/x8-2-h-replay-sealing-evaluator-canonicalization.md](x8-2-h-replay-sealing-evaluator-canonicalization.md)
- [docs/governance/x8-2-i-evaluator-integration-with-runtime-registry-hub.md](x8-2-i-evaluator-integration-with-runtime-registry-hub.md)
- [docs/governance/x8-2-j-evaluator-diagnostic-domain-and-error-model.md](x8-2-j-evaluator-diagnostic-domain-and-error-model.md)
- [docs/governance/x8-2-k-evaluator-test-harness-and-determinism-framework.md](x8-2-k-evaluator-test-harness-and-determinism-framework.md)
- [docs/governance/x8-2-l-evaluator-cross-interaction-contract.md](x8-2-l-evaluator-cross-interaction-contract.md)
- [docs/governance/x8-2-m-evaluator-performance-and-caching-contract.md](x8-2-m-evaluator-performance-and-caching-contract.md)
- [docs/specs/evaluators/X.8.2.tranche-closure.md](../../specs/evaluators/X.8.2.tranche-closure.md)
- [tests/unit/test_evaluator_pipeline_x82b.py](../../tests/unit/test_evaluator_pipeline_x82b.py)
