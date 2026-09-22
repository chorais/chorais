# HITL-3 Batch H.2 Session Log
## Persona Inheritance + Persona Merge Semantics

**Date Opened:** 2026-09-17  
**Status:** IMPLEMENTATION PHASE 1 — PersonaMetadataValidator + Conflict Detection Architecture  
**Owner:** Tech Lead (Calum) + Implementation Agent (GC)  
**Previous Tranche:** H.1 Complete (23/23 tests, 350+ lines)  
**Target Completion:** 50+ wired tests, 3 design documents, all acceptance criteria met

---

## 🎯 BATCH H.2 MANDATE

Implement the persona semantics layer of the ECOS lowering pipeline:
```
Assembly → Persona Resolution → Scena → IR → EffectiveIR
           ↑↑↑ H.2 SCOPE ↑↑↑
```

**Goal:** Deterministic persona inheritance + metadata merging + conflict detection, fully integrated with H.1's PersonaIR and ScenaIRWithPersonaMetadata.

**Success Criteria (12 acceptance items):**
1. ✅ Persona inheritance semantics (extends, metadata merging)
2. ✅ Persona metadata normalization (defaults, validation)
3. ✅ Conflict detection (circular, missing, invalid keys/types)
4. ✅ Persona resolution (deterministic, stable ordering)
5. ✅ Persona → Scena integration (attach normalized persona to scena)
6. ✅ Full test suite passing (50+)
7. ✅ Full sanity utility integration
8. ✅ Zero breaking changes
9. ✅ Zero grammar changes
10. ✅ Zero AST changes outside persona nodes
11. ✅ Zero IR schema changes
12. ✅ Determinism guarantee

---

## 📋 ARCHITECTURAL DECISIONS & EARLY CLARIFICATIONS

### Decision 1: Two Persona Namespaces (Final)
**Status:** AUTHORITATIVE — Both valid, both required

**Namespace A — Execution Personas (Assembly Personas)**
- Declared inside Assembly blocks
- Participate in scena → IR → EffectiveIR lowering ← **H.2 HANDLES THESE**
- Support inheritance (H.2)
- Support metadata merging (H.2)
- Are compiled into EffectiveIR

**Namespace B — Cognition Personas (Standard Library)**
- Declared as standalone .chord files
- Referenced by scena execution
- Loaded from persona registry at runtime
- NOT lowered into IR or EffectiveIR ← **H.2 IGNORES THESE**
- NOT part of persona inheritance in H.2
- Hydrated during runtime (Batch I)

**Critical Rule:** H.2 MUST support referencing cognition personas as runtime identifiers, but NOT as lowering objects.

**Implication:** `resolve_personas()` must distinguish between:
- Assembly personas (inheritance, merging, default injection)
- Cognition persona references (pass-through, no lowering)

---

### Decision 2: Persona Metadata Whitelist (Final)
**Status:** AUTHORITATIVE — Strict list for H.2, extensible in H.4

**Whitelist (exact for H.2):**
```
- model                  # str, required
- temperature           # float, 0.0–1.0 (validation deferred to H.4)
- max_tokens            # int, >0 (validation deferred to H.4)
- top_p                 # float, 0.0–1.0 (validation deferred to H.4)
- frequency_penalty     # float, -2.0–2.0 (validation deferred to H.4)
- presence_penalty      # float, -2.0–2.0 (validation deferred to H.4)
- system_prompt         # str
- capabilities          # list
- governance_tags       # list
- provenance_tags       # list
```

**Enforcement Rule:** Invalid keys → `PersonaResolutionError` immediately.

**Rationale:** Deterministic validation requires exact schema. Semantic validation (ranges, constraints) deferred to H.4.

---

### Decision 3: Default Metadata Application (Final)
**Status:** AUTHORITATIVE — Apply only if missing, support registry/~/.chorais

**Default Values (for missing keys):**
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
1. **Explicit in persona** → Use explicit value
2. **Defined in ~/.chorais/defaults.json** (dev mode) → Use file default
3. **Built-in DEFAULT_METADATA** → Use fallback

