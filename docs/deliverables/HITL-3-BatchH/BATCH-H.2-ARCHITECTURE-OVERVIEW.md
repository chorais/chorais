# Batch H.2: Persona Inheritance + Merge Semantics
## Architecture Overview & DECOR Analysis

**Date:** 2026-09-17  
**Status:** Architecture phase complete; ready for implementation  
**Audience:** Implementation team, architecture reviewers, RC planning committee

---

## 🎯 Executive Summary

Batch H.2 adds persona semantics to the ECOS lowering pipeline:

```
Assembly → Persona Resolution → Scena → IR → EffectiveIR
           ↑↑↑ H.2 SCOPE ↑↑↑
```

**Core Deliverable:** Deterministic persona inheritance + metadata merging + conflict detection, fully integrated with H.1's PersonaIR and ScenaIRWithPersonaMetadata.

**Key Innovation:** Two-namespace persona model:
- **Execution Personas** (Assembly personas) — lowered into IR ✅ H.2
- **Cognition Personas** (Standard library personas) — loaded at runtime ✅ Batch I

**Acceptance Criteria:** 12 items (persona inheritance, metadata merging, conflict detection, normalization, resolution, scena integration, determinism, backward compatibility, round-tripability, zero breaking changes, zero grammar changes, zero AST changes).

---

## 🏗️ DECOR ANALYSIS

### D — DESIGNS (What We Build)

#### Design 1: PersonaMetadataValidator
**Purpose:** Centralized, deterministic metadata validation + default injection

**Scope:**
- Whitelist-based key validation (VALID_KEYS)
- Type conflict detection (parent float, child str → error)
- Default injection (apply DEFAULT_METADATA for missing keys)
- Human-readable error messages with recovery hints

**Location:** `chord/pipeline_v2/assembly_lowering.py`

**Key Methods:**
```python
class PersonaMetadataValidator:
    @staticmethod
    def validate(metadata: Dict[str, Any]) -> Dict[str, Any]:
        """Validate, normalize, inject defaults. Return normalized metadata."""
    
    @staticmethod
    def detect_type_conflict(key: str, parent_val: Any, child_val: Any) -> bool:
        """Return True if types differ (int vs str → conflict)."""
```

**Whitelist (H.2):**
```python
VALID_KEYS = {
    "model", "temperature", "max_tokens", "top_p",
    "frequency_penalty", "presence_penalty", "system_prompt",
    "capabilities", "governance_tags", "provenance_tags"
}
```

**Default Values (H.2):**
```python
DEFAULT_METADATA = {
    "model": "gpt-4.1",
    "temperature": 0.2,
    "max_tokens": 4096,
    "top_p": 1.0,
    "frequency_penalty": 0.0,
    "presence_penalty": 0.0,
    "system_prompt": "",
    "capabilities": [],
    "governance_tags": [],
    "provenance_tags": [],
}
```

**Three-Tier Default Hierarchy:**
1. Explicit in persona metadata
2. Registry defaults (from ~/.chorais/defaults.json or registry API)
3. Built-in DEFAULT_METADATA

---

#### Design 2: Enhanced resolve_personas() Function
**Purpose:** Extend H.1 persona resolution with H.2 semantics

**New Responsibilities (H.2 additions to H.1):**
| Capability | H.1 | H.2 | Implementation |
|---|---|---|---|
| Circular inheritance detection | ✅ | ✅ | Reuse H.1 logic |
| Missing parent detection | ✅ | ✅ | Reuse H.1 logic |
| **Metadata key validation** | ❌ | ✅ | PersonaMetadataValidator |
| **Type conflict detection** | ❌ | ✅ | detect_type_conflict() |
| **Default injection** | ❌ | ✅ | normalize_metadata() |
| **Metadata normalization** | ❌ | ✅ | PersonaMetadataValidator |

**Determinism Guarantee:**
```python
for persona_name in sorted(personas_dict.keys()):  # SORTED for determinism
    for key in sorted(metadata.keys()):             # SORTED for determinism
        # Process in alphabetical order
```

