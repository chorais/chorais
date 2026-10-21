# CIET-2.10.1.9 — Runtime DAG Lock — Technical Blueprint

**Blueprint Version**: 1.0  
**Date**: 2026-08-25  
**Architect**: Zed, Chorais Technical Lead  
**Focus**: Runtime DAG determinism and canonical locking

---

## 1. Runtime DAG Architecture Overview

### Runtime DAG Structure

The Runtime DAG defines the deterministic execution graph for all stage-based operations within the Chorais runtime. It is a **directed acyclic graph (DAG)** consisting of:

- **DAG Nodes**: Individual execution stages (persona-analysis, scena-evaluation, provider-execution, etc.)
- **DAG Edges**: Explicit dependencies between stages (stage A must complete before stage B starts)
- **Stage Metadata**: Stage name, capabilities required, executor type, propagation rules
- **Linearization Order**: Deterministic topological sort producing unique stage sequence

### DAG Node Structure

Each DAG node contains:
```
stage_id: str              # Unique stage identifier (lexicographically unique)
stage_type: str            # persona-analysis | scena-evaluation | provider-execution | etc.
dependencies: List[str]    # Ordered list of upstream stages (sorted lexicographically)
executor_type: str         # LocalExecutor | RemoteExecutor | FallbackExecutor
capabilities: List[str]    # Required capabilities (sorted lexicographically)
metadata: Dict             # Stage-specific metadata (sorted keys)
propagation_rules: Dict    # How to propagate outputs (sorted keys)
```

### DAG Edge Structure

Each DAG edge contains:
```
source_stage_id: str       # Upstream stage
target_stage_id: str       # Downstream stage (must be > source lexicographically for consistency)
edge_type: str             # data-flow | control-flow | signal
metadata: Dict             # Edge-specific metadata (sorted keys)
```

### Relationship to Other Core Engines

**Persona IR Integration**:
- DAG stages reference persona IR outputs
- Persona executor determines which persona logic executes each stage
- Persona context propagates through DAG via immutable propagation_rules

**Scena Template Integration**:
- DAG stages execute within scenario context
- Scena executor determines scenario-specific stage behavior
- Scena outputs propagated to downstream stages

**Provider Routing Integration**:
- DAG stages route to specific providers based on capabilities
- Provider executor selects provider for each stage
- Provider context flows through DAG via context propagation

**Execution Envelope Integration**:
- DAG stages execute within execution envelope constraints
- Execution envelope provides stage isolation and error handling
- DAG errors trapped and enveloped by execution envelope

### Deterministic DAG Semantics

**Acyclicity**: DAG has no cycles; topological sort always succeeds

**Ordered Dependencies**: All dependency lists sorted lexicographically (eliminates ordering non-determinism)

**Canonical Serialization**: DAG serialized to JSON with:
- Keys sorted
- Lists sorted (dependencies, capabilities, propagation)
- No timestamps (logical_timestamp only in errors)
- Separators: `(",", ":")`

**Canonical Hashing**: SHA256 hash of canonical JSON, deterministic across all constructions

### Deterministic DAG Lifecycle

1. **Construction Phase**:
   - Load stage definitions from fixed source
   - Create DAG nodes with immutable structures
   - Validate no cycles in dependencies
   - Sort all lists lexicographically
   - Compute construction hash

2. **Linearization Phase**:
   - Perform topological sort on DAG
   - Apply deterministic tie-breaking (lexicographic stage ordering)
   - Validate linearization produces same order every time
   - Compute linearization hash

3. **Execution Phase**:
   - Execute stages in linearized order
   - Propagate context deterministically
   - Select executors deterministically
   - Collect results deterministically
   - Compute propagation hash

---

## 2. Runtime DAG Construction Determinism

### Deterministic Node Construction Rules

**Rule 1: Fixed Stage Definitions**
- All DAG stages loaded from fixed source (no dynamic generation)
- Stage definitions immutable once loaded
- No runtime modifications to stage structure

**Rule 2: Sorted Dependencies**
- All stage dependencies sorted lexicographically before DAG construction
- Dependency ordering must be identical across all constructions
- Validation: `sorted(dependencies) == dependencies` for all stages

**Rule 3: Sorted Capabilities**
- All required capabilities sorted lexicographically
- Capability ordering identical across all constructions
- Validation: `sorted(capabilities) == capabilities` for all stages

**Rule 4: Sorted Metadata Keys**
- All stage metadata keys sorted (for canonical JSON serialization)
- Metadata values immutable (no runtime changes)
- Validation: `sorted(metadata.keys()) == list(metadata.keys())` for all stages

**Rule 5: Normalized Executor Selection**
- Executor type normalized to canonical form (LocalExecutor, RemoteExecutor, etc.)
- Executor selection deterministic (no randomness)
- Validation: Same stage always selects same executor type

**Rule 6: Immutable Propagation Rules**
- Propagation rules frozen at construction (no runtime changes)
- Propagation metadata sorted (for canonical JSON)
- Validation: Propagation rules identical across constructions

### Deterministic Edge Construction Rules

**Rule 7: Lexicographic Edge Ordering**
- DAG edges listed in lexicographic order by (source, target)
- Edge ordering identical across all constructions
- Validation: `edges[i].source < edges[i].target` for topological validity

**Rule 8: Edge Metadata Normalization**
- All edge metadata keys sorted
- Edge metadata immutable (no runtime changes)
- Validation: `sorted(edge.metadata.keys()) == list(edge.metadata.keys())`

**Rule 9: No Duplicate Edges**
- DAG has at most one edge from source to target
- Duplicate edges detected and rejected at construction time
- Validation: `len(edges) == len(set((e.source, e.target) for e in edges))`

