# X.8.2.C — Governance Evaluator Canonicalization

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)
Status: Accepted
Date: 2026-04-15
Depends on: X.8.2.0, X.8.2.A, X.8.2.B, X.8.1.A through X.8.1.N, ADR-0058

## Objective
Define the canonical Governance Evaluator structure, metadata model, posture model, blocking rules, diagnostics, determinism requirements, and invocation integration points.

Governance evaluator is first in pipeline order and defines the policy boundary for all downstream evaluators.

## Interface
Governance evaluator implements X.8.2.A base evaluator contract with stable identifier:
- `evaluator_name = "governance"`

Reference implementation:
- [chorais/execution/evaluators/governance.py](../../chorais/execution/evaluators/governance.py)

## Scope
In scope:
- governance evaluator structure
- governance metadata/posture model
- governance blocking/diagnostic rules
- determinism guarantees
- integration points across registry/scena flow

Out of scope:
- security/precedence/federation/compatibility/replay evaluator logic
- lifecycle semantics definition (ADR-0058 remains authoritative)
- ingestion/persistence/execution-envelope mechanics (X.8.1.L through X.8.1.N)

## Governance Metadata Inputs
Evaluator consumes metadata from:
- `metadata_extensions.governance_contract`
- lifecycle metadata (`scena_lifecycle_contract` via `metadata.lifecycle_metadata`)
- provenance metadata (`metadata.provenance_metadata`)
- workspace/posture context (`EvaluatorContext`)

Required governance_contract fields:
- `allowed_operations`
- `allowed_registry_categories`
- `allowed_assets`
- `allowed_scena_states`
- `allowed_ingestion_sources`
- `workspace_id`
- `retention_policy`
- `allow_replay`

Malformed metadata is a hard failure with `ERROR` diagnostics.

## Governance Posture Model
Canonical posture labels:
- `open`
- `restricted`
- `locked`
- `audit`
- `production`

Posture gates operation-level permissions through deterministic allow-lists.

## Blocking Rules
Governance evaluator blocks:
- operation disallowed by posture (`X7G10`)
- operation disallowed by governance contract (`X7G11`)
- disallowed registry category (`X7G12`)
- disallowed asset (`X7G13`)
- cross-workspace boundary violations (`X7G20`)
- disallowed lifecycle states (`X7G30`)
- retention-policy archive/purge violations (`X7G40`, `X7G41`)
- disallowed replay (`X7G42`)
- disallowed ingestion source (`X7G50`)
- provenance missing/malformed/mismatched (`X7G60`, `X7G61`, `X7G62`)

## Diagnostic Rules
Diagnostic domain: `X7Gxx`

Severity mapping:
- `BLOCK` for hard policy violations
- `ERROR` for malformed governance metadata
- `WARN` for soft concerns (future expansion)
- `INFO` for pass traceability (`X7G90`)

All governance denials are non-silent and include evaluator provenance.

## Determinism Requirements
Governance evaluator is:
- input-deterministic
- posture-deterministic
- metadata-deterministic
- replay-hash deterministic
- ordering-deterministic (always first in X.8.2.B pipeline)

## Integration Points
Governance evaluator runs at:
- registry entry resolution
- scena creation
- scena ingestion/materialization
- scena persistence/retrieval
- scena execution envelope construction

Pipeline contract source:
- [chorais/execution/evaluators/pipeline.py](../../chorais/execution/evaluators/pipeline.py)

## Test Requirements
Unit tests cover:
- posture enforcement
- workspace boundary checks
- retention checks
- lifecycle state checks
- provenance checks
- deterministic output hashes
- diagnostic codes and severities

Integration tests cover:
- governance first in pipeline
- pipeline stops immediately on governance block

Reference tests:
- [tests/unit/test_governance_evaluator_x82c.py](../../tests/unit/test_governance_evaluator_x82c.py)

## Acceptance Criteria
X.8.2.C is complete when:
1. governance evaluator implementation exists
2. governance metadata model is codified
3. posture model is codified
4. blocking rules are codified
5. diagnostic model is codified (`X7Gxx`)
6. determinism constraints are test-verified
7. integration points are defined and test-covered
8. downstream evaluator tickets reference this contract

## References
- [docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md](x8-2-0-evaluator-framework-tranche-framing-mandate.md)
- [docs/governance/x8-2-a-evaluator-canonical-interface-contract.md](x8-2-a-evaluator-canonical-interface-contract.md)
- [docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md](x8-2-b-evaluator-invocation-pipeline-ordering-contract.md)
- [docs/governance/x8-2-d-security-evaluator-canonicalization.md](x8-2-d-security-evaluator-canonicalization.md)
- [docs/governance/x8-2-e-precedence-evaluator-canonicalization.md](x8-2-e-precedence-evaluator-canonicalization.md)
- [docs/governance/x8-2-f-federation-evaluator-canonicalization.md](x8-2-f-federation-evaluator-canonicalization.md)
- [docs/governance/x8-2-g-compatibility-evaluator-canonicalization.md](x8-2-g-compatibility-evaluator-canonicalization.md)
- [docs/governance/x8-2-h-replay-sealing-evaluator-canonicalization.md](x8-2-h-replay-sealing-evaluator-canonicalization.md)
- [chorais/execution/evaluators/governance.py](../../chorais/execution/evaluators/governance.py)
