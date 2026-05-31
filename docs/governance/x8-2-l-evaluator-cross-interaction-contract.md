# X.8.2.L — Evaluator Cross-Interaction Contract

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)
Status: Accepted
Date: 2026-04-16
Depends on: X.8.2.0, X.8.2.A, X.8.2.B, X.8.2.C, X.8.2.D, X.8.2.E, X.8.2.F, X.8.2.G, X.8.2.H, X.8.2.I, X.8.2.J, X.8.2.K

## Objective
Define and enforce canonical evaluator cross-interaction rules so the evaluator pipeline remains deterministic, isolated, and side-effect free across all invocation contexts.

## GC Implementation Requirement
GC must implement cross-interaction enforcement in code by:
- enforcing evaluator isolation in pipeline execution
- rejecting subject, metadata, and context mutation
- allowing subject transformation only from precedence evaluator
- preserving diagnostic accumulation ordering without suppression or rewrite
- recording deterministic cross-interaction validation outputs in RuntimeRegistryHub traces
- preserving non-weakening posture across governance/security/precedence/federation/compatibility/replay-sealing outcomes

Reference implementation:
- [chorais/execution/evaluators/pipeline.py](../../chorais/execution/evaluators/pipeline.py)
- [chorais/execution/hub.py](../../chorais/execution/hub.py)
- [tests/unit/test_evaluator_cross_interaction_x82l.py](../../tests/unit/test_evaluator_cross_interaction_x82l.py)

## Scope
In scope:
- evaluator isolation rules
- cross-evaluator dependency constraints
- metadata flow and immutability rules
- transformed-subject propagation rules
- diagnostic propagation ordering and provenance preservation
- deterministic cross-interaction invariants in pipeline and hub traces

Out of scope:
- evaluator-specific policy logic (X.8.2.C through X.8.2.H)
- invocation ordering definition (X.8.2.B)
- ingestion/persistence/execution substrate semantics (X.8.1.L through X.8.1.N)

## Canonical Rules
### 1. Evaluator Isolation
- Evaluators may consume only subject, metadata, and context.
- Evaluators must not read other evaluators' internal state.
- Evaluators must not mutate shared inputs.

### 2. Dependency Constraint
- No evaluator may depend on outputs from earlier evaluators except precedence transformed subject.
- Only precedence may return `transformed_subject`.

### 3. Metadata Flow
- Metadata is read-only and invariant across evaluator execution.
- Metadata enrichment/removal/rewrite by evaluators is forbidden.
- Metadata fingerprint stability is mandatory for deterministic replay.

### 4. Subject Transformation
- Precedence may transform subject by selecting a deterministic winner.
- Non-precedence transformed subject is a contract violation.
- In-place subject mutation is a contract violation.

### 5. Diagnostic Propagation
- Diagnostics accumulate in evaluator emission order.
- Prior diagnostics must not be modified, suppressed, or reordered.
- Diagnostic provenance and severity are preserved end-to-end.

### 6. Cross-Evaluator Invariants
- Blocking outcomes remain terminal and non-overridable.
- Evaluators are pure and deterministic for identical inputs.
- Cross-interaction validation markers are recorded at hub boundary traces.

## Acceptance Criteria
X.8.2.L is complete when:
1. cross-interaction rules are codified and enforced in runtime pipeline
2. subject/metadata/context mutation is rejected
3. transformed-subject propagation is precedence-only and deterministic
4. diagnostics preserve canonical emission order
5. RuntimeRegistryHub records cross-interaction validation trace fields
6. deterministic focused X.8.2 regression passes without non-weakening regressions
7. GC acknowledges X.8.2.L as canonical cross-interaction contract

## References
- [docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md](x8-2-0-evaluator-framework-tranche-framing-mandate.md)
- [docs/governance/x8-2-a-evaluator-canonical-interface-contract.md](x8-2-a-evaluator-canonical-interface-contract.md)
- [docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md](x8-2-b-evaluator-invocation-pipeline-ordering-contract.md)
- [docs/governance/x8-2-i-evaluator-integration-with-runtime-registry-hub.md](x8-2-i-evaluator-integration-with-runtime-registry-hub.md)
- [docs/governance/x8-2-j-evaluator-diagnostic-domain-and-error-model.md](x8-2-j-evaluator-diagnostic-domain-and-error-model.md)
- [docs/governance/x8-2-k-evaluator-test-harness-and-determinism-framework.md](x8-2-k-evaluator-test-harness-and-determinism-framework.md)
- [chorais/execution/evaluators/pipeline.py](../../chorais/execution/evaluators/pipeline.py)
- [chorais/execution/hub.py](../../chorais/execution/hub.py)
- [tests/unit/test_evaluator_cross_interaction_x82l.py](../../tests/unit/test_evaluator_cross_interaction_x82l.py)
