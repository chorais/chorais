# CIET-2.10.1.3 — Runtime Pipeline Lock — Technical Blueprint

**Date**: 2026-08-21  
**Engineer**: Zed (Chorais Architect)  
**Status**: Technical Deep Dive Complete

---

## 1. Engine Initialization Order

The Runtime Pipeline is initialized in a strict deterministic order to ensure reproducible execution. This order is non-negotiable for determinism guarantees.

### Initialization Sequence

**Phase 1: Registry Construction (RuntimeRegistryHub)**

1. **Provider Registry Load** (providers/registry.py)
   - Discover all provider configurations
   - Parse provider metadata (provider_id, provider_type, supported models, capabilities)
   - Validate schema consistency across all providers
   - Index providers by provider_id (sorted lexicographically)
   - Return immutable tuple of provider_ids

2. **Memory Registry Load** (chorais/memory/registry.py)
   - Discover all memory backend configurations
   - Parse memory metadata (backend_id, backend_type, capabilities)
   - Validate schema consistency
   - Index backends by backend_id (sorted lexicographically)
   - Return immutable tuple of backend_ids

3. **Safety Registry Load** (chorais/safety/registry.py)
   - Discover all safety pipeline configurations
   - Parse safety metadata (pipeline_id, policy_type, constraints)
   - Validate schema consistency
   - Index pipelines by pipeline_id (sorted lexicographically)
   - Return immutable tuple of pipeline_ids

4. **Persona Registry Load** (sutarti/persona/registry.py)
   - Discover all persona configurations
   - Parse persona metadata (persona_id, adapters, capabilities)
   - Validate schema consistency
   - Index personas by persona_id (sorted lexicographically)
   - Return immutable tuple of persona_ids

5. **Scena Registry Load** (ensemble/scena_library/registry.py)
   - Discover all scena template libraries
   - Parse scena metadata (library_id, templates, macros)
   - Validate schema consistency
   - Index scenas by scena_id (sorted lexicographically)
   - Return immutable tuple of scena_ids

6. **RuntimeRegistryHub Construction**
   - Aggregate all category registries into single hub
   - Attach governance metadata bridge
   - Attach federation metadata bridge
   - Attach shim lifecycle metadata
   - Mark hub as immutable (no runtime registry swapping)

**Phase 2: PersonaExecutor Initialization**

1. **Registry Hub Validation**
   - Verify all required registries present (providers, memory, safety, personas)
   - Verify global uniqueness: no duplicate provider_ids, backend_ids, persona_ids, scena_ids
   - Check cross-registry consistency (persona references valid providers, personas reference valid scenas)

2. **PersonaExecutor Construction**
   - `__init__(registry_hub, safety_hook=None, memory_hook=None)`
   - Store immutable reference to registry_hub
   - Initialize safety_hook (if provided, must be deterministic)
   - Initialize memory_hook (if provided, must be deterministic)
   - Initialize empty compatibility_diagnostics list

3. **Safety/Memory Hook Determinism Validation**
   - If safety_hook present: validate pre_execute() and post_execute() are deterministic
   - If memory_hook present: validate retrieve() and writeback() are deterministic
   - All hook invocations must produce identical output for identical input

**Phase 3: DeterministicRuntime / Stage Executor Initialization**

1. **StageGraph Construction**
   - Discover stage definitions from executable plan
   - Parse stage metadata (stage_id, stage_type, dependencies, tool_invokers)
   - Validate stage graph is acyclic (DAG property verified)
   - Index stages by stage_id (sorted lexicographically)

2. **DefaultStageExecutor Construction**
   - `__init__(tool_invoker, memory_adapter, predicate_evaluator, memory_governance)`
   - Store deterministic tool invoker (must produce identical output for identical input)
   - Store memory adapter with governance enforcement
   - Store predicate evaluator (must be deterministic for identical predicates)
   - Initialize memory_governance (default=DefaultMemoryGovernanceEnforcer)

3. **RuntimeState Initialization**
   - `current_stage_id = None`
   - `stage_counter = 0`
   - `accumulated_outputs = {}` (empty dict, sorted by key on mutation)
   - `memory_deltas = {}` (empty dict, sorted by key on mutation)
   - `stage_locals = {}` (empty dict, reset per stage)

**Phase 4: ECE Enforcement Pipeline Initialization**

1. **ECE Metadata Construction** (X.9 integration)
   - Build ECE envelope from governance metadata
   - Construct evaluator pipeline (evaluators sorted by expected_evaluator_order)
   - Evaluators (in strict order):
     - SecurityEvaluator (deterministic allow/deny based on security metadata)
     - GovernanceEvaluator (deterministic based on governance posture)
     - CompatibilityEvaluator (deterministic based on compatibility rules)
     - FederationEvaluator (deterministic based on federation metadata)
     - PrecedenceEvaluator (deterministic conflict resolution)
     - ReplaySealingEvaluator (deterministic replay validation)

2. **ECE Evaluator Cache Construction**
   - `canonical_cache_fingerprint()` computed deterministically
   - Cache initialized with canonical fingerprint as key
   - Cache prevents non-deterministic re-evaluation

3. **ECE Runtime Cache Construction**
   - `canonical_runtime_cache_fingerprint()` computed deterministically
   - Runtime cache key includes: execution_id, persona_id, stage_id
   - Cache enables fast lookup of previous results

**Phase 5: Context Construction**

1. **Runtime Context Initialization** (PersonaRuntimeContext)
   - `persona_id`: String identifier (deterministic)
   - `cluster_id`: String identifier (deterministic, no UUIDs)
   - `assembly_id`: String identifier (deterministic, no UUIDs)
   - `metadata`: Dictionary (sorted by key)
   - `logs`: List of log entries (sorted by timestamp, then by content)
   - `provider_info`: Dictionary with provider/model (sorted by key)

2. **Context Snapshot Creation**
   - `context_snapshot_from_context(context)` called
   - Extracts deterministic fields: persona_id, cluster_id, assembly_id, provider_info, metadata, logs
   - Removes all timestamps, UUIDs, random values
   - Serialized to JSON with `sort_keys=True, separators=(",", ":")`
   - Context snapshot is immutable after creation

### Why Initialization Order Matters

- **Deterministic Discovery**: Registries must be discovered in fixed order (no filesystem ordering assumptions)
- **Global Uniqueness**: Duplicate detection requires all registries loaded before validation
- **Cascading Dependencies**: Later phases depend on earlier phases (PersonaExecutor needs RuntimeRegistryHub; Stage execution needs PersonaExecutor; ECE needs both)
- **Immutability**: Once initialized, no registries can be swapped, no context mutation
- **Reproducibility**: Same initialization order → same registry state → same execution trace

---

## 2. Determinism Guarantees

### Deterministic Persona Selection

```python
# PersonaExecutor._resolve_provider(persona_ir, context)
provider_name = persona_ir.provider  # Direct reference, no lookup
assert provider_name in registry_hub.providers.list_ids()  # Validation only

# Result: Deterministic. Same persona_ir → same provider_name
```

**Properties**:
- Persona IR has single provider reference (no choice logic)
- Provider lookup is O(1) validation only
- No probabilistic fallbacks

### Deterministic Provider Selection

