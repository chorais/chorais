# X.8.2.M — Evaluator Performance and Caching Contract

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

## 1. Purpose
Define deterministic caching rules for evaluator execution so that repeated invocations with identical canonical inputs avoid redundant evaluation while preserving X.8.2.B ordering, X.8.2.K determinism, and X.8.2.L cross-interaction guarantees.

## 2. Scope
This ticket governs cache key construction, cache value immutability, pipeline and evaluator-level cache usage, and explicit invalidation surfaces for runtime lifecycle changes.

## 3. Contract Rules
1. Cache key construction MUST be canonical and deterministic.
2. Cache keys MUST include invocation context, evaluator identity (for evaluator cache), canonicalized subject, metadata payload, context payload, posture/trust, and federated node context.
3. Cache values MUST be immutable snapshots of evaluator results and pipeline outcomes.
4. Pipeline cache hit MUST bypass evaluator execution and return canonical result + trace.
5. Evaluator cache hit MUST bypass only the matched evaluator while preserving pipeline ordering and transformed-subject propagation.
6. Cache integration MUST NOT permit subject, metadata, or context mutation side effects.
7. Cache usage MUST preserve deterministic diagnostic ordering and blocking semantics.

## 4. Invalidation Rules
1. Scena lifecycle transitions MUST support explicit invalidation by run_id and lifecycle state.
2. Registry hash changes MUST invalidate matching cache entries.
3. Metadata and capability changes MUST support metadata-hash invalidation.
4. Posture/trust changes MUST invalidate matching cache entries.
5. Federated topology changes MUST invalidate by federated node identifier.

## 5. Integration Surfaces
- `chorais/execution/evaluators/cache.py`
  - canonical cache key builders
  - cache scope model
  - in-memory O(1) evaluator/pipeline cache maps
  - deterministic fingerprint utility
  - explicit invalidation APIs
- `chorais/execution/evaluators/pipeline.py`
  - evaluator-level and pipeline-level cache lookup/store paths
  - cache-aware execution preserving ordering and block behavior
- `chorais/execution/hub.py`
  - shared cache store wiring for canonical pipeline runs
  - explicit invalidation helpers for scena/registry/metadata/posture/federated lifecycle events

## 6. Validation Requirements
1. Deterministic key stability tests.
2. Pipeline cache hit behavior tests (no re-execution).
3. Invalidation behavior tests (scena and registry changes).
4. Federated isolation tests (node-sensitive cache partitioning).
5. Hub integration tests proving cache invalidation restores recomputation.

## 7. Acceptance Criteria
X.8.2.M is complete when:
1. Canonical cache primitives are implemented and exported.
2. Pipeline and hub integration are active and deterministic.
3. Explicit invalidation APIs exist for lifecycle, registry, metadata/capability, posture/trust, and federated changes.
4. Unit/integration tests covering cache correctness and invalidation pass.
5. Cross-ticket behavior from X.8.2.B, X.8.2.K, and X.8.2.L remains non-weakened.
