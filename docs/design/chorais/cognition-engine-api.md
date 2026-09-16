# CCE Runtime API Surface Specification

## Runtime Implementation Status
- CCE is not yet implemented.
- This API specification is the authoritative contract for runtime implementation.

## API Design Principles
- Deterministic behavior by default.
- Explicit contracts over implicit conventions.
- Strict typed models and structured exceptions.
- Side effects isolated to orchestrator stage boundaries.

## Public Data Models

### Contract Models

```python
from dataclasses import dataclass
from typing import Any, Mapping, Sequence

@dataclass(frozen=True)
class PersonaModel:
    persona_id: str
    version: str
    cognition: Mapping[str, Any]
    config: Mapping[str, Any]

@dataclass(frozen=True)
class ClusterModel:
    cluster_id: str
    version: str
    cognition: Mapping[str, Any]
    config: Mapping[str, Any]
```

### Execution Models

```python
@dataclass(frozen=True)
class GovernanceContext:
    profile_id: str
    policy_version: str
    rights: Mapping[str, Any]

@dataclass(frozen=True)
class ExecutionContext:
    execution_id: str
    request_id: str
    input_payload: Mapping[str, Any]
    user_intent: str
    risk_level: str
    cluster_type: str | None
    governance: GovernanceContext
    determinism_seed: str
    routing_metadata: Mapping[str, str]
```

### Result Models

```python
@dataclass(frozen=True)
class PersonaExecutionResult:
    persona_id: str
    output_payload: Mapping[str, Any]
    metadata: Mapping[str, Any]
    confidence: float | None
    dissent: bool | None
    trace_event_ids: Sequence[str]

@dataclass(frozen=True)
class ConsensusResult:
    ranked_persona_ids: Sequence[str]
    ranked_candidates: Sequence[Mapping[str, Any]]
    veto_triggered: bool
    dissent_ratio: float
    aggregation_mode: str
    rationale: Mapping[str, Any]

@dataclass(frozen=True)
class ClusterExecutionResult:
    cluster_id: str
    output_type: str
    output_payload: Mapping[str, Any]
    metadata: Mapping[str, Any]
    trace_event_ids: Sequence[str]

@dataclass(frozen=True)
class CognitionExecutionResult:
    output_payload: Mapping[str, Any]
    output_type: str
    metadata: Mapping[str, Any]
    trace_hash: str
    trace: "Trace"
```

### Trace Models

```python
@dataclass(frozen=True)
class TraceEvent:
    event_index: int
    stage: str
    subsystem: str
    event_type: str
    payload: Mapping[str, Any]
    determinism_hash: str

@dataclass(frozen=True)
class Trace:
    execution_id: str
    events: Sequence[TraceEvent]
    canonical_hash: str
```

## Public Classes

### `CognitionEngineRuntime`
Primary orchestrator implementing Stage 0 through Stage 6.

```python
class CognitionEngineRuntime:
    def __init__(
        self,
        contract_loader: "ContractLoader",
        io_validator: "IOConstraintValidator",
        intent_risk_binder: "IntentRiskBinder",
        weight_engine: "WeightCompositionEngine",
        behaviour_engine: "BehaviourModeTriggerEngine",
        epistemic_engine: "EpistemicOperationEngine",
        governance_arbiter: "GovernanceAuthorityArbiter",
        consensus_engine: "ConsensusEngine",
        metadata_engine: "MetadataPropagationEngine",
        hook_runtime: "HookOrchestrationRuntime",
        memory_manager: "EphemeralMemoryManager",
        signal_bus: "SignalBus",
        persona_prompt_builder: "PersonaPromptBuilder",
        cluster_prompt_builder: "ClusterPromptBuilder",
        trace_engine: "DeterministicTraceEngine",
        cluster_assembly_engine: "DynamicClusterAssemblyEngine | None" = None,
    ) -> None: ...

    def execute(
        self,
        context: ExecutionContext,
        persona_ids: Sequence[str],
        cluster_ids: Sequence[str] | None = None,
    ) -> CognitionExecutionResult: ...

    def execute_persona_only(
        self,
        context: ExecutionContext,
        persona_id: str,
    ) -> PersonaExecutionResult: ...

    def execute_cluster_only(
        self,
        context: ExecutionContext,
        cluster_id: str,
        candidates: Sequence[PersonaExecutionResult],
    ) -> ClusterExecutionResult: ...
```

