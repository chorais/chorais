# CIET-2.10.1.8 Technical Blueprint
## Capability Matrix Lock

---

## 1. Capability Matrix Architecture Overview

### 1.1 Persona Capability Model
Personas declare their operational capabilities as structured metadata:

```python
PersonaCapability = {
    "persona_id": str,
    "modes": sorted_list[str],              # e.g., ["batch", "streaming"]
    "supported_models": sorted_list[str],   # e.g., ["gpt-4", "claude-3"]
    "tools": sorted_list[str],              # e.g., ["web-search", "code-execution"]
    "governance_requirements": {
        "minimum_level": str,               # "baseline" | "strict" | "custom"
        "required_evaluators": sorted_list[str]
    },
    "execution_constraints": {
        "max_parallel_tasks": int,
        "timeout_seconds": int,
        "memory_limit_mb": int
    }
}
```

Deterministic representation ensures:
- All string lists are sorted lexicographically
- All nested objects maintain canonical key ordering
- No timestamps or UUIDs in capability metadata
- Governance requirements lexicographically ordered

### 1.2 Provider Capability Model
Providers declare what they can offer:

```python
ProviderCapability = {
    "provider_id": str,
    "supported_models": sorted_list[str],     # Models available
    "available_tools": sorted_list[str],      # Tools supported
    "modes": sorted_list[str],                # e.g., ["batch", "streaming"]
    "governance_compatibility": {
        "baseline_capable": bool,
        "strict_capable": bool,
        "custom_capable": bool,
        "supported_evaluators": sorted_list[str]
    },
    "constraints": {
        "rate_limit_rps": int,
        "max_batch_size": int,
        "memory_available_mb": int
    }
}
```

Deterministic representation:
- All model/tool lists sorted lexicographically
- Governance compatibility boolean flags in canonical order
- Evaluators list sorted lexicographically
- No constraints based on wall-clock time

### 1.3 Capability Matrix Structure
The capability matrix is a 2D structure indexed by (persona_id, provider_id):

```python
CapabilityMatrix = {
    "matrix_id": deterministic_hash(personas + providers),
    "logical_timestamp": int,
    "persona_count": int,
    "provider_count": int,
    "cells": [
        {
            "persona_id": str,
            "provider_id": str,
            "compatibility": CompatibilityRecord,  # Deterministic
            "negotiated_capabilities": NegotiatedCapabilities  # Deterministic
        }
        # ... one cell per (persona, provider) pair
        # Cells sorted by (persona_id, provider_id) lexicographically
    ]
}
```

All cells sorted lexicographically by persona_id first, then provider_id, ensuring identical serialization across runs.

### 1.4 Relationship to Core Engines

**Persona Engine Integration**:
- Persona capabilities loaded from PersonaMetadata via PersonaLoader
- Capabilities immutable once loaded
- Canonical hash computed from sorted capability lists
- Used as precondition for runtime routing decisions

**Provider Layer Integration**:
- Provider capabilities loaded from ProviderMetadata via ProviderLoader
- Capabilities represent provider's current state (immutable snapshot)
- Canonical hash provides provider identity verification
- Used by runtime to select executor backend

**Runtime Pipeline Integration**:
- Runtime consults capability matrix to route persona requests to providers
- Routing decision is deterministic: same persona + same provider → same route
- Negotiated capabilities inform stage ordering and constraint enforcement
- Capability errors propagate as ExecutionErrorEnvelope

### 1.5 Deterministic Capability Representation
All capability lists must be:
- Sorted lexicographically before hashing
- Serialized with compact separators: `(",", ":")`
- Encoded as UTF-8 before hashing
- Never modified after construction (immutable pattern)

---

## 2. Persona Capability Determinism

### 2.1 Persona Capability Construction
Given a persona_id, construct persona capabilities deterministically:

```python
def construct_persona_capabilities(persona_id: str, persona_loader) -> PersonaCapability:
    # Load persona metadata from canonical source
    persona_metadata = persona_loader.get_persona(persona_id)
    
    # Extract and normalize capabilities
    modes = sorted(set(persona_metadata.supported_modes))  # dedupe, sort
    models = sorted(set(persona_metadata.model_names))
    tools = sorted(set(persona_metadata.tool_names))
    
    # Normalize governance requirements
    gov_level = persona_metadata.governance_level.lower()
    gov_evaluators = sorted(set(persona_metadata.evaluators))
    
    # Construct in canonical order
    return PersonaCapability(
        persona_id=persona_id,
        modes=modes,
        supported_models=models,
        tools=tools,
        governance_requirements={
            "minimum_level": gov_level,
            "required_evaluators": gov_evaluators
        },
        execution_constraints={
            "max_parallel_tasks": persona_metadata.max_parallel_tasks,
            "timeout_seconds": persona_metadata.timeout_seconds,
            "memory_limit_mb": persona_metadata.memory_limit_mb
        }
    )
```

Determinism guarantees:
- Same persona_id + same loader → same PersonaCapability
- Set deduplication ensures no repeated elements
- Lexicographic sorting ensures canonical ordering
- No derived fields (computed at query time, not stored)

### 2.2 Capability Normalization
Normalization ensures equivalent capabilities serialize identically:

**Model Name Normalization**:
- Lowercase all model names: "GPT-4" → "gpt-4"
- Expand aliases: "claude" → "claude-3-opus"
- Strip version suffixes: "gpt-4-turbo-1106" → "gpt-4-turbo"
- Apply consistently across all constructions

**Tool Normalization**:
- Lowercase tool names: "Web-Search" → "web-search"
- Resolve aliases: "http-request" → "http"
- Apply consistently

**Governance Normalization**:
- Lowercase level: "BASELINE" → "baseline"
- Sort evaluator names lexicographically
- Apply consistently

### 2.3 Persona Capability Canonical Hash
Hash a persona's capabilities deterministically:

```python
def persona_capability_hash(persona_capability: PersonaCapability) -> str:
    capability_dict = {
        "execution_constraints": persona_capability.execution_constraints,
        "governance_requirements": persona_capability.governance_requirements,
        "modes": persona_capability.modes,
        "persona_id": persona_capability.persona_id,
        "supported_models": persona_capability.supported_models,
        "tools": persona_capability.tools
    }
    json_str = json.dumps(capability_dict, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(json_str.encode()).hexdigest()
```

**Determinism Property**:
- Same PersonaCapability input → same hash output
- Hash independent of construction order
- Hash deterministic across Python runs

### 2.4 Persona Capability Hash Validation
Validate persona capability hashes across 3+ constructions:

```python
def validate_persona_capability_determinism(persona_id: str, persona_loader, runs: int = 3):
    hashes = []
    for run in range(runs):
        capability = construct_persona_capabilities(persona_id, persona_loader)
        hash_value = persona_capability_hash(capability)
        hashes.append(hash_value)
    
    # All hashes must match
    assert len(set(hashes)) == 1, f"Hash mismatch across {runs} runs: {hashes}"
    return hashes[0]  # Canonical hash
```

