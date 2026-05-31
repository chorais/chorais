# Durable Extraction

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Scena Runtime Pipeline](../../scena/runtime_pipeline.md)

Extracted from archive/fugue_docs/specs/runtime/runtime-drift-report-xm4.md.

# Runtime Drift Report
Version: X.M.4
Status: Final

## Scope
Drift analysis across the runtime surface inventory, factory modes, discovery paths, replay harness, trace auditing, and X.9 enforcement surfaces.

## Confirmed Drift Items
1. Factory surface advertised future modes
- Finding: `ExecutionEngineFactory.create` documented and accepted `async` and `distributed` as future modes.
- Impact: non-MVP execution modes were reachable through the factory contract.
- Classification: required fencing.
- Status: fenced by structured unsupported-mode errors.

2. Chorus executor placeholder surface was public
- Finding: `chorais.runtime.ChorusExecutor` existed as a placeholder executor.
- Impact: callable future-mode surface on the public runtime namespace.
- Classification: required fencing.
- Status: fenced by structured unsupported-surface error.

3. Distributed scena manifest discovery surface existed
- Finding: `RuntimeRegistryHubBuilder.with_distributed_scena_manifest` accepted a distributed ingestion path.
- Impact: distributed discovery path was exposed despite not being part of the MVP runtime surface.
- Classification: required fencing.
- Status: fenced by structured unsupported-surface error.

## No-Drift Confirmations
- MVP scena execution path remains intact.
- Provider execution, persona execution, governance enforcement, replay determinism, and X.9 enforcement remain available.
- No grammar, IR, scena AST, governance semantics, metadata propagation, or deterministic ordering changes were made.

## Required Changes List (X.M.4)
Completed required changes:
1. Fence factory async/distributed execution modes.
2. Fence chorus executor placeholder surface.
3. Fence distributed scena manifest discovery.
4. Publish runtime surface map and MVP contract.
5. Publish runtime drift report.
6. Add fencing tests.

## Approval Gate
- No surface removal or rename was required.
- No approval hold triggered.


---
Archival remainder: archive/fugue_docs/specs/runtime/runtime-drift-report-xm4.md
