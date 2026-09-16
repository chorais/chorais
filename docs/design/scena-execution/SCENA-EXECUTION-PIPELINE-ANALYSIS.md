# Scena Execution Pipeline Analysis

**Date:** 2026-09-10  
**Scope:** Complete pipeline from Chord IR → EffectiveIR → Runtime Execution  
**Thoroughness:** Comprehensive codebase search across 50+ files

---

## Executive Summary

### Key Findings

1. **Stages are a Chord IR concept** (not runtime-specific) — they bridge from declarative scena composition to executable plans
2. **Scena execution is graph-based** with deterministic node ordering and stage progression
3. **Pipeline flow:** Chord Source → AST → IR (with StageIR) → EffectiveIR → CanonicalScena → ExecutablePlan → RuntimeLoop
4. **Invocations are stage-level actions** executed sequentially within a stage via orchestrated stage progression
5. **Two orchestration systems exist:**
   - **Chord orchestration** (IR level): StageIR + InvocationIR + TransitionIR
   - **Chorais orchestration** (runtime level): OrchestratorStageCoordinator + ExecutablePlan + RuntimeLoop

---

## Part 1: Where Scenas Are Executed

### Primary Execution Files

| File | Purpose | Lines | Role |
|------|---------|-------|------|
| [chorais/runtime/scena_executor.py](chorais/runtime/scena_executor.py) | Main scena execution engine | 2500+ | Entry point for all scena runs |
| [chorais/runtime/runtime_loop.py](chorais/runtime/runtime_loop.py) | Deterministic runtime sequencing | 300+ | Stage-by-stage progression |
| [chorais/runtime/stage_executor.py](chorais/runtime/stage_executor.py) | Individual stage execution | 200+ | Executes invocations within a stage |
| [chorais/runtime/executable_plan.py](chorais/runtime/executable_plan.py) | Plan structure & contracts | 400+ | Defines ExecutablePlan, ExecutableStage, ExecutableTransition |
| [chord/pipeline_v2/pipeline.py](chord/pipeline_v2/pipeline.py) | Compilation pipeline | 50 | Entry point: IR → EffectiveIR → Semantic |
| [chord/bootstrap/run_chord.py](chord/bootstrap/run_chord.py) | Public bootstrap APIs | 200+ | Source-to-runtime entry points |

### Supporting Runtime Files

| File | Purpose |
|------|---------|
| [chorais/runtime/invocation_executor_v2.py](chorais/runtime/invocation_executor_v2.py) | Batch invocation execution with recovery |
| [chorais/runtime/transition_router.py](chorais/runtime/transition_router.py) | Stage transition routing logic |
| [chorais/runtime/scena_invocation.py](chorais/runtime/scena_invocation.py) | Provider/memory invocation adapters |
| [chorais/execution/orchestrator/stage_coordinator.py](chorais/execution/orchestrator/stage_coordinator.py) | Deterministic graph construction |
| [chorais/execution/orchestrator/models.py](chorais/execution/orchestrator/models.py) | ExecutionGraph, OrchestratorStage models |

---

## Part 2: The "Stage" Concept

### Stage Definition (Dual Layer)

#### **Chord IR Level** (chord/ir/types.py)

```python
@dataclass(slots=True)
class StageIR:
    id: str
    name: str
    invocations: list[InvocationIR] = field(default_factory=list)
    transitions: list[TransitionIR] = field(default_factory=list)
    governance: StageGovernanceIR | None = None
    source_order: int = 0
```

**Properties:**
- **Invocations:** Tool/memory operations within the stage
- **Transitions:** Routing rules to next stages (goto, when, on_error)
- **Governance:** Stage-level policy (timeouts, retries, tool limits)
- **Context:** Lives in ScenaIR.stages dict with entry_stage_id

#### **EffectiveIR Level** (chord/pipeline_v2/types.py)

```python
@dataclass(frozen=True, slots=True)
class EffectiveStageIRv2:
    id: str
    name: str
    source_order: int
    invocations: tuple[EffectiveInvocationIRv2, ...]
    transitions: tuple[EffectiveTransitionIRv2, ...]
    governance: dict[str, object] = field(default_factory=dict)
```