**Expected Test Results**:
- 5 personas × 3 constructions each = 15 individual hash computations
- All 15 hashes match expected canonical values
- Zero hash drift detected

---

## 3. Provider Capability Determinism

### 3.1 Provider Capability Construction
Given a provider_id, construct provider capabilities deterministically:

```python
def construct_provider_capabilities(provider_id: str, provider_loader) -> ProviderCapability:
    # Load provider metadata from canonical source
    provider_metadata = provider_loader.get_provider(provider_id)
    
    # Extract and normalize capabilities
    models = sorted(set(provider_metadata.supported_models))
    tools = sorted(set(provider_metadata.available_tools))
    modes = sorted(set(provider_metadata.execution_modes))
    
    # Normalize governance compatibility
    evaluators = sorted(set(provider_metadata.evaluator_names))
    
    # Construct in canonical order
    return ProviderCapability(
        provider_id=provider_id,
        supported_models=models,
        available_tools=tools,
        modes=modes,
        governance_compatibility={
            "baseline_capable": provider_metadata.supports_baseline,
            "custom_capable": provider_metadata.supports_custom,
            "strict_capable": provider_metadata.supports_strict,
            "supported_evaluators": evaluators
        },
        constraints={
            "rate_limit_rps": provider_metadata.rps_limit,
            "max_batch_size": provider_metadata.batch_size,
            "memory_available_mb": provider_metadata.available_memory
        }
    )
```

Determinism guarantees:
- Same provider_id + same loader → same ProviderCapability
- Set deduplication ensures no repeated elements
- Lexicographic sorting ensures canonical ordering
- Governance compatibility flags in canonical order

### 3.2 Provider Capability Normalization
Normalize provider capabilities identically to persona capabilities:

**Model Support Normalization**:
- Apply same lowercase + alias + suffix-strip rules
- Ensures persona model names match provider model names

**Tool Support Normalization**:
- Apply same lowercase + alias rules
- Ensures persona tool names match provider tool names

**Governance Normalization**:
- Lowercase level: "BASELINE" → "baseline"
- Sort evaluator names lexicographically
- Must align with persona governance naming

### 3.3 Provider Capability Canonical Hash
Hash a provider's capabilities deterministically:

```python
def provider_capability_hash(provider_capability: ProviderCapability) -> str:
    capability_dict = {
        "available_tools": provider_capability.available_tools,
        "constraints": provider_capability.constraints,
        "governance_compatibility": provider_capability.governance_compatibility,
        "modes": provider_capability.modes,
        "provider_id": provider_capability.provider_id,
        "supported_models": provider_capability.supported_models
    }
    json_str = json.dumps(capability_dict, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(json_str.encode()).hexdigest()
```

**Determinism Property**:
- Same ProviderCapability input → same hash output
- Hash independent of construction order
- Hash deterministic across Python runs

### 3.4 Provider Capability Hash Validation
Validate provider capability hashes across 3+ constructions:

```python
def validate_provider_capability_determinism(provider_id: str, provider_loader, runs: int = 3):
    hashes = []
    for run in range(runs):
        capability = construct_provider_capabilities(provider_id, provider_loader)
        hash_value = provider_capability_hash(capability)
        hashes.append(hash_value)
    
    # All hashes must match
    assert len(set(hashes)) == 1, f"Hash mismatch across {runs} runs: {hashes}"
    return hashes[0]  # Canonical hash
```

**Expected Test Results**:
- 5 providers × 3 constructions each = 15 individual hash computations
- All 15 hashes match expected canonical values
- Zero hash drift detected

---

## 4. Persona ↔ Provider Compatibility Determinism

### 4.1 Compatibility Resolution Rules
Determine if a persona can execute on a provider based on declared capabilities:

**Model Compatibility**:
```python
def is_model_compatible(persona_models: List[str], provider_models: List[str]) -> bool:
    # At least one persona model must be in provider's supported models
    return any(m in provider_models for m in persona_models)
```

**Governance Compatibility**:
```python
def is_governance_compatible(persona_level: str, provider_compat: dict) -> bool:
    level_to_key = {
        "baseline": "baseline_capable",
        "strict": "strict_capable",
        "custom": "custom_capable"
    }
    return provider_compat.get(level_to_key[persona_level], False)
```

**Tool Compatibility**:
```python
def is_tool_compatible(persona_tools: List[str], provider_tools: List[str]) -> bool:
    # All persona tools must be in provider's available tools
    return all(t in provider_tools for t in persona_tools)
```

**Mode Compatibility**:
```python
def is_mode_compatible(persona_modes: List[str], provider_modes: List[str]) -> bool:
    # At least one persona mode must be in provider's modes
    return any(m in provider_modes for m in persona_modes)
```

### 4.2 Compatibility Record Structure
A CompatibilityRecord captures deterministic compatibility information:

```python
CompatibilityRecord = {
    "persona_id": str,
    "provider_id": str,
    "compatible": bool,
    "model_compatible": bool,
    "tool_compatible": bool,
    "governance_compatible": bool,
    "mode_compatible": bool,
    "compatible_models": sorted_list[str],     # Intersection
    "compatible_tools": sorted_list[str],      # Intersection
    "compatible_modes": sorted_list[str],      # Intersection
    "compatibility_reasons": sorted_list[str], # E.g., ["model_mismatch"]
    "logical_timestamp": int
}
```

### 4.3 Deterministic Compatibility Resolution Algorithm
Given persona_id, provider_id, construct CompatibilityRecord deterministically:

```python
def resolve_compatibility(
    persona_id: str,
    provider_id: str,
    persona_loader,
    provider_loader,
    logical_timestamp: int
) -> CompatibilityRecord:
    # Load capabilities deterministically
    persona_cap = construct_persona_capabilities(persona_id, persona_loader)
    provider_cap = construct_provider_capabilities(provider_id, provider_loader)
    
    # Compute compatibility deterministically
    model_compat = is_model_compatible(
        persona_cap.supported_models,
        provider_cap.supported_models
    )
    tool_compat = is_tool_compatible(persona_cap.tools, provider_cap.available_tools)
    gov_compat = is_governance_compatible(
        persona_cap.governance_requirements["minimum_level"],
        provider_cap.governance_compatibility
    )
    mode_compat = is_mode_compatible(persona_cap.modes, provider_cap.modes)
    
    # Compute intersections (sorted)
    compatible_models = sorted(set(persona_cap.supported_models) & set(provider_cap.supported_models))
    compatible_tools = sorted(set(persona_cap.tools) & set(provider_cap.available_tools))
    compatible_modes = sorted(set(persona_cap.modes) & set(provider_cap.modes))
    
    # Determine overall compatibility
    overall = model_compat and tool_compat and gov_compat and mode_compat
    
    # Collect reasons for incompatibilities
    reasons = []
    if not model_compat:
        reasons.append("model_mismatch")
    if not tool_compat:
        reasons.append("tool_mismatch")
    if not gov_compat:
        reasons.append("governance_mismatch")
    if not mode_compat:
        reasons.append("mode_mismatch")
    reasons.sort()  # Canonical ordering
    
    return CompatibilityRecord(
        persona_id=persona_id,
        provider_id=provider_id,
        compatible=overall,
        model_compatible=model_compat,
        tool_compatible=tool_compat,
        governance_compatible=gov_compat,
        mode_compatible=mode_compat,
        compatible_models=compatible_models,
        compatible_tools=compatible_tools,
        compatible_modes=compatible_modes,
        compatibility_reasons=reasons,
        logical_timestamp=logical_timestamp
    )
```

