# Runtime Overview

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Scena Runtime Pipeline](../../scena/runtime_pipeline.md)
Version: X.M.4
Status: Frozen Contract

## Purpose
Define the MVP runtime surface for Chorais and fence non-MVP runtime entrypoints.

## Runtime Surface Inventory
Core execution modules:
- `chorais.runtime.context_builder`
- `chorais.runtime.executable_plan`
- `chorais.runtime.execution_engine`
- `chorais.runtime.runtime_loop`
- `chorais.runtime.runtime_loop_observability`
- `chorais.runtime.trace_auditor`
- `chorais.runtime.determinism_contract`
- `chorais.runtime.replay_harness`
- `chorais.runtime.provider_runtime`
- `chorais.runtime.persona_executor`
- `chorais.runtime.cluster_executor`
- `chorais.runtime.assembly_executor`
- `chorais.runtime.scena_runtime`

Registry and boundary modules:
- `chorais.execution.discovery`
- `chorais.execution.factory`
- `chorais.execution.hub`
- `chorais.execution.registry_entry_boundary_adapter`
- `chorais.execution.runtime_registry`
- `chorais.execution.runtime_replay`
- `chorais.execution.runtime_security_enforcement`
- `chorais.execution.x9_enforcement_runtime`

CLI/bootstrap entrypoints:
- `chord.cli.main`
- `chord.bootstrap.run_chord.run_chord_source`
- `chord.bootstrap.run_chord.run_chord_file`

Support surfaces required by the MVP runtime contract:
- `chorais.runtime.trace_governance`
- `chorais.runtime.governance_profile_resolver`
- `chorais.runtime.governance_profile_introspector`
- `chorais.runtime.policy_violation_handler`
- `chorais.runtime.provider_simulation`
- `chorais.runtime.operational_simulation`
- `chorais.runtime.runtime_classes`
- `chorais.execution.mock_engine`

## MVP Runtime Surfaces
Required for MVP execution and reporting:
- `chorais.runtime.context_builder.build_runtime_context`
- `chorais.runtime.executable_plan.ExecutablePlanBuilder`
- `chorais.runtime.scena_runtime.ScenaRuntime`
- `chorais.runtime.provider_runtime.invoke_provider`
- `chorais.runtime.provider_runtime.select_provider`
- `chorais.runtime.persona_executor.PersonaExecutor`
- `chorais.runtime.cluster_executor.ClusterExecutor`
- `chorais.runtime.assembly_executor.AssemblyExecutor`
- `chorais.runtime.execution_engine.ExecutionEngine`
- `chorais.runtime.runtime_loop.DefaultRuntimeLoop`
- `chorais.runtime.replay_harness.replay_scena`
- `chorais.runtime.trace_auditor.DefaultTraceAuditor`
- `chorais.runtime.determinism_contract.DefaultDeterminismContractValidator`
- `chorais.execution.x9_enforcement_runtime.run_x9_gate_with_session_log`
- `chord.bootstrap.run_chord.run_chord_source`
- `chord.bootstrap.run_chord.run_chord_file`

## Supported Execution Modes
Supported for the MVP runtime surface:
- `sync`
- `mock`

Unsupported for the MVP runtime surface:
- `async`
- `distributed`

## Fenced Surfaces
The following surfaces are fenced with deterministic structured errors when invoked:
- `chorais.runtime.chorus_executor.ChorusExecutor`
- `chorais.execution.factory.ExecutionEngineFactory.create(mode='async')`
- `chorais.execution.factory.ExecutionEngineFactory.create(mode='distributed')`
- `chorais.execution.discovery.RuntimeRegistryHubBuilder.with_distributed_scena_manifest`

## Future Surfaces
These surfaces remain implemented but are documented as future-only or non-MVP:
- `chorais.runtime.chorus_executor`
- `chorais.runtime.orchestration_legacy_surface`
- `chorais.execution.registry_federation_readiness_contract`
- `chorais.execution.registry_contract_matrix_runner`
- `chorais.execution.registry_contract_test_matrix`

## Runtime Contract
- MVP runtime remains deterministic.
- Replay, conformance reporting, and X.9 enforcement remain available.
- Future distributed and async execution paths are not part of the MVP contract.

## Cross-Links
- Surface map: `fugue_docs/specs/runtime/runtime-surface-map-xm4.md`
- Drift report: `fugue_docs/specs/runtime/runtime-drift-report-xm4.md`
- Replay contract: `fugue_docs/specs/runtime/replay-contract.md`
- Admissibility contract: `fugue_docs/specs/runtime/runtime-admissibility.md`
- Publication bundle: `fugue_docs/specs/chord/chord-documentation-publication-bundle-xm6.md`
- Publication drift report: `fugue_docs/specs/chord/chord-documentation-drift-report-xm6.md`