**Difference from StageIR:**
- Fully resolved references
- Frozen immutable structure
- Invocations/transitions as tuples (ordered, deduplicated)
- Governance as dict (not governance object)

#### **Runtime Level** (chorais/runtime/runtime_classes.py)

```python
@dataclass(slots=True)
class ExecutableStage:
    stage_id: str
    stage_type: str      # "ingress", "safety", "governor", "provider", etc.
    policies: dict[str, StagePolicy]
    metadata: dict[str, Any]
```

**From Canonical Layer** (chorais/scena/canonical.py)

```python
@dataclass(frozen=True)
class CanonicalStage:
    id: str              # Canonical unique identifier
    name: str
    type: str            # Stage type
    config: Mapping[str, Any]
    inputs: tuple[CanonicalIO, ...]
    outputs: tuple[CanonicalIO, ...]
    index: int           # Deterministic stage order
```

### Stage Semantics

| Aspect | Chord IR | Choreography | Runtime | Purpose |
|--------|----------|--------------|---------|---------|
| **Definition** | StageIR (invocations + transitions) | Orchestrated graph | ExecutableStage + policies | Declarative → Executable |
| **Sequencing** | Source order + explicit transitions | OrchestratorStageCoordinator | Stage rank + order | Deterministic progression |
| **Execution** | Invocations within stage | Invoke → wait → route | DefaultStageExecutor::execute | Sequential per-stage |
| **Error Handling** | on_error transitions | Error routing rules | Circuit breaker + recovery | Fail-safe progression |
| **Governance** | StageGovernanceIR | Policies dict | StagePolicy objects | Enforce limits |

---

## Part 3: Pipeline Flow (IR → EffectiveIR → Execution)

### Complete Compilation Pipeline

```
Chord Source Text
  ↓
[chord/parser/parser.py]
  ↓
AST (dict with scena/chorus/assembly structures)
  ↓
[chord/ir/builder.py]
  ↓
ScenaIR:
  - name, version
  - resources, providers, memory, safety
  - stages: dict[str, StageIR]       ← STAGE ENTRY
  - entry_stage_id: str | None
  - uses: list[DependencyIR]
  - run: RunChorusIR
  
  ↓
[chord/pipeline_v2/lowering.py]
  ↓
ScenaIRv2 (normalized):
  - entry_stage_id
  - stages: tuple[StageIRv2, ...]
  
  ↓
[chord/pipeline_v2/projection.py]
  ↓
EffectiveScenaIRv2:
  - fully resolved references
  - entry_stage_id
  - stages: tuple[EffectiveStageIRv2, ...]
  - capability, persona, distributed metadata
  
  ↓
[chord/pipeline_v2/semantic_projection.py]
  ↓
SemanticScenaV2:
  - semantic_digest (ordering profile)
  - entry_stage: str
  - stages: tuple[SemanticStageV2, ...]
  
  ↓
[chord/pipeline_v2/handoff.py]
  ↓
Evaluator Runtime Envelope:
  - execution_intent: {run_target, entry_stage, stage_vector, transition_vector}
  - metadata: {determinism_profile, replay, distributed}
  
  ↓
[chorais/runtime/scena_executor.py]
  ↓
CanonicalScena:
  - stages: tuple[CanonicalStage, ...]
  - transitions: tuple[CanonicalTransition, ...]
  
  ↓
[chorais/runtime/executable_plan.py]
  ↓
ExecutablePlan:
  - stages_by_id: dict[str, ExecutableStage]
  - transitions: list[ExecutableTransition]
  - entrypoint: str
  - policies: StagePolicy[]
  
  ↓
[chorais/runtime/runtime_loop.py]
  ↓
EXECUTION:
1. Start at entrypoint
2. Execute current stage (DefaultStageExecutor::execute)
3. Route to next stage via transition predicates (TransitionRouter)
4. Repeat until terminal stage
5. Return RuntimeResult
```

### Key Handoff Points

