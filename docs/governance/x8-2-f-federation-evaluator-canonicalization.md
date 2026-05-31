# X.8.2.F — Federation Evaluator Canonicalization

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)
Status: Accepted
Date: 2026-04-15
Depends on: X.8.2.0, X.8.2.A, X.8.2.B, X.8.2.C, X.8.2.D, X.8.2.E, X.8.1.A through X.8.1.N, ADR-0058

## Objective
Define the canonical Federation Evaluator structure, metadata model, locality boundaries,
federated trust/workspace/precedence boundaries, federated ingestion/materialization/replay rules,
and deterministic diagnostics.

Federation evaluator is fourth in pipeline order and defines execution locality boundaries
without implementing distributed routing mechanics.

## Interface
Federation evaluator implements X.8.2.A base evaluator contract with stable identifier:
- `evaluator_name = "federation"`

Reference implementation:
- [chorais/execution/evaluators/federation.py](../../chorais/execution/evaluators/federation.py)

## Scope
In scope:
- federation evaluator structure
- federation metadata model
- local-vs-remote execution boundary enforcement
- federated trust/provenance boundary enforcement
- federated workspace boundary enforcement
- federated precedence boundary checks
- federated ingestion/materialization/promotion/retrieval checks
- federated replay checks
- deterministic diagnostics

Out of scope:
- governance/security/precedence policy authoring (X.8.2.C through X.8.2.E)
- compatibility and replay sealing logic (X.8.2.G and X.8.2.H)
- distributed execution routing implementation
- lifecycle semantic definition (ADR-0058 remains authoritative)

## Federation Metadata Inputs
Evaluator consumes metadata from:
- `metadata_extensions.federation_contract`
- provenance metadata (`metadata.provenance_metadata`)
- workspace metadata (`metadata.workspace_metadata`)
- selected subject metadata produced by precedence stage

Required federation_contract fields:
- `allowed_execution_locations`
- `federated_trust_level`
- `federated_precedence_rules`
- `federated_workspace_boundaries`
- `federated_ingestion_permissions`
- `federated_materialization_permissions`
- `federated_replay_permissions`
- `federated_provenance_chain`
- `federated_routing_hints`

## Federation Boundary Rules
Federation evaluator enforces:
1. execution locality constraints (local/remote required/forbidden states)
2. federated trust boundaries (remote node trust + provenance trust minimums)
3. federated workspace boundaries (subject, asset, and replay cross-workspace restrictions)
4. federated precedence boundaries (remote outrank constraints and ambiguity blocks)
5. federated ingestion/materialization/promotion/retrieval permissions
6. federated replay permissions and posture constraints

## Blocking Rules
Federation evaluator blocks on:
- missing/malformed federation metadata (`X7F01` to `X7F05`)
- locality violations (`X7F10` to `X7F13`)
- trust/provenance violations (`X7F20` to `X7F22`)
- workspace boundary violations (`X7F30` to `X7F32`)
- federated precedence violations (`X7F40`, `X7F41`)
- ingestion/materialization/promotion/retrieval violations (`X7F50` to `X7F53`)
- replay boundary violations (`X7F60` to `X7F63`)

## Diagnostic Rules
Diagnostic domain: `X7Fxx`

Severity mapping:
- `BLOCK` for hard federated boundary violations
- `ERROR` for malformed federation metadata
- `INFO` for routing-hint and pass traceability (`X7F80`, `X7F90`)

## Determinism Requirements
Federation evaluator is:
- input-deterministic
- metadata-deterministic
- locality-deterministic
- trust-deterministic
- precedence-boundary deterministic
- replay-hash deterministic
- pipeline-deterministic (always fourth in X.8.2.B order)

## Integration Points
Federation evaluator runs at:
- registry entry resolution
- scena ingestion/materialization
- scena persistence/retrieval
- scena execution envelope construction
- replay sealing pre-check paths

Pipeline contract source:
- [chorais/execution/evaluators/pipeline.py](../../chorais/execution/evaluators/pipeline.py)

## Test Requirements
Unit tests cover:
- locality enforcement
- trust/provenance enforcement
- workspace boundary enforcement
- federated precedence enforcement
- ingestion/materialization/retrieval/promotion enforcement
- replay enforcement
- deterministic hash stability
- diagnostic correctness

Integration tests cover:
- federation executes fourth in pipeline
- pipeline halts on federation block
- governance/security/precedence behavior is not weakened

Reference tests:
- [tests/unit/test_federation_evaluator_x82f.py](../../tests/unit/test_federation_evaluator_x82f.py)

## Acceptance Criteria
X.8.2.F is complete when:
1. federation evaluator implementation exists
2. federation metadata model is codified
3. federation boundary rules are codified
4. federation blocking rules are codified
5. diagnostic model is codified (`X7Fxx`)
6. determinism constraints are test-verified
7. fourth-order pipeline behavior is test-covered
8. downstream evaluator tickets reference this contract

## References
- [docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md](x8-2-0-evaluator-framework-tranche-framing-mandate.md)
- [docs/governance/x8-2-a-evaluator-canonical-interface-contract.md](x8-2-a-evaluator-canonical-interface-contract.md)
- [docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md](x8-2-b-evaluator-invocation-pipeline-ordering-contract.md)
- [docs/governance/x8-2-c-governance-evaluator-canonicalization.md](x8-2-c-governance-evaluator-canonicalization.md)
- [docs/governance/x8-2-d-security-evaluator-canonicalization.md](x8-2-d-security-evaluator-canonicalization.md)
- [docs/governance/x8-2-e-precedence-evaluator-canonicalization.md](x8-2-e-precedence-evaluator-canonicalization.md)
- [docs/governance/x8-2-g-compatibility-evaluator-canonicalization.md](x8-2-g-compatibility-evaluator-canonicalization.md)
- [docs/governance/x8-2-h-replay-sealing-evaluator-canonicalization.md](x8-2-h-replay-sealing-evaluator-canonicalization.md)
- [chorais/execution/evaluators/federation.py](../../chorais/execution/evaluators/federation.py)
- [tests/unit/test_federation_evaluator_x82f.py](../../tests/unit/test_federation_evaluator_x82f.py)