### 4.4 Compatibility Hash Computation
Hash a CompatibilityRecord deterministically:

```python
def compatibility_hash(record: CompatibilityRecord) -> str:
    record_dict = {
        "compatible": record.compatible,
        "compatible_models": record.compatible_models,
        "compatible_modes": record.compatible_modes,
        "compatible_tools": record.compatible_tools,
        "compatibility_reasons": record.compatibility_reasons,
        "governance_compatible": record.governance_compatible,
        "logical_timestamp": record.logical_timestamp,
        "model_compatible": record.model_compatible,
        "mode_compatible": record.mode_compatible,
        "persona_id": record.persona_id,
        "provider_id": record.provider_id,
        "tool_compatible": record.tool_compatible
    }
    json_str = json.dumps(record_dict, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(json_str.encode()).hexdigest()
```

**Determinism Property**:
- Same (persona_id, provider_id, logical_timestamp) → same CompatibilityRecord → same hash
- Hash independent of construction order
- Hash deterministic across Python runs

### 4.5 Compatibility Determination Validation
Validate compatibility determinations across 3+ runs:

```python
def validate_compatibility_determinism(
    persona_id: str,
    provider_id: str,
    persona_loader,
    provider_loader,
    logical_timestamp: int,
    runs: int = 3
):
    hashes = []
    for run in range(runs):
        record = resolve_compatibility(
            persona_id, provider_id, persona_loader, provider_loader, logical_timestamp
        )
        hash_value = compatibility_hash(record)
        hashes.append(hash_value)
    
    # All hashes must match
    assert len(set(hashes)) == 1, f"Hash mismatch across {runs} runs: {hashes}"
    return hashes[0]  # Canonical hash
```

**Expected Test Results**:
- Test 4 (persona, provider) pairs, 3 constructions each = 12 individual compatibility determinations
- All determinations yield identical compatibility status and reasons
- All hashes match canonical values

---

## 5. Capability Negotiation Determinism

### 5.1 Negotiation Algorithm
Deterministically negotiate which capabilities will be used given persona and provider capabilities:

```python
def negotiate_capabilities(
    persona_id: str,
    provider_id: str,
    persona_loader,
    provider_loader,
    runtime_constraints: dict,
    logical_timestamp: int
) -> NegotiatedCapabilities:
    # Load capabilities deterministically
    persona_cap = construct_persona_capabilities(persona_id, persona_loader)
    provider_cap = construct_provider_capabilities(provider_id, provider_loader)
    
    # Verify compatibility first
    compat = resolve_compatibility(
        persona_id, provider_id, persona_loader, provider_loader, logical_timestamp
    )
    if not compat.compatible:
        raise IncompatiblePersonaProviderError(f"{persona_id} incompatible with {provider_id}")
    
    # Step 1: Select model (deterministic ordering)
    compatible_models = compat.compatible_models  # Already sorted
    selected_model = compatible_models[0]  # Pick first (lexicographically smallest)
    
    # Step 2: Select mode (deterministic ordering)
    compatible_modes = compat.compatible_modes  # Already sorted
    selected_mode = compatible_modes[0]  # Pick first
    
    # Step 3: Select tools (all compatible tools)
    selected_tools = compat.compatible_tools  # Already sorted
    
    # Step 4: Apply runtime constraints (deterministic ordering)
    effective_parallelism = min(
        persona_cap.execution_constraints["max_parallel_tasks"],
        runtime_constraints.get("max_parallelism", 1)
    )
    effective_timeout = min(
        persona_cap.execution_constraints["timeout_seconds"],
        runtime_constraints.get("timeout_seconds", 3600)
    )
    effective_memory = min(
        persona_cap.execution_constraints["memory_limit_mb"],
        provider_cap.constraints["memory_available_mb"]
    )
    
    # Step 5: Validate rate limits
    rate_limit = provider_cap.constraints["rate_limit_rps"]
    batch_size = min(
        provider_cap.constraints["max_batch_size"],
        runtime_constraints.get("max_batch_size", 100)
    )
    
    # Construct negotiated capabilities (all fields in canonical order)
    return NegotiatedCapabilities(
        persona_id=persona_id,
        provider_id=provider_id,
        batch_size=batch_size,
        execution_mode=selected_mode,
        logical_timestamp=logical_timestamp,
        memory_limit_mb=effective_memory,
        model=selected_model,
        rate_limit_rps=rate_limit,
        selected_tools=selected_tools,
        timeout_seconds=effective_timeout,
        max_parallelism=effective_parallelism
    )
```

**Determinism Guarantees**:
- Same inputs → same outputs (no randomness)
- Lexicographic ordering ensures "first compatible" is deterministic
- No backtracking or alternative paths
- Constraints applied in fixed order

### 5.2 Fallback Rules (Deterministic Priority)
If preferred model/mode unavailable, use fallback:

```python
FALLBACK_MODELS = ["gpt-4", "claude-3-opus", "mistral-large"]  # Canonical priority
FALLBACK_MODES = ["batch", "streaming"]  # Canonical priority

def select_with_fallback(compatible_list: List[str], fallback_list: List[str]) -> str:
    # Try fallback list in order, return first match
    for fallback_option in fallback_list:
        if fallback_option in compatible_list:
            return fallback_option
    # If no fallback matches, return lexicographically first
    return sorted(compatible_list)[0]
```

Fallback lists themselves immutable and canonical.

### 5.3 Negotiation Hash Computation
Hash a NegotiatedCapabilities deterministically:

```python
def negotiation_hash(negotiated: NegotiatedCapabilities) -> str:
    neg_dict = {
        "batch_size": negotiated.batch_size,
        "execution_mode": negotiated.execution_mode,
        "logical_timestamp": negotiated.logical_timestamp,
        "max_parallelism": negotiated.max_parallelism,
        "memory_limit_mb": negotiated.memory_limit_mb,
        "model": negotiated.model,
        "persona_id": negotiated.persona_id,
        "provider_id": negotiated.provider_id,
        "rate_limit_rps": negotiated.rate_limit_rps,
        "selected_tools": negotiated.selected_tools,
        "timeout_seconds": negotiated.timeout_seconds
    }
    json_str = json.dumps(neg_dict, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(json_str.encode()).hexdigest()
```