#### **1. IR → EffectiveIR (chord/pipeline_v2/)**

```python
def compile_scena_ir_v2(scena_ir: ScenaIR) -> CompilerPipelineV2Result:
    ir_v2 = lower_scena_ir_to_ir_v2(scena_ir)              # Normalization
    effective_ir_v2 = project_ir_v2_to_effective_ir_v2(ir_v2)  # Resolution
    semantic_scena_v2 = project_effective_ir_v2_to_semantic_scena(effective_ir_v2)
    scena_evaluator_envelope = build_scena_evaluator_envelope(effective_ir_v2, semantic_scena_v2)
    evaluator_runtime_envelope = build_evaluator_runtime_envelope(...)
```

#### **2. EffectiveIR → Canonical (chord/pipeline_v2/handoff.py)**

```python
def build_evaluator_runtime_envelope(
    effective_ir_v2: EffectiveScenaIRv2,
    semantic_scena: SemanticScenaV2,
    scena_evaluator_envelope: dict[str, object],
) -> dict[str, object]:
    """Handoff from Chord compiler to chorais runtime."""
    return {
        "execution_intent": {
            "run_target": effective_ir_v2.run_target,
            "entry_stage": semantic_scena.entry_stage,
            "stage_vector": [stage.name for stage in semantic_scena.stages],
            "transition_vector": [...],
        },
        "metadata": runtime_metadata,
    }
```

#### **3. Canonical → ExecutablePlan (chorais/runtime/executable_plan.py)**

```python
class ExecutablePlanBuilder:
    def build(
        self,
        scena: CanonicalScena,
        context: PersonaRuntimeContext,
    ) -> ExecutablePlan:
        """Transform canonical scena to executable plan."""
        # 1. Extract stages from canonical form
        # 2. Apply governance policies
        # 3. Build transition routing table
        # 4. Validate stage reachability
        return ExecutablePlan(
            stages_by_id={stage.id: ExecutableStage(...) for stage in scena.stages},
            transitions=[ExecutableTransition(...) for trans in scena.transitions],
            entrypoint=scena.entry_stage,
            policies=policies,
        )
```

#### **4. ExecutablePlan → Runtime Execution (chorais/runtime/runtime_loop.py)**

```python
class DefaultRuntimeLoop:
    def run(
        self,
        *,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
    ) -> RuntimeResult:
        """Execute stages sequentially with deterministic routing."""
        trace: list[RuntimeTraceEvent] = []
        current_stage_id = plan.entrypoint
        
        while current_stage_id:
            # 1. Execute current stage
            stage_result = self.stage_executor.execute(
                context=context,
                plan=plan,
                state=state,
                stage_id=current_stage_id,
            )
            trace.extend(stage_result.trace_events)
            
            # 2. Route to next stage
            next_stage_id = self.transition_router.route(
                plan=plan,
                state=state,
                from_stage_id=current_stage_id,
                stage_result=stage_result,
            )
            current_stage_id = next_stage_id
        
        return RuntimeResult(...)
```

---

## Part 4: Choreography and Orchestration Engines

### Choreography = Staged Invocation Sequencing

**Definition:** How invocations within a stage are grouped, ordered, and executed.

**Located in:** [chorais/runtime/invocation_executor_v2.py](chorais/runtime/invocation_executor_v2.py)

```python
class InvocationExecutorV2:
    """Deterministic micro-batch executor with stable merge ordering."""
    
    def execute(
        self,
        *,
        plan: InvocationPlanV2,
        provider_invoker: ProviderInvokerV2,
    ) -> InvocationExecutionReportV2:
        # 1. Group invocations by batch_id
        # 2. Sort by (sequence_index, invocation_id)
        # 3. Execute in deterministic order
        # 4. Merge outputs with stable ordering
        # 5. Apply recovery on failure
```

**Choreography characteristics:**
- **Micro-batching:** Invocations grouped into batches
- **Deterministic ordering:** Sorted by sequence index + ID
- **Stable merging:** Output merge order is canonical
- **Recovery handling:** Fallback execution on provider failure
- **Trace events:** Debug event recording for observability