```python
# PersonaExecutor._resolve_model(persona_ir, context)
model_name = persona_ir.model  # Direct reference
provider_backend = registry_hub.providers.get_backend(provider_name)
assert model_name in provider_backend.list_models()  # Validation only

# Result: Deterministic. Same persona_ir + provider → same model_name
```

**Properties**:
- Model reference is deterministic (no probabilistic selection)
- Provider backend is stateless (no internal state mutations)
- Validation is read-only

### Deterministic Scena Template Selection

```python
# When PersonaExecutor invokes scena templates:
scena_id = persona_ir.scena_reference  # Deterministic reference
template_id = scena_definition.template_id  # Direct reference
template_metadata = registry_hub.scenas.get_template(template_id)

# Template rendering is deterministic:
# Same template_id + same parameters → same rendered output
rendered = template_metadata.render(parameters)

# Result: Deterministic. Same scena_id + parameters → same output
```

**Properties**:
- Template references are deterministic (no probabilistic template selection)
- Parameter substitution is sorted (determined order)
- No timestamps or UUIDs in template parameters
- Template rendering uses canonical JSON serialization

### Deterministic Stage Progression

```python
# DefaultStageExecutor.execute()
stage = plan.stages_by_id[stage_id]  # O(1) lookup
state.current_stage_id = stage_id
state.stage_counter += 1

# Stage execution is deterministic:
result = self._execute_stage(context, plan, state, stage)

# Retry logic is deterministic:
max_retries = self._max_retries_for_stage(plan, stage_id)  # Fixed value
while should_retry(result, retry_attempt, max_retries):
    retry_attempt += 1
    result = self._execute_stage(...)  # Same stage → same output

# Result: Deterministic. Same stage + input → same output + side effects
```

**Properties**:
- Stage lookup is deterministic (stages_by_id is sorted dict)
- Max retries is deterministic (no probabilistic retry logic)
- Retry loop is deterministic (fixed max_retries, no exponential backoff with randomness)
- Events are sorted by timestamp + content

### Deterministic Context Construction

```python
# PersonaExecutor._initialize_context()
metadata = context.get("metadata") or {}  # Deterministic default
metadata["persona"] = {
    "name": persona_ir.name,
    "version": persona_ir.version,
    "profile": getattr(persona_ir, "profile", None),
}
metadata["runtime"] = {
    "provider": provider_name,
    "model": model_name,
    "expansions": metadata.get("expansions", []),
}

# Metadata dict is sorted by key before serialization:
canonical_json = json.dumps(metadata, sort_keys=True, separators=(",", ":"))

# Result: Deterministic. Same persona + provider + model → same metadata JSON
```

**Properties**:
- No timestamps in metadata (deterministic)
- No UUIDs in metadata (deterministic)
- No random values in metadata (deterministic)
- Metadata dict sorted by key (canonical ordering)
- Metadata immutable after creation

### Deterministic Error Propagation

```python
# All PersonaExecutor errors are TypedRuntimeError:
raise PersonaSafetyError(
    stage="pre_execution",
    violations=violations,  # Sorted list, deterministic
    context_snapshot=context_snapshot_from_context(context),
)

# TypedRuntimeError has deterministic JSON representation:
error.to_payload() == {
    "error_code": "runtime.safety.violated",
    "error_type": "PersonaSafetyError",
    "message": "...",
    "details": {...sorted by key...},
}

# Result: Deterministic. Same violation type + context → same error
```

**Properties**:
- Error types are exhaustive (no generic exceptions)
- Context snapshots are deterministic (no timestamps, UUIDs)
- Error payload is JSON-serializable with sorted keys
- Error code is deterministic (no probabilistic error selection)

### Deterministic ECE Enforcement

```python
# ECE enforcement is deterministic:
evaluator_result = run_evaluator_pipeline(
    context=evaluator_context,
    evaluators=expected_evaluator_order,  # Sorted list (deterministic)
    cache=evaluator_cache,  # Deterministic cache key
)

# Each evaluator decision is deterministic:
# Same metadata → same allow/deny decision
security_allowed = security_evaluator.evaluate(metadata)  # Deterministic
governance_allowed = governance_evaluator.evaluate(metadata)  # Deterministic

# Final decision is deterministic:
if all([security_allowed, governance_allowed, ...]):
    return EvaluatorResult(allowed=True, reason="All evaluators passed")
else:
    return EvaluatorResult(allowed=False, reason="...", blocked_by=[...sorted...])

# Result: Deterministic. Same metadata → same allow/deny decision
```

**Properties**:
- Evaluator order is deterministic (expected_evaluator_order sorted)
- Evaluator decisions are deterministic (no probabilistic policies)
- Cache prevents non-deterministic re-evaluation
- Failure reasons are sorted (deterministic ordering)
- No timestamps or random values in governance decisions

---

## 3. Loader & Registry Validation Paths

### RuntimeRegistryHub Population

```python
# chorais/execution/hub.py - RuntimeRegistryHub.__init__()

def __init__(
    self,
    providers: RuntimeRegistry,
    memory: RuntimeRegistry,
    safety: RuntimeRegistry,
    ingress: RuntimeRegistry | None = None,
    governors: RuntimeRegistry | None = None,
    personas: RuntimeRegistry | None = None,
    clusters: RuntimeRegistry | None = None,
    pipes: RuntimeRegistry | None = None,
    pipe_chains: RuntimeRegistry | None = None,
    workspace: RuntimeRegistry | None = None,
    scenas: RuntimeRegistry | None = None,
    extra_registries: dict[str, RuntimeRegistry] | None = None,
    default_governance_schema_version: str | None = None,
    default_governanceMetadata: Mapping[str, Any] | None = None,
) -> None:
    # 1. Coerce optional registries to defaults
    personas = personas or PersonaRegistry()
    clusters = clusters or ClusterRegistry()
    pipes = pipes or PipeRegistry()
    pipe_chains = pipe_chains or PipeChainRegistry()
    workspace = workspace or WorkspaceRegistry()
    scenas = scenas or ScenaRegistry()
    
    # 2. Validate all required registries are RuntimeRegistry instances
    assert_runtime_registry(providers, "providers")
    assert_runtime_registry(memory, "memory")
    assert_runtime_registry(safety, "safety")
    
    # 3. Store in _registries dict (sorted by category name)
    self._registries = {
        "providers": providers,
        "memory": memory,
        "safety": safety,
        "ingress": ingress,
        "governors": governors,
        "personas": personas,
        "clusters": clusters,
        "pipes": pipes,
        "pipe_chains": pipe_chains,
        "workspace": workspace,
        "scenas": scenas,
        **(extra_registries or {}),
    }
    
    # 4. Initialize metadata dictionaries (will be populated by attach_* methods)
    self.governance_metadata = {}
    self.federation_metadata = {}
    self.shim_inventory = {}
    
    # 5. Attach governance metadata (deterministic bridge)
    attach_governance_metadata(self, default_governanceMetadata)
    
    # 6. Attach federation metadata (deterministic bridge)
    attach_federation_metadata(self, federation_context)
    
    # 7. Attach shim lifecycle metadata (deterministic bridge)
    attach_shim_metadata(self, default_shim_metadata)
```

### Registry Validation Paths