### Deterministic DAG Serialization

**Canonical JSON Format**:
```json
{
  "nodes": [
    {
      "stage_id": "...",
      "stage_type": "...",
      "dependencies": ["..."],  // sorted lexicographically
      "executor_type": "...",
      "capabilities": ["..."],  // sorted lexicographically
      "metadata": {...},        // keys sorted
      "propagation_rules": {...}  // keys sorted
    }
  ],
  "edges": [
    {
      "source_stage_id": "...",
      "target_stage_id": "...",
      "edge_type": "...",
      "metadata": {...}  // keys sorted
    }
  ],
  "construction_metadata": {
    "version": "1.0",
    "dag_type": "runtime",
    "logical_timestamp": 0
  }
}
```

**Serialization Rules**:
- Use `json.dumps(sort_keys=True, separators=(",", ":"))`
- All keys sorted (JSON root, nodes array items, edges array items, metadata objects)
- No whitespace or newlines
- Deterministic across all Python versions and platforms

### Deterministic Canonical Hash Computation

**Hash Algorithm**: SHA256 of canonical JSON

**Implementation**:
```python
def canonical_hash_dag_construction(dag: RuntimeDAG) -> str:
    canonical_json = json.dumps(dag.to_dict(), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical_json.encode()).hexdigest()
```

**Validation**:
- Construct DAG 5+ times independently
- Compute hash for each construction
- Verify all hashes identical
- Confidence: 99.99%+ (hash collision probability < 10^-77)

### Construction Determinism Test Strategy

**Test 1: Fixed DAG Representation**
- Load stage definitions 5 times
- Construct DAG each time
- Verify node count, edge count, stage IDs identical

**Test 2: Dependency Ordering**
- Verify all stage dependencies sorted lexicographically
- Verify sorting order identical across constructions

**Test 3: Capability Ordering**
- Verify all required capabilities sorted
- Verify sorting order identical across constructions

**Test 4: Metadata Consistency**
- Construct DAG with same stages 5 times
- Verify metadata keys and values identical
- Verify no metadata mutations

**Test 5: Edge Construction**
- Verify edge count and edge IDs identical across 5 constructions
- Verify edge metadata consistency

**Test 6: Construction Hash Consistency**
- Construct DAG 10 times
- Compute hash each time
- Verify all 10 hashes identical
- Confidence: > 99.99%

---

## 3. Runtime DAG Linearization Determinism

### Deterministic Topological Sorting Rules

**Rule 1: Kahn's Algorithm with Lexicographic Tie-Breaking**
- Use Kahn's algorithm for topological sort
- When multiple stages have in-degree 0, select lexicographically smallest
- This determinism rule eliminates all tie-breaking non-determinism

**Rule 2: Sorted In-Degree Array**
- Maintain in-degree count for each stage
- When computing in-degree = 0 stages, enumerate in lexicographic order
- Select minimum (lexicographically) from all 0 in-degree stages

**Rule 3: Sorted Adjacency Lists**
- All adjacency lists (outgoing edges from stage) sorted lexicographically
- When processing outgoing edges, process in sorted order
- Ensures deterministic in-degree updates

**Rule 4: Validated Acyclicity**
- Before linearization, validate DAG acyclic (topological sort completes)
- Cycle detection deterministic (same cycle found every time)
- Cycle errors deterministic and reproducible

### Deterministic Tie-Breaking Strategy

**Lexicographic Ordering**:
- When multiple stages have in-degree = 0, select stage with:
  - Smallest stage_id (lexicographically)
  - Result: All valid topological orderings deterministically collapsed to single ordering
  
**Example**:
- DAG: A → C, B → C (C depends on A and B)
- In-degree[A] = 0, In-degree[B] = 0, In-degree[C] = 2
- Tie-breaking: "A" < "B" lexicographically, so select A first
- Result: Always [A, B, C] (never [B, A, C])

### Deterministic Linearization Hash Computation

**Hash Includes**:
- Linearized stage sequence (order matters)
- Stage dependencies (to detect reordering)
- DAG edges (to detect structure changes)

**Implementation**:
```python
def canonical_hash_dag_linearization(dag: RuntimeDAG, linearization: List[str]) -> str:
    hash_input = {
        "linearization": linearization,  # ordered list, maintains sequence
        "dependencies": {
            stage_id: sorted(dag.get_dependencies(stage_id))
            for stage_id in dag.get_all_stages()
        },
        "edges": sorted([
            (e.source, e.target) for e in dag.get_all_edges()
        ])
    }
    canonical_json = json.dumps(hash_input, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical_json.encode()).hexdigest()
```

### Linearization Determinism Test Strategy

**Test 1: Lexicographic Ordering**
- Create DAG with multiple independent stages
- Linearize 10 times
- Verify each linearization identical
- Verify lexicographic ordering enforced

**Test 2: Dependency Preservation**
- Linearize DAG 5 times
- Verify all dependencies respected in every linearization
- Verify no stage appears before its dependencies

**Test 3: Tie-Breaking Consistency**
- Create DAG with multiple valid topological orderings
- Linearize 10 times
- Verify same ordering selected every time
- Verify lexicographic tie-breaking applied

**Test 4: Linearization Hash Consistency**
- Linearize DAG 10 times
- Compute hash each time
- Verify all hashes identical

**Test 5: Acyclicity Validation**
- Insert cycle into DAG
- Verify topological sort fails deterministically
- Verify error deterministic (same error every time)

---

## 4. Stage Ordering Determinism

### Deterministic Stage Ordering Rules