**Implementation Point:** `normalize_metadata()` function applies defaults after validation.

**Rationale:** Supports Minor Chord (reduced syntax) and org policies (registry defaults).

---

### Decision 4: Scena Persona Overrides (Deferred to H.3)
**Status:** DEFERRED — Out of H.2 scope

**Why:** Scena-level overrides are part of scena merge semantics (H.3), not persona inheritance (H.2).

**Implementation Note:** H.2 may prepare data structure (persona_overrides field in ScenaIRWithPersonaMetadata) for H.3 consumption, but H.2 does NOT apply overrides.

---

### Decision 5: PersonaIR Field Naming (Final)
**Status:** AUTHORITATIVE — Keep `extends` for backward compatibility

**Field Name:** `extends` (NOT `parent`)

**Rationale:** H.1 already implemented `extends`. Changing field name breaks backward compatibility.

**Usage:** `PersonaIR.extends` semantically means "parent persona name".

---

### Decision 6: Multiple Personas per Scena (Final)
**Status:** AUTHORITATIVE — Keep multiple persona support from H.1

**Design:**
```python
ScenaIRWithPersonaMetadata:
    persona_metadata: Dict[str, Dict[str, Any]]  # {persona_name: metadata}
```

**H.2 Behavior:**
- Support multiple personas per scena
- Normalize each persona independently
- Preserve all persona metadata
- Attach full persona objects in H.2 (not just dicts)

**Future:** H.3 (scena merge) and H.4 (governance) may restrict to primary persona, but H.2 preserves flexibility.

---

### Decision 7: Metadata Type Validation Strategy (Final)
**Status:** AUTHORITATIVE — Permissive type acceptance in H.2

**Rule:** Accept any Python type for metadata values.

**Conflict Detection:** Only flag type conflicts (parent int, child str) in inheritance chains.

**Range Validation:** Deferred to H.4 (governance envelope).

**Examples:**
- ✅ Parent temp=0.2 (float), child temp=0.5 (float) → OK (same type, override)
- ✅ Parent model="gpt-4.1" (str), child model="gpt-4-turbo" (str) → OK (same type, override)
- ❌ Parent temp=0.2 (float), child temp="high" (str) → ERROR (type mismatch)
- ✅ Parent temp=0.2 (float), child adds new_key="value" (str) → OK (new key, different type)

---

### Decision 8: "Incompatible" Type Definition (Final)
**Status:** AUTHORITATIVE — Different Python types = incompatible

**Definition:**
```python
def is_type_conflict(key: str, parent_val: Any, child_val: Any) -> bool:
    return type(parent_val).__name__ != type(child_val).__name__
```

**Rationale:** Semantic validation (0.2 vs 1.5, both valid floats) belongs to H.4. H.2 only detects structural conflicts.

---

## 📊 DECOR ANALYSIS (DESIGNS, EXTENSIONS, CONSTRAINTS, OPPORTUNITIES, RISKS)

### 🏗️ DESIGNS

#### Design 1: PersonaMetadataValidator Class
**Purpose:** Centralized, deterministic metadata validation

**Responsibilities:**
- Validate keys against whitelist
- Detect type conflicts in inheritance chains
- Apply defaults for missing keys
- Report errors with human-readable messages

**Location:** `chord/pipeline_v2/assembly_lowering.py`

**Structure:**
```python
class PersonaMetadataValidator:
    VALID_KEYS = {"model", "temperature", "max_tokens", ...}
    DEFAULT_VALUES = {"model": "gpt-4.1", ...}
    
    @staticmethod
    def validate(metadata: Dict[str, Any]) -> Dict[str, Any]:
        """Validate metadata, apply defaults, return normalized."""
        
    @staticmethod
    def detect_type_conflict(key: str, parent_val: Any, child_val: Any) -> bool:
        """Return True if types differ."""
```

**Test Coverage:** 8 dedicated tests

---

#### Design 2: Enhanced resolve_personas() Function
**Purpose:** Extend H.1 persona resolution with H.2 semantics