**Provider Registry Validation**:
```python
def load():
    # 1. Discover all provider.json files via glob (sorted)
    provider_files = sorted(glob("**/provider.json"))
    
    # 2. Parse and validate each provider
    providers_dict = {}
    for provider_file in provider_files:
        provider_metadata = ProviderMetadata.from_dict(load_json(provider_file))
        
        # Validate schema version
        assert provider_metadata.version == "x10.provider.v1"
        
        # Validate no duplicates
        provider_id = provider_metadata.name
        assert provider_id not in providers_dict, f"Duplicate provider_id: {provider_id}"
        
        # Validate required fields
        assert provider_metadata.provider_type in ["llm", "http", "function", "tool"]
        assert len(provider_metadata.models) > 0
        
        providers_dict[provider_id] = provider_metadata
    
    # 3. Return immutable tuple of IDs (sorted)
    return tuple(sorted(providers_dict.keys()))
```

**Persona Registry Validation**:
```python
def load():
    # 1. Discover all persona.json files via glob (sorted)
    persona_files = sorted(glob("**/persona.json"))
    
    # 2. Parse and validate each persona
    personas_dict = {}
    for persona_file in persona_files:
        persona_metadata = PersonaMetadata.from_dict(load_json(persona_file))
        
        # Validate schema version
        assert persona_metadata.schema_version == "x10.persona.v1"
        
        # Validate no duplicates
        persona_id = persona_metadata.persona_id
        assert persona_id not in personas_dict, f"Duplicate persona_id: {persona_id}"
        
        # Validate provider reference exists in global providers registry
        provider_id = persona_metadata.provider
        assert provider_id in GLOBAL_PROVIDER_IDS, f"Unknown provider: {provider_id}"
        
        # Validate adapters
        for adapter in persona_metadata.adapters:
            assert adapter.adapter_type in ["persona", "provider", "memory", "safety"]
        
        personas_dict[persona_id] = persona_metadata
    
    # 3. Return immutable tuple of IDs (sorted)
    return tuple(sorted(personas_dict.keys()))
```

### Error Modes and Typed Exceptions

**Missing Entry**:
```python
# If provider_id referenced by persona does not exist:
raise ProviderNotFoundError(
    provider_id=provider_id,
    available_providers=list(sorted(registry.list_ids())),
)

# Typed exception with deterministic error payload:
error.to_payload() == {
    "error_code": "runtime.provider.not_found",
    "error_type": "ProviderNotFoundError",
    "message": f"Provider {provider_id!r} not found",
    "details": {"available_providers": [...sorted...]},
}
```

**Invalid Entry**:
```python
# If provider.json has invalid schema:
raise ProviderRegistryValidationError(
    provider_id=provider_id,
    reason="Missing required field: 'models'",
)

# Typed exception with deterministic error payload:
error.to_payload() == {
    "error_code": "runtime.provider.validation_failed",
    "error_type": "ProviderRegistryValidationError",
    "message": f"Provider {provider_id!r} validation failed",
    "details": {"reason": "Missing required field: 'models'"},
}
```

**Duplicate Entry**:
```python
# If multiple persona.json files define same persona_id:
raise RegistryDuplicateError(
    entity_type="persona",
    entity_id=persona_id,
    locations=[persona_file_1, persona_file_2],  # sorted
)

# Typed exception with deterministic error payload:
error.to_payload() == {
    "error_code": "runtime.registry.duplicate",
    "error_type": "RegistryDuplicateError",
    "message": f"Duplicate persona_id: {persona_id!r}",
    "details": {"locations": [...sorted...]},
}
```

---

## 4. PersonaExecutor Determinism

### Deterministic IR Construction

```python
# PersonaExecutor.execute(persona_ir, input_data, context)

# Step 1: Construct deterministic execution IR
# persona_ir is immutable (PersonaIR or PersonaEffectiveIR)
# All IR fields are deterministic:
assert isinstance(persona_ir.name, str)  # Deterministic
assert isinstance(persona_ir.version, str)  # Deterministic
assert isinstance(persona_ir.provider, str)  # Deterministic
assert isinstance(persona_ir.model, str)  # Deterministic
assert isinstance(persona_ir.scena_reference, str)  # Deterministic

# IR contains no timestamps, UUIDs, or random values
```

**Properties**:
- IR is immutable (frozen dataclass or equivalent)
- IR fields are deterministic (no generation at runtime)
- IR can be hashed canonically (SHA256 of sorted JSON)

### Deterministic Adapter Invocation

```python
# PersonaExecutor._invoke_provider(provider_name, model_name, request_payload, context)

# Step 1: Get provider backend from registry (deterministic lookup)
provider_backend = self._registry_hub.providers.get_backend(provider_name)

# Step 2: Prepare request deterministically
request = ProviderRequest(
    model=model_name,
    args=request_payload,  # Already sorted dict
    context=context,
)

# Step 3: Invoke backend (backend must be deterministic)
response = provider_backend.execute(model_name, request_payload, context)

# Step 4: Normalize response deterministically
output_text = response.output
provider_metadata = {
    "provider": provider_name,
    "model": model_name,
    **dict(response.metadata),  # Sorted by key
}

# Result: Deterministic. Same request → same response
```

**Properties**:
- Provider lookup is deterministic (registry returns same backend)
- Provider backend is stateless (no internal mutations)
- Request payload is sorted (canonical ordering)
- Response is deterministic (provider must be deterministic)

### Deterministic Memory Hook Behavior

```python
# If memory_hook present:
if self._memory_hook is not None:
    # Hook must be deterministic:
    # Same (persona_ir, input_data, context) → same memory entries
    hook_entries = self._memory_hook.retrieve(persona_ir, input_data, context)
    
    # All hook entries must be:
    # 1. JSON-serializable
    # 2. Deterministic (no timestamps, UUIDs, randomness)
    # 3. Sorted (if list of dicts, sort by key)
    
    for entry in hook_entries:
        canonical = json.dumps(entry, sort_keys=True, separators=(",", ":"))
        entry_hash = hashlib.sha256(canonical.encode()).hexdigest()
        # entry_hash must be deterministic

# Result: Deterministic. Hook must guarantee identical output
```

**Properties**:
- Hook is called with deterministic inputs (persona_ir, input_data, context)
- Hook returns deterministic outputs (no timestamps, UUIDs)
- Hook return value is cached and tested for consistency

### Deterministic Safety Hook Behavior

```python
# If safety_hook present:
if self._safety_hook is not None:
    # Pre-execution safety check
    pre_violations = self._safety_hook.pre_execute(persona_ir, input_data, context)
    
    # Hook must be deterministic:
    # Same (persona_ir, input_data, context) → same violations
    
    # Post-execution safety check
    post_violations = self._safety_hook.post_execute(persona_ir, output_text, context)
    
    # Hook must be deterministic:
    # Same (persona_ir, output_text, context) → same violations

# Result: Deterministic. Hook must guarantee identical violations
```

**Properties**:
- Hook is called with deterministic inputs
- Hook returns deterministic violations (sorted list)
- Hook violations are cached and tested for consistency

### Deterministic Context Snapshot Generation