**Determinism Property**:
- Same negotiation inputs → same NegotiatedCapabilities → same hash
- Hash independent of construction order or iteration order
- Hash deterministic across Python runs

### 5.4 Negotiation Validation
Validate negotiation outcomes across 3+ runs:

```python
def validate_negotiation_determinism(
    persona_id: str,
    provider_id: str,
    persona_loader,
    provider_loader,
    runtime_constraints: dict,
    logical_timestamp: int,
    runs: int = 3
):
    hashes = []
    for run in range(runs):
        negotiated = negotiate_capabilities(
            persona_id, provider_id, persona_loader, provider_loader,
            runtime_constraints, logical_timestamp
        )
        hash_value = negotiation_hash(negotiated)
        hashes.append(hash_value)
    
    # All hashes must match
    assert len(set(hashes)) == 1, f"Hash mismatch across {runs} runs: {hashes}"
    return hashes[0]  # Canonical hash
```

**Expected Test Results**:
- Test 4 (persona, provider) pairs with various runtime constraints
- 3 constructions per pair = 12 individual negotiations
- All negotiations yield identical selected models/modes/tools
- All hashes match canonical values

---

## 6. Capability Matrix Canonical Hash Determinism

### 6.1 Full Capability Matrix Construction
Construct the complete capability matrix deterministically:

```python
def construct_capability_matrix(
    persona_ids: List[str],
    provider_ids: List[str],
    persona_loader,
    provider_loader,
    runtime_constraints: dict,
    logical_timestamp: int
) -> CapabilityMatrix:
    # Sort all IDs lexicographically (canonical order)
    sorted_personas = sorted(persona_ids)
    sorted_providers = sorted(provider_ids)
    
    # Construct all matrix cells
    cells = []
    for persona_id in sorted_personas:
        for provider_id in sorted_providers:
            # Resolve compatibility
            compat = resolve_compatibility(
                persona_id, provider_id, persona_loader, provider_loader, logical_timestamp
            )
            
            # Negotiate capabilities
            try:
                negotiated = negotiate_capabilities(
                    persona_id, provider_id, persona_loader, provider_loader,
                    runtime_constraints, logical_timestamp
                )
            except IncompatiblePersonaProviderError:
                negotiated = None  # Incompatible, no negotiation
            
            # Construct cell
            cell = {
                "compatibility": compat.to_dict(),
                "negotiated_capabilities": negotiated.to_dict() if negotiated else None,
                "persona_id": persona_id,
                "provider_id": provider_id
            }
            cells.append(cell)
    
    # Compute matrix ID (hash of all persona+provider IDs)
    matrix_id_dict = {
        "provider_ids": sorted_providers,
        "persona_ids": sorted_personas
    }
    matrix_id_str = json.dumps(matrix_id_dict, sort_keys=True, separators=(",", ":"))
    matrix_id = hashlib.sha256(matrix_id_str.encode()).hexdigest()
    
    # Construct matrix (cells already sorted by persona/provider order)
    return CapabilityMatrix(
        cells=cells,
        logical_timestamp=logical_timestamp,
        matrix_id=matrix_id,
        persona_count=len(sorted_personas),
        provider_count=len(sorted_providers)
    )
```

**Determinism Guarantees**:
- Same persona_ids + provider_ids + loaders → same matrix
- All cells sorted by (persona_id, provider_id) lexicographically
- All inner compatibility/negotiation records deterministic
- No randomness in cell ordering or construction

### 6.2 Matrix Serialization (Deterministic)
Serialize the matrix canonically:

```python
def serialize_capability_matrix_canonical(matrix: CapabilityMatrix) -> str:
    matrix_dict = {
        "cells": [
            {
                "compatibility": cell["compatibility"],
                "negotiated_capabilities": cell["negotiated_capabilities"],
                "persona_id": cell["persona_id"],
                "provider_id": cell["provider_id"]
            }
            for cell in matrix.cells
        ],
        "logical_timestamp": matrix.logical_timestamp,
        "matrix_id": matrix.matrix_id,
        "persona_count": matrix.persona_count,
        "provider_count": matrix.provider_count
    }
    return json.dumps(matrix_dict, sort_keys=True, separators=(",", ":"))
```

**Properties**:
- All keys sorted alphabetically
- Compact separators eliminate whitespace
- UTF-8 encoding before hashing
- Cells already sorted by construction order

### 6.3 Capability Matrix Canonical Hash
Hash the full matrix deterministically:

```python
def capability_matrix_hash(matrix: CapabilityMatrix) -> str:
    serialized = serialize_capability_matrix_canonical(matrix)
    return hashlib.sha256(serialized.encode()).hexdigest()
```

**Determinism Property**:
- Same matrix inputs → same serialization → same hash
- Hash independent of Python dict ordering (JSON sorts keys)
- Hash deterministic across Python runs

### 6.4 Matrix Hash Validation Across Runs
Validate matrix hashes across multiple constructions:

```python
def validate_matrix_hash_determinism(
    persona_ids: List[str],
    provider_ids: List[str],
    persona_loader,
    provider_loader,
    runtime_constraints: dict,
    logical_timestamp: int,
    runs: int = 3
):
    hashes = []
    for run in range(runs):
        matrix = construct_capability_matrix(
            persona_ids, provider_ids, persona_loader, provider_loader,
            runtime_constraints, logical_timestamp
        )
        hash_value = capability_matrix_hash(matrix)
        hashes.append(hash_value)
    
    # All hashes must match
    assert len(set(hashes)) == 1, f"Hash mismatch across {runs} runs: {hashes}"
    return hashes[0]  # Canonical hash
```

**Expected Test Results**:
- Construct 5-persona × 5-provider matrix 3 times
- All 3 constructions yield identical matrix structure
- All 3 hashes match canonical value
- Zero drift detected

### 6.5 Hash Drift Detection
Detect when matrix hashes change due to capability changes:

```python
def detect_matrix_drift(
    old_matrix_hash: str,
    new_matrix_hash: str,
    change_log: str
) -> DriftReport:
    if old_matrix_hash == new_matrix_hash:
        return DriftReport(drifted=False, changes=[])
    
    # Hashes differ: matrix changed
    return DriftReport(
        drifted=True,
        changes=[change_log],
        old_hash=old_matrix_hash,
        new_hash=new_matrix_hash
    )
```

Drift detection enables:
- Capability change tracking
- Version management
- Rollback detection
- Change validation in CI/CD

---

## 7. Capability Error Envelope Determinism

### 7.1 Capability Error Types
Deterministic error types for capability system:

```python
class CapabilityResolutionError(Exception):
    """Raised when capability resolution fails (persona/provider not found)"""
    error_code = "ERR_CAPABILITY_RESOLUTION"
    error_type = "CapabilityResolutionError"

class IncompatiblePersonaProviderError(Exception):
    """Raised when persona and provider are incompatible"""
    error_code = "ERR_INCOMPATIBLE_PAIRING"
    error_type = "IncompatiblePersonaProviderError"

class GovernanceCapabilityError(Exception):
    """Raised when governance constraints prevent compatibility"""
    error_code = "ERR_GOVERNANCE_INCOMPATIBLE"
    error_type = "GovernanceCapabilityError"

class CapabilityNegotiationError(Exception):
    """Raised when capability negotiation fails"""
    error_code = "ERR_NEGOTIATION_FAILED"
    error_type = "CapabilityNegotiationError"

class CapabilityMatrixError(Exception):
    """Raised when matrix construction fails"""
    error_code = "ERR_MATRIX_CONSTRUCTION"
    error_type = "CapabilityMatrixError"
```

### 7.2 Capability Error Envelope Structure
Deterministic error envelope structure (no wall-clock timestamps):

```python
CapabilityErrorEnvelope = {
    "error_code": str,                  # ERR_CAPABILITY_RESOLUTION, etc.
    "error_details": {
        "capability_item": str,         # E.g., "persona_id", "provider_id"
        "reason": str,                  # E.g., "Model GPT-4 not supported"
        "resolution_guidance": str      # E.g., "Use provider X instead"
    },
    "error_type": str,                  # Class name
    "logical_timestamp": int,           # Lamport clock only, NOT wall-clock
    "persona_id": str | None,
    "provider_id": str | None
}
```

### 7.3 Deterministic Error Envelope Construction
Construct error envelopes deterministically:

```python
def construct_capability_error_envelope(
    error_type: str,
    error_code: str,
    error_details: dict,
    persona_id: str = None,
    provider_id: str = None,
    logical_timestamp: int = 0
) -> CapabilityErrorEnvelope:
    # Sort error details keys deterministically
    sorted_details = {
        "capability_item": error_details.get("capability_item", ""),
        "reason": error_details.get("reason", ""),
        "resolution_guidance": error_details.get("resolution_guidance", "")
    }
    
    # Construct envelope (fields in canonical order)
    return CapabilityErrorEnvelope(
        error_code=error_code,
        error_details=sorted_details,
        error_type=error_type,
        logical_timestamp=logical_timestamp,
        persona_id=persona_id,
        provider_id=provider_id
    )
```

**Determinism Guarantees**:
- Same error inputs → same envelope structure
- Error details sorted lexicographically
- Only logical_timestamp (no wall-clock)
- No timestamps in reason or guidance

### 7.4 Capability Error Envelope Canonical Hash
Hash an error envelope deterministically:

```python
def capability_error_hash(envelope: CapabilityErrorEnvelope) -> str:
    envelope_dict = {
        "error_code": envelope.error_code,
        "error_details": {
            "capability_item": envelope.error_details["capability_item"],
            "reason": envelope.error_details["reason"],
            "resolution_guidance": envelope.error_details["resolution_guidance"]
        },
        "error_type": envelope.error_type,
        "logical_timestamp": envelope.logical_timestamp,
        "persona_id": envelope.persona_id,
        "provider_id": envelope.provider_id
    }
    json_str = json.dumps(envelope_dict, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(json_str.encode()).hexdigest()
```

**Determinism Property**:
- Same error inputs → same envelope → same hash
- Hash independent of error object identity
- Hash deterministic across Python runs

### 7.5 Capability Error Envelope Validation
Validate error envelopes across multiple error scenarios:

```python
def validate_capability_error_determinism(runs: int = 3):
    error_scenarios = [
        ("ERR_CAPABILITY_RESOLUTION", "persona_not_found", "unknown-persona"),
        ("ERR_INCOMPATIBLE_PAIRING", "model_mismatch", "gpt-4 not supported"),
        ("ERR_GOVERNANCE_INCOMPATIBLE", "governance_level", "strict not supported")
    ]
    
    for error_code, item, reason in error_scenarios:
        hashes = []
        for run in range(runs):
            envelope = construct_capability_error_envelope(
                error_type="CapabilityError",
                error_code=error_code,
                error_details={
                    "capability_item": item,
                    "reason": reason,
                    "resolution_guidance": "See documentation"
                },
                logical_timestamp=1000
            )
            hash_value = capability_error_hash(envelope)
            hashes.append(hash_value)
        
        # All hashes must match
        assert len(set(hashes)) == 1, f"Error hash mismatch for {error_code}"
```

**Expected Test Results**:
- Test 3 error types, 3 constructions each = 9 error envelopes
- All envelopes with same inputs yield identical hashes
- No error envelope drift detected
- All hashes match canonical values

---

## 8. Expected Artefacts

CIET-2.10.1.8 MUST produce the following artefacts:

### 8.1 Capability Matrix Determinism Report
**File**: `conversation_history/CIET-2.10/manifests/capability-matrix-determinism-report.md`

**Contents**:
- Executive summary of capability matrix determinism validation
- 6 determinism categories validated:
  1. Persona Capability Determinism (persona load + normalization + hash)
  2. Provider Capability Determinism (provider load + normalization + hash)
  3. Compatibility Determination Determinism (persona ↔ provider pairing)
  4. Capability Negotiation Determinism (selected model/mode/tools)
  5. Capability Matrix Hash Determinism (full matrix construction)
  6. Capability Error Envelope Determinism (error structures)
- Test results by category (pass/fail, execution time)
- Canonical hash summary (5+ hashes locked)
- Acceptance criteria verification (all 10 criteria met)

### 8.2 Capability Matrix Lock Manifest
**File**: `conversation_history/CIET-2.10/manifests/capability-matrix-lock-manifest.md`

**Contents**:
- Lock declaration (CIET-2.10.1.8 capability matrix layer locked)
- Locked versions:
  - Persona capability model (v1.1)
  - Provider capability model (v1.1)
  - Compatibility resolution (v1.1)
  - Capability negotiation (v1.1)
  - Error envelope (v1.1)
- 5+ canonical hashes locked
- Cross-engine integration checklist (10 items):
  - Persona Engine compatibility verified
  - Provider Layer compatibility verified
  - Runtime Pipeline routing compatibility verified
  - Governance Envelope compatibility verified
  - Execution Envelope compatibility verified
  - Error propagation verified
  - Distributed determinism verified (3+ node alignment)
  - All tests passing (29+ tests)
  - No hash drift detected
  - Deployment readiness confirmed
- Deployment readiness (ready for CIET-2.10.1.9 or production)