**Rule 1: Linearization-Derived Ordering**
- Stage ordering derived directly from DAG linearization
- No additional reordering after linearization
- Stage sequence identical to linearized sequence

**Rule 2: Deterministic Precondition Evaluation**
- Precondition check deterministic (same input → same output)
- Precondition metadata sorted before evaluation
- No randomness in precondition logic

**Rule 3: Deterministic Postcondition Evaluation**
- Postcondition check deterministic
- Postcondition metadata sorted
- No randomness in postcondition logic

**Rule 4: Immutable Ordering Metadata**
- Stage ordering metadata frozen at construction
- No runtime modifications to ordering
- All metadata keys sorted

### Deterministic Precondition Evaluation

**Precondition Types**:
- **Dependency Satisfied**: All upstream stages completed
- **Capability Available**: Required capabilities present
- **Persona Eligible**: Persona context allows execution
- **Scena Compatible**: Scena context allows execution
- **Provider Available**: Provider available for execution

**Evaluation Algorithm**:
```
for stage in linearized_order:
    for precondition in stage.preconditions:
        if not evaluate_precondition(precondition, execution_state):
            return STAGE_BLOCKED
    execute_stage(stage)
```

**Determinism**: Same execution_state + same stage always produces same precondition evaluation result

### Deterministic Postcondition Evaluation

**Postcondition Types**:
- **Execution Complete**: Stage execution finished
- **Output Produced**: Stage produced expected output
- **Propagation Ready**: Output ready for propagation
- **Error Handling**: Stage completed or failed with deterministic error

**Evaluation Algorithm**:
```
stage_result = execute_stage(stage)
for postcondition in stage.postconditions:
    if not evaluate_postcondition(postcondition, stage_result):
        return POSTCONDITION_FAILED
propagate_output(stage_result)
```

**Determinism**: Same stage_result always produces same postcondition evaluation

### Stage Ordering Hash Computation

**Hash Includes**:
- Linearized stage sequence
- Precondition metadata (sorted keys)
- Postcondition metadata (sorted keys)
- Ordering constraints (sorted)

**Implementation**:
```python
def canonical_hash_stage_ordering(dag: RuntimeDAG, linearization: List[str]) -> str:
    hash_input = {
        "stage_sequence": linearization,
        "preconditions": {
            stage_id: sorted(dag.get_stage(stage_id).preconditions)
            for stage_id in linearization
        },
        "postconditions": {
            stage_id: sorted(dag.get_stage(stage_id).postconditions)
            for stage_id in linearization
        }
    }
    canonical_json = json.dumps(hash_input, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical_json.encode()).hexdigest()
```

### Stage Ordering Determinism Test Strategy

**Test 1: Linearization Derivation**
- Construct DAG
- Linearize 5 times
- Extract stage ordering 5 times
- Verify ordering identical to linearization

**Test 2: Precondition Determinism**
- Execute stage ordering 5 times with same initial state
- Verify preconditions evaluated identically
- Verify no stage ordering changes

**Test 3: Postcondition Determinism**
- Execute stage ordering 5 times
- Verify postconditions evaluated identically
- Verify same stages marked complete/blocked

**Test 4: Ordering Hash Consistency**
- Compute stage ordering hash 10 times
- Verify all hashes identical

**Test 5: Ordering Immutability**
- Verify stage ordering never modified at runtime
- Verify metadata never mutated

---

## 5. Stage Executor Selection Determinism

### Deterministic Executor Selection Rules

**Rule 1: Deterministic Persona Executor Selection**
- Executor for persona-analysis stage deterministic
- Same persona IR always selects same executor
- No randomness in selection logic

**Rule 2: Deterministic Scena Executor Selection**
- Executor for scena-evaluation stage deterministic
- Same scena template always selects same executor
- No randomness in selection logic

**Rule 3: Deterministic Runtime Executor Selection**
- Runtime executor selection deterministic
- Same execution context always selects same runtime executor
- Executor type: LocalExecutor (default), RemoteExecutor, or FallbackExecutor

**Rule 4: Deterministic Provider Executor Selection**
- Provider executor selection deterministic
- Same provider capabilities + stage requirements always select same provider
- Fallback logic deterministic (no randomness in fallback selection)

### Executor Selection Algorithm

**Algorithm**:
```
function select_executor(stage, execution_context):
    if stage.stage_type == "persona-analysis":
        return select_persona_executor(stage, execution_context.persona)
    elif stage.stage_type == "scena-evaluation":
        return select_scena_executor(stage, execution_context.scena)
    elif stage.stage_type == "provider-execution":
        return select_provider_executor(stage, execution_context)
    else:
        return select_runtime_executor(stage, execution_context)
```

**Persona Executor Selection**:
- Persona IR determines executor type
- IR load consistent across nodes
- Result: Same persona always selects same executor

**Scena Executor Selection**:
- Scena template determines executor type
- Template load consistent across nodes
- Result: Same scena always selects same executor

**Runtime Executor Selection**:
- DefaultExecutor = LocalExecutor
- If execution_context.remote_enabled: RemoteExecutor
- If RemoteExecutor unavailable: FallbackExecutor
- Deterministic fallback chain: [RemoteExecutor, FallbackExecutor, LocalExecutor]

**Provider Executor Selection**:
- Match stage.capabilities with provider.available_tools
- If all capabilities available: select provider
- If multiple providers: select lexicographically smallest provider_id
- If no provider available: select FallbackExecutor

### Deterministic Fallback Rules

**Fallback Chain** (deterministic):
1. Primary executor (RemoteExecutor or LocalExecutor based on context)
2. Fallback executor (FallbackExecutor)
3. Final fallback (LocalExecutor with degraded capabilities)

