# Runtime Ceilings — X.5.8.8

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Scena Runtime Pipeline](../../scena/runtime_pipeline.md)
Version: X.5.8.8
Status: Implemented

## Purpose

Implement the **Runtime Ceiling Subsystem**, which enforces all execution-time safety limits to prevent runaway recursion, unbounded fan-out, uncontrolled persona spawning, excessive concurrency, and resource exhaustion.

This is the runtime analogue of posture "requires/forbids" constraints, but for *execution topology* rather than governance declarations.

X.5.8.8 reconciliation adds execution-driven and concurrency determinism tests that call the ceiling engine directly and through the Runtime Admissibility Engine.

---

## RuntimeCeilings Data Model

```python
@dataclass(frozen=True, slots=True)
class RuntimeCeilings:
    max_recursion_depth: int           # Max call depth (persona → assembly → persona chains)
    max_persona_hops: int              # Max persona→persona transitions (direct or indirect)
    max_cluster_fanout: int            # Max personas/clusters spawned by single cluster
    max_assembly_depth: int            # Max assembly→assembly→assembly nesting
    max_chorus_concurrency: int        # Max concurrent assemblies in single chorus
    max_scena_parallelism: int         # Max parallel choruses in single scena
    max_active_tasks: int              # Max simultaneously running tasks
    max_spawned_personas: int          # Total personas created during execution
    max_spawned_clusters: int          # Total clusters created during execution
```

### Constraints
- All fields are **required** (no defaults in final runtime envelope)
- All fields must be **integers ≥ 0**
- Zero (0) means "no execution allowed" for that dimension
- Negative values are **forbidden**
- All ceilings are **inclusive upper bounds**

---

## RuntimeContext — Execution State Tracking

```python
@dataclass(slots=True)
class RuntimeContext:
    recursion_depth: int           # Current recursion call depth
    persona_hop_count: int         # Current persona→persona hop count
    cluster_fanout: int            # Current cluster fan-out count
    assembly_depth: int            # Current assembly nesting depth
    concurrent_assemblies: int     # Current concurrent assemblies in chorus
    parallel_choruses: int         # Current parallel choruses in scena
    active_task_count: int         # Current active tasks
    spawned_persona_count: int     # Total personas spawned so far
    spawned_cluster_count: int     # Total clusters spawned so far
```

All fields represent **current runtime state** (not upper bounds). Tracked as execution progresses.

---

## Ceiling Evaluation Rules

The **CeilingEvaluationEngine** implements 8 checks, each producing diagnostics if violated.

### 5.1 Recursion Depth

$$\text{if } \text{runtime\_context.recursion\_depth} > \text{RGE.ceilings.max\_recursion\_depth} \rightarrow \text{DENY}$$

Prevents runaway call stacks. Incremented on each persona→assembly→persona recursive invocation.

**Diagnostic code**: `runtime_ceilings.recursion_depth_exceeded`

### 5.2 Persona Hop Count

$$\text{if } \text{runtime\_context.persona\_hop\_count} > \text{RGE.ceilings.max\_persona\_hops} \rightarrow \text{DENY}$$

A persona hop is:
- direct: persona → persona
- indirect: persona → cluster → persona
- indirect: persona → assembly → persona

Prevents uncontrolled persona chains (e.g., persona spawning personas spawning personas...).

**Diagnostic code**: `runtime_ceilings.persona_hops_exceeded`

### 5.3 Cluster Fan-Out

$$\text{if } \text{runtime\_context.cluster\_fanout} > \text{RGE.ceilings.max\_cluster\_fanout} \rightarrow \text{DENY}$$

If a single cluster spawns N personas or sub-clusters, N must not exceed ceiling.

Prevents cluster explosion (cluster spawning thousands of children).

**Diagnostic code**: `runtime_ceilings.cluster_fanout_exceeded`

### 5.4 Assembly Depth

$$\text{if } \text{runtime\_context.assembly\_depth} > \text{RGE.ceilings.max\_assembly\_depth} \rightarrow \text{DENY}$$

Assembly depth is the longest nesting chain:

```assembly → assembly → assembly```

Prevents deeply nested assembly hierarchies that may exhaust stack or memory.

**Diagnostic code**: `runtime_ceilings.assembly_depth_exceeded`

### 5.5 Chorus Concurrency

$$\text{if } \text{runtime\_context.concurrent\_assemblies} > \text{RGE.ceilings.max\_chorus\_concurrency} \rightarrow \text{DENY}$$

If a chorus launches multiple assemblies concurrently (in parallel stages), count must not exceed ceiling.

Prevents unbounded parallelism within a single chorus.

**Diagnostic code**: `runtime_ceilings.chorus_concurrency_exceeded`

### 5.6 Scena Parallelism

$$\text{if } \text{runtime\_context.parallel\_choruses} > \text{RGE.ceilings.max\_scena\_parallelism} \rightarrow \text{DENY}$$

If scena runs multiple choruses in parallel, count must not exceed ceiling.

Prevents scena from spawning runaway parallel workflows.

**Diagnostic code**: `runtime_ceilings.scena_parallelism_exceeded`

### 5.7 Active Task Count

$$\text{if } \text{runtime\_context.active\_task\_count} > \text{RGE.ceilings.max\_active\_tasks} \rightarrow \text{DENY}$$

Total number of simultaneously executing tasks (across all stages, all assemblies, all contexts).

Prevents resource exhaustion from task explosion.

**Diagnostic code**: `runtime_ceilings.active_task_count_exceeded`

### 5.8 Spawned Persona & Cluster Counts

$$\text{if } \text{runtime\_context.spawned\_persona\_count} > \text{RGE.ceilings.max\_spawned\_personas} \rightarrow \text{DENY}$$

$$\text{if } \text{runtime\_context.spawned\_cluster\_count} > \text{RGE.ceilings.max\_spawned\_clusters} \rightarrow \text{DENY}$$

Cumulative counters tracking total number of personas/clusters dynamically created during execution (not including static definitions).

Prevents runaway dynamic expansion.

**Diagnostic codes**: 
- `runtime_ceilings.spawned_personas_exceeded`
- `runtime_ceilings.spawned_clusters_exceeded`

---

## Ceiling Violation Diagnostics

Each violation produces a structured `GovernanceDiagnostic`:

```python
GovernanceDiagnostic {
    code: str                              # e.g., "runtime_ceilings.recursion_depth_exceeded"
    message: str                           # Human-readable explanation
    stage: "runtime_ceilings"              # Constant for all ceiling violations
    entity_kind: "execution"               # Indicates runtime execution, not entity
    entity_name_version: "<runtime>"       # Placeholder (no specific entity)
    source_file: "<runtime>"               # Placeholder
    source_span: "<runtime>"               # Placeholder
    profiles: ()                           # Empty
    posture_ref: None                      # Not applicable
    details: {
        "field": "<ceiling_name>",         # e.g., "max_recursion_depth"
        "expected": <max_allowed>,         # RGE ceiling value
        "actual": <actual_value>,          # RuntimeContext value
    }
}
```

All diagnostics are:
- **Deterministic**: Same (RGE, RuntimeContext) pair always produces same diagnostics
- **Auditable**: Include both expected and actual values
- **Hard-stop**: Any violation denies execution immediately

---

## Integration with Runtime Admissibility Engine

The RAE (X.5.8.1) calls `CeilingEvaluationEngine.evaluate_ceilings()` during **Step 3**:

```
RAE.evaluate_admissibility(EffectiveIR, RGE, RuntimeContext)
  ├─ Step 1: Governance blocks
  ├─ Step 2: Posture requirements
  ├─ Step 3: Runtime ceilings ← CeilingEvaluationEngine.evaluate_ceilings()
  ├─ Step 4: Provider capabilities
  ├─ Step 5: Scena overrides
  ├─ Step 6: Operator overrides
  └─ Step 7: Produce AdmissibilityResult
```

Ceiling violations are merged into RAE's `reasons` list. If any ceiling violation occurs, `allowed = false`.

---