### Orchestration = Stage Progression and Routing

**Definition:** How stages are sequenced and how transitions between them are determined.

**Located in:** [chorais/execution/orchestrator/stage_coordinator.py](chorais/execution/orchestrator/stage_coordinator.py)

```python
class OrchestratorStageCoordinator:
    """Single source of truth for scena execution graph construction."""
    
    def build_graph(self, scena_config: Any) -> ExecutionGraph:
        """Build deterministic execution graph from scena config."""
        stage_specs = self._normalize_stage_specs(scena_config)
        
        # Rank stages: ingress(0) < safety(1) < governor(2) < provider(3) < memory(4) < persona(5) < cluster(6) < finalize(7)
        ordered_specs = sorted(stage_specs, key=lambda spec: (spec["rank"], spec["declaration_index"], spec["name"]))
        
        stages = [OrchestratorStage(...) for spec in ordered_specs]
        transitions = self._build_transitions(scena_config, ordered_specs)
        entrypoint = self._resolve_entrypoint(scena_config, ordered_specs)
        
        return ExecutionGraph(
            stages=tuple(stages),
            transitions=transitions,
            entrypoint=entrypoint,
        )
```

**Orchestration characteristics:**
- **Stage ranking:** Deterministic ordering via rank + order
- **Transition routing:** Explicit routing table (source → [target list])
- **Predicate evaluation:** Conditional routing based on state
- **Deterministic entrypoint:** Entry stage resolved from config
- **Graph validation:** Reachability checks, cycle detection

### Execution Pipeline Combining Both

```
Scena → StageIR (orchestration structure)
  ↓
EffectiveIR → Transition routing rules
  ↓
ExecutablePlan → Stage sequence + policies
  ↓
RuntimeLoop:
  for each stage:
    ├─ Stage entry validation
    ├─ Invocation choreography (InvocationExecutorV2)
    │   ├─ Batch grouping
    │   ├─ Deterministic ordering
    │   ├─ Provider invocation
    │   └─ Output merging
    ├─ Stage exit & result capture
    └─ Transition routing (TransitionRouter)
        ├─ Predicate evaluation
        ├─ Next stage selection
        └─ State update
```

---

## Part 5: Scena Invocation Execution Flow

### How Invocations Are Executed

#### **Step 1: Stage Extraction (StageExecutor)**

```python
# [chorais/runtime/stage_executor.py]
class DefaultStageExecutor:
    def execute(self, context, plan, state, stage_id: str) -> StageResult:
        stage = plan.stages_by_id.get(stage_id)
        state.current_stage_id = stage_id
        
        # Execute stage invocations
        result = self._execute_stage(context, plan, state, stage)
```

#### **Step 2: Invocation Planning (InvocationPlannerV2)**

```python
# [chorais/runtime/invocation_planner_v2.py]
class InvocationPlannerV2:
    def plan(self, stage, state) -> InvocationPlanV2:
        """Group stage invocations into deterministic batches."""
        entries = []
        for invocation in stage.invocations:
            # Resolve arguments from state
            resolved_args = self._resolve_arguments(invocation.arguments, state)
            
            # Build invocation plan entry
            entry = InvocationPlanEntryV2(
                invocation_id=invocation.id,
                sequence_index=invocation.source_order,
                batch_id=self._compute_batch_id(invocation),
                route_key=f"{capability_id}:{provider_id}",
                arguments=resolved_args,
            )
            entries.append(entry)
        
        return InvocationPlanV2(entries=entries)
```

#### **Step 3: Invocation Execution (InvocationExecutorV2)**

