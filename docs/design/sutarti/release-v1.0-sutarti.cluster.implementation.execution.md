# Release v1.0: Sutarti Cluster Execution Implementation

## Scope
- Lane: sutarti
- Tranche: sutarti.cluster.implementation.execution
- Theme: implementation
- Semantic Name: cluster.implementation.execution

This tranche implements deterministic cluster execution runtime behavior over the bootstrap foundation: dispatch, scheduling, failover, retry, load-balancing, execution envelopes, engine/persona/scena/ir integration, telemetry, and regression protection.

## Deliverables

1. Cluster execution runtime
- File: sutarti/cluster/execution_runtime.py
- Deterministic runtime orchestration for topology lookup, verification, safety, scheduling, load balancing, dispatch, failover, retry, and envelope assembly.

2. Cluster dispatch rules
- File: sutarti/cluster/dispatch.py
- Deterministic dispatch contract over allowed routing strategies with compatibility safety enforcement.

3. Cluster scheduling rules
- File: sutarti/cluster/scheduling.py
- Deterministic phase scheduling for persona/scena/ir/mixed and single-pass execution.

4. Cluster failover rules
- File: sutarti/cluster/failover.py
- Deterministic fallback selection with fail-closed no-candidate rejection.

5. Cluster retry rules
- File: sutarti/cluster/retry.py
- Deterministic retry planning with bounded attempt limits.

6. Cluster load-balancing rules
- File: sutarti/cluster/load_balancing.py
- Deterministic node ordering by role or canonical weight.

7. Cluster execution envelopes
- File: sutarti/cluster/execution_envelopes.py
- Canonical execution envelope projection with deterministic envelope_hash.

8. Persona/Scena/IR integration
- Files:
  - sutarti/persona/execution_adapter.py
  - sutarti/scena/execution_adapter.py
  - sutarti/ir/mapping_execution.py
- Execution strategies flow through cluster_request and are resolved through one canonical cluster runtime path.

9. Engine integration
- Files:
  - sutarti/engine/runtime/state.py
  - sutarti/engine/runtime/engine.py
  - sutarti/cluster/adapter.py
- ClusterExecutionRuntime is bootstrapped and injected into ClusterAdapter; engine route path remains unified in _execute_persona_aware (no parallel path).

10. Cluster execution telemetry
- Files:
  - sutarti/cluster/execution_runtime.py
  - sutarti/engine/telemetry/runtime.py
- Emitted operations: cluster_dispatch, cluster_scheduling, cluster_failover, cluster_retry, cluster_load_balancing, cluster_execution, cluster_execution_error.

11. Golden/Dark/Fastlane tests
- Files:
  - tests/golden/test_sutarti_cluster_execution_golden.py
  - tests/unit/test_sutarti_cluster_execution_dark.py
  - tests/fastlane/test_sutarti_cluster_execution_fastlane.py

## Determinism and Safety Guarantees
- Only deterministic strategies are accepted for scheduling/failover/retry/load-balancing.
- Retry attempts are bounded and fail-closed.
- Compatibility and request safety checks remain enforced before dispatch.
- Cluster execution context is canonical and envelope identity is computed deterministically.
- Engine/persona/scena/ir execution continues through the same single execution path.