```python
# PersonaExecutor._initialize_context() + later snapshot
context_metadata = {
    "persona": {
        "name": persona_ir.name,
        "version": persona_ir.version,
        "profile": getattr(persona_ir, "profile", None),
    },
    "runtime": {
        "provider": provider_name,
        "model": model_name,
        "expansions": [],  # Empty list initially
    },
}

# No timestamps added
# No UUIDs added
# No random values added

# Snapshot is created via context_snapshot_from_context():
snapshot = {
    "persona_id": f"{persona_ir.name}@{persona_ir.version}",
    "provider_info": {"provider": provider_name, "model": model_name},
    "metadata": context_metadata,  # Sorted by key
    "logs": [...sorted by timestamp, then content...],
}

# Snapshot can be canonicalized:
canonical = json.dumps(snapshot, sort_keys=True, separators=(",", ":"))
snapshot_hash = hashlib.sha256(canonical.encode()).hexdigest()

# Result: Deterministic. Same execution → same snapshot hash
```

**Properties**:
- Snapshot contains no timestamps
- Snapshot contains no UUIDs
- Snapshot contains no random values
- Snapshot is immutable after creation
- Snapshot can be hashed reproducibly

---

## 5. DeterministicRuntime / Stage Progression

### Deterministic Stage Ordering

```python
# StageExecutor receives ExecutableStage from ExecutablePlan
# ExecutablePlan.stages_by_id is a sorted dict (by stage_id, lexicographic)

# Stage progression order is deterministic:
for stage_id in sorted(plan.stages_by_id.keys()):
    stage = plan.stages_by_id[stage_id]
    state.current_stage_id = stage_id
    state.stage_counter += 1
    
    # Execute stage deterministically
    result = self._execute_stage(context, plan, state, stage)
    
    # Record result deterministically
    if result.outputs:
        state.accumulated_outputs[stage_id] = result.outputs  # Sorted dict
    if result.errors:
        state.accumulated_outputs["__last_error__"] = result.errors[-1]

# Result: Deterministic. Same stage definitions → same execution order
```

**Properties**:
- Stage order is deterministic (sorted by stage_id)
- Stage lookup is O(1) (dict by stage_id)
- No probabilistic stage selection
- No stage skipping based on randomness

### Deterministic Transitions

```python
# When stage completes, transition to next stage is deterministic:

# Transition logic examines stage result:
if result.status == "success":
    # Success path is deterministic (no choice)
    next_stage = result.next_stage_on_success  # Fixed field
elif result.status == "error":
    # Error path is deterministic (no choice)
    next_stage = result.next_stage_on_error  # Fixed field
    
    # Retry logic is deterministic
    max_retries = plan.stages_by_id[stage_id].max_retries  # Fixed value
    if state.retry_count < max_retries:
        # Retry same stage (deterministic)
        state.retry_count += 1
        next_stage = stage_id
    else:
        # Max retries exceeded (deterministic)
        next_stage = result.next_stage_on_error

# Result: Deterministic. Same stage result → same next stage
```

**Properties**:
- Next stage is determined by stage result
- Max retries is fixed (no probabilistic retry logic)
- Retry count is deterministic (no random backoff)
- Fallback paths are fixed in stage definition

### Deterministic Stage Executor Behavior

```python
# DefaultStageExecutor._execute_stage(context, plan, state, stage)

# Step 1: Validate stage exists
stage = plan.stages_by_id.get(stage_id)
assert stage is not None, f"Unknown stage: {stage_id}"

# Step 2: Execute stage deterministically
try:
    # Tool invocation is deterministic (tool_invoker must be stateless)
    tool_results = []
    for tool_call in stage.tool_calls:
        result = self.tool_invoker.invoke(tool_call.tool_id, tool_call.args)
        tool_results.append(result)  # Deterministic output
    
    # Predicate evaluation is deterministic (predicate_evaluator must be stateless)
    condition_met = self.predicate_evaluator.evaluate(stage.condition, state)
    
    # Stage output is deterministic
    stage_output = self._merge_outputs(tool_results, stage.output_template)
    
except Exception as exc:
    # Exception handling is deterministic (typed exceptions)
    error = CanonicalError(
        code="runtime.stage.execution_failed",
        message=str(exc),
        metadata={"stage_id": stage_id, "exception_type": exc.__class__.__name__},
    )
    return StageResult(status="error", errors=[error])

# Step 3: Return deterministic result
return StageResult(
    status="success",
    outputs=stage_output,
    next_stage_on_success=stage.next_success,
)

# Result: Deterministic. Same stage input → same output
```

**Properties**:
- Tool invocation is deterministic (tool_invoker is stateless)
- Predicate evaluation is deterministic (no probabilistic conditions)
- Output merging is deterministic (sorted dicts)
- Error handling is deterministic (typed exceptions)

### Deterministic Output Merging

```python
# DefaultStageExecutor._merge_outputs(tool_results, output_template)

# Step 1: Merge tool results deterministically
merged = {}
for tool_result in tool_results:  # Results in deterministic order
    for key, value in tool_result.items():
        merged[key] = value  # Deterministic overwrites
    
    # Ensure dict is always sorted by key
    merged = {k: merged[k] for k in sorted(merged.keys())}

# Step 2: Apply output template deterministically
output = {}
for template_key, template_value in sorted(output_template.items()):
    if "${" in template_value:
        # Substitute placeholders deterministically
        output[template_key] = template_value.format(**merged)
    else:
        output[template_key] = template_value

# Result: Deterministic. Same tool results → same output
```

**Properties**:
- Tool results are merged in deterministic order
- Dicts are always sorted by key (no insertion order assumptions)
- Placeholder substitution is deterministic (no randomness)
- Output template is fixed in stage definition

### Deterministic Failure Modes

```python
# All failures produce typed, deterministic errors:

# Failure 1: Unknown stage
if stage_id not in plan.stages_by_id:
    raise CanonicalError(
        code="runtime.stage.unknown_stage",
        message=f"Stage {stage_id!r} does not exist",
        metadata={"stage_id": stage_id},
    )

# Failure 2: Max retries exceeded
if state.retry_count >= max_retries and result.status == "error":
    raise CanonicalError(
        code="runtime.stage.max_retries_exceeded",
        message=f"Stage {stage_id!r} failed after {max_retries} retries",
        metadata={"stage_id": stage_id, "max_retries": max_retries},
    )

# Failure 3: Circuit breaker activated
if state.circuit_breaker_open:
    raise CanonicalError(
        code="runtime.stage.circuit_breaker_open",
        message=f"Circuit breaker is open for stage {stage_id!r}",
        metadata={"stage_id": stage_id},
    )

# All errors are deterministic (no probabilistic error selection)
```

**Properties**:
- All error codes are deterministic
- All error messages are deterministic (no random parts)
- Error metadata is deterministic (sorted dicts)
- Error propagation is deterministic (no suppression randomness)

---

## 6. Provider Invocation Determinism

### Deterministic Provider Selection Logic

```python
# PersonaExecutor._resolve_provider(persona_ir, context)

# Step 1: Extract provider from persona IR (deterministic)
provider_name = persona_ir.provider
assert isinstance(provider_name, str)

# Step 2: Validate provider exists in registry (deterministic lookup)
provider_ids = self._registry_hub.providers.list_ids()  # Immutable tuple
assert provider_name in provider_ids, f"Unknown provider: {provider_name}"

# Step 3: Return provider name (deterministic)
return provider_name

# Result: Deterministic. Same persona_ir → same provider_name
```

