# HITL-3 Batch H.2: Implementation Kickoff Report
## Persona Inheritance + Persona Merge Semantics

**Date:** 2026-09-17  
**Status:** 🟢 READY FOR PHASE 1  
**Owner:** Tech Lead (Calum) + Implementation Team (GC)  
**Predecessor:** HITL-3 Batch H.1 (Complete — 23/23 tests, 350+ lines)  
**Success Target:** 50+ wired tests, 3 design docs, 12/12 acceptance criteria

---

## 📋 EXECUTIVE SUMMARY

### Mission
Implement persona semantics layer for ECOS lowering pipeline:
```
Assembly → Persona Resolution → Scena → IR → EffectiveIR
           ↑↑↑ H.2 SCOPE ↑↑↑
```

### Core Innovation: Two-Namespace Persona Model
**Namespace A — Execution Personas** (Assembly personas)
- Declared inside Assembly blocks
- Lowered into EffectiveIR ← **H.2 HANDLES**
- Support inheritance + merging
- Compiled for deterministic replay

**Namespace B — Cognition Personas** (Standard library)
- Standalone .chord files
- Referenced at runtime
- NOT lowered into IR ← **H.2 IGNORES**
- Hydrated during execution (Batch I)

**Critical Rule:** H.2 handles execution personas; cognition personas are runtime-only.

---

## 🎯 BATCH H.2 MANDATE (12 Acceptance Criteria)

| # | Criterion | Status | Note |
|---|-----------|--------|------|
| 1 | Persona inheritance semantics | 🟢 Ready | Extends, metadata merging |
| 2 | Persona metadata normalization | 🟢 Ready | Defaults, validation |
| 3 | Conflict detection | 🟢 Ready | Circular, missing, invalid, type conflicts |
| 4 | Persona resolution | 🟢 Ready | Deterministic, stable ordering |
| 5 | Persona → Scena integration | 🟢 Ready | Attach normalized persona to scena |
| 6 | Test suite passing | 🟢 Ready | 50+ wired tests required |
| 7 | Sanity utility integration | 🟢 Ready | chord-sanity + chord-test-all |
| 8 | Zero breaking changes | 🟢 Ready | Backward compatible |
| 9 | Zero grammar changes | 🟢 Ready | spec/chord.ebnf frozen |
| 10 | Zero AST changes (outside persona) | 🟢 Ready | chord/parser/ast.py untouched |
| 11 | Zero IR schema changes (additive) | 🟢 Ready | Only add fields, don't modify |
| 12 | Determinism guarantee | 🟢 Ready | Same input → same output × 100 |

---

## 📊 DECOR FRAMEWORK ANALYSIS

### 🏗️ D — DESIGNS (What We Build)

#### Design D.1: PersonaMetadataValidator Class
**Responsibility:** Centralized, deterministic metadata validation + default injection

**Key Methods:**
```python
class PersonaMetadataValidator:
    VALID_KEYS = {...}  # Whitelist
    DEFAULT_VALUES = {...}  # H.2 defaults
    
    validate(metadata: Dict) → Dict  # Validate, normalize, inject defaults
    detect_type_conflict(key, parent_val, child_val) → bool  # Type checking
```

**Whitelist (H.2 Final):**
```
model, temperature, max_tokens, top_p, frequency_penalty, presence_penalty,
system_prompt, capabilities, governance_tags, provenance_tags
```

**Three-Tier Default Hierarchy:**
1. Explicit in persona → Use explicit value
2. Registry defaults (~/.chorais/defaults.json) → Use file default
3. Built-in DEFAULT_METADATA → Use fallback

---

#### Design D.2: Enhanced resolve_personas() Function
**Responsibility:** Extend H.1 resolution with H.2 semantics

| Capability | H.1 | H.2 | Implementation |
|---|---|---|---|
| Circular inheritance detection | ✅ | ✅ | Reuse H.1 |
| Missing parent detection | ✅ | ✅ | Reuse H.1 |
| **Metadata key validation** | ❌ | ✅ | PersonaMetadataValidator |
| **Type conflict detection** | ❌ | ✅ | detect_type_conflict() |
| **Default injection** | ❌ | ✅ | normalize_metadata() |
| **Metadata normalization** | ❌ | ✅ | PersonaMetadataValidator |

**Determinism:** Sort all dict keys alphabetically before processing.

**Error Handling:** All errors raise `PersonaResolutionError` with human-readable messages + recovery hints.

---

#### Design D.3: ScenaIRWithPersonaMetadata Enhancement
**Responsibility:** Attach normalized PersonaIR objects (not just metadata dicts)

**H.1 Structure:**
```python
ScenaIRWithPersonaMetadata:
    persona_metadata: Dict[str, Dict[str, Any]]  # {name: metadata_dict}
```

**H.2 Structure (additive):**
```python
ScenaIRWithPersonaMetadata:
    persona_metadata: Dict[...]  # KEEP for H.3 merging
    personas: Dict[str, PersonaIR] = field(default_factory=dict)  # NEW
```

