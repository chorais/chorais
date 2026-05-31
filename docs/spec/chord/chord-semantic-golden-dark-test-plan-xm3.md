# Durable Extraction

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Extracted from archive/fugue_docs/specs/chord/chord-semantic-golden-dark-test-plan-xm3.md.

# Chord Semantic Golden/Dark Test Plan
Version: X.M.3
Status: Active Baseline

## Objective
Define deterministic semantic-validation coverage for the full Chord lowering pipeline.

## Golden (Positive) Semantic Matrix
1. AST -> IR correctness
- declaration collation by name@version
- scena stage graph normalization
- invocation/transition ordering

2. IR -> Effective IR correctness
- chorus/scena effective projection
- governance envelope merge success paths
- profile/posture default/resolution success paths
- artifact filtering success paths

3. Effective IR -> ScenaAST correctness
- deterministic stage projection
- deterministic invocation/transition projection
- governance stage metadata projection

4. Scena validation/expansion/canonicalisation correctness
- validation pass-order stability
- expansion deterministic ordering
- canonical ordering policy and hash stability

5. Runtime lowering correctness
- runtime context deterministic projection
- executable plan deterministic projection
- runtime result deterministic projection

6. Governance/metadata correctness
- governance metadata extraction and canonical payload integrity
- metadata propagation across all lowering boundaries

## Dark (Negative) Semantic Matrix
1. IR-level failures
- duplicate/unknown stage references
- invalid invocation/transition shapes

2. Effective IR failures
- unknown profile/posture refs
- posture requires/forbids/compatibility violations
- unsupported governance block names/shapes
- artifact allow/deny conflicts and missing required assets

3. Scena conversion failures
- duplicate stage names in effective IR
- transition target missing during effective->ast conversion

4. Runtime lowering failures
- invalid entry stage hint
- missing declared provider/memory scope references
- deprecated governance metadata field usage

## Baseline Suites
- tests/unit/test_scena_end_to_end_parser_ir.py
- tests/unit/test_scena_end_to_end_effective_ir.py
- tests/unit/test_effective_ir_to_scena_ast_x5410a1.py
- tests/unit/test_effective_ir_governance_merge_x573.py
- tests/unit/test_chord_to_scena_x5410a.py
- tests/unit/test_runtime_context_builder_x5410b.py
- tests/test_golden_ingestion.py
- tests/test_golden_runtime.py

## Execution Guidance
- Iterative: run targeted semantic slices when editing docs/contracts.
- Tranche close: run full baseline suite list above.


---
Archival remainder: archive/fugue_docs/specs/chord/chord-semantic-golden-dark-test-plan-xm3.md