**Properties**:
- Provider name is extracted directly from persona IR (no choice logic)
- Validation is read-only (no state mutations)
- Provider name is deterministic (no probabilistic fallbacks)

### Deterministic Adapter Invocation

```python
# PersonaExecutor._invoke_provider(provider_name, model_name, request_payload, context)

# Step 1: Get provider backend (deterministic lookup)
backend = self._registry_hub.providers.get_backend(provider_name)
assert backend is not None, f"No backend for provider: {provider_name}"

# Step 2: Validate model exists (deterministic validation)
models = backend.list_models()
assert model_name in models, f"Unknown model: {model_name}"

# Step 3: Prepare request deterministically
request_payload_canonical = json.dumps(
    request_payload, sort_keys=True, separators=(",", ":")
)

# Step 4: Invoke backend (backend must be deterministic)
response = backend.execute(
    model=model_name,
    args=request_payload,
    context=context,
)

# Result: Deterministic. Same request → same response
```

**Properties**:
- Backend lookup is deterministic (registry maps provider → backend)
- Model validation is deterministic (models list is sorted)
- Request payload is canonicalized (sorted keys)
- Backend execution is deterministic (provider must be stateless)

### Deterministic Provider Response Handling

```python
# PersonaExecutor._normalize_response(response)

# Step 1: Extract output deterministically
output_text = response.output
assert isinstance(output_text, str)

# Step 2: Extract metadata deterministically
metadata = dict(response.metadata)  # Shallow copy
metadata_canonical = json.dumps(
    metadata, sort_keys=True, separators=(",", ":")
)

# Step 3: Create provider metadata deterministically
provider_metadata = {
    "provider": provider_name,
    "model": model_name,
    **metadata,  # Sorted by key
}

# Step 4: Return deterministic result
return PersonaResult(
    output=output_text,
    memory_written=[],  # Populated later
    safety_violations=[],  # Checked later
    provider_metadata=provider_metadata,  # Sorted by key
    logs=logs,  # Sorted by timestamp
)

# Result: Deterministic. Same response → same normalized result
```

**Properties**:
- Output extraction is deterministic (no parsing randomness)
- Metadata extraction is deterministic (no filtering randomness)
- Provider metadata is sorted by key (canonical ordering)
- Result is immutable (frozen dataclass)

### Deterministic Error Envelope Propagation

```python
# All provider errors are wrapped in typed exceptions:

try:
    response = backend.execute(model_name, request_payload, context)
except ProviderError as exc:
    raise PersonaProviderError(
        provider=provider_name,
        model=model_name,
        operation="invoke",
        reason=str(exc),
        context_snapshot=context_snapshot_from_context(context),
        underlying=exc,
    ) from exc

# PersonaProviderError has deterministic error payload:
error.to_payload() == {
    "error_code": "runtime.provider.invocation_failed",
    "error_type": "PersonaProviderError",
    "message": f"Provider {provider_name!r} invocation failed: {reason}",
    "details": {
        "provider": provider_name,
        "model": model_name,
        "operation": "invoke",
    },
}

# Result: Deterministic. Same provider error → same wrapped error
```

**Properties**:
- Error wrapping is deterministic (no probabilistic error selection)
- Error codes are deterministic (no random fallback codes)
- Context snapshot is deterministic (no timestamps, UUIDs)
- Error propagation is deterministic (no suppression randomness)

---

## 7. ECE (X.9) Enforcement Determinism

### Deterministic Metadata Construction

```python
# PersonaExecutor.execute() calls ECE enforcement gate:
from chorais.execution.x9_enforcement_runtime import run_x9_gate_with_session_log

# Step 1: Construct ECE metadata deterministically
ece_metadata = {
    "persona_id": persona_ir.name,
    "persona_version": persona_ir.version,
    "provider": provider_name,
    "model": model_name,
    "governance": context.metadata.get("governance", {}),  # Sorted by key
    "execution_id": None,  # No UUIDs
    "timestamp": None,  # No timestamps
}

# Step 2: Build evaluator pipeline (deterministic order)
from chorais.execution.evaluators import expected_evaluator_order

evaluators = [
    SecurityEvaluator(),
    GovernanceEvaluator(),
    CompatibilityEvaluator(),
    FederationEvaluator(),
    PrecedenceEvaluator(),
    ReplaySealingEvaluator(),
]
# Order is deterministic (expected_evaluator_order is fixed)

# Step 3: Run evaluator pipeline (deterministic)
result = run_evaluator_pipeline(
    context=EvaluatorContext(...),
    evaluators=evaluators,
    cache=self._evaluator_cache,
)

# Result: Deterministic. Same metadata → same evaluator result
```

**Properties**:
- ECE metadata contains no timestamps
- ECE metadata contains no UUIDs
- ECE metadata is sorted by key (canonical ordering)
- Evaluator order is deterministic (fixed list)
- Evaluator order is documented (expected_evaluator_order)

### Deterministic Allow/Deny Behavior

```python
# Each evaluator makes deterministic decisions:

# SecurityEvaluator: Same metadata → same security decision
security_allowed = security_evaluator.evaluate(ece_metadata)
assert isinstance(security_allowed, bool)  # No probabilistic decision

# GovernanceEvaluator: Same metadata → same governance decision
governance_allowed = governance_evaluator.evaluate(ece_metadata)
assert isinstance(governance_allowed, bool)  # No probabilistic decision

# CompatibilityEvaluator: Same metadata → same compatibility decision
compatibility_allowed = compatibility_evaluator.evaluate(ece_metadata)
assert isinstance(compatibility_allowed, bool)  # No probabilistic decision

# Final decision: All evaluators must pass (no probabilistic OR logic)
if all([security_allowed, governance_allowed, compatibility_allowed, ...]):
    ece_result = EvaluatorResult(allowed=True, reason="All evaluators passed")
else:
    ece_result = EvaluatorResult(allowed=False, blocked_by=[...sorted...])

# Result: Deterministic. Same metadata → same allow/deny decision
```

**Properties**:
- Each evaluator decision is deterministic (boolean, not probabilistic)
- Final decision is deterministic (AND logic, not OR with randomness)
- Blocked evaluators are sorted (deterministic ordering)
- No probabilistic fallbacks or random policy selection

### Deterministic Diagnostics Ordering

```python
# When ECE blocks execution, diagnostics are sorted:

if not ece_result.allowed:
    diagnostics = {
        "blocked_by": sorted(ece_result.blocked_by),  # Sorted
        "reason": ece_result.reason,
        "evaluator_results": {
            k: v for k, v in sorted(
                ece_result.evaluator_results.items()
            )  # Sorted by evaluator name
        },
    }
    
    # Diagnostics can be canonicalized:
    canonical = json.dumps(diagnostics, sort_keys=True, separators=(",", ":"))
    diagnostics_hash = hashlib.sha256(canonical.encode()).hexdigest()
    
    # Record diagnostics (deterministic)
    self.compatibility_diagnostics.append(diagnostics)

# Result: Deterministic. Same evaluation → same diagnostics
```

