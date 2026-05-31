# X.8.2.G — Compatibility Evaluator Canonicalization

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)
Status: Accepted
Date: 2026-04-15
Depends on: X.8.2.0, X.8.2.A, X.8.2.B, X.8.2.C, X.8.2.D, X.8.2.E, X.8.2.F, X.8.1.A through X.8.1.N, ADR-0058

## Objective
Define the canonical Compatibility Evaluator structure, metadata model, compatibility rules,
blocking semantics, deterministic diagnostics, and integration behavior.

Compatibility evaluator is fifth in pipeline order and is the final compatibility gate
before replay sealing.

## GC Implementation Requirement
GC must actively implement this ticket in code by delivering:
- `CompatibilityEvaluator` conforming to X.8.2.A interface
- pipeline integration at stage 5 (after federation, before replay sealing)
- deterministic compatibility validation logic
- canonical diagnostics (`X7CPxx`)
- full unit and integration test coverage
- non-weakening behavior relative to governance/security/precedence/federation stages

Reference implementation:
- [chorais/execution/evaluators/compatibility.py](../../chorais/execution/evaluators/compatibility.py)

## Scope
In scope:
- compatibility evaluator structure
- compatibility metadata model
- capability, step, parameter, metadata, version, federated, and lifecycle compatibility checks
- deterministic diagnostics and blocking semantics

Out of scope:
- governance/security/precedence/federation rule authoring (X.8.2.C through X.8.2.F)
- replay sealing logic (X.8.2.H)
- lifecycle semantic definition (ADR-0058 remains authoritative)
- distributed routing mechanics

## Compatibility Metadata Inputs
Evaluator consumes metadata from:
- `metadata_extensions.compatibility_contract`
- `metadata.capability_contracts`
- lifecycle metadata (`metadata.lifecycle_metadata`)
- scena/provider/persona/pipe/federated metadata on subject
- execution-context metadata on subject

Required compatibility_contract fields:
- `required_capabilities`
- `provided_capabilities`
- `scena_step_compatibility_rules`
- `persona_provider_compatibility_rules`
- `pipe_provider_compatibility_rules`
- `persona_pipe_compatibility_rules`
- `scena_parameter_compatibility_rules`
- `federated_compatibility_rules`
- `version_compatibility_rules`
- `deprecation_rules`
- `environment_compatibility_rules`

## Compatibility Rules
Evaluator enforces:
1. capability compatibility (presence, version, deprecation)
2. scena-step compatibility (provider/persona/pipe/context feasibility)
3. parameter compatibility (required/disallowed/type constraints)
4. metadata compatibility and contradiction checks
5. version compatibility and deprecation constraints
6. federated compatibility constraints
7. lifecycle compatibility constraints for execution

## Blocking Rules
Compatibility evaluator blocks on:
- missing required capabilities (`X7CP10`)
- incompatible capability versions (`X7CP11`)
- deprecated capabilities when disallowed (`X7CP12`)
- step compatibility failures (`X7CP22` to `X7CP27`)
- parameter compatibility failures (`X7CP30` to `X7CP32`)
- metadata contradiction failures (`X7CP40`, `X7CP43`)
- version/federated/lifecycle incompatibilities (`X7CP50` to `X7CP66`)
- malformed compatibility metadata (`X7CP01` to `X7CP05`, `X7CP20`, `X7CP21`, `X7CP41`, `X7CP42`)

## Diagnostic Rules
Diagnostic domain: `X7CPxx`

Severity mapping:
- `BLOCK` for hard compatibility violations
- `ERROR` for malformed compatibility metadata
- `WARN` for soft deprecation concerns under explicit allow rules (`X7CP70`)
- `INFO` for successful deterministic compatibility confirmation (`X7CP90`)

## Determinism Requirements
Compatibility evaluator is:
- input-deterministic
- metadata-deterministic
- capability/version-deterministic
- federation-deterministic
- replay-hash deterministic
- pipeline-deterministic (always fifth in X.8.2.B order)

## Integration Points
Compatibility evaluator runs at:
- registry entry resolution
- scena ingestion/materialization
- scena persistence/retrieval
- scena execution envelope construction
- replay sealing pre-check path

Pipeline contract source:
- [chorais/execution/evaluators/pipeline.py](../../chorais/execution/evaluators/pipeline.py)

## Test Requirements
Unit tests cover:
- capability compatibility
- scena step compatibility
- parameter compatibility
- metadata compatibility
- version compatibility
- federated compatibility
- lifecycle compatibility
- deterministic result hashing
- diagnostic and blocking correctness

Integration tests cover:
- compatibility executes fifth in pipeline
- stop-on-block semantics prior to replay sealing
- non-weakening relative to governance/security/precedence/federation

Reference tests:
- [tests/unit/test_compatibility_evaluator_x82g.py](../../tests/unit/test_compatibility_evaluator_x82g.py)

## Acceptance Criteria
X.8.2.G is complete when:
1. compatibility evaluator implementation exists
2. compatibility metadata model is codified
3. compatibility rules are codified
4. blocking rules are codified
5. diagnostic model is codified (`X7CPxx`)
6. determinism constraints are test-verified
7. fifth-order pipeline behavior is test-covered
8. downstream evaluator tickets reference this contract

## References
- [docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md](x8-2-0-evaluator-framework-tranche-framing-mandate.md)
- [docs/governance/x8-2-a-evaluator-canonical-interface-contract.md](x8-2-a-evaluator-canonical-interface-contract.md)
- [docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md](x8-2-b-evaluator-invocation-pipeline-ordering-contract.md)
- [docs/governance/x8-2-c-governance-evaluator-canonicalization.md](x8-2-c-governance-evaluator-canonicalization.md)
- [docs/governance/x8-2-d-security-evaluator-canonicalization.md](x8-2-d-security-evaluator-canonicalization.md)
- [docs/governance/x8-2-e-precedence-evaluator-canonicalization.md](x8-2-e-precedence-evaluator-canonicalization.md)
- [docs/governance/x8-2-f-federation-evaluator-canonicalization.md](x8-2-f-federation-evaluator-canonicalization.md)
- [docs/governance/x8-2-h-replay-sealing-evaluator-canonicalization.md](x8-2-h-replay-sealing-evaluator-canonicalization.md)
- [chorais/execution/evaluators/compatibility.py](../../chorais/execution/evaluators/compatibility.py)
- [tests/unit/test_compatibility_evaluator_x82g.py](../../tests/unit/test_compatibility_evaluator_x82g.py)