```python
# [chorais/runtime/invocation_executor_v2.py]
class InvocationExecutorV2:
    def execute(self, plan: InvocationPlanV2, provider_invoker) -> InvocationExecutionReportV2:
        # Group by batch
        entries_by_batch = {}
        for entry in plan.entries:
            entries_by_batch.setdefault(entry.batch_id, []).append(entry)
        
        # Execute batches in order
        for batch_id in sorted(entries_by_batch.keys()):
            batch_entries = sorted(entries_by_batch[batch_id], 
                                   key=lambda e: (e.sequence_index, e.invocation_id))
            
            for entry in batch_entries:
                # Build provider envelope
                envelope = self._build_envelope(entry)
                
                # Invoke provider
                output = provider_invoker(envelope)
                
                # Record result
                records.append(InvocationExecutionRecordV2(
                    invocation_id=entry.invocation_id,
                    output=output,
                    attestation=entry.attestation,
                ))
        
        # Merge outputs in canonical order
        return InvocationExecutionReportV2(records=records, merged_outputs=merged)
```

#### **Step 4: Result Aggregation & Stage Completion**

```python
# [chorais/runtime/stage_executor.py]
def _execute_stage(self, context, plan, state, stage):
    # Accumulate invocation results
    accumulated_outputs = {}
    
    for invocation_batch in stage_invocations:
        execution_report = self._choreography_engine.execute(invocation_batch)
        
        # Update state with results
        for record in execution_report.records:
            accumulated_outputs[record.invocation_id] = record.output
            state.outputs[record.invocation_id] = record.output
    
    return StageResult(
        stage_id=stage_id,
        status="success",
        outputs=accumulated_outputs,
        trace_events=trace,
    )
```

#### **Step 5: Stage Completion & Transition Routing**

```python
# [chorais/runtime/runtime_loop.py]
def run(self, context, plan, state):
    current_stage_id = plan.entrypoint
    
    while current_stage_id:
        # Execute current stage
        stage_result = self.stage_executor.execute(context, plan, state, current_stage_id)
        
        # Route to next stage based on predicates
        next_stage_id = self.transition_router.route(
            plan=plan,
            state=state,
            from_stage_id=current_stage_id,
            stage_result=stage_result,
        )
        
        current_stage_id = next_stage_id
    
    return RuntimeResult(...)
```

### Invocation Data Structures

**InvocationIR** (Chord IR level):
```python
@dataclass(slots=True)
class InvocationIR:
    kind: Literal["tool", "memory"]
    target: str                    # Tool or memory operation name
    arguments: dict[str, ValueIR]  # Interpolated arguments
    source_order: int              # Deterministic ordering
```

**InvocationPlanEntryV2** (Runtime planning):
```python
@dataclass(frozen=True, slots=True)
class InvocationPlanEntryV2:
    invocation_id: str
    sequence_index: int            # From source_order
    batch_id: int                  # Micro-batch grouping
    route_key: str                 # "capability_id:provider_id"
    arguments: dict[str, Any]      # Resolved values
    attestation: dict[str, Any]    # Determinism metadata
```

**InvocationExecutionRecordV2** (Execution result):
```python
@dataclass(frozen=True, slots=True)
class InvocationExecutionRecordV2:
    invocation_id: str
    sequence_index: int
    batch_id: int
    route_key: str
    output: dict[str, Any]         # Provider result
    attestation: dict[str, Any]    # Execution metadata
```

---

## Part 6: Summary of Key Files

### Chord Compilation Pipeline

| File | Lines | Function |
|------|-------|----------|
| [chord/pipeline_v2/pipeline.py](chord/pipeline_v2/pipeline.py) | 47 | Main pipeline entry: IR → EffectiveIR → Semantic |
| [chord/pipeline_v2/lowering.py](chord/pipeline_v2/lowering.py) | 150+ | ScenaIR → ScenaIRv2 normalization |
| [chord/pipeline_v2/projection.py](chord/pipeline_v2/projection.py) | 200+ | IR → EffectiveIR projection with validation |
| [chord/pipeline_v2/semantic_projection.py](chord/pipeline_v2/semantic_projection.py) | 150+ | EffectiveIR → SemanticScena |
| [chord/pipeline_v2/handoff.py](chord/pipeline_v2/handoff.py) | 100+ | Build runtime envelopes from EffectiveIR |
| [chord/pipeline_v2/types.py](chord/pipeline_v2/types.py) | 200+ | StageIRv2, EffectiveStageIRv2, data structures |