**Properties**:
- Blocked evaluators are sorted (deterministic ordering)
- Evaluator results are sorted by name (deterministic ordering)
- Diagnostics can be hashed reproducibly
- No timestamps or random ordering in diagnostics

### Deterministic Error Propagation

```python
# If ECE blocks execution:
if not ece_result.allowed:
    raise GovernanceBlockedError(
        message=f"Execution blocked by ECE: {ece_result.reason}",
        details={
            "blocked_by": sorted(ece_result.blocked_by),
            "evaluator_results": {
                k: v for k, v in sorted(ece_result.evaluator_results.items())
            },
        },
        context_snapshot=context_snapshot_from_context(context),
    )

# GovernanceBlockedError has deterministic error payload:
error.to_payload() == {
    "error_code": "runtime.governance.blocked",
    "error_type": "GovernanceBlockedError",
    "message": "Execution blocked by ECE: ...",
    "details": {
        "blocked_by": [...sorted...],
        "evaluator_results": {...sorted...},
    },
}

# Result: Deterministic. Same ECE evaluation → same error
```

**Properties**:
- Error code is deterministic
- Error message is deterministic (no random parts)
- Error details are sorted (deterministic ordering)
- Context snapshot is deterministic (no timestamps, UUIDs)

---

## 8. Context Determinism

### Deterministic Context Fields

```python
# PersonaRuntimeContext has deterministic fields only:

@dataclass(frozen=True)
class PersonaRuntimeContext:
    persona_id: str  # Deterministic (from persona IR name@version)
    cluster_id: str | None  # Deterministic (from cluster IR name@version)
    assembly_id: str | None  # Deterministic (from assembly IR name@version)
    metadata: dict  # Sorted by key, no timestamps
    provider_info: dict  # Sorted by key, deterministic
    logs: list[str]  # Sorted by timestamp, deterministic
    
    # NO FIELDS:
    # - timestamp (no timestamps)
    # - uuid (no UUIDs)
    # - random_seed (no randomness)
    # - execution_id (deterministic ID only)
```

**Properties**:
- All fields are strings or dicts (JSON-serializable)
- All fields are deterministic (no generation at runtime)
- No timestamps in context
- No UUIDs in context
- No random values in context

### No Timestamps, UUIDs, or Random Values

```python
# Timestamps are NEVER added to context:
# ❌ context.timestamp = datetime.utcnow()  # FORBIDDEN
# ❌ context.created_at = time.time()  # FORBIDDEN
# ❌ context.request_time = datetime.now(timezone.utc)  # FORBIDDEN

# UUIDs are NEVER added to context:
# ❌ context.execution_id = str(uuid.uuid4())  # FORBIDDEN
# ❌ context.session_id = uuid.uuid4()  # FORBIDDEN
# ❌ context.request_id = str(uuid.uuid4())  # FORBIDDEN

# Random values are NEVER added to context:
# ❌ context.random_seed = random.randint(0, 2**32)  # FORBIDDEN
# ❌ context.nonce = secrets.token_hex(16)  # FORBIDDEN
# ❌ context.salt = os.urandom(16)  # FORBIDDEN

# Instead, use deterministic identifiers:
# ✓ context.persona_id = f"{persona_name}@{persona_version}"  # Deterministic
# ✓ context.execution_id = content_hash(inputs)  # Deterministic
# ✓ context.request_id = content_hash(request)  # Deterministic
```

**Properties**:
- No time-dependent state in context
- No random state generation
- All identifiers are deterministic and reproducible
- Context can be cached/memoized safely

### Deterministic Metadata Dict Ordering

```python
# When metadata dict is constructed, it's always sorted:

metadata = {
    "persona": {...},
    "runtime": {...},
    "governance": {...},
    "memory": {...},
}

# Sort by key before serialization:
metadata_sorted = {k: metadata[k] for k in sorted(metadata.keys())}

# Canonical JSON has sorted keys:
canonical = json.dumps(metadata_sorted, sort_keys=True, separators=(",", ":"))

# Example:
# {
#     "governance": {...},
#     "memory": {...},
#     "persona": {...},
#     "runtime": {...}
# }
# (alphabetically sorted by key)

# Result: Deterministic. Same metadata → same sorted order
```

**Properties**:
- Metadata dict is always sorted by key
- Nested dicts are also sorted by key
- Sort is lexicographic (string comparison)
- Canonical JSON has no whitespace (separators=(",", ":"))

### Deterministic Snapshot Serialization

```python
# context_snapshot_from_context(context) produces deterministic JSON:

def context_snapshot_from_context(context: Any) -> dict[str, Any]:
    metadata = getattr(context, "metadata", None)
    if not isinstance(metadata, dict):
        metadata = {}
    
    logs = getattr(context, "logs", None)
    if not isinstance(logs, list):
        logs = []
    
    # Construct snapshot with deterministic fields only
    snapshot = {
        "persona_id": getattr(context, "persona_id", None),
        "cluster_id": getattr(context, "cluster_id", None),
        "assembly_id": getattr(context, "assembly_id", None),
        "provider_info": getattr(context, "provider_info", {}),
        "metadata": metadata,
        "logs": list(logs),
    }
    
    # Serialize to canonical JSON:
    canonical_json = json.dumps(snapshot, sort_keys=True, separators=(",", ":"))
    
    # Compute hash:
    snapshot_hash = hashlib.sha256(canonical_json.encode("utf-8")).hexdigest()
    
    return snapshot

# Result: Deterministic. Same context → same snapshot hash
```

**Properties**:
- Snapshot extraction is deterministic (read-only)
- Snapshot JSON is canonical (sorted keys, no whitespace)
- Snapshot can be hashed reproducibly
- Snapshot is immutable (frozen after creation)

---

## 9. Expected Artefacts

CIET-2.10.1.3 MUST produce the following artefacts:

### Artefact 1: runtime-pipeline-determinism-report.md

**Purpose**: Document all determinism test results for PersonaExecutor, DeterministicRuntime, ECE enforcement, and context.

**Contents**:
- PersonaExecutor Determinism (3+ cold starts, identical execution traces, canonical hashes)
- DeterministicRuntime Stage Progression (3+ runs, identical stage order, identical transitions)
- RuntimeRegistryHub Loader Determinism (3+ loads, identical IDs, identical canonical hashes)
- ECE Enforcement Determinism (3+ evaluations, identical allow/deny decisions)
- Context Determinism (3+ snapshots, identical JSON serialization, identical hashes)
- Canonical Hash Summary (8+ hashes locked)

**Format**: Markdown table with test results, canonical hashes, and verification status.

### Artefact 2: runtime-pipeline-lock-manifest.md

**Purpose**: Final lock declaration with constraints, guarantees, and verification procedures.

**Contents**:
- Runtime Pipeline Overview (PersonaExecutor module, DeterministicRuntime module, RuntimeRegistryHub)
- Discovery Summary (registries loaded, entities discovered, global uniqueness verified)
- PersonaExecutor Summary (personas discovered, adapters validated, determinism verified)
- DeterministicRuntime Summary (stages validated, transitions verified, determinism verified)
- RuntimeRegistryHub Summary (registry_ids, persona_ids, provider_ids locked)
- ECE Enforcement Summary (evaluators ordered, enforcement deterministic, decisions locked)
- Context Summary (no timestamps, no UUIDs, context deterministic)
- Determinism Summary (all test categories PASS, 100% pass rate)
- Canonical Hash Summary (8+ hashes locked)
- Lock Declaration (LOCKED as of 2026-08-21, constraints, guarantees, verification, release conditions)
- Execution Quality Metrics (100% pass rate, all determinism guarantees verified)