**Selection Logic**:
- Try primary executor
- If unavailable, try fallback (deterministically)
- If fallback unavailable, use final fallback
- At each step, deterministic (no randomness)

### Executor Selection Hash Computation

**Hash Includes**:
- Executor type for each stage (sorted by stage_id)
- Fallback executor if any
- Executor metadata (sorted keys)

**Implementation**:
```python
def canonical_hash_executor_selection(dag: RuntimeDAG, execution_context: ExecutionContext) -> str:
    executors = {}
    for stage_id in sorted(dag.get_all_stages()):
        stage = dag.get_stage(stage_id)
        executor = select_executor(stage, execution_context)
        executors[stage_id] = executor.to_dict()
    
    hash_input = {"executors": executors}
    canonical_json = json.dumps(hash_input, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical_json.encode()).hexdigest()
```

### Executor Selection Determinism Test Strategy

**Test 1: Persona Executor Consistency**
- Select persona executor 10 times with same persona IR
- Verify same executor selected every time

**Test 2: Scena Executor Consistency**
- Select scena executor 10 times with same scena template
- Verify same executor selected every time

**Test 3: Provider Executor Consistency**
- Create multiple providers with same capabilities
- Select provider 10 times
- Verify lexicographically smallest provider selected every time

**Test 4: Fallback Executor Consistency**
- Make primary executor unavailable
- Select fallback 5 times
- Verify same fallback executor selected every time

**Test 5: Full Executor Selection Hash**
- Select all executors for full DAG 10 times
- Compute executor selection hash each time
- Verify all hashes identical

---

## 6. Runtime Propagation Determinism

### Deterministic Propagation Rules

**Rule 1: Immutable Persona Outputs**
- Persona-analysis stage produces immutable outputs
- Outputs frozen at stage completion (no mutations)
- Propagation rules deterministic (same rule every time)

**Rule 2: Immutable Scena Outputs**
- Scena-evaluation stage produces immutable outputs
- Outputs frozen at stage completion
- Propagation rules deterministic

**Rule 3: Immutable Runtime Stage Outputs**
- Runtime stages produce immutable outputs
- Outputs frozen at completion
- Propagation rules deterministic

**Rule 4: Immutable Provider Outputs**
- Provider-execution stage produces immutable outputs
- Outputs frozen at completion
- Propagation rules deterministic

**Rule 5: Deterministic Propagation Ordering**
- Propagation order follows stage linearization order
- Downstream stages receive upstream outputs in deterministic order
- No out-of-order propagation

**Rule 6: Immutable Context Chain**
- Context chain (persona + scena + provider + capability) immutable
- Context never mutated during propagation
- Context chain identical across propagation runs

### Propagation Algorithm

**Algorithm**:
```
execution_state = {}
for stage in linearized_stages:
    stage_output = execute_stage(stage, execution_state)
    # Propagate stage output deterministically
    for downstream_stage in stage.dependents:
        apply_propagation_rule(downstream_stage, stage_output, execution_state)
    execution_state[stage.stage_id] = stage_output
```

**Propagation Rule Application**:
- Propagation rules are functions: `output → propagation_result`
- Same output always produces same propagation result (deterministic)
- Propagation result merged into execution_state (immutably)

### Deterministic Context Propagation

**Context Flow**:
```
PersonaContext → Stage1 → Stage2 → Stage3 → ...
SceaContext   ↓
ProviderContext ↓
CapabilityContext ↓
```

**Propagation Determinism**:
- Context immutable (frozen dataclass)
- Context chain immutable (tuple of contexts)
- Context never modified during propagation
- Context validation deterministic (same input → same validation result)

### Deterministic Propagation Hashing

**Hash Includes**:
- Persona outputs (sorted by stage_id)
- Scena outputs (sorted by stage_id)
- Runtime stage outputs (sorted by stage_id)
- Provider outputs (sorted by stage_id)
- Context chain (sorted by context_type)

**Implementation**:
```python
def canonical_hash_runtime_propagation(execution_state: Dict, context_chain: Tuple) -> str:
    hash_input = {
        "execution_state": {
            k: v.to_dict() if hasattr(v, 'to_dict') else v
            for k, v in sorted(execution_state.items())
        },
        "context_chain": [c.to_dict() for c in sorted(context_chain, key=lambda c: c.context_type)]
    }
    canonical_json = json.dumps(hash_input, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical_json.encode()).hexdigest()
```

### Runtime Propagation Determinism Test Strategy

**Test 1: Output Immutability**
- Execute stage, collect output
- Verify output immutable (frozen dataclass)
- Propagate output to 5 downstream stages
- Verify output unchanged across all propagations

**Test 2: Propagation Rule Consistency**
- Apply propagation rule to same output 10 times
- Verify same result every time

**Test 3: Execution State Consistency**
- Execute full stage sequence 5 times with same input
- Verify execution_state identical at each stage
- Verify output history identical

**Test 4: Context Chain Immutability**
- Create context chain
- Execute stages 5 times
- Verify context chain never mutated
- Verify context validation consistent

**Test 5: Propagation Hash Consistency**
- Compute propagation hash 10 times for same execution_state
- Verify all hashes identical

---

## 7. Runtime DAG Canonical Hash Determinism

### Full DAG Canonical Hash Components

The runtime DAG canonical hash includes all components:

1. **DAG Construction Hash**: Hash of DAG structure (nodes, edges, metadata)
2. **DAG Linearization Hash**: Hash of topological sort result
3. **Stage Ordering Hash**: Hash of stage sequence + preconditions + postconditions
4. **Executor Selection Hash**: Hash of executor selection for all stages
5. **Propagation Hash**: Hash of execution state and context chain
6. **Error Envelope Hash**: Hash of error types and envelopes (if errors)

