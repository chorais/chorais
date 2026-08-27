# Release v1.0: Sutarti IR Transforms Implementation

## Scope
Tranche: `sutarti.ir.implementation.transforms`

This tranche introduces a deterministic IR transform pipeline that executes before IR contract storage and before IR mapping to scena/persona/execution. The implementation preserves fail-closed behavior and reuses existing execution routes to avoid parallel runtime paths.

## Deliverables Implemented
1. IR canonicalization: `sutarti/ir/transforms/canonicalization.py`
2. IR normalization: `sutarti/ir/transforms/normalization.py`
3. IR rewrite rules: `sutarti/ir/transforms/rewrite_rules.py`
4. IR optimization passes: `sutarti/ir/transforms/optimization.py`
5. IR structural transforms: `sutarti/ir/transforms/structural.py`
6. IR semantic transforms: `sutarti/ir/transforms/semantic.py`
7. IR diffing: `sutarti/ir/transforms/diff.py`
8. IR hashing after transforms: final contract hash generated from transformed canonical projection via `IRSchema.from_definition(...)`
9. IR registry integration: `IRRegistry` now applies transforms in `load_from_memory` and `update_from_memory`
10. Scena integration: scena mapper + scena adapter carry transform metadata
11. Persona integration: persona mapper + persona adapter carry transform metadata
12. Engine integration: runtime state includes transform runtime, route `ir_transform_execution` exposed, no bypass of execution safety/verification path
13. IR transform telemetry: per-stage `emit_ir_event` operations
14. Golden/Dark/Fastlane tests: new transform suites under `tests/golden`, `tests/unit`, and `tests/fastlane`

## Determinism and Safety
- No random, time, UUID, or parallel-stage behavior in transform pipeline.
- All stage output is normalized and canonically sorted.
- Transform runtime preserves deterministic IR error envelopes for contract and mapping failures.
- Structural transform fails closed on self-loops or unknown edge endpoints.
- Semantic transform fails closed for missing `persona_id` or `scena_id` on type-specific contracts.

## Stage Pipeline
Ordered stage execution in `IRTransformRuntime`:
1. Normalize
2. Canonicalize
3. Rewrite
4. Optimize
5. Structural transform
6. Semantic transform
7. Re-canonicalize
8. Build transformed `IRSchema`
9. Diff against pre-transform canonical contract

## Telemetry Operations
- `ir_normalize`
- `ir_canonicalize`
- `ir_rewrite`
- `ir_optimize`
- `ir_structural_transform`
- `ir_semantic_transform`
- `ir_diff`
- `ir_transform_error`

## Integration Notes
- `IRRegistry` now holds `transformer: IRTransformRuntime` and emits transform report metadata with load events.
- `IRExecutionMapper`, `IRScenaMapper`, and `IRPersonaMapper` now optionally transform contracts and propagate `ir_transform` metadata.
- `SutartiEngine` loads `ir_transform_runtime` before IR registry/mappers and exposes `ir_transform_execution` route.
- Existing `ir_to_execution` route remains canonical execution path.

## Compatibility
This tranche preserves existing bootstrap behavior while extending IR path metadata and transform observability.