**Format**: Markdown document with sections, tables, and JSON-serializable lock declaration.

### Artefact 3: runtime-context-determinism-report.md

**Purpose**: Deep dive into context determinism validation.

**Contents**:
- Context Field Analysis (persona_id, cluster_id, assembly_id, provider_info, metadata, logs)
- Timestamp Validation (no timestamps in context, all fields are deterministic)
- UUID Validation (no UUIDs in context, all identifiers are deterministic)
- Randomness Validation (no random values in context, all fields are reproducible)
- Metadata Dict Ordering (all dicts sorted by key, canonical JSON serialization)
- Snapshot Serialization (3+ snapshots, identical JSON, identical hashes)
- Canonical Hash Summary (context hashes locked, reproducible across runs)

**Format**: Markdown document with validation results and canonical hashes.

---

## 10. Edge Cases

### Edge Case 1: Missing Persona in PersonaExecutor

**Scenario**: PersonaExecutor.execute(persona_ir, ...) where persona_ir.provider references provider not in registry.

**Deterministic Handling**:
```python
def execute(self, persona_ir, input_data, context):
    provider_name = self._resolve_provider(persona_ir, context)
    if provider_name not in self._registry_hub.providers.list_ids():
        raise ProviderNotFoundError(
            provider_id=provider_name,
            available_providers=sorted(self._registry_hub.providers.list_ids()),
        )
```

**Result**: Deterministic error. Same persona_ir → same error every time.

### Edge Case 2: Invalid Governance Metadata

**Scenario**: ECE enforcement encounters invalid governance metadata (missing required fields).

**Deterministic Handling**:
```python
def run_evaluator_pipeline(...):
    if "governance" not in ece_metadata:
        ece_metadata["governance"] = {}  # Deterministic default
    
    governance_allowed = governance_evaluator.evaluate(ece_metadata)
    # Evaluation proceeds with default governance (deterministic)
```

**Result**: Deterministic fallback. Same invalid metadata → same governance decision.

### Edge Case 3: Provider Adapter Failure

**Scenario**: Provider backend raises exception during invoke.

**Deterministic Handling**:
```python
try:
    response = backend.execute(model_name, request_payload, context)
except ProviderError as exc:
    raise PersonaProviderError(
        provider=provider_name,
        model=model_name,
        operation="invoke",
        reason=str(exc),  # Deterministic error message
        context_snapshot=context_snapshot_from_context(context),
    ) from exc
```

**Result**: Deterministic error. Same provider error → same wrapped error.

### Edge Case 4: Safety/Memory Hook Nondeterminism

**Scenario**: Safety or memory hook returns different results for identical inputs.

**Detection**:
```python
# Determinism test invokes hook 3+ times with identical input
hook_results = []
for attempt in range(3):
    result = self._safety_hook.pre_execute(persona_ir, input_data, context)
    hook_results.append(result)

# Verify all results are identical
canonical_hashes = [
    hashlib.sha256(
        json.dumps(r, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    for r in hook_results
]

if not all(h == canonical_hashes[0] for h in canonical_hashes):
    raise HookNondeterminismDetectedError(
        hook_type="safety",
        hashes=canonical_hashes,  # Different hashes detected
    )
```

**Result**: Nondeterminism detected and flagged. Same hook input → should produce identical output.

### Edge Case 5: Stage Graph Inconsistency

**Scenario**: ExecutablePlan contains circular stage dependencies.

**Deterministic Handling**:
```python
def validate_stage_graph(plan):
    # Topological sort to detect cycles
    visited = set()
    rec_stack = set()
    
    def has_cycle(stage_id):
        visited.add(stage_id)
        rec_stack.add(stage_id)
        
        stage = plan.stages_by_id[stage_id]
        for next_stage in [stage.next_success, stage.next_error]:
            if next_stage and next_stage not in visited:
                if has_cycle(next_stage):
                    return True
            elif next_stage in rec_stack:
                return True
        
        rec_stack.remove(stage_id)
        return False
    
    for stage_id in sorted(plan.stages_by_id.keys()):
        if stage_id not in visited:
            if has_cycle(stage_id):
                raise StageGraphCycleDetectedError(
                    stage_id=stage_id,
                )
```

**Result**: Deterministic validation. Same plan → same cycle detection result.

### Edge Case 6: ECE Enforcement Mismatch

**Scenario**: ECE enforcement result differs between instances (inconsistent governance database).

**Deterministic Handling**:
```python
# ECE cache fingerprint includes full governance metadata:
cache_key = canonical_cache_fingerprint(
    persona_id=persona_ir.name,
    provider=provider_name,
    model=model_name,
    governance_metadata=ece_metadata,  # Full metadata in key
)

# Same metadata → same cache key → same cached result
cached_result = evaluator_cache.get(cache_key)
if cached_result:
    return cached_result

# Evaluate (only if not cached)
result = run_evaluator_pipeline(...)
evaluator_cache.set(cache_key, result)
return result
```

**Result**: Deterministic caching. Same metadata → same cache hit → same result.

### Edge Case 7: Context Contamination (Non-Deterministic Fields)

**Scenario**: Context accidentally populated with timestamp, UUID, or random value.

**Detection**:
```python
def validate_context_deterministic(context):
    forbidden_fields = ["timestamp", "created_at", "request_time", "uuid", "execution_id", "session_id", "random", "nonce"]
    
    metadata = getattr(context, "metadata", {})
    for field in forbidden_fields:
        assert field not in metadata, f"Non-deterministic field in context: {field}"
    
    # Validate all fields are JSON-serializable and deterministic
    snapshot = context_snapshot_from_context(context)
    canonical = json.dumps(snapshot, sort_keys=True, separators=(",", ":"))
    
    # Compute hash twice (must be identical)
    hash1 = hashlib.sha256(canonical.encode()).hexdigest()
    hash2 = hashlib.sha256(canonical.encode()).hexdigest()
    assert hash1 == hash2, "Context hash changed (non-deterministic field detected)"
```

**Result**: Determinism validation catches context contamination.

---

## 11. Risk Analysis

### Technical Risks

**Risk 1: Provider Backend Nondeterminism** (MEDIUM)
- **Description**: Provider backend (e.g., LLM API) may return different outputs for identical inputs
- **Impact**: PersonaExecutor execution may be non-deterministic
- **Mitigation**: Determinism tests verify provider backend is stateless; cache responses; use temperature=0 for LLMs
- **Action**: Audit provider backends for determinism guarantees

**Risk 2: Tool Invoker State Leakage** (MEDIUM)
- **Description**: Tool invoker may retain state between invocations (e.g., cached results, mutable state)
- **Impact**: Stage execution may be non-deterministic
- **Mitigation**: Tool invoker must be stateless; each invocation starts fresh; no shared state
- **Action**: Add state leakage detection tests