**Why Two Fields?**
- `persona_metadata`: For H.3 scena merge operations
- `personas`: For direct access to normalized PersonaIR objects

---

#### Design D.4: Default Injection Architecture
**Responsibility:** Support three-tier default hierarchy without breaking roundtrip

**Load Sequence:**
```
Initialize → DEFAULT_METADATA (built-in)
          → Registry defaults (~/.chorais/defaults.json)
          → Explicit persona metadata (overrides all)
```

**Roundtrip Support:** Track which keys were injected (not explicit) so reconstruction omits them.

```python
@dataclass(frozen=True)
class PersonaIR:
    name: str
    extends: Optional[str]
    metadata: Dict[str, Any]
    injected_keys: Set[str] = field(default_factory=set)  # NEW
    
    def to_chord(self) -> str:
        """Reconstruct Chord. Omit injected keys."""
        explicit_metadata = {
            k: v for k, v in self.metadata.items()
            if k not in self.injected_keys
        }
        # Generate with only explicit values
```

---

### 🔧 E — EXTENSIONS (Future Capabilities)

| Extension | Current (H.2) | Future (H.3+) | Status |
|-----------|---------------|---------------|--------|
| External persona refs | Local assembly only | Registry imports | Design |
| Semantic type validation | Permissive (any type) | Strict ranges (0.0–1.0) | Design |
| Multi-parent inheritance | Single parent only | Mixin-style composition | Design |
| Metadata key registry | Static whitelist | Dynamic plugin system | Design |
| Determinism audit trail | Scaffold only | Full governance envelope | Design |

---

### ⚙️ C — CONSTRAINTS (What We Cannot Do)

| Constraint | Rule | Verification |
|-----------|------|--------------|
| **Grammar Frozen** | No changes to spec/chord.ebnf | `git diff spec/chord.ebnf` must be empty |
| **No AST Changes** | chord/parser/ast.py untouched | Review diffs carefully; keep surgical |
| **Deterministic** | Same input → same output (100x) | Add determinism test |
| **Backward Compat** | All existing Chord files work | chord-test-all must pass 100% |
| **Additive Schema** | Only add IR fields, don't modify | Use `field(default_factory=...)` |

---

### 💡 O — OPPORTUNITIES (High-Value Adds)

| Opportunity | Scope | Benefit | Effort | Priority |
|---|---|---|---|---|
| **Registry defaults** | H.2 scaffold | Org policies w/o code changes | 2–3h | High |
| **Error recovery hints** | H.2 error reporting | Users self-recover | 1–2h | High |
| **Determinism audit trail** | H.2 scaffold | Future debugging | 3–4h | Medium |
| **Conflict resolution strategies** | H.2 → H.4 | Extensible conflict handling | High | Low |

---

### ⚠️ R — RISKS (What Could Go Wrong)

| Risk | Severity | Likelihood | Mitigation | Action |
|---|---|---|---|---|
| **Circular detection incomplete** | HIGH | MEDIUM | Reuse proven H.1 logic; add iteration limit | Test 10+ cycle patterns |
| **Type conflict too permissive** | MEDIUM | MEDIUM | Document semantic deferred to H.4 | Document + error tests |
| **Default injection breaks roundtrip** | HIGH | LOW | Track injected_keys; test roundtrip | Implement tracking + test |
| **Registry loading fails silently** | MEDIUM | MEDIUM | Graceful fallback; loud on malformed | Error handling + tests |
| **Tests become synthetic** | HIGH | MEDIUM | Enforce wired test standards | Code review all tests |

---

## 🎯 CRITICAL DECISIONS (Final & Authoritative)

### 1️⃣ Two-Namespace Persona Model
**Execution Personas (Assembly):** Lowered in H.2 ✅  
**Cognition Personas (Standard Library):** Runtime in Batch I ✅

### 2️⃣ Metadata Whitelist (Strict)
**VALID_KEYS:** model, temperature, max_tokens, top_p, frequency_penalty, presence_penalty, system_prompt, capabilities, governance_tags, provenance_tags

### 3️⃣ Default Values (Applied if Missing)
**DEFAULT_METADATA:** model="gpt-4.1", temperature=0.2, max_tokens=4096, etc.

### 4️⃣ Scena Overrides (Deferred to H.3)
**Not in H.2:** Persona overrides are scena merge semantics

### 5️⃣ PersonaIR Field Naming
**Keep `extends`** for backward compatibility (not `parent`)