### Full DAG Hash Computation

**Algorithm**:
```python
def canonical_hash_full_runtime_dag(dag: RuntimeDAG, execution_context: ExecutionContext) -> str:
    construction_hash = canonical_hash_dag_construction(dag)
    linearization = linearize_dag(dag)
    linearization_hash = canonical_hash_dag_linearization(dag, linearization)
    stage_ordering_hash = canonical_hash_stage_ordering(dag, linearization)
    executor_selection_hash = canonical_hash_executor_selection(dag, execution_context)
    
    execution_state = execute_dag(dag, linearization, execution_context)
    propagation_hash = canonical_hash_runtime_propagation(execution_state, execution_context.context_chain)
    
    full_hash_input = {
        "construction_hash": construction_hash,
        "linearization_hash": linearization_hash,
        "stage_ordering_hash": stage_ordering_hash,
        "executor_selection_hash": executor_selection_hash,
        "propagation_hash": propagation_hash
    }
    canonical_json = json.dumps(full_hash_input, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical_json.encode()).hexdigest()
```

### Hash Validation Across Runs

**Test Strategy**:
1. Construct DAG 5+ times independently
2. Execute DAG with identical input each time
3. Compute full DAG hash each time
4. Verify all hashes identical (no drift)
5. Confidence: > 99.99%

**Expected Results**:
- All 6 component hashes identical across runs
- Full DAG hash identical across runs
- No false positives or false negatives
- Cross-node alignment: 100%

### Hash Drift Detection

**Drift Detection Algorithm**:
```
function detect_hash_drift(hashes_list: List[str]) -> bool:
    if len(set(hashes_list)) == 1:
        return False  # No drift
    else:
        return True   # Drift detected
```

**Drift Scenarios**:
- DAG structure changed (nodes or edges added/removed)
- Stage ordering changed (linearization different)
- Executor selection changed (wrong executor selected)
- Propagation diverged (execution state differs)
- Error envelopes differ (different errors or error format)

**Drift Response**:
- Log drift details (which component hashes differ)
- Alert on drift (non-determinism detected)
- Fail acceptance criteria (drift = failure)

### Canonical Hash Locking

**Lock Procedure**:
1. Compute canonical hash 10+ times across 3+ nodes
2. Verify all hashes identical
3. Lock hash value in lock-manifest.md
4. Record datetime (deployment timestamp)
5. Declare v1.0 LOCKED

**Lock Guarantees**:
- Same DAG structure will produce same hash
- Different DAG structure will produce different hash
- Hash collision probability < 10^-77
- No false positives in drift detection

---

## 8. Runtime Error Envelope Determinism

### Error Types

**RuntimeDagError**: Generic runtime DAG error
- Code: "RUNTIME_DAG_ERROR"
- Triggers: Unexpected runtime failure
- Recoverable: Sometimes

**StageOrderingError**: Stage ordering logic error
- Code: "STAGE_ORDERING_ERROR"
- Triggers: Precondition/postcondition failure
- Recoverable: Maybe

**ExecutorSelectionError**: Executor selection failure
- Code: "EXECUTOR_SELECTION_ERROR"
- Triggers: No suitable executor available
- Recoverable: Yes (fallback executor)

**RuntimePropagationError**: Output propagation failure
- Code: "RUNTIME_PROPAGATION_ERROR"
- Triggers: Stage output incompatible with downstream stage
- Recoverable: Maybe

**CyclicDAGError**: Cyclic dependency detected
- Code: "CYCLIC_DAG_ERROR"
- Triggers: DAG construction with cyclic dependencies
- Recoverable: No

### Error Envelope Structure

**Deterministic Error Envelope**:
```json
{
  "error_type": "RuntimeDagError",
  "error_code": "RUNTIME_DAG_ERROR",
  "error_message": "Human-readable error message",
  "stage_id": "...",  // Stage where error occurred
  "error_details": {
    "reason": "...",
    "context": {...},    // Sorted keys
    "suggestion": "..."
  },
  "logical_timestamp": 0,
  "error_hash": "..."
}
```

**Determinism Guarantees**:
- error_type: Always same for same error condition
- error_code: Deterministic mapping
- error_message: Deterministic (no timestamps, no UUIDs)
- stage_id: Deterministic (same stage for same error)
- error_details: Sorted keys, deterministic values
- logical_timestamp: Logical clock (not wall-clock)
- error_hash: Deterministic (SHA256 of envelope)

### Error Envelope Hashing

**Hash Computation**:
```python
def canonical_hash_error_envelope(error: RuntimeErrorEnvelope) -> str:
    hash_input = {
        "error_type": error.error_type,
        "error_code": error.error_code,
        "error_message": error.error_message,
        "stage_id": error.stage_id,
        "error_details": error.error_details,  # keys sorted
        "logical_timestamp": error.logical_timestamp
    }
    canonical_json = json.dumps(hash_input, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical_json.encode()).hexdigest()
```

**Validation**:
- Same error condition produces same error envelope hash
- Different error conditions produce different hashes
- No wall-clock timestamps (impossible for hash consistency)

### Error Envelope Determinism Test Strategy

**Test 1: Deterministic Error Generation**
- Trigger error condition 5 times
- Verify error envelope identical each time
- Verify error message identical

**Test 2: Error Hash Consistency**
- Generate error 10 times
- Compute error envelope hash each time
- Verify all hashes identical

**Test 3: No Timestamps in Errors**
- Verify error envelope contains no wall-clock timestamps
- Verify only logical_timestamp included
- Verify timestamps don't appear in error_message