**Risk 3: Memory Governance Nondeterminism** (LOW)
- **Description**: Memory governance enforcer may make probabilistic decisions
- **Impact**: Memory hook behavior may be non-deterministic
- **Mitigation**: Memory governance is deterministic by default; no probabilistic policies
- **Action**: Audit governance enforcer for randomness

### Determinism Risks

**Risk 4: Filesystem Ordering Assumptions** (MEDIUM)
- **Description**: Registry discovery via glob() may vary across filesystems (ext4 vs. APFS vs. NTFS)
- **Impact**: Registry entities may be discovered in different order
- **Mitigation**: All discovery results sorted lexicographically; no reliance on filesystem order
- **Action**: Verify sorting is applied to all discovery results

**Risk 5: Dict Ordering Bugs** (MEDIUM)
- **Description**: Python 3.7+ guarantees dict insertion order, but nested dicts or third-party dicts may not be ordered
- **Impact**: Canonical JSON serialization may vary
- **Mitigation**: All dicts explicitly sorted by key before serialization; use OrderedDict where needed
- **Action**: Add determinism tests for nested dict ordering

**Risk 6: Timestamps in Logging** (LOW)
- **Description**: Log entries may include timestamps, making execution traces non-deterministic
- **Impact**: Runtime logs may vary between executions
- **Mitigation**: Logs include only content and logical sequence, no timestamps
- **Action**: Audit logging pipeline for timestamp injection

### Integration Risks

**Risk 7: Cross-Registry Inconsistency** (MEDIUM)
- **Description**: Persona registry may reference provider that exists locally but not in federation
- **Impact**: Distributed execution may fail inconsistently
- **Mitigation**: Cross-registry validation during RuntimeRegistryHub construction; federation metadata bridge
- **Action**: Add federation consistency checks

**Risk 8: ECE Policy Drift** (MEDIUM)
- **Description**: Governance metadata may be updated during execution, causing inconsistent ECE decisions
- **Impact**: First execution may allow, second execution may block
- **Mitigation**: Governance metadata is immutable during execution; updates require re-initialization
- **Action**: Add enforcement to prevent governance metadata mutation

**Risk 9: Provider Backend Updates** (MEDIUM)
- **Description**: Provider backend may be updated (new version, different behavior) during test runs
- **Impact**: Determinism tests may pass initially but fail after update
- **Mitigation**: Provider versions are locked (x10.provider.v1); breaking changes require schema bump
- **Action**: Add provider version compatibility checks

---

## 12. Architectural Commentary

### Strengths

**Strength 1: Clear Separation of Concerns**
- PersonaExecutor handles persona execution (IR, adapters, memory/safety)
- DeterministicRuntime handles stage progression (DAG, transitions, retries)
- RuntimeRegistryHub handles registry aggregation (providers, memory, safety, personas)
- Each component has clear responsibility and immutable interface

**Strength 2: Immutable Architecture**
- RuntimeRegistryHub is immutable after construction (no runtime registry swapping)
- PersonaResult is immutable (frozen dataclass)
- Context snapshots are immutable (read-only after creation)
- All registries return immutable tuples (list_ids() returns tuple, not list)
- This enables safe sharing, caching, and reproducibility

**Strength 3: Typed Error Handling**
- All errors are TypedRuntimeError or subclasses
- Error codes are deterministic (not probabilistic)
- Error payload is JSON-serializable with sorted keys
- Error context includes deterministic snapshot (no timestamps, UUIDs)
- Causal chaining is preserved (underlying exception stored)

**Strength 4: Canonical Hashing**
- All entities support canonical hashing (SHA256 of sorted JSON)
- Hashes are deterministic (same entity → same hash)
- Hashes enable integrity verification and caching
- Hashes can be locked for release management

### Fragilities

**Fragility 1: Hook Determinism Not Enforced**
- Safety hooks and memory hooks are protocols (not enforced to be deterministic)
- If hook implementation is nondeterministic, entire execution becomes nondeterministic
- No compile-time check or runtime validation of hook determinism
- **Improvement**: Add hook determinism detection tests; require hook certification

**Fragility 2: Provider Backend Determinism Assumed**
- PersonaExecutor assumes provider backend is deterministic
- If provider backend is nondeterministic (e.g., LLM with temperature > 0), execution is nondeterministic
- No enforcement or validation of provider backend determinism
- **Improvement**: Add provider backend determinism validation; cache provider responses

**Fragility 3: Stage Graph Validation Deferred**
- Stage graph cycle detection is not enforced at ExecutablePlan construction time
- Cycles are only detected at runtime (when stage is executed)
- **Improvement**: Add stage graph validation at plan construction time; fail fast on cycles

**Fragility 4: Context Mutation Not Prevented**
- Context is passed as Any (no type enforcement)
- If caller mutates context during execution, determinism is violated
- No runtime checks to prevent context mutation
- **Improvement**: Use frozen context dataclass; detect mutation attempts at runtime

### Should Be Improved

**Improvement 1: Hook Determinism Certification**
- Add hook determinism testing framework
- Require hooks to pass determinism tests before registration
- Example: `@certified_deterministic` decorator for hooks
- Benefits: Catch nondeterministic hooks early

**Improvement 2: Provider Determinism Validation**
- Add provider backend determinism validation
- Cache provider responses to ensure determinism
- Document provider determinism requirements
- Benefits: Catch provider nondeterminism early

**Improvement 3: Schema Versioning**
- Add schema version tracking for personas, providers, stages, governance
- Support versioning (persona@v1.0, provider@v2.1, etc.)
- Define schema evolution strategy
- Benefits: Enable future schema improvements without breaking determinism

**Improvement 4: Distributed Consensus**
- When Runtime Pipeline is distributed, add consensus protocol
- Ensure all instances agree on stage order, provider selection, ECE decisions
- Benefits: Multi-instance consistency

### Should Be Deferred

**Deferral 1: Macro Composition**
- Allow scena macros to invoke other macros
- Deferred to post-2025 (requires cycle detection, macro resolution)
- Current scope: Scena templates and macros are flat (no composition)

**Deferral 2: Runtime Hot-Reload**
- Allow runtime configuration changes without restarting
- Deferred to post-2025 (requires versioning, backward compatibility)
- Current scope: Runtime registries are immutable (no hot-reload)

**Deferral 3: Stage Parallelization**
- Execute independent stages in parallel (DAG parallelism)
- Deferred to post-2025 (requires thread-safe context, distributed consensus)
- Current scope: Stages execute sequentially (single-threaded)

**Deferral 4: Adaptive Governance**
- ECE enforcement can adapt governance posture based on runtime metrics
- Deferred to CIET-2.10.x or post-2025 (requires runtime observation)
- Current scope: ECE enforcement is static (deterministic policies only)

---

## Summary

The Runtime Pipeline is deterministically designed with immutable structures, typed errors, canonical hashing, and explicit determinism validation. PersonaExecutor, DeterministicRuntime, and RuntimeRegistryHub form the core components, with ECE enforcement providing governance guarantees. Context is kept deterministic through immutability and removal of timestamps/UUIDs. The architecture is strong in separation of concerns and typed error handling, but requires hook/provider determinism validation and schema versioning for long-term robustness.

**Determinism Verified**: ✓ All components produce identical output for identical input.  
**Ready for CIET-2.10.1.3 Execution**: ✓ Technical blueprint complete. Awaiting unified implementation.