### 6️⃣ Multiple Personas per Scena
**Keep support** from H.1 (don't reduce capability)

### 7️⃣ Type Validation (Permissive in H.2)
**Accept any type;** detect type conflicts only; semantic validation → H.4

### 8️⃣ "Incompatible" Definition
**Different Python types** = incompatible (int vs str, not 0.2 vs 1.5)

---

## 📈 IMPLEMENTATION ROADMAP

### Phase 1: PersonaMetadataValidator (1–2 hours)
- [ ] Create class + VALID_KEYS whitelist
- [ ] Implement validate() + detect_type_conflict()
- [ ] Implement load_defaults_from_registry()
- [ ] Add comprehensive docstrings
- **Tests:** 8 tests

### Phase 2: Enhanced resolve_personas() (2–3 hours)
- [ ] Extend with metadata validation
- [ ] Add type conflict detection
- [ ] Apply defaults for missing keys
- [ ] Maintain deterministic ordering
- [ ] Comprehensive error reporting
- **Tests:** 12 tests

### Phase 3: ScenaIRWithPersonaMetadata Enhancement (1 hour)
- [ ] Add `personas: Dict[str, PersonaIR]` field
- [ ] Update to_dict() method
- [ ] Update normalize_scenas()
- [ ] Update existing tests
- **Tests:** 10 tests

### Phase 4: Comprehensive Test Suite (2–3 hours)
- [ ] MetadataValidator: 8 tests
- [ ] resolve_personas(): 12 tests
- [ ] Scena integration: 10 tests
- [ ] Conflict detection: 8 tests
- [ ] Round-trip: 8 tests
- [ ] Edge cases: 6 tests
- **Total:** 52 wired tests

### Phase 5: Design Documentation (1–2 hours)
- [ ] BATCH-H.2-PERSONA-INHERITANCE.md
- [ ] BATCH-H.2-PERSONA-MERGE-SEMANTICS.md
- [ ] BATCH-H.2-PERSONA-RESOLUTION.md

### Phase 6: Validation (1 hour)
- [ ] All 52 tests passing
- [ ] chord-sanity passing
- [ ] chord-test-all passing
- [ ] Determinism verified (100 cycles)
- [ ] Documentation complete

**Estimated Total:** 8–10 hours

---

## 📁 FILE LOCATIONS

| Item | Location | Purpose |
|------|----------|---------|
| **Implementation** | `chord/pipeline_v2/assembly_lowering.py` | Extend from H.1 |
| **Tests** | `tests/test_assembly_h2_persona_semantics.py` | 52 wired tests |
| **Design Docs** | `docs/deliverables/BATCH-H.2-*.md` | Architecture + semantics |
| **Session Log** | `conversation_history/HITL-3-BATCH-H/H.2-SESSION-LOG.md` | Decisions + progress |
| **Deferred** | `docs/deliverables/HITL-3-BatchH/DEFERRED_DECISIONS.md` | Future items |

---

## ✅ SUCCESS CRITERIA CHECKLIST

**Pre-H.2 Readiness:**
- ✅ H.1 complete (23/23 tests, 350+ lines)
- ✅ All 8 clarifying questions answered
- ✅ DECOR analysis complete
- ✅ Implementation roadmap defined
- ✅ Test strategy documented
- ✅ Risk mitigation plans in place

**H.2 Definition of Done:**
- [ ] All 12 acceptance criteria met
- [ ] 52+ wired tests passing (0% synthetic)
- [ ] chord-sanity passing
- [ ] chord-test-all passing (backward compatible)
- [ ] Determinism verified (100 lowering cycles → identical output)
- [ ] 3 design documents complete
- [ ] Session log finalized
- [ ] No breaking changes
- [ ] No grammar changes
- [ ] No AST changes (outside persona)
- [ ] No IR schema changes (additive only)

---

## 🚀 NEXT STEPS

**Immediate (Today):**
1. Read this kickoff report fully
2. Review BATCH-H.2-ARCHITECTURE-OVERVIEW.md (DECOR analysis)
3. Review H.2-SESSION-LOG.md (decisions + risks)
4. Review DEFERRED_DECISIONS.md (future items)

**Phase 1 Kickoff (Next):**
1. Create PersonaMetadataValidator class
2. Implement validate() + detect_type_conflict()
3. Implement load_defaults_from_registry()
4. Write 8 tests for validator

**Phase 1 Validation:**
1. All 8 tests passing
2. No import errors
3. Ready to move to Phase 2

---

## 📚 REFERENCE DOCUMENTS

- **H.1 Foundation:** [BATCH-H.1-ASSEMBLY-LOWERING.md](../BATCH-H.1-ASSEMBLY-LOWERING.md)
- **H.2 Architecture:** [BATCH-H.2-ARCHITECTURE-OVERVIEW.md](./BATCH-H.2-ARCHITECTURE-OVERVIEW.md)
- **H.2 Session Log:** [H.2-SESSION-LOG.md](../../conversation_history/HITL-3-BATCH-H/H.2-SESSION-LOG.md)
- **Deferred Decisions:** [DEFERRED_DECISIONS.md](./DEFERRED_DECISIONS.md)
- **Grammar Spec:** [spec/chord.ebnf](../../spec/chord.ebnf) (frozen)
- **RC Roadmap:** [RC-0 Index](../RC-0_INDEX.md)

---

**Prepared by:** Calum Shaw-MacKay (Tech Lead)  
**Date:** 2026-09-17  
**Status:** 🟢 Ready for Phase 1  
**Duration Estimate:** 8–10 hours (implementation + tests + docs)  
**Definition of Done:** All 12 acceptance criteria met + full sanity integration