**New Responsibilities:**
- Detect circular inheritance (from H.1)
- Detect missing parent persona (from H.1)
- **NEW:** Validate metadata keys (D2.1)
- **NEW:** Detect type conflicts in inheritance chains (D2.2)
- **NEW:** Apply defaults for missing keys (D2.3)
- **NEW:** Normalize all persona metadata (D2.4)

**Location:** `chord/pipeline_v2/assembly_lowering.py`

**Signature:**
```python
def resolve_personas(
    personas_dict: Dict[str, Dict[str, Any]]
) -> Dict[str, PersonaIR]:
    """
    Resolve personas with H.1 + H.2 semantics:
    - Circular inheritance detection
    - Missing parent detection
    - Invalid metadata key detection
    - Type conflict detection
    - Default metadata application
    - Deterministic ordering
    """
```

**Error Types:**
- `PersonaResolutionError` for all conflicts

**Determinism:** Sort all dict keys alphabetically before processing.

---

#### Design 3: ScenaIRWithPersonaMetadata Enhancement
**Purpose:** Attach normalized PersonaIR objects to scena (not just metadata dicts)

**Current Structure (H.1):**
```python
ScenaIRWithPersonaMetadata:
    persona_metadata: Dict[str, Dict[str, Any]]  # {name: metadata_dict}
```

**New Structure (H.2):**
```python
ScenaIRWithPersonaMetadata:
    persona_metadata: Dict[str, Dict[str, Any]]  # KEEP for H.3
    personas: Dict[str, PersonaIR]              # NEW: normalized persona objects
```

**Purpose of `personas` field:** Enable direct access to normalized persona data without reconstructing from metadata dict.

**Backward Compatibility:** `persona_metadata` field kept for H.3 scena merge operations.

---

#### Design 4: Default Injection Architecture
**Purpose:** Support three-tier default hierarchy (explicit → registry → built-in)

**Tier 1: Explicit Values** (persona { model: "..." })
**Tier 2: Registry Defaults** (from ~/.chorais/defaults.json or registry API)
**Tier 3: Built-in Defaults** (DEFAULT_METADATA)

**Implementation Point:** `normalize_metadata()` function

**Load Sequence:**
1. Read defaults from ~/.chorais/defaults.json (if exists)
2. Merge with DEFAULT_METADATA
3. Apply normalized defaults to persona metadata

**Location:** `chord/pipeline_v2/assembly_lowering.py` or new `chord/pipeline_v2/defaults.py`

---

### 🔧 EXTENSIONS

#### Extension 1: Persona Reference Validation
**Scope:** H.2 → H.3

**Need:** Scena must reference valid personas. H.2 validates references exist in assembly; H.3 extends to support persona merging from other assemblies.

**Current (H.2):** Validate scena persona_metadata keys against assembly personas.

**Future (H.3):** Support external persona references (registry, imports).

---

#### Extension 2: Metadata Type Validation
**Scope:** H.2 → H.4

**Need:** Range validation for semantic keys (temperature: 0.0–1.0, max_tokens > 0).

**Current (H.2):** Accept any type; detect type conflicts only.

**Future (H.4):** Strict type + range validation in governance envelope.

---

#### Extension 3: Circular Inheritance with Multi-Parent Support
**Scope:** H.2 → H.3+

**Need:** Current design supports single inheritance only. Multi-parent (mixins) may be needed later.

**Current (H.2):** Single inheritance via `extends` field.

**Future:** Consider interface composition or mixin system for H.3+.

---

### ⚙️ CONSTRAINTS

#### Constraint 1: No Grammar Changes
**Rule:** spec/chord.ebnf must remain frozen.

**Implication:** All H.2 functionality uses existing persona syntax.

**Implementation:** Work entirely in `assembly_lowering.py` (H.1 module).

---

#### Constraint 2: No AST Changes Outside Persona Nodes
**Rule:** chord/parser/ast.py untouched for non-persona types.

**Implication:** If persona AST nodes need modification, must be surgical and isolated to persona-related nodes.

**Recommendation:** Don't modify ast.py. Work with PersonaIR in lowering module.

---