**Error Handling:**
```python
if invalid_key in metadata:
    raise PersonaResolutionError(
        message=f"Invalid metadata key '{invalid_key}' in persona '{name}'. "
                f"Valid keys: {sorted(VALID_KEYS)}",
        filename=..., line=..., column=...
    )
```

---

#### Design 3: ScenaIRWithPersonaMetadata Enhancement
**Purpose:** Attach normalized PersonaIR objects (not just metadata dicts)

**Current Structure (H.1):**
```python
@dataclass(frozen=True, slots=True)
class ScenaIRWithPersonaMetadata:
    name: str
    version: str
    stages: Dict[str, Any]
    persona_metadata: Dict[str, Dict[str, Any]]  # {persona_name: metadata_dict}
```

**Enhanced Structure (H.2):**
```python
@dataclass(frozen=True, slots=True)
class ScenaIRWithPersonaMetadata:
    name: str
    version: str
    stages: Dict[str, Any]
    persona_metadata: Dict[str, Dict[str, Any]]  # KEEP for H.3 merging
    personas: Dict[str, PersonaIR] = field(default_factory=dict)  # NEW: normalized objects
```

**Why Two Fields?**
- `persona_metadata`: Stores metadata dicts for H.3 scena merge operations
- `personas`: Stores normalized PersonaIR objects for direct access

**Usage in normalize_scenas():**
```python
for scena_name, scena_data in scenas_dict.items():
    # Extract persona references from scena
    persona_names = scena_data.get("personas", {}).keys()
    
    # Validate references exist
    for persona_name in persona_names:
        if persona_name not in resolved_personas:
            raise ScenaNormalizationError(f"Unknown persona {persona_name}")
    
    # Attach normalized persona objects
    personas_ir = {
        persona_name: resolved_personas[persona_name]
        for persona_name in persona_names
    }
    
    # Build ScenaIRWithPersonaMetadata with both fields
    scena_ir = ScenaIRWithPersonaMetadata(
        name=scena_name,
        version=scena_data.get("version"),
        stages=scena_data.get("stages", {}),
        persona_metadata={...},  # For H.3
        personas=personas_ir,    # For direct access
    )
```

---

#### Design 4: Default Injection Architecture
**Purpose:** Support three-tier default hierarchy without breaking roundtrip

**Load Sequence:**
```
1. Initialize defaults = {}
2. Merge with DEFAULT_METADATA (built-in)
3. Merge with registry defaults (from ~/.chorais/defaults.json, if exists)
4. Merge with explicit persona metadata (overrides all)
```

**Implementation Point:**
```python
def normalize_metadata(metadata: Dict[str, Any]) -> Dict[str, Any]:
    """
    Apply defaults for missing keys + validate keys.
    Returns normalized metadata with all VALID_KEYS present.
    """
    # Load registry defaults
    registry_defaults = load_defaults_from_registry()  # ~/.chorais/defaults.json
    
    # Start with built-in defaults
    normalized = dict(DEFAULT_METADATA)
    
    # Apply registry defaults (override built-in)
    normalized.update(registry_defaults)
    
    # Apply explicit metadata (override registry and built-in)
    normalized.update(metadata)
    
    # Validate all keys are valid
    for key in normalized.keys():
        if key not in VALID_KEYS:
            raise PersonaResolutionError(f"Invalid key: {key}")
    
    return normalized
```

**Registry Format (~/.chorais/defaults.json):**
```json
{
    "model": "gpt-4-turbo",
    "temperature": 0.3,
    "max_tokens": 8192,
    "governance_tags": ["company-policy", "audit-enabled"]
}
```

