# 2026-05-31 - C.compiler.contract-alignment Parser/AST Regeneration + Lowering + Projection Session Log

## Intake

Tranche: C.compiler.contract-alignment - Parser/AST Regeneration + Scena -> IR v2 Lowering + IR v2 -> EffectiveIR v2 Projection
Lane: C - Semantic Compiler and Language Definition
Type: Macro-Tranche (Implementation)
Authority stack:
- Release v1.0 Governance Charter
- Release v1.0 Lane C Persona Definition
- Release v1.0 Architecture Diagram
- Release v1.0 SIDAS-C
- Release v1.0 Tranche Overview
- spec/chord.ebnf
- docs/design/language/release-v1.0-c.language.contract-definition.md

## Objectives

1. Regenerate parser from authoritative EBNF.
2. Regenerate AST model from authoritative EBNF.
3. Implement contract-aligned scena -> IR v2 lowering.
4. Implement contract-aligned IR v2 -> EffectiveIR v2 projection.
5. Align with existing implementation where correct; correct divergence where needed.
6. Publish C.compiler.contract-alignment contract and audit/overview/session artifacts.

## Implementation Work Completed

### Parser and AST regeneration

- Executed parser rebuild workflow:
  - scripts/rebuild_chord_parser.sh
- Regenerated parser artifacts in:
  - chord/parser/generated/
- Added deterministic AST regeneration tooling:
  - scripts/generate_ast_model_from_spec.py
- Generated AST artifacts:
  - chord/parser/generated/ast_model_v2.json
  - chord/parser/generated/ast_model_v2.py

### Lowering (scena -> IR v2)

Updated chord/pipeline_v2/lowering.py to:
- propagate scena operational blocks into IR metadata.extra.scena_surfaces
  - resources/providers/memory/safety/ingress/allow/deny/registry/run/uses/profile_refs/identity/governance/compatibility
- derive persona/capability metadata deterministically from declared surfaces when absent
- preserve deterministic canonical metadata map ordering

### Projection (IR v2 -> EffectiveIR v2)

Updated chord/pipeline_v2/projection.py to enforce:
- persona_id completeness
- capability_id/provider_candidates completeness for invocation-bearing graphs
- determinism profile/order profile completeness
- distributed lineage key completeness
- unique stage-id constraints
- canonical deterministic error envelopes for all new enforcement surfaces

### Error-family alignment

Updated chord/pipeline_v2/errors.py to register canonical families for new projection enforcement codes.

## Validation

Targeted pipeline suite:
- pytest -q tests/unit/test_compiler_pipeline_v2_b24.py
- Result: 22 passed

Regeneration checks:
- scripts/rebuild_chord_parser.sh executed successfully
- scripts/generate_ast_model_from_spec.py executed successfully

## Artifact Publications

- docs/design/compiler/release-v1.0-c.compiler.contract-alignment.md
- docs/audit/release-v1.0-lane-c-sidas.md (Section 21.2)
- docs/design/tranches/release-v1.0-path-c-overview.md (C.compiler.contract-alignment registration)

## Determinism and Integrity Notes

- Regeneration workflows are script-driven and deterministic.
- Lowering/projection now explicitly enforce C.language.contract-definition persona/capability/distributed/determinism contract surfaces.
- Runtime-only evaluator/provider logic remains excluded from compiler lowering/projection.

## Test Delta

- Updated and expanded tests/unit/test_compiler_pipeline_v2_b24.py for new projection preconditions and C.compiler.contract-alignment metadata mapping.
- Final targeted result: 22 passed, 0 failed.

## Outcome

C.compiler.contract-alignment implementation outputs are complete and published.
Parser/AST regeneration and compiler lowering/projection are aligned to C.language.contract-definition contract surfaces with deterministic enforcement and passing targeted validation.