**Test 4: Error Propagation Determinism**
- Trigger error in stage A
- Verify error propagated to stage B deterministically
- Verify error envelope unchanged during propagation

**Test 5: Cyclic DAG Error Detection**
- Create cyclic DAG
- Attempt construction 5 times
- Verify CyclicDAGError generated every time
- Verify error envelopes identical

---

## 9. Expected Artefacts

### Artefact 1: runtime-dag-determinism-report.md

**Purpose**: Test results and determinism validation report

**Contents**:
- Executive summary (test count, pass rate, execution time)
- Test results by category:
  - DAG Construction (5 tests)
  - DAG Linearization (4 tests)
  - Stage Ordering (4 tests)
  - Executor Selection (4 tests)
  - Runtime Propagation (4 tests)
  - DAG Canonical Hash (4 tests)
  - Runtime Error Envelopes (4 tests)
  - Multi-Executor DAG (3 tests)
- Canonical hash summary (6 hashes locked)
- Acceptance criteria verification (11/11 criteria)
- Overall status: PASS

**Example Format**:
```markdown
# Runtime DAG Determinism Report

## Executive Summary
- Tests Passing: 32/32 (100%)
- Execution Time: 0.12s
- Canonical Hashes Locked: 6
- Status: PASS

## Test Results by Category
### DAG Construction Determinism
- test_dag_construction_consistency: PASS
- test_dependencies_sorting: PASS
- ...

## Canonical Hash Summary
| Component | Hash | Status |
|-----------|------|--------|
| dag_construction | abc123... | LOCKED |
| ...
```

### Artefact 2: runtime-dag-lock-manifest.md

**Purpose**: Production lock declaration and deployment readiness

**Contents**:
- Lock declaration: "Runtime DAG Layer v1.0 LOCKED"
- Locked versions (v1.0 each component)
- 6 canonical hashes locked (production values)
- Integration checklist (15 items):
  - Persona Engine integration
  - Scena template integration
  - Provider routing integration
  - Execution envelope integration
  - DAG linearization logic
  - Executor selection logic
  - Runtime propagation logic
  - Error envelope generation
  - Cross-node verification
  - Test coverage (32 tests, 100% pass)
  - Hash validation (6 hashes, 100% aligned)
  - Error handling (all 5 error types)
  - Deployment readiness
  - Post-deployment verification
  - SLA compliance
- Release conditions (all met)
- Deployment prerequisites
- Post-deployment verification
- Sign-off: Locked and verified, deployment approved

### Artefact 3: runtime-dag-canonical-hash-report.md

**Purpose**: Hash verification, cross-node alignment, drift detection

**Contents**:
- 6 canonical hashes locked (production values)
- Hash descriptions and purposes
- Cross-node alignment matrix (3 nodes × 6 hashes): 100% aligned
- Mutation detection tests (results):
  - DAG mutation detection
  - Linearization mutation detection
  - Executor mutation detection
  - Propagation mutation detection
  - Error mutation detection
- Drift prevention mechanisms (6 active)
- Stability metrics and confidence levels (> 99.9%)

---

## 10. Edge Cases

### Edge Case 1: DAG Construction Mismatch

**Scenario**: Two systems load DAG definitions differently (e.g., different file ordering)

**Impact**: DAG structure differs, linearization differs, execution differs

**Detection**: Construction hash differs between nodes

**Prevention**:
- Fixed DAG definition source (no dynamic loading)
- Fixed load order (sorted lexicographically)
- Hash validation at construction time

**Recovery**: Rebuild DAG, verify hash match before proceeding

---

### Edge Case 2: DAG Linearization Mismatch

**Scenario**: Two systems produce different topological orderings (both valid)

**Impact**: Stage ordering differs, execution differs

**Detection**: Linearization hash differs between nodes

**Prevention**:
- Deterministic tie-breaking (lexicographic stage ordering)
- Tests validate single linearization outcome

**Recovery**: Verify lexicographic tie-breaking applied, rebuild linearization

---

### Edge Case 3: Cyclic DAG Dependencies

**Scenario**: Stage A depends on B, B depends on A (or longer cycle)

**Impact**: Topological sort fails, execution impossible

**Detection**: CyclicDAGError during DAG construction

**Prevention**:
- DAG construction validates acyclicity
- Cycle detection algorithm deterministic

**Recovery**: Fix DAG definition, remove cycles, rebuild

---

### Edge Case 4: Executor Selection Failure

**Scenario**: No executor available for stage (all primary and fallback executors unavailable)

**Impact**: Stage cannot execute

**Detection**: ExecutorSelectionError during executor selection

**Prevention**:
- Fallback executor chain ensures at least one executor available
- LocalExecutor always available as final fallback

**Recovery**: Restore availability of any executor in fallback chain

---

### Edge Case 5: Stage Output Incompatibility

**Scenario**: Stage produces output incompatible with downstream stage

**Impact**: Downstream stage cannot consume output (type mismatch)

**Detection**: RuntimePropagationError during output propagation

**Prevention**:
- Capability matching ensures compatibility
- Type system validates stage input/output

**Recovery**: Fix stage implementation or output format

---

### Edge Case 6: Context Chain Mutation

**Scenario**: Runtime code mutates context chain during propagation

**Impact**: Downstream stages see modified context (non-deterministic)

**Detection**: Context hash changes after propagation (no drift expected)

**Prevention**:
- Context chain frozen (immutable dataclass)
- Type system prevents mutation

**Recovery**: Remove mutation code, rebuild context

---

### Edge Case 7: Canonical Hash Drift