**Roundtrip Support:**
```python
# Store which defaults were applied (for roundtrip)
@dataclass(frozen=True, slots=True)
class PersonaIR:
    name: str
    extends: Optional[str]
    metadata: Dict[str, Any]
    injected_keys: Set[str] = field(default_factory=set)  # Track defaults
    
    def to_chord(self) -> str:
        """Reconstruct Chord syntax. Omit injected keys (not explicit)."""
        explicit_metadata = {
            k: v for k, v in self.metadata.items()
            if k not in self.injected_keys
        }
        # Generate persona block with only explicit metadata
```

---

### E — EXTENSIONS (What We Prepare for Future)

#### Extension 1: Persona Reference Validation (H.2 → H.3)
**Current (H.2):** Validate scena persona references within assembly only.
```python
# H.2: Local validation
if persona_name not in assembly.personas:
    raise PersonaResolutionError(f"Unknown persona: {persona_name}")
```

**Future (H.3):** Support external persona references (imports, registry).
```python
# H.3: External validation
def resolve_external_persona_ref(ref: str) -> PersonaIR:
    """Resolve 'module.PersonaA' or 'registry://PersonaA'"""
```

---

#### Extension 2: Semantic Type Validation (H.2 → H.4)
**Current (H.2):** Accept any type; detect type conflicts only.
```python
# H.2: Permissive
def is_type_conflict(parent_val, child_val) -> bool:
    return type(parent_val).__name__ != type(child_val).__name__
```

**Future (H.4):** Strict range + type validation.
```python
# H.4: Semantic validation
METADATA_SCHEMA = {
    "temperature": {"type": float, "min": 0.0, "max": 1.0},
    "max_tokens": {"type": int, "min": 1},
}

def validate_semantic(key: str, value: Any) -> bool:
    schema = METADATA_SCHEMA.get(key)
    if not schema:
        return True  # No semantic constraint
    # Check type and range...
```

---

#### Extension 3: Multi-Parent Inheritance (H.2 → H.3+)
**Current (H.2):** Single inheritance only.
```python
@dataclass(frozen=True)
class PersonaIR:
    extends: Optional[str]  # Single parent
```

**Future (H.3+):** Mixin-style multi-parent.
```python
# Future design (not H.2)
@dataclass(frozen=True)
class PersonaIR:
    extends: Optional[str]
    implements: List[str] = field(default_factory=list)  # Interface list
```

---

#### Extension 4: Metadata Key Registry Plugin System (H.2 → H.4/H.5)
**Current (H.2):** Static VALID_KEYS whitelist.
```python
VALID_KEYS = {"model", "temperature", ...}  # Hardcoded
```

**Future (H.4/H.5):** Dynamic key registration.
```python
# Future design (not H.2)
class MetadataKeyRegistry:
    @staticmethod
    def register_key(key: str, validator: Callable[[Any], bool]):
        """Allow plugins to register new metadata keys."""

# Usage (H.4 governance or H.5 plugins)
MetadataKeyRegistry.register_key("audit_enabled", lambda v: isinstance(v, bool))
MetadataKeyRegistry.register_key("slo_tier", lambda v: v in ["gold", "silver", "bronze"])
```

---

### C — CONSTRAINTS (What We Cannot Do)

#### Constraint 1: No Grammar Changes
**Rule:** `spec/chord.ebnf` frozen during H.2.

**Implication:**
- All H.2 functionality uses existing persona syntax
- No new keywords or grammar productions
- Work entirely in `assembly_lowering.py` module

**Verification:** `git diff spec/chord.ebnf` must be empty after H.2.

---

#### Constraint 2: No AST Changes Outside Persona Nodes
**Rule:** `chord/parser/ast.py` untouched for non-persona types.

**Implication:**
- Only add new persona-related AST nodes if absolutely necessary
- Don't modify StageAST, ScenaAST, WithBlockAST, qualifier ASTs
- All persona work happens in `assembly_lowering.py` (IR layer)

**Recommendation:** Don't modify `ast.py` at all. Keep all H.2 work in lowering module.

**Verification:** Review `ast.py` diffs carefully; keep changes surgical if any.

---

