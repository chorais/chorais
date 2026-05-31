# X.8.2.D — Security Evaluator Canonicalization

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)
Status: Accepted
Date: 2026-04-15
Depends on: X.8.2.0, X.8.2.A, X.8.2.B, X.8.2.C, X.8.1.A through X.8.1.N, ADR-0058

## Objective
Define the canonical Security Evaluator structure, trust model, immutability checks,
workspace isolation rules, remote execution safety checks, provenance trust checks,
unsafe-state rules, and deterministic diagnostics.

Security evaluator is second in pipeline order and executes after governance to enforce
runtime safety constraints on subjects that are already governance-eligible.

## Interface
Security evaluator implements X.8.2.A base evaluator contract with stable identifier:
- `evaluator_name = "security"`

Reference implementation:
- [chorais/execution/evaluators/security.py](../../chorais/execution/evaluators/security.py)

## Scope
In scope:
- security evaluator structure
- trust boundary model and posture trust floors
- immutability enforcement
- workspace/cross-workspace boundary enforcement
- remote execution constraints
- provenance trust/source validation
- unsafe lifecycle-state blocking
- deterministic diagnostics and hash stability

Out of scope:
- governance policy decisions (X.8.2.C)
- precedence/federation/compatibility/replay evaluator logic (X.8.2.E through X.8.2.H)
- lifecycle semantics definition (ADR-0058 remains authoritative)

## Security Metadata Inputs
Evaluator consumes metadata from:
- `metadata_extensions.security_contract`
- lifecycle metadata (`metadata.lifecycle_metadata`)
- provenance metadata (`metadata.provenance_metadata`)
- posture/workspace context (`EvaluatorContext`)

Required security_contract fields:
- `trust_level`
- `asset_trust_levels`
- `workspace_id`
- `provenance_trust_minimum`
- `immutable_subject`
- `allow_promotion`
- `allow_retrieval`
- `allow_replay`
- `allow_cross_workspace`
- `allow_remote_execution`
- `allowed_postures`

Malformed security metadata is a hard failure with `ERROR` diagnostics.

## Security Posture Model
Canonical posture labels:
- `open`
- `restricted`
- `hardened`
- `isolated`
- `audit`
- `production`

Each posture has deterministic operation allow-lists and minimum trust thresholds.

## Blocking Rules
Security evaluator blocks:
- malformed or missing security contract (`X7S01` to `X7S05`)
- operation disallowed by posture (`X7S10`)
- subject/asset trust below posture minimum (`X7S11`, `X7S12`)
- subject mutation/hash mismatch (`X7S20`, `X7S21`)
- cross-workspace violations (`X7S30`, `X7S31`)
- remote execution violations (`X7S40`, `X7S41`, `X7S42`)
- missing/malformed/low-trust provenance (`X7S50` to `X7S53`)
- unsafe lifecycle-state access/execution/promotion paths (`X7S60` to `X7S66`)

## Diagnostic Rules
Diagnostic domain: `X7Sxx`

Severity mapping:
- `BLOCK` for hard security violations
- `ERROR` for malformed security metadata
- `INFO` for pass traceability (`X7S90`)

All security denials are non-silent and include evaluator provenance.

## Determinism Requirements
Security evaluator is:
- input-deterministic
- posture-deterministic
- metadata-deterministic
- replay-hash deterministic
- ordering-deterministic (always second in X.8.2.B pipeline)

## Integration Points
Security evaluator runs at:
- registry entry resolution
- scena creation
- scena ingestion/materialization
- scena persistence/retrieval
- scena execution envelope construction
- replay sealing pre-check path

Pipeline contract source:
- [chorais/execution/evaluators/pipeline.py](../../chorais/execution/evaluators/pipeline.py)

## Test Requirements
Unit tests cover:
- metadata shape validation
- posture operation gate and posture allow-list gate
- trust boundary checks (subject and asset)
- immutability checks
- workspace isolation checks
- remote execution checks
- provenance checks
- unsafe lifecycle-state checks
- deterministic output hashes
- security-second pipeline integration and stop-on-block semantics

Reference tests:
- [tests/unit/test_security_evaluator_x82d.py](../../tests/unit/test_security_evaluator_x82d.py)

## Acceptance Criteria
X.8.2.D is complete when:
1. security evaluator implementation exists
2. security metadata model is codified
3. trust and posture model is codified
4. blocking rules are codified
5. diagnostic model is codified (`X7Sxx`)
6. determinism constraints are test-verified
7. second-in-order pipeline behavior is test-covered
8. downstream evaluator tickets reference this contract

## References
- [docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md](x8-2-0-evaluator-framework-tranche-framing-mandate.md)
- [docs/governance/x8-2-a-evaluator-canonical-interface-contract.md](x8-2-a-evaluator-canonical-interface-contract.md)
- [docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md](x8-2-b-evaluator-invocation-pipeline-ordering-contract.md)
- [docs/governance/x8-2-c-governance-evaluator-canonicalization.md](x8-2-c-governance-evaluator-canonicalization.md)
- [docs/governance/x8-2-e-precedence-evaluator-canonicalization.md](x8-2-e-precedence-evaluator-canonicalization.md)
- [docs/governance/x8-2-f-federation-evaluator-canonicalization.md](x8-2-f-federation-evaluator-canonicalization.md)
- [docs/governance/x8-2-g-compatibility-evaluator-canonicalization.md](x8-2-g-compatibility-evaluator-canonicalization.md)
- [docs/governance/x8-2-h-replay-sealing-evaluator-canonicalization.md](x8-2-h-replay-sealing-evaluator-canonicalization.md)
- [chorais/execution/evaluators/security.py](../../chorais/execution/evaluators/security.py)
- [tests/unit/test_security_evaluator_x82d.py](../../tests/unit/test_security_evaluator_x82d.py)