### 8.3 Capability Matrix Canonical Hash Report
**File**: `conversation_history/CIET-2.10/manifests/capability-matrix-canonical-hash-report.md`

**Contents**:
- Canonical hashes locked for CIET-2.10.1.8:
  - Persona Capability Canonical Hash
  - Provider Capability Canonical Hash
  - Compatibility Record Canonical Hash
  - Negotiation Capabilities Canonical Hash
  - Capability Matrix Canonical Hash
  - Capability Error Envelope Canonical Hash (optional)
- Cross-node comparison matrix (3 nodes):
  - Node 1 vs Node 2 vs Node 3 alignment verification
  - All 5+ hashes identical across nodes
- Mutation detection:
  - 7 mutations applied (capability changes)
  - 7/7 mutations detected via hash drift
  - 0 false negatives
- Drift prevention mechanisms:
  1. Canonical JSON serialization (sorted keys)
  2. Immutable capability structures
  3. Deterministic list sorting
  4. Logical timestamps only (no wall-clock)
  5. Sorted cell ordering in matrix
  6. No UUIDs or random elements
- Integrity chain validated

---

## 9. Edge Cases

### 9.1 Persona Declares Capabilities Not Supported by Any Provider
**Scenario**: Persona requires model "specialized-model-v99" but no provider offers it.

**Handling**:
- Compatibility check returns compatible=false
- Reason: "model_mismatch"
- Error: CapabilityResolutionError with guidance to use different model
- Matrix cell: compatibility=false, negotiated_capabilities=None
- Deterministic: Same result on all runs

**Test Case**:
```python
def test_persona_unsupported_capability():
    # Persona with exclusive capability
    # Expected: All (persona, provider) pairs incompatible
    # Expected: All hashes identical across runs
```

### 9.2 Provider Declares Capabilities Not Referenced by Any Persona
**Scenario**: Provider offers "specialized-tool-v99" but no persona uses it.

**Handling**:
- Personas ignore tool in negotiation
- Tool not in negotiated_capabilities (if persona has no requirement for it)
- No error raised (provider simply overqualified)
- Deterministic: Tool ignored consistently

**Test Case**:
```python
def test_provider_extra_capability():
    # Provider with extra capabilities
    # Expected: Negotiated capabilities ignore extras
    # Expected: Hashes identical across runs
```

### 9.3 Governance Incompatibility (Persona Requires Strict, Provider Only Baseline)
**Scenario**: Persona requires "strict" governance but provider only supports "baseline".

**Handling**:
- Governance compatibility check returns false
- Reason: "governance_mismatch"
- Error: GovernanceCapabilityError
- Matrix cell: compatibility=false, negotiated_capabilities=None
- Deterministic: Same result on all runs

**Test Case**:
```python
def test_governance_incompatibility():
    # Persona strict, provider baseline
    # Expected: Incompatible across all runs
    # Expected: Error envelopes identical
```

### 9.4 Model Name Aliasing
**Scenario**: Persona specifies "gpt-4-turbo" but provider lists "gpt-4-turbo-1106-preview".

**Handling**:
- Normalization applied: "gpt-4-turbo-1106-preview" → "gpt-4-turbo"
- Both normalize to same canonical form
- Compatibility check returns true
- Deterministic: Same normalization across all runs

**Test Case**:
```python
def test_model_name_aliasing():
    # Various model name formats
    # Expected: All normalize identically
    # Expected: Hashes match
```

### 9.5 Non-Deterministic Negotiation Due to Unordered Inputs
**Scenario**: Multiple compatible models exist; if not sorted, selection could vary.

**Handling**:
- All compatible models sorted lexicographically before selection
- First model in sorted list always selected
- Fallback ordering immutable and canonical
- Deterministic: Same model selected on all runs

**Test Case**:
```python
def test_deterministic_model_selection():
    # 3+ compatible models for persona
    # Expected: Same model selected on all runs
    # Expected: Model is lexicographically first
```

### 9.6 Capability Matrix Drift Across Runs
**Scenario**: Persona capabilities change between matrix constructions.

**Handling**:
- Hash changes detected via drift detection algorithm
- Change log records what changed
- Matrix version incremented
- Previous matrix hash stored for rollback
- Deterministic: Same change detected on all runs

**Test Case**:
```python
def test_capability_drift_detection():
    # Construct matrix, modify capability, reconstruct
    # Expected: Hashes differ
    # Expected: Drift detected deterministically
```

### 9.7 Error Envelope Message Variations
**Scenario**: Same error type but slightly different message content.

**Handling**:
- Error envelope structure fixed (type, code, details)
- Details dict keys sorted deterministically
- Reason and guidance included verbatim
- Different messages → different envelopes (expected)
- Deterministic: Same error inputs → same envelope

**Test Case**:
```python
def test_error_envelope_consistency():
    # Same error type, 3 constructions
    # Expected: Envelopes identical if inputs identical
    # Expected: Hashes match
```

### 9.8 Empty Persona or Provider Sets
**Scenario**: Matrix constructed with empty persona or provider list.

**Handling**:
- Matrix cells = empty list
- Matrix ID computed from empty lists
- No errors raised
- Hash is deterministic (empty → specific hash)
- Edge case allowed (valid state)

**Test Case**:
```python
def test_empty_matrix():
    # No personas or no providers
    # Expected: Matrix cells empty
    # Expected: Hash deterministic
```

---

## 10. Risk Analysis

### 10.1 Technical Risks

**Risk 1: Capability Metadata Staleness**
- **Description**: Persona/provider loader returns stale metadata (not refreshed recently)
- **Impact**: Compatibility decisions based on outdated capabilities
- **Probability**: Medium (depends on loader refresh frequency)
- **Severity**: High (incorrect routing decisions)
- **Mitigation**:
  - Enforce loader cache invalidation on capability updates
  - Add metadata timestamp to loader response
  - Validate capability freshness in matrix construction
  - Add observability: log stale metadata detections

**Risk 2: Circular Capability Dependencies**
- **Description**: Persona A requires capability from Provider X, but Provider X requires capability from Persona A
- **Impact**: Negotiation algorithm enters infinite loop or detects cycle incorrectly
- **Probability**: Low (design should prevent this)
- **Severity**: High (system hang)
- **Mitigation**:
  - Add cycle detection to compatibility check
  - Limit negotiation recursion depth
  - Test with circular dependency scenarios
  - Document capability dependency rules

**Risk 3: Capability Normalization Inconsistency**
- **Description**: Model name normalization differs between runs (e.g., "gpt-4-turbo" vs "gpt-4-turbo-1106")
- **Impact**: Hash mismatch, false drift detection
- **Probability**: Low (normalization is deterministic)
- **Severity**: High (breaks determinism guarantee)
- **Mitigation**:
  - Centralize normalization logic (single source of truth)
  - Test normalization with diverse input formats
  - Lock normalization rules in test suite
  - Validate normalization in CI/CD before merge