#### Constraint 3: Deterministic Lowering
**Rule:** Same input → same output, always.

**Implementation:**
```python
# ALWAYS sort before iteration
for persona_name in sorted(personas_dict.keys()):
    for metadata_key in sorted(metadata.keys()):
        # Process in deterministic order
```

**Test:** Run `resolve_personas()` 100x on same input; verify output hash is identical all 100 times.

**Verification:** Add determinism test to test suite.

---

#### Constraint 4: Backward Compatibility
**Rule:** All existing Chord files must parse and lower correctly after H.2.

**Implication:**
- H.2 must not break H.1 functionality
- All H.1 tests must still pass
- AssemblyIR schema changes must be additive only

**Verification:** `chord-test-all` must pass 100% after H.2 complete.

---

#### Constraint 5: Zero Breaking Changes to IR Schema
**Rule:** Schema evolution is additive only.

**H.1 Schema:**
```python
PersonaIR(name, extends, metadata)
ScenaIRWithPersonaMetadata(name, version, stages, persona_metadata)
```

**H.2 Addition (additive):**
```python
PersonaIR(name, extends, metadata, injected_keys)  # NEW field (optional)
ScenaIRWithPersonaMetadata(..., personas)          # NEW field (optional)
```

**Non-Breaking Strategy:** Use `field(default_factory=dict)` for new fields so old code still works.

---

### O — OPPORTUNITIES (High-Value Future Work)

#### Opportunity 1: Registry-Based Defaults Infrastructure
**Scope:** H.2 can scaffold; valuable for ops/compliance teams

**Benefit:**
- Org can define company-wide defaults (model, temperature, governance tags)
- No code changes needed to apply org policies
- Supports multi-team configurations (different defaults per team)

**Implementation (H.2):**
```python
def load_defaults_from_registry() -> Dict[str, Any]:
    """Load ~/.chorais/defaults.json if it exists. Otherwise return {}."""
    registry_file = Path.home() / ".chorais" / "defaults.json"
    if not registry_file.exists():
        return {}
    
    try:
        with open(registry_file) as f:
            return json.load(f)
    except Exception as e:
        # Log warning; fall back to built-in defaults
        return {}
```

**High-Value Extension (H.4 governance):**
- Load defaults from registry API (not just local file)
- Support team-scoped defaults
- Support audit logging of which defaults were applied

**Effort:** Low (2-3 hours for H.2 scaffold). High value for compliance/ops.

---

#### Opportunity 2: Comprehensive Error Messages with Recovery Hints
**Scope:** H.2 error reporting

**Benefit:** Users can self-recover without documentation

**Examples:**
```
❌ Circular inheritance detected: PersonaA → PersonaB → PersonaA
   💡 Break the cycle by removing 'extends PersonaB' from PersonaA

❌ Unknown metadata key 'temp' in PersonaA
   💡 Did you mean 'temperature'? Valid keys: [model, temperature, max_tokens, ...]

❌ Type conflict in PersonaB.temperature: parent=0.2 (float), child="high" (str)
   💡 Use consistent types. Change "high" to a float (0.5-0.7) or to a string in parent.
```

**Implementation (H.2):**
```python
raise PersonaResolutionError(
    message=f"Circular inheritance detected: {' → '.join(cycle)}. "
            f"Break the cycle by removing 'extends' from one persona.",
    filename=filename,
    line=line,
    column=column,
)
```

**Test Coverage:** Add error message tests (verify hint is present).

**Effort:** Low (1-2 hours). High DX impact.

---

#### Opportunity 3: Determinism Audit Trail (Scaffold)
**Scope:** H.2 can scaffold; full in H.4 (governance)

**Benefit:** Future debugging (why did persona resolution produce X instead of Y?)