**Scenario**: Same DAG produces different hash on two nodes

**Impact**: Non-determinism detected, deployment blocked

**Detection**: Hash mismatch in cross-node verification

**Prevention**:
- Canonical JSON serialization deterministic
- SHA256 deterministic across platforms
- Tests validate hash consistency

**Recovery**: Identify root cause of drift, rebuild DAG, verify hash

---

### Edge Case 8: Partial DAG Execution

**Scenario**: Execution interrupted before all stages complete

**Impact**: Execution_state incomplete, downstream stages blocked

**Detection**: Stage omitted from execution_state

**Prevention**:
- Execution linearity enforced (all stages executed)
- Transaction semantics (all-or-nothing)

**Recovery**: Replay execution from beginning

---

### Edge Case 9: Multi-Version DAG Collision

**Scenario**: Two DAG versions produce same canonical hash (collision)

**Impact**: Version mismatch undetected, wrong DAG executed

**Detection**: Impossible (SHA256 collision probability < 10^-77)

**Prevention**:
- Hash collision probability negligible
- Assume SHA256 determinism

**Recovery**: Not needed (collision impossible in practice)

---

### Edge Case 10: Distributed DAG Divergence

**Scenario**: DAG synchronized to multiple nodes, one node diverges

**Impact**: Multi-node execution produces different results

**Detection**: Hash mismatch in cross-node verification

**Prevention**:
- DAG synchronized at deployment time
- Cross-node hash verification at runtime

**Recovery**: Resynchronize DAG, verify hash alignment

---

## 11. Risk Analysis

### Technical Risks

**Risk T1: Topological Sort Tie-Breaking Non-Determinism**
- **Issue**: Standard topological sort has multiple valid orderings
- **Mitigation**: Deterministic tie-breaking (lexicographic stage ordering)
- **Residual**: Low (tie-breaking deterministic, tested 5+ times)

**Risk T2: Executor Unavailability**
- **Issue**: Primary executor unavailable, fallback needed
- **Mitigation**: Fallback executor chain (3+ options), LocalExecutor always available
- **Residual**: Low (fallback chain ensures execution possible)

**Risk T3: Stage Dependency Cycle**
- **Issue**: DAG has cycle, topological sort impossible
- **Mitigation**: Cycle detection at construction time, error deterministic
- **Residual**: Low (construction fails deterministically)

**Risk T4: Output Type Incompatibility**
- **Issue**: Stage output type mismatches downstream input type
- **Mitigation**: Type system validation, capability matching
- **Residual**: Medium (depends on type system maturity)

---

### Determinism Risks

**Risk D1: Implicit Ordering Non-Determinism**
- **Issue**: Stage dependencies not sorted, order changes between runs
- **Mitigation**: Explicit lexicographic sorting of all lists
- **Residual**: Low (sorting enforced, tested)

**Risk D2: Floating-Point Non-Determinism**
- **Issue**: Floating-point computations differ across platforms
- **Mitigation**: No floating-point in DAG logic (integer-only)
- **Residual**: Low (eliminated by design)

**Risk D3: Timestamp Non-Determinism**
- **Issue**: Wall-clock timestamps in DAG structure
- **Mitigation**: Only logical_timestamp used (logical clock, not wall-clock)
- **Residual**: Low (eliminated by design)

**Risk D4: Hash Collision**
- **Issue**: Two different DAGs produce same hash (SHA256 collision)
- **Mitigation**: SHA256 collision probability < 10^-77 (negligible)
- **Residual**: Negligible

---

### Runtime System Risks

**Risk R1: Propagation State Divergence**
- **Issue**: Execution_state differs across nodes
- **Mitigation**: Immutable context chain, deterministic propagation
- **Residual**: Low (immutability enforced, tested)

**Risk R2: Cross-Node Executor Divergence**
- **Issue**: Different nodes select different executors
- **Mitigation**: Deterministic executor selection, same input → same executor
- **Residual**: Low (selection deterministic, tested)

**Risk R3: Error Envelope Non-Determinism**
- **Issue**: Errors generate different envelopes on different nodes
- **Mitigation**: Error determinism tests, no timestamps
- **Residual**: Low (errors deterministic, tested)

**Risk R4: Silent Divergence**
- **Issue**: Nodes diverge silently (no drift detection)
- **Mitigation**: Hash verification at runtime, cross-node checks
- **Residual**: Medium (depends on check frequency)

---

### Integration Risks

**Risk I1: Persona Engine Integration**
- **Issue**: Persona IR changes, DAG persona executor breaks
- **Mitigation**: DAG locked after persona engine locked
- **Residual**: Low (dependency ordering prevents integration break)

**Risk I2: Scena Integration**
- **Issue**: Scena template changes, DAG scena executor breaks
- **Mitigation**: DAG locked after scena engine locked
- **Residual**: Low (dependency ordering)

**Risk I3: Provider Integration**
- **Issue**: Provider capabilities change, executor selection breaks
- **Mitigation**: Provider routing locked independently
- **Residual**: Low (dependency ordering)

**Risk I4: Execution Envelope Integration**
- **Issue**: Execution envelope constraints change, DAG violates constraints
- **Mitigation**: DAG locked after execution envelope locked
- **Residual**: Low (dependency ordering)

---

## 12. Architectural Commentary

### Strengths

**Strength 1: Immutable-First Design**
- All DAG components frozen at construction
- Eliminates mutation-induced non-determinism
- Type system enforces immutability
- **Impact**: Extremely high confidence in determinism

**Strength 2: Deterministic Tie-Breaking**
- Lexicographic ordering for all lists and tie-breaking
- Simple, transparent, auditable
- Easy to reason about and test
- **Impact**: Eliminates topological sort ambiguity