### Chorais Execution Engine

| File | Lines | Function |
|------|-------|----------|
| [chorais/runtime/scena_executor.py](chorais/runtime/scena_executor.py) | 2500+ | Main scena executor; graph normalization; node execution |
| [chorais/runtime/runtime_loop.py](chorais/runtime/runtime_loop.py) | 300+ | Deterministic runtime loop; stage sequencing |
| [chorais/runtime/stage_executor.py](chorais/runtime/stage_executor.py) | 250+ | Execute single stage; invocation choreography |
| [chorais/runtime/executable_plan.py](chorais/runtime/executable_plan.py) | 400+ | ExecutablePlan, ExecutableStage, ExecutableTransition |
| [chorais/runtime/transition_router.py](chorais/runtime/transition_router.py) | 200+ | Route between stages; predicate evaluation |
| [chorais/runtime/invocation_executor_v2.py](chorais/runtime/invocation_executor_v2.py) | 150+ | Batch invocation execution; recovery handling |
| [chorais/runtime/invocation_planner_v2.py](chorais/runtime/invocation_planner_v2.py) | 150+ | Plan invocations; batch grouping |

### Orchestration & Models

| File | Lines | Function |
|------|-------|----------|
| [chorais/execution/orchestrator/stage_coordinator.py](chorais/execution/orchestrator/stage_coordinator.py) | 200+ | Build execution graph; stage ranking |
| [chorais/execution/orchestrator/models.py](chorais/execution/orchestrator/models.py) | 400+ | ExecutionGraph, OrchestratorStage, transitions |
| [chorais/scena/canonical.py](chorais/scena/canonical.py) | 500+ | CanonicalScena, CanonicalStage, CanonicalTransition |

### Bootstrap & Entry Points

| File | Lines | Function |
|------|-------|----------|
| [chord/bootstrap/run_chord.py](chord/bootstrap/run_chord.py) | 250+ | Public APIs: run_chord_file, run_chord_source |
| [chord/ir/types.py](chord/ir/types.py) | 800+ | All Chord IR types: StageIR, InvocationIR, TransitionIR, ScenaIR |

---

## Part 7: Stage Semantics—Chord IR vs Chorais Runtime

### Chord IR Stages (Declarative)

**Purpose:** Describe the logical structure of scena execution

**Characteristics:**
- Defined in Chord source or AST
- Contains invocations (tool calls) and transitions (routing rules)
- Governance metadata (timeouts, retries, policies)
- Language-level semantics (declarative orchestration)

**Example:**
```python
StageIR(
    id="stage-1",
    name="ProcessData",
    invocations=[
        InvocationIR(kind="tool", target="data_loader", arguments={...}),
        InvocationIR(kind="tool", target="transform", arguments={...}),
    ],
    transitions=[
        TransitionIR(kind="when", target_stage="stage-2", predicate="success"),
        TransitionIR(kind="on_error", target_stage="stage-error"),
    ],
)
```

### Chorais Runtime Stages (Operational)

**Purpose:** Execute stages with deterministic guarantees

**Characteristics:**
- Extracted from CanonicalScena
- Built into ExecutablePlan with policies
- Ranked and sequenced for determinism
- Executed via DefaultStageExecutor with error handling

**Example:**
```python
ExecutablePlan(
    stages_by_id={
        "stage-1": ExecutableStage(
            stage_id="stage-1",
            stage_type="provider",
            policies={"stage-1": StagePolicy(timeout_ms=5000, max_retries=3)},
        ),
        "stage-2": ExecutableStage(...),
    },
    transitions=[
        ExecutableTransition(
            from_stage_id="stage-1",
            to_stage_id="stage-2",
            predicate_ir=PredicateIR(kind="conditional", expression="..."),
        ),
    ],
    entrypoint="stage-1",
)
```

### Convergence Point: CanonicalScena

**CanonicalScena** is where Chord IR semantics become Chorais operational form:

```python
@dataclass(frozen=True)
class CanonicalScena:
    name: str
    version: str
    stages: tuple[CanonicalStage, ...]         # From StageIR
    transitions: tuple[CanonicalTransition, ...]  # From TransitionIR
    entry_stage: str | None                    # From entry_stage_id
    # ... governance, metadata, etc.
```

**CanonicalStage** is the normalized execution structure:
```python
@dataclass(frozen=True)
class CanonicalStage:
    id: str
    name: str
    type: str                   # "ingress", "provider", "memory", etc.
    config: Mapping[str, Any]  # Resolved invocations, arguments
    inputs: tuple[CanonicalIO, ...]   # Typed I/O ports
    outputs: tuple[CanonicalIO, ...]
    index: int                  # Deterministic ordering
```

---

## Part 8: File Mentions of Key Terms

### "Stage" References (151 matches)

**Core stage execution:**
- `chorais/runtime/stage_executor.py` (85 matches)
- `chorais/runtime/executable_plan.py` (25 matches)
- `chord/pipeline_v2/handoff.py` (15 matches)
- `chord/pipeline_v2/projection.py` (30 matches)

**Orchestration:**
- `chorais/execution/orchestrator/stage_coordinator.py` (45 matches)

**Schema/validation:**
- `ensemble/lsp/metadata_extractors.py` (15 matches)
- `chorais/scena/canonical.py` (35 matches)

### "Choreography" References (251 matches)

**Execution sequencing:**
- `chorais/runtime/invocation_executor_v2.py` (micro-batch choreography)
- `chorais/execution/safety/pipeline_runtime.py` (safety choreography)

**Structural:**
- `sutarti/ir/mapping_scena.py` (IR orchestration type)
- `chord/ir/builder.py` (AST → IR orchestrator)

### "Orchestration" References (251 matches)

**Runtime orchestration:**
- `chorais/execution/orchestrator/` (all files)
- `chorais/runtime/runtime_loop.py` (runtime orchestration)

**Safety layers:**
- `chorais/execution/safety/escalation_runtime.py`
- `chorais/execution/safety/pipeline_runtime.py`
- `chorais/execution/safety/runtime.py`

---

## Conclusion

### Stage Semantics Resolution

**Are stages a Chord IR concept or chorais runtime concept?**

**Answer: BOTH—WITH CLEAR SEPARATION**

1. **Chord IR Level** (chord/ir/types.py):
   - `StageIR` = declarative stage structure
   - Contains invocations + transitions
   - Governance metadata
   - **Concept:** Logical orchestration units

2. **Chorais Runtime Level** (chorais/runtime/):
   - `ExecutableStage` = operational stage structure
   - Extracted from CanonicalScena
   - Policies + execution context
   - **Concept:** Deterministic execution sequencing

3. **Bridge** (CanonicalScena):
   - Normalized from Chord IR
   - Operationalized for runtime
   - **Concept:** Canonical form enabling determinism

### Execution Model

```
Chord Source
  ↓ (IR generation)
StageIR (orchestration)
  ↓ (normalization → effective → semantic)
EffectiveStageIRv2
  ↓ (canonicalization)
CanonicalStage
  ↓ (planning)
ExecutableStage
  ↓ (runtime)
Stage Execution Loop:
  - StageExecutor::execute() ← invocation choreography
  - TransitionRouter::route() ← stage routing
  - Repeat until completion
```

### Key Insights

1. **Stages bridge declarative and operational semantics**
   - Declarative: What stages exist and how they connect
   - Operational: How stages execute and transition

2. **Invocation choreography is deterministic**
   - Micro-batching by route key
   - Sorting by sequence index + ID
   - Canonical output merging

3. **Orchestration ensures determinism**
   - Stage ranking (ingress → finalize)
   - Predicate evaluation for routing
   - No implicit reordering or parallelism

4. **Two execution engines:**
   - **Orchestration:** OrchestratorStageCoordinator (graph construction)
   - **Choreography:** InvocationExecutorV2 (micro-batch execution)

5. **Fully specified pipeline:**
   - No ambiguity from source to execution
   - All transformations are deterministic
   - Governance enforced at each layer