**Implementation (H.2):**
```python
def resolve_personas(
    personas_dict: Dict[str, Dict[str, Any]],
    emit_audit_trail: bool = False,
) -> Dict[str, PersonaIR]:
    """
    Resolve personas. Optionally emit audit trail for debugging.
    Audit trail shows: inheritance resolution steps, conflicts detected, defaults applied.
    """
    audit_trail = [] if emit_audit_trail else None
    
    # ... resolution logic ...
    
    if emit_audit_trail:
        audit_trail.append({
            "step": "resolve_persona_X",
            "parent": "parent_persona",
            "metadata_merged": {...},
            "defaults_applied": [...],
        })
    
    if emit_audit_trail:
        return personas_ir, audit_trail
    return personas_ir
```

**Test Usage:**
```python
personas_ir, trail = resolve_personas(personas_dict, emit_audit_trail=True)
assert trail[0]["step"] == "resolve_persona_A"
assert trail[0]["defaults_applied"] == ["temperature", "max_tokens"]
```

**Future (H.4):** Emit audit trail in governance envelope for compliance auditing.

**Effort:** Medium (3-4 hours for scaffold). High future value.

---

#### Opportunity 4: Metadata Conflict Resolution Strategies (H.2 → H.4)
**Scope:** H.2 detects conflicts; H.4 can provide resolution strategies

**Future Design (not H.2):**
```python
class ConflictResolution(Enum):
    PARENT_WINS = "use parent value"
    CHILD_WINS = "use child value"  # Current H.2 strategy
    MERGE = "merge lists/dicts"
    ERROR = "raise error"  # Current H.2 on type conflicts

def resolve_with_strategy(
    parent_val: Any,
    child_val: Any,
    strategy: ConflictResolution = ConflictResolution.CHILD_WINS
) -> Any:
    """Resolve conflict using specified strategy."""
```

**Effort:** High. Lower priority.

---

### R — RISKS (What Could Go Wrong)

#### Risk 1: Circular Inheritance Detection Incompleteness
**Severity:** HIGH | **Likelihood:** MEDIUM

**Issue:** If circular detection misses a cycle, `resolve_personas()` could hang in infinite loop.

**Current Mitigation (from H.1):** Proven circular detection logic reused.

**H.2 Additions:**
- Add unit tests for complex cycles (A→B→C→A, A→B→A→C, etc.)
- Add iteration limit as safety net
- Document cycle detection algorithm

**Implementation:**
```python
def detect_circular_inheritance(personas_dict: Dict[str, Dict[str, Any]]) -> Optional[List[str]]:
    """Return cycle list if found, None if no cycle."""
    visited = set()
    recursion_stack = set()
    
    def has_cycle(name: str) -> Optional[List[str]]:
        visited.add(name)
        recursion_stack.add(name)
        
        parent = personas_dict[name].get("extends")
        if parent:
            if parent in recursion_stack:
                return [name, parent]  # Found cycle
            if parent not in visited:
                cycle = has_cycle(parent)
                if cycle:
                    return cycle + [name]
        
        recursion_stack.remove(name)
        return None
    
    for name in personas_dict:
        if name not in visited:
            cycle = has_cycle(name)
            if cycle:
                return cycle
    
    return None
```

**Test:** Add 10+ cycle patterns.

---

#### Risk 2: Type Conflict Detection Too Permissive
**Severity:** MEDIUM | **Likelihood:** MEDIUM

**Issue:** Accepting any type could silently allow nonsensical metadata (temperature=[], model={}).

**Current Mitigation:** Semantic validation deferred to H.4.

**H.2 Additions:**
- Document that H.2 is permissive; H.4 adds semantic validation
- Provide comprehensive error messages when type conflicts occur
- Add error tests verifying type conflict detection works

**Implementation:**
```python
def resolve_with_type_validation(parent_meta: Dict, child_meta: Dict) -> Dict:
    """Merge metadata, detecting type conflicts."""
    merged = dict(parent_meta)
    
    for key, child_val in child_meta.items():
        if key in merged:
            parent_val = merged[key]
            if type(parent_val).__name__ != type(child_val).__name__:
                raise PersonaResolutionError(
                    message=f"Type conflict in metadata key '{key}': "
                            f"parent type {type(parent_val).__name__}, "
                            f"child type {type(child_val).__name__}. "
                            f"Use consistent types.",
                    ...
                )
        merged[key] = child_val
    
    return merged
```