### `ContractLoader`
```python
class ContractLoader:
    def load_persona(self, persona_id: str, version: str = "1.0.0") -> PersonaModel: ...
    def load_cluster(self, cluster_id: str, version: str = "1.0.0") -> ClusterModel: ...
    def load_registry(self) -> tuple[dict[str, PersonaModel], dict[str, ClusterModel]]: ...
```

### `IOConstraintValidator`
```python
class IOConstraintValidator:
    def validate_persona_input(self, payload: Mapping[str, Any], model: PersonaModel) -> Mapping[str, Any]: ...
    def validate_persona_output(self, payload: Mapping[str, Any], model: PersonaModel) -> Mapping[str, Any]: ...
    def validate_cluster_input(
        self,
        payloads: Sequence[Mapping[str, Any]],
        model: ClusterModel,
    ) -> Sequence[Mapping[str, Any]]: ...
    def validate_cluster_output(self, payload: Mapping[str, Any], model: ClusterModel) -> Mapping[str, Any]: ...
```

### `IntentRiskBinder`
```python
class IntentRiskBinder:
    def bind(self, context: ExecutionContext) -> ExecutionContext: ...
```

### `WeightCompositionEngine`
```python
class WeightCompositionEngine:
    def compose_for_persona(self, model: PersonaModel, context: ExecutionContext) -> Mapping[str, float]: ...
    def compose_for_cluster(self, model: ClusterModel, context: ExecutionContext) -> Mapping[str, float]: ...
```

### `BehaviourModeTriggerEngine`
```python
class BehaviourModeTriggerEngine:
    def evaluate(
        self,
        behaviour_modes: Mapping[str, Any],
        context: ExecutionContext,
        intermediate_state: Mapping[str, Any],
    ) -> Mapping[str, Any]: ...
```

### `EpistemicOperationEngine`
```python
class EpistemicOperationEngine:
    def execute(
        self,
        operation_plan: Sequence[Mapping[str, Any]],
        allowed_contract: Mapping[str, Any],
        context: ExecutionContext,
    ) -> Sequence[Mapping[str, Any]]: ...
```

### `GovernanceAuthorityArbiter`
```python
class GovernanceAuthorityArbiter:
    def evaluate_persona_output(
        self,
        model: PersonaModel,
        output_payload: Mapping[str, Any],
        context: ExecutionContext,
    ) -> Mapping[str, Any]: ...

    def evaluate_final_output(
        self,
        output_payload: Mapping[str, Any],
        context: ExecutionContext,
    ) -> Mapping[str, Any]: ...
```

### `ConsensusEngine`
```python
class ConsensusEngine:
    def aggregate(
        self,
        results: Sequence[PersonaExecutionResult],
        models: Mapping[str, PersonaModel],
        context: ExecutionContext,
    ) -> ConsensusResult: ...
```

### `MetadataPropagationEngine`
```python
class MetadataPropagationEngine:
    def propagate(
        self,
        inputs: Sequence[PersonaExecutionResult],
        cluster_model: ClusterModel,
    ) -> Mapping[str, Any]: ...
```

### `HookOrchestrationRuntime`
```python
class HookOrchestrationRuntime:
    def run_persona_before(self, model: PersonaModel, context: ExecutionContext) -> Mapping[str, Any]: ...
    def run_persona_after(
        self,
        model: PersonaModel,
        context: ExecutionContext,
        persona_output: Mapping[str, Any],
    ) -> Mapping[str, Any]: ...
    def run_cluster_before(self, model: ClusterModel, context: ExecutionContext) -> Mapping[str, Any]: ...
    def run_cluster_after(
        self,
        model: ClusterModel,
        context: ExecutionContext,
        cluster_output: Mapping[str, Any],
    ) -> Mapping[str, Any]: ...
```

### `EphemeralMemoryManager`
```python
class EphemeralMemoryManager:
    def allocate_persona_scope(self, execution_id: str, persona_id: str, spec: Mapping[str, Any]) -> Mapping[str, Any]: ...
    def allocate_cluster_scope(self, execution_id: str, cluster_id: str, spec: Mapping[str, Any]) -> Mapping[str, Any]: ...
    def clear_execution_scopes(self, execution_id: str) -> None: ...
```

### `SignalBus`
```python
class SignalBus:
    def emit(self, signal_name: str, payload: Mapping[str, Any], context: ExecutionContext) -> None: ...
    def emit_many(self, events: Sequence[tuple[str, Mapping[str, Any]]], context: ExecutionContext) -> None: ...
```