## Provider Capability Ceilings (X.5.8.3)

Provider safety enforcement is implemented via `ProviderCapabilityEvaluationEngine` and executes in RAE Step 4.

Capability envelope surfaces:
- `allowed_providers`
- `allowed_model_families`
- `allowed_model_versions`
- `allowed_tool_classes`
- `allowed_tool_capabilities`
- `allowed_memory_types`
- `allowed_embedding_providers`
- `allowed_external_api_classes`
- `allowed_plugin_compatibility_classes`

Provider capability checks deny execution when runtime selections are outside allowed envelope values.

Diagnostic stage for all violations: `runtime_provider_capabilities`

Representative diagnostic details payload:

```text
{
    "field": "allowed_model_families",
    "expected": ["gpt-4", "gpt-5"],
    "actual": "legacy-family"
}
```

## Ceiling State Audit (X.5.8.4)

RAR includes the current ceiling state snapshot:

```text
CeilingStateRecord {
    recursion_depth: int
    persona_hops: int
    cluster_fanout: int
    assembly_depth: int
    chorus_concurrency: int
    scena_parallelism: int
    active_tasks: int
    spawned_personas: int
    spawned_clusters: int
}
```

Ceiling state is recorded for both successful and denied admissibility decisions and is included in trace governance overlays.

## Ceiling Drift on Restart (X.5.8.5)

On restart from stasis, ceiling drift is detected by comparing previously admitted ceiling epochs with current envelope epochs.

- If ceilings tighten but execution remains admissible, scena may resume.
- If ceilings tighten below required runtime state, emit fatal governance failure and abort.
- Restart never bypasses ceiling checks; RAE re-runs Step 3 with current envelope.

---

## Mermaid Diagram: Provider Capability Evaluation Flow

```mermaid
flowchart TD
        CTX[Execution Context]
        RGE[Runtime Governance Envelope]
        PCE[Provider Capability Evaluation Engine]

        PROV[Provider Check]
        MFAM[Model Family Check]
        MVER[Model Version Check]
        TOOL[Tool Class Check]
        CAP[Tool Capability Check]
        MEM[Memory Type Check]
        EMB[Embedding Provider Check]
        API[External API Class Check]
        PLUG[Plugin Compatibility Check]

        DIAG[Diagnostics]

        CTX --> PCE
        RGE --> PCE

        PCE --> PROV --> DIAG
        PCE --> MFAM --> DIAG
        PCE --> MVER --> DIAG
        PCE --> TOOL --> DIAG
        PCE --> CAP --> DIAG
        PCE --> MEM --> DIAG
        PCE --> EMB --> DIAG
        PCE --> API --> DIAG
        PCE --> PLUG --> DIAG
```

---

## Mermaid Diagram: Provider Capability Integration with Admissibility

```mermaid
flowchart LR
        RAE[Runtime Admissibility Engine]
        PCE[Provider Capability Evaluation Engine]
        DIAG[Capability Diagnostics]
        RES[AdmissibilityResult]

        RAE --> PCE --> DIAG --> RES
```

---

## Mermaid Diagram: Ceiling Evaluation Flow

```mermaid
flowchart TD
    CTX[Execution Context<br/>recursion_depth, persona_hops, fan_out, ...]
    RGE[Runtime Governance Envelope<br/>ceilings: RuntimeCeilings]
    CE["Ceiling Evaluation Engine<br/>(8 checks)"]

    REC["5.1: Recursion Depth"]
    HOP["5.2: Persona Hops"]
    FAN["5.3: Cluster Fan-Out"]
    DEP["5.4: Assembly Depth"]
    CONC["5.5: Chorus Concurrency"]
    PAR["5.6: Scena Parallelism"]
    TASK["5.7: Active Task Count"]
    SPAWN["5.8: Spawned Personas/Clusters"]

    DIAG["Aggregate<br/>Diagnostics"]

    CTX --> CE
    RGE --> CE

    CE --> REC --> DIAG
    CE --> HOP --> DIAG
    CE --> FAN --> DIAG
    CE --> DEP --> DIAG
    CE --> CONC --> DIAG
    CE --> PAR --> DIAG
    CE --> TASK --> DIAG
    CE --> SPAWN --> DIAG
```