**Test:** Add type conflict tests (int vs str, float vs list, etc.).

---

#### Risk 3: Default Injection Breaks Roundtrip
**Severity:** HIGH | **Likelihood:** LOW

**Issue:** If defaults are injected during lowering but not recorded, IR → Chord reconstruction loses information.

**Current Mitigation:** Track injected defaults in PersonaIR.

**Implementation:**
```python
@dataclass(frozen=True)
class PersonaIR:
    name: str
    extends: Optional[str]
    metadata: Dict[str, Any]
    injected_keys: Set[str] = field(default_factory=set)  # Track defaults
    
    def to_chord(self) -> str:
        """Reconstruct Chord. Omit injected keys (not explicit)."""
        explicit_metadata = {
            k: v for k, v in self.metadata.items()
            if k not in self.injected_keys
        }
        # Reconstruct persona block with only explicit metadata
        ...
```

**Test:** Roundtrip test verifies:
```python
# Start with minimal persona (only model specified)
input_chord = "persona A { model: 'gpt-4' }"

# Lower to IR (inject defaults)
personas_ir = resolve_personas(parse(input_chord))
assert personas_ir["A"].metadata["temperature"] == 0.2  # Default injected
assert "temperature" in personas_ir["A"].injected_keys  # Track

# Reconstruct Chord (omit injected)
output_chord = personas_ir["A"].to_chord()
assert output_chord == "persona A { model: 'gpt-4' }"  # No temperature

# Verify semantically equivalent (same EffectiveIR output)
ir1 = lower_to_effective_ir(parse(input_chord))
ir2 = lower_to_effective_ir(parse(output_chord))
assert ir1 == ir2  # Same effective IR
```

**Action:** Implement `injected_keys` tracking + roundtrip test.

---

#### Risk 4: Registry Default Loading Fails Silently
**Severity:** MEDIUM | **Likelihood:** MEDIUM

**Issue:** If ~/.chorais/defaults.json is missing or malformed, system should fail loudly.

**Current Mitigation:** Graceful fallback to built-in defaults.

**Implementation:**
```python
def load_defaults_from_registry() -> Dict[str, Any]:
    """Load ~/.chorais/defaults.json. Fail loudly if malformed, gracefully if missing."""
    registry_file = Path.home() / ".chorais" / "defaults.json"
    
    if not registry_file.exists():
        # Graceful: no file, use built-in defaults
        return {}
    
    try:
        with open(registry_file) as f:
            defaults = json.load(f)
            # Validate defaults are well-formed
            for key, value in defaults.items():
                if key not in VALID_KEYS:
                    raise PersonaResolutionError(
                        message=f"Invalid metadata key in ~/.chorais/defaults.json: {key}"
                    )
            return defaults
    except json.JSONDecodeError as e:
        # Fail loudly: malformed JSON
        raise PersonaResolutionError(
            message=f"Malformed JSON in ~/.chorais/defaults.json: {e}"
        )
```

**Test:**
- Test with missing file (should return {})
- Test with malformed JSON (should raise error)
- Test with invalid keys (should raise error)

---

#### Risk 5: H.2 Tests Become Synthetic (90% Problem from RC Audit)
**Severity:** HIGH | **Likelihood:** MEDIUM

**Issue:** RC audit found 90% of tests are synthetic (mocked outputs, not wired). H.2 could repeat.

**Current Mitigation:** Enforce wired test standards.

**Definition of "Wired Test":**
- ✅ Calls actual `resolve_personas()` or `normalize_metadata()`
- ✅ Uses fixtures for test data (not mocks)
- ❌ Does NOT mock return values
- ❌ Does NOT assert on mocked outputs
- ✅ Asserts on actual function output

