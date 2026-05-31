# X.8.2.H — Replay Sealing Evaluator Canonicalization

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)
Status: Accepted
Date: 2026-04-15
Depends on: X.8.2.0, X.8.2.A, X.8.2.B, X.8.2.C, X.8.2.D, X.8.2.E, X.8.2.F, X.8.2.G, X.8.1.A through X.8.1.N, ADR-0058

## Objective
Define the canonical Replay Sealing Evaluator structure, sealing metadata model,
canonical hash verification rules, tamper/divergence detection rules, deterministic diagnostics,
and final-stage pipeline behavior.

Replay sealing evaluator is sixth and final in pipeline order and acts as the determinism anchor.

## GC Implementation Requirement
GC must actively implement this ticket in code by delivering:
- `ReplaySealingEvaluator` conforming to X.8.2.A interface
- pipeline integration at stage 6 (final stage)
- deterministic canonical hash verification across scena/registry/envelope surfaces
- replay divergence and tamper detection logic
- federated sealing validation
- canonical diagnostics (`X7Rxx`)
- full unit and integration test coverage
- non-weakening behavior relative to stages C through G

Reference implementation:
- [chorais/execution/evaluators/replay_sealing.py](../../chorais/execution/evaluators/replay_sealing.py)

## Scope
In scope:
- replay sealing evaluator structure
- sealing metadata model
- scena/registry/envelope hash verification
- replay divergence detection
- tamper/mutation detection
- federated sealing validation
- deterministic diagnostics and blocking semantics

Out of scope:
- governance/security/precedence/federation/compatibility rule authoring
- lifecycle semantic definition (ADR-0058 remains authoritative)
- distributed routing mechanics
- substrate execution mechanics from X.8.1.L through X.8.1.N

## Sealing Metadata Inputs
Evaluator consumes metadata from:
- `metadata_extensions.replay_sealing_contract`
- provenance metadata (`metadata.provenance_metadata`)
- subject payload surfaces representing scena/registry/envelope artifacts

Required replay_sealing_contract fields:
- `scena_canonical_hash`
- `registry_canonical_hash`
- `execution_envelope_hash`
- `sealing_timestamp`
- `sealing_posture`
- `sealing_provenance`
- `sealing_version`
- `federated_sealing_metadata`

## Sealing Rules
Evaluator enforces:
1. scena canonical hash integrity and cross-artifact consistency
2. registry canonical hash integrity and cross-artifact consistency
3. execution envelope hash integrity and cross-artifact consistency
4. replay divergence detection
5. tamper/mutation detection across scena/metadata/capability/provenance/registry/federated/envelope surfaces
6. federated sealing hash/provenance consistency for federated subjects
7. sealing version/posture/provenance consistency checks

## Blocking Rules
Replay sealing evaluator blocks on:
- missing/malformed sealing metadata (`X7R01` to `X7R04`)
- scena hash violations (`X7R10`, `X7R11`)
- registry hash violations (`X7R20`, `X7R21`)
- envelope hash violations (`X7R30`, `X7R31`)
- replay divergence (`X7R40`, `X7R41`)
- tamper indicators (`X7R50`)
- federated sealing mismatches (`X7R60` to `X7R63`)
- sealing version/posture/provenance mismatches (`X7R70` to `X7R72`)

## Diagnostic Rules
Diagnostic domain: `X7Rxx`

Severity mapping:
- `BLOCK` for hard sealing violations
- `ERROR` for malformed sealing metadata
- `WARN` for soft sealing concerns (`X7R80`)
- `INFO` for successful sealing confirmation (`X7R90`)

## Determinism Requirements
Replay sealing evaluator is:
- input-deterministic
- metadata-deterministic
- hash-deterministic
- federation-deterministic
- pipeline-deterministic (always final stage)

## Integration Points
Replay sealing evaluator runs at:
- scena ingestion/materialization validation paths
- scena persistence/retrieval validation paths
- scena execution envelope construction validation path
- replay validation path

Pipeline contract source:
- [chorais/execution/evaluators/pipeline.py](../../chorais/execution/evaluators/pipeline.py)

## Test Requirements
Unit tests cover:
- scena hash verification
- registry hash verification
- envelope hash verification
- replay divergence detection
- tamper detection
- federated sealing checks
- deterministic hash behavior
- diagnostic correctness

Integration tests cover:
- replay sealing executes last in pipeline
- stop-on-block behavior at final stage
- non-weakening relative to governance/security/precedence/federation/compatibility

Reference tests:
- [tests/unit/test_replay_sealing_evaluator_x82h.py](../../tests/unit/test_replay_sealing_evaluator_x82h.py)

## Acceptance Criteria
X.8.2.H is complete when:
1. replay sealing evaluator implementation exists
2. sealing metadata model is codified
3. sealing rules are codified
4. blocking rules are codified
5. diagnostic model is codified (`X7Rxx`)
6. determinism constraints are test-verified
7. final-stage pipeline behavior is test-covered
8. evaluator-framework docs reference this contract

## References
- [docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md](x8-2-0-evaluator-framework-tranche-framing-mandate.md)
- [docs/governance/x8-2-a-evaluator-canonical-interface-contract.md](x8-2-a-evaluator-canonical-interface-contract.md)
- [docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md](x8-2-b-evaluator-invocation-pipeline-ordering-contract.md)
- [docs/governance/x8-2-c-governance-evaluator-canonicalization.md](x8-2-c-governance-evaluator-canonicalization.md)
- [docs/governance/x8-2-d-security-evaluator-canonicalization.md](x8-2-d-security-evaluator-canonicalization.md)
- [docs/governance/x8-2-e-precedence-evaluator-canonicalization.md](x8-2-e-precedence-evaluator-canonicalization.md)
- [docs/governance/x8-2-f-federation-evaluator-canonicalization.md](x8-2-f-federation-evaluator-canonicalization.md)
- [docs/governance/x8-2-g-compatibility-evaluator-canonicalization.md](x8-2-g-compatibility-evaluator-canonicalization.md)
- [chorais/execution/evaluators/replay_sealing.py](../../chorais/execution/evaluators/replay_sealing.py)
- [tests/unit/test_replay_sealing_evaluator_x82h.py](../../tests/unit/test_replay_sealing_evaluator_x82h.py)