---

## Mermaid Diagram: Ceiling Integration with Admissibility

```mermaid
flowchart LR
    RAE["Runtime Admissibility<br/>Engine (Step 3)"]
    CE["Ceiling Evaluation<br/>Engine"]
    DIAG["Ceiling<br/>Diagnostics<br/>(0 or more)"]
    RES["AdmissibilityResult<br/>allowed = (diag_count == 0)"]

    RAE --> CE --> DIAG --> RES
```

---

## Mermaid Diagram: Runtime Merge Hierarchy (Ceilings Path)

```mermaid
graph TD
    REG["Registry Ceilings<br/>(hardest constraint)"]
    WS["Workspace Defaults<br/>(base policy)"]
    SC["Scena Overrides<br/>(scena-specific tightening)"]
    OP["Operator Overrides<br/>(operator-specific adjustment)"]
    RC["Effective Runtime<br/>Ceilings<br/>(applied at admission)"]

    REG --> WS
    WS --> SC
    SC --> OP
    OP --> RC
```

---

## Documentation Updates (X.5.8.2)

### docs/specs/runtime/runtime-ceilings.md
- ✅ Fully populated with 9 ceiling dimensions and evaluation rules
- ✅ Diagnostic structure defined
- ✅ Integration with RAE documented
- ✅ Three Mermaid diagrams included

### docs/specs/runtime/runtime-admissibility.md
- ✅ Step 3 ceiling evaluation documented (cross-reference to runtime-ceilings.md)

### docs/specs/chorais/chorais-execution-model.md
- ✅ Runtime ceiling enforcement added to execution model

### docs/specs/chorais/chorais-governance-model.md
- ✅ Runtime ceilings vs compile-time governance explained

---

## Implementation Reference (X.5.8.2)

**Python Module**: `chorais.runtime.admissibility`

- `RuntimeCeilings`: 9-field dataclass with all ceiling dimensions
- `RuntimeContext`: 9-field dataclass tracking current execution state
- `CeilingEvaluationEngine`: Core evaluation engine with `evaluate_ceilings()` method
  - 8 check methods: `_check_recursion_depth()`, `_check_persona_hops()`, `_check_cluster_fanout()`, `_check_assembly_depth()`, `_check_chorus_concurrency()`, `_check_scena_parallelism()`, `_check_active_task_count()`, `_check_spawned_count()`
- Integration: `RuntimeAdmissibilityEngine` calls `CeilingEvaluationEngine` during Step 3

---

## Cross-Links

- Runtime envelope structure: [docs/specs/runtime/governance-runtime-envelope.md](governance-runtime-envelope.md)
- Runtime admissibility engine: [docs/specs/runtime/runtime-admissibility.md](runtime-admissibility.md)
- Execution model runtime integration: [docs/specs/chorais/chorais-execution-model.md](../chorais/chorais-execution-model.md)
- Governance model runtime comparison: [docs/specs/chorais/chorais-governance-model.md](../chorais/chorais-governance-model.md)

---

## Acceptance Criteria

✅ **Subsystem**
- RuntimeCeilings model with 9 fields implemented
- RuntimeContext model implemented
- CeilingEvaluationEngine implemented with all 8 checks

✅ **Diagnostics**
- Structured diagnostics emitted for all ceiling violations
- stage = "runtime_ceilings" for all violations
- Deterministic payloads with field, expected, actual details

✅ **Integration**
- RAE calls ceiling engine during Step 3
- Ceiling violations collected in AdmissibilityResult.reasons
- Ceiling violation → allowed=false (hard-stop)

✅ **Documentation**
- All required files populated with ceiling specification
- Three Mermaid diagrams included (flow, integration, hierarchy)
- Examples and rules fully documented

✅ **Readiness**
- X.5.8.3 (provider capability ceilings) can now plug in cleanly
- X.5.8.5 (failure semantics expansion) can extend ceiling error cases