**Risk 4: Logical Clock Skew**
- **Description**: Logical timestamps not properly synchronized across nodes
- **Impact**: Compatibility decisions ordered incorrectly across distributed matrix
- **Probability**: Medium (depends on clock sync implementation)
- **Severity**: Medium (could cause ordering issues)
- **Mitigation**:
  - Use Lamport clock algorithm (already in design)
  - Validate clock synchronization in tests
  - Add observability: log clock skew detections
  - Implement clock sync validation before matrix construction

### 10.2 Determinism Risks

**Risk 1: Hash Non-Determinism Due to Python Dict Ordering**
- **Description**: Python 3.7+ guarantees dict insertion order, but JSON sorting required for portability
- **Impact**: Hashes match on single machine but differ across language boundaries
- **Probability**: Low (JSON sorting enforced)
- **Severity**: Critical (determinism guarantee violated)
- **Mitigation**:
  - Always use json.dumps with sort_keys=True
  - Test with Java/Go implementations to verify portability
  - Document JSON sorting requirement
  - Validate in CI/CD before merge

**Risk 2: Timestamp Leakage in Error Messages**
- **Description**: Wall-clock timestamp accidentally included in error message
- **Impact**: Error envelope hash varies across runs
- **Probability**: Medium (easy to miss)
- **Severity**: High (breaks determinism)
- **Mitigation**:
  - Enforce no wall-clock timestamps in error envelopes
  - Use only logical_timestamp field
  - Add test to validate no "datetime", "epoch", "time" in error strings
  - Code review checklist: verify all timestamp use

**Risk 3: Unordered Iteration in Capability Lists**
- **Description**: Capability lists iterated without sorting (e.g., dict iteration)
- **Impact**: Cell ordering in matrix non-deterministic
- **Probability**: Low (explicit sorting enforced)
- **Severity**: High (matrix construction non-deterministic)
- **Mitigation**:
  - Always sort capability lists before iteration
  - Test with Python -R (randomize hash seed)
  - Add static analysis rule: no unordered iteration
  - Code review: verify all loops sort first

**Risk 4: Floating-Point Precision in Constraints**
- **Description**: Rate limits or timeouts involve floating-point arithmetic
- **Impact**: Different rounding across runs or languages
- **Probability**: Low (constraints should be integers)
- **Severity**: Medium (could affect negotiation)
- **Mitigation**:
  - Use only integer constraints (no floats)
  - Test with extreme values (1, 999999)
  - Validate JSON serialization (integers stay integers)

### 10.3 Capability-System Risks

