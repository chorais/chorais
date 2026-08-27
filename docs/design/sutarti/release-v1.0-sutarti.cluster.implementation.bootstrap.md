# Release v1.0: Sutarti Cluster Bootstrap Implementation

## Scope
- Lane: sutarti
- Tranche: sutarti.cluster.implementation.bootstrap
- Theme: implementation
- Semantic Name: cluster.implementation.bootstrap

This tranche implements deterministic cluster bootstrap for node/topology/metadata contracts, routing, safety and verification, adapter integration into persona/scena/IR execution, engine route integration, envelope metadata propagation, and telemetry.

## Deliverables

1. Cluster node schema
- File: sutarti/cluster/node_schema.py
- Immutable deterministic node contracts with canonical node_hash.

2. Cluster topology schema
- File: sutarti/cluster/topology.py
- Deterministic topology graph with canonical cluster_hash and strict graph validation.

3. Cluster metadata schema
- File: sutarti/cluster/metadata.py
- Canonical metadata contract with deterministic normalization and projection.

4. Cluster registry
- File: sutarti/cluster/registry.py
- Deterministic load/lookup/fail-closed behavior with cluster load telemetry.

5. Cluster safety
- File: sutarti/cluster/safety.py
- Enforced visibility, metadata token, routing compatibility, and fail-closed safety checks.

6. Cluster verification
- File: sutarti/cluster/verification.py
- Contract/request verification and deterministic verification failure paths.

7. Cluster routing rules
- File: sutarti/cluster/routing.py
- Deterministic node selection for persona/scena/ir/mixed routes.

8. Cluster execution envelopes
- File: sutarti/cluster/envelopes.py
- Canonical cluster envelope with envelope_hash.

9. Cluster adapter
- File: sutarti/cluster/adapter.py
- Cluster request validation, route resolution, envelope construction, and cluster telemetry.

10. Persona/Scena/IR integration
- Files:
  - sutarti/persona/execution_adapter.py
  - sutarti/scena/execution_adapter.py
  - sutarti/ir/mapping_execution.py
- Cluster context is routed deterministically and injected into envelope metadata blocks with envelope identity recomputation preserved.

11. Engine integration
- Files:
  - sutarti/engine/runtime/state.py
  - sutarti/engine/runtime/engine.py
- Cluster registry + adapter bootstrap added.
- New route added: cluster_execution.
- Existing execution path reused; no parallel path introduced.

12. Cluster telemetry
- File: sutarti/engine/telemetry/runtime.py
- Added emit_cluster_event for cluster load/routing/execution/error events.

13. Golden/Dark/Fastlane tests
- Files:
  - tests/golden/test_sutarti_cluster_bootstrap_golden.py
  - tests/unit/test_sutarti_cluster_bootstrap_dark.py
  - tests/fastlane/test_sutarti_cluster_bootstrap_fastlane.py

## Determinism and Safety Guarantees
- No nondeterministic routing strategy accepted.
- No nondeterministic node metadata accepted.
- Visibility and token safety enforced fail-closed.
- Envelope identity recomputation performed after metadata mutation.
- Persona-scena and scena-ir routes remain on unified execution path.