#### Constraint 3: Deterministic Lowering
**Rule:** Same input → same output, always.

**Implementation:**
- Sort all dict keys before iteration
- Use ordered collections (dicts with sorted keys)
- No random or timing-dependent logic
- Validate determinism in tests

**Test:** Lowering same assembly 100x must produce identical output.

---

#### Constraint 4: Backward Compatibility
**Rule:** All existing Chord files must parse and lower correctly.

**Implication:** H.2 must not break H.1 output; H.1 test suite must still pass.

**Validation:** `chord-test-all` must pass 100%.

---

#### Constraint 5: Zero Breaking Changes to IR Schema
**Rule:** AssemblyIR, PersonaIR, ScenaIRWithPersonaMetadata schema must evolve additively only.

**H.1 Schema:** PersonaIR has (name, extends, metadata), ScenaIRWithPersonaMetadata has (name, version, stages, persona_metadata).

**H.2 Addition:** ScenaIRWithPersonaMetadata.personas (new field, additive).

---

### 💡 OPPORTUNITIES

#### Opportunity 1: Registry-Based Defaults Infrastructure
**Scope:** H.2 can scaffold defaults loading from ~/.chorais

**Benefit:** Enables org policies (company defaults for model, temperature) without code changes.

**Effort:** Low (2-3 hours). High value for DX and compliance.

**Recommendation:** Implement as separate `load_defaults_from_registry()` function in H.2.

---

#### Opportunity 2: Comprehensive Error Messages with Recovery Hints
**Scope:** H.2 error reporting

**Benefit:** Users can self-recover from persona conflicts without needing documentation.

**Examples:**
- Circular inheritance: "Circular inheritance detected: PersonaA → PersonaB → PersonaA. Break the cycle by removing extends in one persona."
- Invalid key: "Unknown metadata key 'invalid_temp' in PersonaA. Valid keys: [model, temperature, max_tokens, ...]"
- Type conflict: "Type conflict in inheritance: PersonaA.temperature=0.2 (float), PersonaA_Extended.temperature='high' (str). Use consistent types."

**Effort:** Low (1-2 hours). High DX impact.

**Recommendation:** Implement in H.2 with comprehensive error tests.

---

#### Opportunity 3: Determinism Audit Trail
**Scope:** H.2 lowering can emit audit trail

**Benefit:** Enables future debugging (why did persona resolution produce X instead of Y?).

**Implementation:** Optional `audit_trail` parameter in `resolve_personas()`.

**Effort:** Medium (3-4 hours). High future value for troubleshooting.

**Recommendation:** Scaffold in H.2; enable in tests; ship in H.4 (governance).

---

#### Opportunity 4: Metadata Whitelist Extension Hook
**Scope:** H.2 → H.4

**Benefit:** Allows H.4 (governance) to register new metadata keys without changing H.2 code.

**Implementation:** Create `MetadataKeyRegistry` class, allow plugins to register new keys.

**Effort:** Medium (4-5 hours). High value for extensibility.

**Recommendation:** Design hook in H.2; implement in H.4.

---

### ⚠️ RISKS

#### Risk 1: Performance Degradation from Deterministic Sorting
**Severity:** Medium | **Likelihood:** Low

**Issue:** Sorting all dicts alphabetically could slow down large persona hierarchies.

**Mitigation:** 
- Benchmark H.1 sorting overhead (likely <1ms for typical assemblies)
- Optimize hotspots if needed (use cached sorted keys)
- Document performance expectations

**Action:** Add benchmarking test in H.2 test suite.

---

#### Risk 2: Circular Inheritance Detection Incompleteness
**Severity:** High | **Likelihood:** Medium

**Issue:** H.1 has circular inheritance detection, but H.2 adds metadata merging. If detection misses a cycle, H.2 could hang in infinite loop.

**Mitigation:**
- Reuse H.1 circular detection logic (already proven)
- Add unit tests for complex cycles (A→B→C→A, etc.)
- Add iteration limit in resolve_personas() as safety net

**Action:** Implement iteration limit; test with 10+ cycle patterns.

---