**Risk 1: Persona Capability Over-Declaration**
- **Description**: Persona declares capabilities it doesn't actually need
- **Impact**: Incorrect provider selection, wasted resources
- **Probability**: Medium (design doesn't enforce minimality)
- **Severity**: Low (wrong provider, not wrong answer)
- **Mitigation**:
  - Validate persona capability declarations during load
  - Add warnings for over-declared capabilities
  - Test persona with unused capabilities

**Risk 2: Provider Capability Under-Declaration**
- **Description**: Provider doesn't declare all capabilities it supports
- **Impact**: Persona cannot use available provider
- **Probability**: Medium (depends on provider honesty)
- **Severity**: Medium (lost routing options)
- **Mitigation**:
  - Require provider to declare all capabilities
  - Add audit trail for capability changes
  - Test with provider that updates capabilities mid-negotiation

**Risk 3: Governance Escalation**
- **Description**: Persona negotiates "baseline" but runtime enforces "strict"
- **Impact**: Execution blocked after negotiation succeeded
- **Probability**: Low (design separates governance from negotiation)
- **Severity**: High (execution failure)
- **Mitigation**:
  - Validate governance level is immutable during execution
  - Test runtime governance escalation scenarios
  - Add observability: log governance level changes

### 10.4 Integration Risks

**Risk 1: Capability Matrix ↔ Governance Envelope Conflict**
- **Description**: Capability negotiation allows model X, but governance envelope denies it
- **Impact**: Negotiated capabilities rejected at runtime
- **Probability**: Medium (two independent systems)
- **Severity**: High (execution failure after negotiation)
- **Mitigation**:
  - Validate capability compatibility with governance level
  - Add integration test: negotiate, then check governance
  - Document governance precedence (governance wins)

**Risk 2: Capability Matrix ↔ Runtime Pipeline Routing**
- **Description**: Matrix indicates provider X is compatible, but runtime cannot reach provider X
- **Impact**: Routing decision invalid at execution time
- **Probability**: Low (routing should validate provider availability)
- **Severity**: High (routing failure)
- **Mitigation**:
  - Add provider availability check before matrix construction
  - Test with unavailable provider scenarios
  - Add observability: log provider availability changes

**Risk 3: Capability Matrix ↔ Execution Envelope Stage Ordering**
- **Description**: Capability negotiation incompatible with execution stage ordering
- **Impact**: Execution stages cannot complete with negotiated capabilities
- **Probability**: Low (design considers stage ordering)
- **Severity**: Medium (execution failure)
- **Mitigation**:
  - Validate negotiated capabilities compatible with all stages
  - Test capability negotiation with various stage orderings
  - Add observability: log stage capability failures

### 10.5 Risk Summary Matrix

| Risk | Probability | Severity | Mitigation Priority |
|------|-------------|----------|---------------------|
| Capability Metadata Staleness | Medium | High | High |
| Circular Dependencies | Low | High | High |
| Normalization Inconsistency | Low | High | Critical |
| Logical Clock Skew | Medium | Medium | Medium |
| Hash Non-Determinism | Low | Critical | Critical |
| Timestamp Leakage | Medium | High | High |
| Unordered Iteration | Low | High | High |
| Persona Over-Declaration | Medium | Low | Low |
| Provider Under-Declaration | Medium | Medium | Medium |
| Governance Escalation | Low | High | Medium |
| Capability ↔ Governance Conflict | Medium | High | High |
| Capability ↔ Routing Conflict | Low | High | Medium |
| Capability ↔ Execution Conflict | Low | Medium | Medium |

---

## 11. Architectural Commentary

### 11.1 What is Strong

**Strength 1: Deterministic Capability Representation**
The design enforces deterministic capability representation through:
- Sorted lists (lexicographic ordering)
- Canonical JSON serialization (sort_keys=True)
- Immutable structures (no mutation after construction)
- Comprehensive hashing strategy (SHA256 of canonical JSON)

This is a strong architectural choice because it enables:
- Reproducible routing decisions
- Drift detection
- Cross-node verification
- Simplified testing

**Strength 2: Layered Compatibility Resolution**
The design separates compatibility concerns into layers:
- Model compatibility (semantic)
- Tool compatibility (syntactic)
- Governance compatibility (policy)
- Mode compatibility (execution)

This is strong because it allows independent verification of each layer and enables granular error reporting.

**Strength 3: Deterministic Negotiation Algorithm**
The negotiation algorithm avoids randomness through:
- Lexicographic selection (first compatible model/mode)
- Immutable fallback ordering
- Fixed constraint application sequence
- No backtracking

This is strong because the same negotiation inputs always produce the same outputs, enabling reproducible routing and deployment.

**Strength 4: Integration with Execution Envelope**
The capability system integrates cleanly with ExecutionContext:
- Negotiated capabilities inform stage ordering
- Governance compatibility informs evaluator selection
- Error envelopes propagate deterministically
- Logical timestamps align across engines

This is strong because it creates a cohesive system where capability matrix decisions flow naturally into execution.

### 11.2 What is Fragile

**Fragility 1: Capability Metadata Staleness**
The system assumes persona and provider loaders return fresh metadata:
- If loaders cache stale capabilities, routing decisions are incorrect
- No built-in cache invalidation mechanism
- No freshness validation

This is fragile because external systems (loaders) control correctness. Mitigation: Add metadata timestamp to loader response and validate freshness in matrix construction.

**Fragility 2: Normalization Rules Centralization**
All capability name normalization depends on canonical rules:
- If rules differ across components, hashes diverge
- If rules change, all old hashes become invalid
- No version tracking for normalization rules

This is fragile because normalization is distributed (persona loader, provider loader, compatibility check). Mitigation: Centralize normalization in single module, version rules, validate in tests.

**Fragility 3: Circular Dependency Detection**
The system doesn't explicitly detect circular dependencies:
- If Persona A requires Model X and Model X is only available through Persona B, and Persona B requires Persona A, infinite loop possible
- No cycle detection algorithm in compatibility or negotiation

This is fragile because it relies on constraints never being violated in practice. Mitigation: Add explicit cycle detection algorithm, test with pathological scenarios.

**Fragility 4: Governance Escalation Risk**
The system doesn't prevent governance escalation:
- Capability matrix negotiates based on declared governance level
- Runtime pipeline could enforce higher governance level
- No check that negotiated capabilities satisfy runtime governance

This is fragile because two independent systems (capability matrix, governance envelope) could diverge. Mitigation: Add validation that negotiated capabilities satisfy governance envelope constraints before execution.

### 11.3 What Should Be Improved

**Improvement 1: Dynamic Capability Updates**
Current design assumes capabilities are static (loaded once, never change):
- Should support runtime capability updates (model released, provider goes down)
- Should have versioned capabilities (v1, v2, v3)
- Should have fallback mechanism if capability becomes unavailable

Recommendation: Extend matrix construction to accept timestamp range and version constraints. Implement capability versioning. Add capability change event stream.

**Improvement 2: Capability Scoring and Ranking**
Current design treats all compatible options equally:
- "First compatible model" is arbitrary (lexicographic)
- Should have scoring mechanism (latency, cost, reliability)
- Should have ranking algorithm (prefer faster provider)

Recommendation: Add capability preference system (weighted scoring). Define scoring rules deterministically. Extend negotiation to consider scoring. This allows routing optimization within determinism constraints.

**Improvement 3: Capability Negotiation Fallback Chain**
Current design has single fallback ordering (FALLBACK_MODELS):
- Should have persona-specific preference ordering
- Should have provider-specific affinity rules
- Should handle failure gracefully

Recommendation: Extend NegotiatedCapabilities to include preference chain. Add provider affinity metadata. Implement ordered fallback with logging.

**Improvement 4: Capability Error Recovery**
Current design returns error on incompatibility:
- Should have recovery suggestions (use different model, use different provider)
- Should have retry mechanism (wait for new provider capability)
- Should have escalation path

Recommendation: Extend CapabilityErrorEnvelope to include suggestions. Add automatic retry with exponential backoff. Implement escalation to admin for manual intervention.

**Improvement 5: Capability Observability**
Current design has minimal observability:
- Should have metrics (compatibility rate, negotiation success rate)
- Should have traces (which capabilities were considered, why selected)
- Should have audit logs (who changed capabilities, when)

Recommendation: Add instrumentation throughout capability system. Define metrics SLOs. Implement audit trail for capability changes. Export traces to observability backend.

### 11.4 What Should Be Deferred

**Deferral 1: Distributed Capability Registry**
The system currently assumes centralized capability registry (all metadata from single loaders):
- Distributed registry could sync capabilities across multiple data centers
- Would require distributed consensus, conflict resolution
- Adds significant complexity

Recommendation: Defer to CIET-2.10.1.9 or future ticket. For now, assume centralized registry with occasional replication.

**Deferral 2: Capability Marketplace**
A future system could allow dynamic capability registration:
- Providers advertise new capabilities
- Personas subscribe to capability updates
- Market-based pricing for capabilities

Recommendation: Defer to future roadmap phase. Requires significant architectural changes. Not in scope for CIET-2.10.1.8.

**Deferral 3: Capability Machine Learning**
A future system could use ML to predict capability compatibility:
- Learn patterns from successful/failed negotiation history
- Predict which capabilities are actually needed
- Optimize routing based on learned preferences

Recommendation: Defer to future roadmap phase. Introduces non-determinism (model weights). Would require separate system. Not compatible with determinism requirement.

**Deferral 4: Capability Security Policies**
The system could enforce fine-grained security policies:
- Which personas can use which models
- Which providers can access which tools
- Encryption/isolation requirements for certain capabilities

Recommendation: Defer to CIET-2.10.1.9 or future security ticket. For now, treat governance envelope as sufficient policy enforcement.

### 11.5 Architectural Closure

The Capability Matrix Lock (CIET-2.10.1.8) completes the four-engine locked architecture:

- **Persona Engine v1.1**: Personas declare capabilities (deterministic)
- **Provider Layer v1.4**: Providers declare capabilities (deterministic)
- **Governance Envelope v1.1**: Governance constraints on capabilities (deterministic)
- **Execution Envelope v1.1**: Negotiated capabilities inform stage ordering (deterministic)
- **Capability Matrix v1.1**: Deterministic routing decisions (NEW in CIET-2.10.1.8)

The matrix layer bridges Persona Engine → Provider Layer, ensuring that routing decisions are:
1. **Deterministic**: Same input → same output
2. **Verifiable**: Canonical hashes enable drift detection
3. **Compatible**: With governance, execution, and distributed constraints
4. **Observable**: Full traceability of compatibility and negotiation decisions

This enables RC-Journey-1.0.0 Alpha Foundations Cooldown to proceed to CIET-2.10.1.9 (Capability Matrix Distribution) with locked, verified, deterministic routing semantics.

---

## End of Technical Blueprint

**Blueprint Status**: Complete
**Expected Execution**: CIET-2.10.1.8 unified execution (all 7 subtasks)
**Next Stage**: Test suite implementation and validation
