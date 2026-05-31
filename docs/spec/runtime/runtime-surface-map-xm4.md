# Runtime Surface Map

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Scena Runtime Pipeline](../../scena/runtime_pipeline.md)
Version: X.M.4
Status: Frozen Contract

## MVP Surfaces
These surfaces are required for the MVP runtime contract:
- `chorais.runtime.context_builder.build_runtime_context`
- `chorais.runtime.executable_plan.ExecutablePlanBuilder.build`
- `chorais.runtime.execution_engine.ExecutionEngine.execute_persona`
- `chorais.runtime.execution_engine.ExecutionEngine.execute_cluster`
- `chorais.runtime.execution_engine.ExecutionEngine.execute_assembly`
- `chorais.runtime.provider_runtime.invoke_provider`
- `chorais.runtime.provider_runtime.select_provider`
- `chorais.runtime.persona_executor.PersonaExecutor.execute`
- `chorais.runtime.cluster_executor.ClusterExecutor.execute`
- `chorais.runtime.assembly_executor.AssemblyExecutor.execute`
- `chorais.runtime.scena_runtime.ScenaRuntime`
- `chorais.runtime.replay_harness.replay_scena`
- `chorais.runtime.trace_auditor.DefaultTraceAuditor.audit`
- `chorais.runtime.determinism_contract.DefaultDeterminismContractValidator`
- `chorais.execution.x9_enforcement_runtime.run_x9_gate_with_session_log`
- `chord.bootstrap.run_chord.run_chord_source`
- `chord.bootstrap.run_chord.run_chord_file`
- `chord.cli.main`

## Fenced Surfaces
These surfaces are fenced with structured unsupported-surface errors:
- `chorais.runtime.chorus_executor.ChorusExecutor.execute`
- `chorais.execution.factory.ExecutionEngineFactory.create(mode='async')`
- `chorais.execution.factory.ExecutionEngineFactory.create(mode='distributed')`
- `chorais.execution.discovery.RuntimeRegistryHubBuilder.with_distributed_scena_manifest`

## Future Surfaces
These surfaces are future-only and remain out of MVP scope:
- `chorais.runtime.orchestration_legacy_surface`
- `chorais.execution.registry_federation_readiness_contract`
- `chorais.execution.registry_contract_matrix_runner`
- `chorais.execution.registry_contract_test_matrix`
- `chorais.execution.golden_regeneration_runner`

## Removed Surfaces
- None.

## Publication Cross-Links
- Publication bundle: `fugue_docs/specs/chord/chord-documentation-publication-bundle-xm6.md`
- Publication drift report: `fugue_docs/specs/chord/chord-documentation-drift-report-xm6.md`
