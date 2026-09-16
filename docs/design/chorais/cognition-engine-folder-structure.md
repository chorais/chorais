# CCE Folder Structure Specification

## Runtime Implementation Status
- CCE is not yet implemented.
- This document defines the authoritative top-level implementation layout for CCE.

## Canonical Root Layout
The CCE runtime must be implemented under a top-level `cognition/` package root (not under `chorais/` for this tranche design contract):

```text
cognition/
  engine/
  persona/
  cluster/
  hooks/
  signals/
  memory/
  epistemic_ops/
  consensus/
  governance/
  prompt_builder/
  trace/
```

## Folder Purposes and Module Boundaries

### `cognition/engine/`
- Purpose:
  - Top-level orchestration and stage coordinator for Stage 0 through Stage 6.
- Owns:
  - runtime coordinator, stage executors, execution context binding, deterministic stage transitions.
- Must not own:
  - domain-specific hook logic, governance policy content, or operation implementations.
- Example modules:
  - `runtime.py`, `pipeline.py`, `contracts.py`, `errors.py`

### `cognition/persona/`
- Purpose:
  - Persona model loading, validation adapters, persona execution wrappers.
- Owns:
  - `PersonaModel`, persona contract normalization, persona execution result projection.
- Must not own:
  - cluster sequencing, global consensus policy implementation.
- Example modules:
  - `models.py`, `loader.py`, `executor.py`, `validators.py`

### `cognition/cluster/`
- Purpose:
  - Cluster model loading and cluster execution wrappers.
- Owns:
  - `ClusterModel`, cluster IO contracts, metadata propagation entrypoints.
- Must not own:
  - persona prompt generation, provider invocation adapters.
- Example modules:
  - `models.py`, `loader.py`, `executor.py`, `routing.py`

### `cognition/hooks/`
- Purpose:
  - Hook lifecycle orchestration interfaces and hook registry.
- Owns:
  - deterministic hook execution policy, hook error wrappers.
- Must not own:
  - direct governance decision logic or trace hashing algorithm.
- Example modules:
  - `runtime.py`, `registry.py`, `contracts.py`

### `cognition/signals/`
- Purpose:
  - Signal bus, signal event contracts, sink adapters.
- Owns:
  - signal emission order, subscription APIs (future), event normalization.
- Must not own:
  - stage orchestration or prompt rendering.
- Example modules:
  - `bus.py`, `models.py`, `sinks.py`

### `cognition/memory/`
- Purpose:
  - Ephemeral memory allocation, scoped handles, cleanup lifecycle.
- Owns:
  - node and cluster memory scopes, shape validation, cleanup reports.
- Must not own:
  - metadata propagation semantics.
- Example modules:
  - `manager.py`, `scopes.py`, `models.py`

### `cognition/epistemic_ops/`
- Purpose:
  - Epistemic operation registry and enforcement engine.
- Owns:
  - operation allowlist/constraint checks, operation execution adapters.
- Must not own:
  - prompt templates or output envelope construction.
- Example modules:
  - `engine.py`, `registry.py`, `constraints.py`

### `cognition/consensus/`
- Purpose:
  - Persona consensus calculation and threshold enforcement.
- Owns:
  - vote weighting, dissent/veto evaluation, candidate ranking.
- Must not own:
  - governance overrides or final output formatting.
- Example modules:
  - `engine.py`, `models.py`, `ranking.py`

### `cognition/governance/`
- Purpose:
  - Governance boundary and authority enforcement.
- Owns:
  - rights checks, authority arbitration, escalation semantics.
- Must not own:
  - contract loading or prompt rendering.
- Example modules:
  - `arbiter.py`, `models.py`, `policies.py`

### `cognition/prompt_builder/`
- Purpose:
  - Persona and cluster prompt materialization.
- Owns:
  - deterministic template rendering, constraint block insertion.
- Must not own:
  - provider SDK invocation, consensus scoring.
- Example modules:
  - `persona.py`, `cluster.py`, `templates.py`

### `cognition/trace/`
- Purpose:
  - Deterministic trace event capture, canonicalization, hashing.
- Owns:
  - trace models, canonical serializer, trace integrity validation.
- Must not own:
  - any execution decision logic.
- Example modules:
  - `engine.py`, `models.py`, `canonical.py`

## Expected Import Paths
Canonical imports for implementation code:
- `from cognition.engine.runtime import CognitionEngineRuntime`
- `from cognition.persona.models import PersonaModel`
- `from cognition.cluster.models import ClusterModel`
- `from cognition.hooks.runtime import HookOrchestrator`
- `from cognition.signals.bus import SignalBus`
- `from cognition.memory.manager import EphemeralMemoryManager`
- `from cognition.epistemic_ops.engine import EpistemicOperationEngine`
- `from cognition.consensus.engine import ConsensusEngine`
- `from cognition.governance.arbiter import GovernanceAuthorityArbiter`
- `from cognition.prompt_builder.persona import PersonaPromptBuilder`
- `from cognition.prompt_builder.cluster import ClusterPromptBuilder`
- `from cognition.trace.engine import DeterministicTraceEngine`

## Dependency Direction Rules
Allowed dependency direction:
1. `engine` depends on all feature subsystems.
2. `persona` and `cluster` depend on shared contracts and validators.
3. `consensus`, `governance`, `epistemic_ops`, `hooks`, `memory`, `signals`, `prompt_builder`, `trace` are leaf feature modules from the perspective of business policy.
4. `trace` is append-only observer and must not call back into decision modules.

Recommended DAG:
- `engine` -> `persona`, `cluster`, `hooks`, `signals`, `memory`, `epistemic_ops`, `consensus`, `governance`, `prompt_builder`, `trace`
- `persona` -> `epistemic_ops`, `prompt_builder`, `hooks`, `signals`, `memory`
- `cluster` -> `prompt_builder`, `hooks`, `signals`, `memory`
- `consensus` -> `persona` models only (no runtime calls)
- `governance` -> `persona` and `cluster` models only
- `trace` -> model contracts only

## Circular Dependency Avoidance Rules
1. Define shared data models in per-domain `models.py` and import interfaces, not concrete runtime classes.
2. Use protocol interfaces for subsystem contracts in `cognition/engine/contracts.py`.
3. For optional integrations (Sutarti/Chord adapters), resolve via dependency injection in engine startup, not direct module imports.
4. Keep `trace` write-only from callers: subsystems emit events to trace engine, but trace engine never imports subsystem implementations.
5. Avoid cross-calls between `consensus` and `governance`; coordination happens in `engine` stage logic.
6. Keep prompt builders pure: they consume data and return prompt packages, without importing runtime executors.

## Package Initialization Guidance
- Each folder should expose stable public API via `__init__.py`.
- `__init__.py` must avoid eager imports of heavy modules to prevent import cycles.
- Prefer explicit exports (`__all__`) with deterministic ordering.

## Integration Extension Boundaries
- Sutarti-specific adapters should live outside `cognition/` core package and call into `cognition.engine` APIs.
- Chord pipeline adapters should map node contracts to CCE request/response models without leaking pipeline classes into core CCE modules.
- Governance readers consume emitted metadata and traces; core governance arbiter does not depend on external governor implementations.