### `PersonaPromptBuilder`
```python
class PersonaPromptBuilder:
    def build(
        self,
        model: PersonaModel,
        context: ExecutionContext,
        effective_weights: Mapping[str, float],
        behaviour_state: Mapping[str, Any],
        memory_snapshot: Mapping[str, Any],
    ) -> Mapping[str, Any]: ...
```

### `ClusterPromptBuilder`
```python
class ClusterPromptBuilder:
    def build(
        self,
        model: ClusterModel,
        context: ExecutionContext,
        candidates: Sequence[PersonaExecutionResult],
        propagated_metadata: Mapping[str, Any],
    ) -> Mapping[str, Any]: ...
```

### `DeterministicTraceEngine`
```python
class DeterministicTraceEngine:
    def record(self, stage: str, subsystem: str, event_type: str, payload: Mapping[str, Any]) -> str: ...
    def finalize(self, execution_id: str) -> Trace: ...
```

### `DynamicClusterAssemblyEngine` (Future)
```python
class DynamicClusterAssemblyEngine:
    def select_clusters(
        self,
        context: ExecutionContext,
        consensus_result: ConsensusResult,
        available_clusters: Sequence[ClusterModel],
    ) -> Sequence[str]: ...
```

## Public Functions

```python
def build_execution_context(
    request_id: str,
    input_payload: Mapping[str, Any],
    governance: GovernanceContext,
    *,
    user_intent: str | None = None,
    risk_level: str | None = None,
    cluster_type: str | None = None,
    routing_metadata: Mapping[str, str] | None = None,
    determinism_seed: str | None = None,
) -> ExecutionContext: ...


def canonicalize_trace(trace: Trace) -> Mapping[str, Any]: ...


def verify_trace_determinism(trace: Trace) -> None: ...
```

## Exceptions
Public exception hierarchy:

```python
class CognitionEngineError(Exception): ...

class SchemaViolation(CognitionEngineError): ...
class IOConstraintViolation(CognitionEngineError): ...
class MultiplicityViolation(IOConstraintViolation): ...
class IntentBindingError(CognitionEngineError): ...
class RiskComputationError(CognitionEngineError): ...
class WeightCompositionError(CognitionEngineError): ...
class BehaviourTriggerError(CognitionEngineError): ...
class EpistemicOperationViolation(CognitionEngineError): ...
class ConsensusComputationError(CognitionEngineError): ...
class GovernanceViolation(CognitionEngineError): ...
class AuthorityViolation(GovernanceViolation): ...
class MetadataPropagationError(CognitionEngineError): ...
class HookExecutionError(CognitionEngineError): ...
class MemoryScopeError(CognitionEngineError): ...
class SignalDispatchError(CognitionEngineError): ...
class PromptBuildError(CognitionEngineError): ...
class TraceIntegrityError(CognitionEngineError): ...
class DeterminismViolation(CognitionEngineError): ...
```

## Deterministic Ordering Rules (API Contract)
All public methods with iterable inputs must enforce deterministic ordering:
1. Personas sorted by registry order (then persona_id lexicographically for equal rank).
2. Clusters sorted by explicit pipeline order (then cluster_id lexicographically).
3. Dict-like payloads canonicalized to sorted keys before hash or trace operations.
4. Diagnostics sorted by `(error_code, path, message)`.
5. Signal emission follows stage order and declared signal sequence.

## MVP API Surface
Endpoints/classes required in MVP:
- `CognitionEngineRuntime.execute`
- `ContractLoader` load methods
- `IOConstraintValidator`
- `IntentRiskBinder`
- `WeightCompositionEngine`
- `BehaviourModeTriggerEngine`
- `EpistemicOperationEngine`
- `GovernanceAuthorityArbiter`
- `ConsensusEngine` (persona-only scope)
- `MetadataPropagationEngine`
- `HookOrchestrationRuntime`
- `EphemeralMemoryManager`
- `SignalBus` emit-only path
- `PersonaPromptBuilder`
- `ClusterPromptBuilder`
- `DeterministicTraceEngine`

## Future API Endpoints
Deferred beyond MVP:
- `CognitionEngineRuntime.execute_dynamic_clusters(...)`
- `DynamicClusterAssemblyEngine.select_clusters(...)`
- signal subscription and filter APIs
- governance policy DSL loader and policy compilation APIs
- trace compression and selective trace-level APIs

## Backward Compatibility and Versioning
- API version starts at `v1alpha1` for initial implementation.
- Breaking changes require explicit version bump and migration notes.
- Contract loader must reject unknown major schema versions.