**Examples:**

**Synthetic (BAD):**
```python
# DON'T DO THIS
def test_persona_inheritance():
    mock_resolve = MagicMock(return_value={"PersonaA": mock_persona_ir})
    result = mock_resolve(...)
    assert result == {"PersonaA": mock_persona_ir}  # Asserts on mock!
```

**Wired (GOOD):**
```python
# DO THIS
def test_persona_inheritance():
    personas_dict = {"PersonaA": {"name": "PersonaA", "metadata": {"model": "gpt-4"}}}
    result = resolve_personas(personas_dict)  # Call actual function
    assert result["PersonaA"].name == "PersonaA"
    assert result["PersonaA"].metadata["model"] == "gpt-4"
```

**Test:**
- 50+ tests total
- 0% synthetic (all wired)
- 100% asserting on actual function output

**Action:** Code review all tests for synthetic patterns before finalizing.

---

## 📊 Implementation Roadmap

### Phase 1: PersonaMetadataValidator + Default Injection (1-2 hours)
- [ ] Create PersonaMetadataValidator class
- [ ] Implement validate() method
- [ ] Implement detect_type_conflict() method
- [ ] Implement load_defaults_from_registry() function
- [ ] Add comprehensive docstrings

**Tests:** 8 tests

---

### Phase 2: Enhanced resolve_personas() (2-3 hours)
- [ ] Extend with metadata validation
- [ ] Add type conflict detection
- [ ] Apply defaults for missing keys
- [ ] Maintain deterministic ordering (sorted keys)
- [ ] Comprehensive error reporting

**Tests:** 12 tests

---

### Phase 3: ScenaIRWithPersonaMetadata Enhancement (1 hour)
- [ ] Add `personas: Dict[str, PersonaIR]` field
- [ ] Update to_dict() method
- [ ] Update normalize_scenas() to populate field
- [ ] Update existing tests

**Tests:** 10 tests

---

### Phase 4: Comprehensive Test Suite (2-3 hours)
- [ ] MetadataValidator: 8 tests
- [ ] resolve_personas() extended: 12 tests
- [ ] Scena-persona integration: 10 tests
- [ ] Conflict detection: 8 tests
- [ ] Round-trip: 8 tests
- [ ] Edge cases: 6 tests

**Total:** 52 tests, all wired

---

### Phase 5: Design Documentation (1-2 hours)
- [ ] BATCH-H.2-PERSONA-INHERITANCE.md
- [ ] BATCH-H.2-PERSONA-MERGE-SEMANTICS.md
- [ ] BATCH-H.2-PERSONA-RESOLUTION.md

---

### Phase 6: Validation (1 hour)
- [ ] All 52 tests passing
- [ ] chord-sanity passing
- [ ] chord-test-all passing
- [ ] Determinism verified (100 lowering cycles)
- [ ] Documentation complete

---

## ✅ Success Criteria (12 Items)

1. ✅ Persona inheritance semantics (extends, metadata merging)
2. ✅ Persona metadata normalization (defaults, validation)
3. ✅ Conflict detection (circular, missing, invalid keys/types)
4. ✅ Persona resolution (deterministic, stable ordering)
5. ✅ Persona → Scena integration (attach normalized persona to scena)
6. ✅ Full test suite passing (50+ wired tests)
7. ✅ Full sanity utility integration (chord-sanity + chord-test-all)
8. ✅ Zero breaking changes (backward compatible)
9. ✅ Zero grammar changes (spec/chord.ebnf frozen)
10. ✅ Zero AST changes outside persona nodes
11. ✅ Zero IR schema changes (additive only)
12. ✅ Determinism guarantee (100 cycles → identical output)

---

**Document Owner:** Calum Shaw-MacKay (Tech Lead)  
**Status:** Architecture complete; ready for implementation  
**Next Action:** Begin Phase 1 (PersonaMetadataValidator)

