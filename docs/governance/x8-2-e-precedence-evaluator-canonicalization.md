# X.8.2.E — Precedence Evaluator Canonicalization

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)
Status: Accepted
Date: 2026-04-15
Depends on: X.8.2.0, X.8.2.A, X.8.2.B, X.8.2.C, X.8.2.D, X.8.1.A through X.8.1.N, ADR-0058

## Objective
Define the canonical Precedence Evaluator structure, metadata model, ordering rules,
conflict-resolution rules, deterministic tie-breaking rules, transformed-subject behavior,
and diagnostics.

Precedence evaluator is third in pipeline order and is the only evaluator allowed to return
`transformed_subject` under X.8.2.B.

## Interface
Precedence evaluator implements X.8.2.A base evaluator contract with stable identifier:
- `evaluator_name = "precedence"`

Reference implementation:
- [chorais/execution/evaluators/precedence.py](../../chorais/execution/evaluators/precedence.py)

## Scope
In scope:
- precedence evaluator structure
- precedence metadata model
- strict ordering and deterministic tie-breaking
- single-winner conflict resolution
- transformed subject emission
- diagnostics and determinism guarantees

Out of scope:
- governance rules (X.8.2.C)
- security rules (X.8.2.D)
- federation policy authoring (X.8.2.F)
- compatibility logic (X.8.2.G)
- replay sealing logic (X.8.2.H)
- lifecycle semantic definition (ADR-0058 remains authoritative)

## Precedence Metadata Inputs
Evaluator consumes metadata from:
- `metadata_extensions.precedence_contract`
- provenance metadata (`metadata.provenance_metadata`)
- workspace context (`EvaluatorContext.workspace_id`)
- federated context and federated precedence configuration

Required precedence_contract fields:
- `source_type_priority`
- `rank_bounds`
- `federated_precedence_rules`
- `conflict_resolution_strategy`

Each candidate subject entry must include:
- `precedence_rank`
- `source_type`
- `workspace_id`
- `provenance_chain`
- `version`
- `federation_rank`

## Ordering Rules
Entries are sorted in strict sequence by:
1. precedence rank (lower rank is higher priority)
2. source type priority (workspace > stdlib > plugin > remote by default)
3. workspace match priority (matching workspace first)
4. provenance trust level
5. version/revision priority (highest version first)
6. federated precedence rank

Deterministic tie-breaking order:
1. entry name (lexicographic)
2. provenance ID (lexicographic)
3. run ID (lexicographic)

## Conflict Resolution Rules
Precedence evaluator blocks on:
- missing/malformed precedence metadata (`X7P01` to `X7P09`)
- malformed candidate precedence data (`X7P10` to `X7P17`)
- rank-range violations (`X7P12`)
- irreducible ambiguity after deterministic tie-break (`X7P20`)
- cross-workspace precedence violations (`X7P30`)
- federated local-vs-remote precedence violations (`X7P40`)

Note: ties on primary ordering dimensions are resolved deterministically first; evaluator
blocks only when a single winner still cannot be derived after deterministic tie-breaking.

## Diagnostic Rules
Diagnostic domain: `X7Pxx`

Severity mapping:
- `BLOCK` for invalid/ambiguous precedence states and policy violations
- `ERROR` for malformed precedence metadata
- `INFO` for tie-break and deterministic-selection traceability (`X7P80`, `X7P90`)

## Determinism Requirements
Precedence evaluator is:
- input-deterministic
- metadata-deterministic
- ordering-deterministic
- tie-break-deterministic
- replay-hash deterministic
- pipeline-deterministic (always third in X.8.2.B order)

## Integration Points
Precedence evaluator runs at:
- registry entry resolution
- scena ingestion/materialization
- scena execution envelope construction
- replay sealing pre-resolution paths

Pipeline contract source:
- [chorais/execution/evaluators/pipeline.py](../../chorais/execution/evaluators/pipeline.py)

## Test Requirements
Unit tests cover:
- ordering correctness across all precedence dimensions
- deterministic tie-breaking
- malformed metadata and malformed candidate blocking
- transformed subject correctness
- diagnostic correctness
- deterministic output hash stability

Integration tests cover:
- precedence executes third in pipeline
- downstream evaluators receive transformed subject
- governance/security are not weakened by precedence behavior

Reference tests:
- [tests/unit/test_precedence_evaluator_x82e.py](../../tests/unit/test_precedence_evaluator_x82e.py)

## Acceptance Criteria
X.8.2.E is complete when:
1. precedence evaluator implementation exists
2. metadata model is codified
3. ordering and tie-breaking rules are codified
4. conflict-resolution rules are codified
5. diagnostic model is codified (`X7Pxx`)
6. transformed-subject behavior is codified and test-verified
7. determinism constraints are test-verified
8. pipeline third-order behavior is test-covered

## References
- [docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md](x8-2-0-evaluator-framework-tranche-framing-mandate.md)
- [docs/governance/x8-2-a-evaluator-canonical-interface-contract.md](x8-2-a-evaluator-canonical-interface-contract.md)
- [docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md](x8-2-b-evaluator-invocation-pipeline-ordering-contract.md)
- [docs/governance/x8-2-c-governance-evaluator-canonicalization.md](x8-2-c-governance-evaluator-canonicalization.md)
- [docs/governance/x8-2-d-security-evaluator-canonicalization.md](x8-2-d-security-evaluator-canonicalization.md)
- [docs/governance/x8-2-f-federation-evaluator-canonicalization.md](x8-2-f-federation-evaluator-canonicalization.md)
- [docs/governance/x8-2-g-compatibility-evaluator-canonicalization.md](x8-2-g-compatibility-evaluator-canonicalization.md)
- [docs/governance/x8-2-h-replay-sealing-evaluator-canonicalization.md](x8-2-h-replay-sealing-evaluator-canonicalization.md)
- [chorais/execution/evaluators/precedence.py](../../chorais/execution/evaluators/precedence.py)
- [tests/unit/test_precedence_evaluator_x82e.py](../../tests/unit/test_precedence_evaluator_x82e.py)
