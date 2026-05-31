# X.8.2.K — Evaluator Test Harness & Determinism Framework

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)
Status: Accepted
Date: 2026-04-15
Depends on: X.8.2.0, X.8.2.A, X.8.2.B, X.8.2.C, X.8.2.D, X.8.2.E, X.8.2.F, X.8.2.G, X.8.2.H, X.8.2.I, X.8.2.J, X.8.1.K, X.8.1.L, X.8.1.M, X.8.1.N, ADR-0058

## Objective
Define and implement the canonical evaluator test harness and determinism framework to prove deterministic, immutable, and replay-stable behavior across evaluator and pipeline surfaces.

## GC Implementation Requirement
GC must implement this ticket at code level by delivering:
- unified evaluator harness utilities reusable across evaluator suites
- deterministic input/context generation helpers
- mutation guards for subject/metadata/context
- deterministic hash and diagnostic stability validators
- deterministic pipeline replay checks
- replay determinism checks across scena ingestion/persistence/retrieval/execution
- federated determinism checks
- harness self-tests

Reference implementation:
- [chorais/execution/evaluators/test_harness.py](../../chorais/execution/evaluators/test_harness.py)
- [tests/unit/test_evaluator_harness_determinism_x82k.py](../../tests/unit/test_evaluator_harness_determinism_x82k.py)

## Scope
In scope:
- evaluator harness architecture and reusable runner
- deterministic replay checks for evaluator and pipeline
- mutation detection
- hash/provenance/diagnostic stability checks
- federated determinism coverage

Out of scope:
- evaluator policy rule authoring
- runtime integration mechanics already specified in X.8.2.I
- scena lifecycle semantic definition

## Harness Architecture
Canonical harness module provides:
- `HarnessInput`
- `HarnessReport`
- `DeterministicInputFactory`
- `MutationGuard`
- `HashStabilityValidator`
- `DiagnosticStabilityValidator`
- `run_determinism_harness(...)`
- `run_pipeline_replay(...)`

Behavior contract:
- repeated runs with identical inputs produce identical result hashes
- repeated runs preserve diagnostic signatures and ordering
- evaluator inputs remain unchanged after invocation

## Determinism Framework Requirements
The framework enforces:
- input determinism
- metadata determinism
- pipeline ordering determinism
- diagnostic determinism
- provenance determinism
- replay hash determinism for scena/registry/envelope surfaces

## Required Test Suites
Implemented and validated:
1. Evaluator harness determinism suite
2. Pipeline replay determinism suite
3. Scena replay determinism suite (ingest/persist/retrieve/execute)
4. Mutation detection suite
5. Federated determinism suite

Reference tests:
- [tests/unit/test_evaluator_harness_determinism_x82k.py](../../tests/unit/test_evaluator_harness_determinism_x82k.py)

## Acceptance Criteria
X.8.2.K is complete when:
1. canonical harness module is implemented
2. deterministic replay utilities are implemented
3. mutation guard utilities are implemented
4. hash/provenance/diagnostic stability validators are implemented
5. evaluator and pipeline determinism suites pass
6. scena replay determinism suite passes
7. federated determinism suite passes
8. no X.8.2 non-weakening regressions are introduced

## References
- [docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md](x8-2-0-evaluator-framework-tranche-framing-mandate.md)
- [docs/governance/x8-2-a-evaluator-canonical-interface-contract.md](x8-2-a-evaluator-canonical-interface-contract.md)
- [docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md](x8-2-b-evaluator-invocation-pipeline-ordering-contract.md)
- [docs/governance/x8-2-i-evaluator-integration-with-runtime-registry-hub.md](x8-2-i-evaluator-integration-with-runtime-registry-hub.md)
- [docs/governance/x8-2-j-evaluator-diagnostic-domain-and-error-model.md](x8-2-j-evaluator-diagnostic-domain-and-error-model.md)
- [chorais/execution/evaluators/test_harness.py](../../chorais/execution/evaluators/test_harness.py)
- [tests/unit/test_evaluator_harness_determinism_x82k.py](../../tests/unit/test_evaluator_harness_determinism_x82k.py)