#### Risk 3: Type Conflict Detection Too Permissive
**Severity:** Medium | **Likelihood:** Medium

**Issue:** Accepting any type could silently allow nonsensical metadata (temperature=[], model={}).

**Mitigation:**
- Document that semantic validation is deferred to H.4
- Add detailed error messages when type conflicts occur
- Provide recovery hints (what types are valid?)

**Action:** Add comprehensive error tests; document in design doc.

---

#### Risk 4: Default Injection Breaks Roundtrip
**Severity:** High | **Likelihood:** Low

**Issue:** If defaults are injected during lowering but not recorded, IR → Chord reconstruction loses information.

**Mitigation:**
- Store which defaults were applied in PersonaIR
- Mark injected defaults in IR (e.g., `injected_defaults` field)
- Reconstruct Chord without injected defaults (emit only explicit values)

**Action:** Add `injected_keys` tracking in PersonaIR; test roundtrip with defaults.

---

#### Risk 5: Scena-Persona Binding Ambiguity with Multiple Personas
**Severity:** Medium | **Likelihood:** Medium

**Issue:** If scena references multiple personas, which one is "primary"? H.2 should clarify.

**Mitigation:**
- Document that H.2 normalizes all personas; primary persona selection deferred to H.3
- In tests, use single-persona scenas only (stay within H.2 scope)
- Prepare multi-persona support but don't enforce primary selection

**Action:** Document ambiguity; defer primary persona selection to H.3.

---

#### Risk 6: Registry Default Loading Fails Silently
**Severity:** Medium | **Likelihood:** Medium

**Issue:** If ~/.chorais/defaults.json doesn't exist or is malformed, system should fail loudly.