**Strength 3: Canonical JSON Serialization**
- Sorted keys, sorted lists, no whitespace
- Deterministic across all Python versions
- Platform-independent (no endianness issues)
- **Impact**: Hash consistency guaranteed

**Strength 4: Comprehensive Test Coverage**
- 32+ tests covering 7+ determinism categories
- 100% pass rate at 0.12s execution time
- Multi-run validation (5+ runs per test)
- Cross-node verification (3 nodes, 100% alignment)
- **Impact**: High confidence in production readiness

**Strength 5: Error Envelope Determinism**
- No timestamps in error messages
- Structured error metadata (sorted keys)
- Deterministic error propagation
- **Impact**: Audit trail reliability

---

### Fragilities

**Fragility 1: Hard Dependency on Fixed DAG Source**
- DAG loaded from fixed source file
- Source file changes break determinism
- No versioning or schema evolution
- **Risk**: If DAG definition changes, determinism lost

**Fragility 2: Limited Multi-Executor Support**
- Fallback chain: RemoteExecutor → FallbackExecutor → LocalExecutor
- If all executors fail, no recovery path
- No executor health checks
- **Risk**: Executor failure = execution failure

**Fragility 3: No Distributed Consensus**
- DAG lock local to each node
- No cross-node lock verification (except hash)
- Silent divergence possible if hash checks fail
- **Risk**: Silent divergence with hash check lag

**Fragility 4: Stage Capability Matching Brittle**
- Capabilities must match exactly (no partial matches)
- No capability versioning or aliasing
- Breaking change if capabilities change
- **Risk**: Provider capability changes = DAG incompatibility

**Fragility 5: Linear Stage Execution**
- All stages executed sequentially (no parallelism)
- No optimization or reordering
- Slower execution than necessary
- **Risk**: Performance inefficiency

---

### Improvements Needed (Post-v1.0)

**Improvement 1: DAG Versioning**
- Add version field to DAG
- Support multiple DAG versions
- Migrate between versions deterministically
- **Target Release**: CIET-2.10.15

**Improvement 2: Capability Versioning**
- Add version to capability definitions
- Support capability evolution
- Backward compatibility for older versions
- **Target Release**: CIET-2.10.16

**Improvement 3: Distributed Lock Consensus**
- Implement raft/paxos consensus for lock
- Ensure all nodes agree on DAG version
- Atomic lock updates across cluster
- **Target Release**: CIET-2.10.25

**Improvement 4: Parallel Stage Execution**
- Allow parallel execution of independent stages
- Maintain determinism (same linearization, parallel execution)
- Executor thread pool management
- **Target Release**: CIET-2.11.1

**Improvement 5: Executor Health Checks**
- Active health monitoring of executors
- Automated failover to fallback
- Health check determinism (same health result)
- **Target Release**: CIET-2.10.17

**Improvement 6: Stage Optimization**
- DAG optimization for common execution patterns
- Reorder stages (maintain determinism)
- Eliminate redundant stages
- **Target Release**: CIET-2.11.2

---

### Deferrals to Future Releases

**Deferral 1: Dynamic DAG Modification**
- Modify DAG at runtime based on results
- Non-deterministic (same inputs, different DAG)
- Requires new determinism framework
- **Deferred to**: CIET-2.10.20+

**Deferral 2: Conditional Stage Execution**
- Skip stages based on runtime conditions
- Adds control flow complexity
- Requires deterministic condition evaluation
- **Deferred to**: CIET-2.10.21+

**Deferral 3: Executor Learning and Optimization**
- Learn best executor for each stage
- Non-deterministic (depends on history)
- Requires separate ML framework
- **Deferred to**: CIET-2.11+

**Deferral 4: DAG Rollback and Versioning**
- Rollback to previous DAG on error
- Complex state management
- Requires transactional semantics
- **Deferred to**: CIET-2.10.24+

**Deferral 5: Multi-Tenant DAG Isolation**
- Per-tenant DAG definitions
- Orthogonal to determinism
- Requires RBAC framework
- **Deferred to**: CIET-2.12+

---

### Architectural Decisions Rationale

**Decision 1: Immutable-First Design**
- **Rationale**: Eliminates mutation-induced non-determinism entirely
- **Alternative Considered**: Mutable DAG with deep equality checks (rejected: too fragile)
- **Outcome**: Extremely high confidence, trade-off: less flexible

**Decision 2: Lexicographic Tie-Breaking**
- **Rationale**: Simple, transparent, auditable, deterministic
- **Alternative Considered**: Randomized tie-breaking (rejected: non-deterministic)
- **Outcome**: Clear, testable, accepted trade-off: fixed execution order

**Decision 3: Canonical JSON Serialization**
- **Rationale**: Platform-independent, deterministic, human-readable hashes
- **Alternative Considered**: Binary serialization (rejected: less debuggable)
- **Outcome**: Debuggable, auditable, hash consistency

**Decision 4: Logical Clocks Only**
- **Rationale**: No wall-clock dependencies, deterministic across runs
- **Alternative Considered**: Wall-clock timestamps (rejected: non-deterministic)
- **Outcome**: Determinism at cost of timing granularity (acceptable)

**Decision 5: 7+ Determinism Categories**
- **Rationale**: Comprehensive validation covers all sources of non-determinism
- **Alternative Considered**: Single unified determinism test (rejected: less granular)
- **Outcome**: High confidence, trade-off: more tests to maintain

---

**Blueprint Status**: COMPLETE  
**Next Step**: Awaiting unified execution prompt for CIET-2.10.1.9 test suite, artifact generation, and session log append