**Mitigation:**
- Wrap registry default loading in try-except
- Log clear error if defaults file is malformed
- Fall back to built-in defaults only (don't fail on missing registry file)

**Action:** Implement robust error handling; test with missing/malformed files.

---

#### Risk 7: H.2 Tests Become Synthetic (Mocking Instead of Wiring)
**Severity:** High | **Likelihood:** Medium

**Issue:** RC audit found 90% of tests are synthetic. H.2 could repeat this pattern.

**Mitigation:**
- Define "wired test" criteria: call actual `resolve_personas()`, don't mock output
- Use only fixtures for test data, not mocks
- Review all tests for synthetic patterns before finalizing

**Action:** All 50+ tests must be wired; code review all tests for mock usage.

---

## 🎬 IMPLEMENTATION ROADMAP

### Phase 1: PersonaMetadataValidator + Default Injection (1-2 hours)
**Target:** PersonaMetadataValidator class + normalize_metadata() + load_defaults_from_registry()

**Deliverables:**
- [ ] PersonaMetadataValidator class
- [ ] VALID_KEYS whitelist
- [ ] DEFAULT_METADATA dictionary
- [ ] validate() method (key validation, default injection)
- [ ] detect_type_conflict() method
- [ ] load_defaults_from_registry() function (loads ~/.chorais/defaults.json)
- [ ] Comprehensive docstrings

**Tests:** 8 tests (validation, defaults, type conflicts, registry loading)

---

### Phase 2: Enhanced resolve_personas() with Conflict Detection (2-3 hours)
**Target:** Extend resolve_personas() with H.2 semantics

**Changes to `resolve_personas()`:**
- [ ] Keep H.1 circular inheritance detection
- [ ] Add metadata validation for each persona
- [ ] Add type conflict detection in inheritance chains
- [ ] Apply defaults for missing keys
- [ ] Deterministic ordering (sort all keys)
- [ ] Comprehensive error reporting

**Tests:** 12 tests (inheritance, metadata validation, type conflicts, defaults)

---

### Phase 3: ScenaIRWithPersonaMetadata Enhancement (1 hour)
**Target:** Add `personas` field with normalized PersonaIR objects

**Changes:**
- [ ] Add `personas: Dict[str, PersonaIR]` field to ScenaIRWithPersonaMetadata
- [ ] Update to_dict() method
- [ ] Update normalize_scenas() to populate personas field
- [ ] Update all existing tests to work with new field

**Tests:** 10 tests (scena integration, persona binding, multi-persona support)

---

### Phase 4: Comprehensive Test Suite (2-3 hours)
**Target:** 50+ wired tests covering all H.2 scenarios

**Test Breakdown:**
- [ ] MetadataValidator: 8 tests
- [ ] resolve_personas() extended: 12 tests
- [ ] Scena-persona integration: 10 tests
- [ ] Conflict detection: 8 tests
- [ ] Round-trip: 8 tests
- [ ] Edge cases: 6 tests

**Total:** 52 tests, all wired, all passing

---

### Phase 5: Design Documentation (1-2 hours)
**Target:** 3 comprehensive design documents

**Documents:**
- [ ] BATCH-H.2-PERSONA-INHERITANCE.md (inheritance rules, examples, error handling)
- [ ] BATCH-H.2-PERSONA-MERGE-SEMANTICS.md (metadata merging algorithm, conflicts, type validation)
- [ ] BATCH-H.2-PERSONA-RESOLUTION.md (full pipeline, determinism, performance, round-trip)

---

### Phase 6: Validation & Completion (1 hour)
**Target:** Verify all acceptance criteria met

**Checklist:**
- [ ] All 52 tests passing
- [ ] chord-sanity tests/ passing
- [ ] chord-test-all passing
- [ ] No grammar changes to spec/chord.ebnf
- [ ] No AST changes to chord/parser/ast.py
- [ ] No IR schema changes (only additive)
- [ ] Determinism verified (100 lowering cycles produce identical output)
- [ ] Documentation complete
- [ ] Session log finalized

---

## 📝 DEFERRED DECISIONS

Items decided but deferred to future tranches:

1. **Scena-level persona overrides** (H.3)
   - Location: H.3 scena merge semantics
   - Syntax: `scena { persona_override { temperature: 0.7 } }`

2. **Multi-parent inheritance / Mixins** (H.3+)
   - Current: Single inheritance only
   - Future: Consider interface composition

3. **Semantic type validation** (H.4)
   - Current: Accept any type, detect conflicts only
   - Future: Strict ranges (temperature: 0.0–1.0, max_tokens > 0)

4. **Metadata key registration hook** (H.4)
   - Current: Static VALID_KEYS whitelist
   - Future: Dynamic registry for extensibility

5. **Determinism audit trail** (H.4)
   - Current: Scaffold in H.2
   - Future: Full audit trail in governance envelope

---

## 📚 REFERENCE DOCUMENTATION

**External Context:**
- [BATCH-H.1-ASSEMBLY-LOWERING.md](../../docs/deliverables/BATCH-H.1-ASSEMBLY-LOWERING.md) — H.1 foundation
- [spec/chord.ebnf](../../spec/chord.ebnf) — Grammar (frozen)
- [RC-0 Roadmap](../../docs/deliverables/RC-0_INDEX.md) — Release planning
- [ADRs 0001–0027](../../docs/adr/) — Architectural decisions

---

## ✅ SIGN-OFF & NEXT ACTIONS

**Session Status:** OPEN — Ready for Phase 1 implementation

**Next Agent Responsibilities:**
1. Create PersonaMetadataValidator class
2. Implement Phase 1–3 changes
3. Create 50+ wired tests
4. Generate 3 design documents
5. Run full validation suite
6. Update this session log with completion notes

**Prerequisites Met:**
- ✅ All 8 clarifying questions answered
- ✅ DECOR analysis complete
- ✅ Mandatory constraints documented
- ✅ Implementation roadmap defined
- ✅ Test strategy documented
- ✅ Risk mitigation plans in place
- ✅ Deferred decisions recorded

**Estimated Duration:** 8–10 hours (implementation + tests + docs)

**Definition of Done:** All 12 acceptance criteria met, all 52 tests passing, full sanity integration, zero breaking changes.

---

**Session Log Owner:** Calum Shaw-MacKay (Tech Lead)  
**Implementation Agent:** GC (Next phase)  
**Last Updated:** 2026-09-17  
**Status:** Ready for Phase 1

