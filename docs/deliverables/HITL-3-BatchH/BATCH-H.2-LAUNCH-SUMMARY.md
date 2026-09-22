# HITL-3 Batch H.2 Launch Summary
## Status Report & Ready-to-Implement Brief

**Date:** 2026-09-17  
**Status:** 🟢 READY TO BEGIN PHASE 1  
**Caller:** Tech Lead (Calum Shaw-MacKay)  
**Implementer:** Next Agent (GC)  
**Session:** HITL-3-Batch-H.2

---

## 📋 EXECUTIVE HANDOFF

### What You're Doing
Implementing **Persona Inheritance + Persona Merge Semantics** for the ECOS lowering pipeline:

```
Assembly → Persona Resolution → Scena → IR → EffectiveIR
           ↑↑↑ H.2 SCOPE ↑↑↑
```

### What's Already Done (H.1 Foundation)
- ✅ Assembly grammar implemented
- ✅ Assembly AST created
- ✅ Assembly → Scena lowering working
- ✅ Persona resolution (basic) implemented
- ✅ 23/23 tests passing
- ✅ ~350 lines of production code
- ✅ All H.1 tests remain passing as H.2 proceeds

### Your Mission (H.2)
Extend H.1 to add:
1. **Persona metadata validation** (whitelist-based)
2. **Type conflict detection** (int vs str → error)
3. **Default injection** (apply DEFAULT_METADATA for missing keys)
4. **Comprehensive conflict detection** (circular, missing, invalid, type mismatches)
5. **Scena-persona integration** (attach normalized personas to scena)
6. **50+ wired tests** (no synthetic/mocks)
7. **3 design documents** (inheritance, merge semantics, resolution)

### Success Criteria
✅ 12/12 acceptance criteria met  
✅ 50+ wired tests passing  
✅ 0% synthetic tests (all wired)  
✅ chord-sanity passing  
✅ chord-test-all passing (backward compatible)  
✅ Determinism verified (100 lowering cycles → identical output)  
✅ No grammar changes, no AST changes, no breaking changes

---

## 🎯 Key Decisions (Final & Authoritative)

### 1. Two-Namespace Persona Model (LOCKED)
**Execution Personas** (Assembly): Lowered in H.2 ✅  
**Cognition Personas** (Standard library): Runtime in Batch I ✅

### 2. Metadata Whitelist (LOCKED)
```
model, temperature, max_tokens, top_p, frequency_penalty, presence_penalty,
system_prompt, capabilities, governance_tags, provenance_tags
```

### 3. Default Values (LOCKED)
```
model="gpt-4.1", temperature=0.2, max_tokens=4096, top_p=1.0,
frequency_penalty=0.0, presence_penalty=0.0, system_prompt="",
capabilities=[], governance_tags=[], provenance_tags=[]
```

### 4. Type Validation (LOCKED)
Permissive in H.2 (accept any type); detect type conflicts only; semantic validation → H.4

### 5. Scena Overrides (LOCKED)
Deferred to H.3 (scena merge semantics, not persona inheritance)

### 6. PersonaIR Field Naming (LOCKED)
Keep `extends` (not `parent`) for backward compatibility

### 7. Multiple Personas per Scena (LOCKED)
Keep support from H.1 (don't reduce capability)

### 8. "Incompatible" Definition (LOCKED)
Different Python types = incompatible (int vs str, not 0.2 vs 1.5)

---

## 📊 What's Delivered (Documentation)

✅ **[BATCH-H.2-KICKOFF-REPORT.md](./BATCH-H.2-KICKOFF-REPORT.md)**  
→ 6-phase roadmap, DECOR analysis, success criteria

✅ **[BATCH-H.2-ARCHITECTURE-OVERVIEW.md](./BATCH-H.2-ARCHITECTURE-OVERVIEW.md)**  
→ Deep dive: Design, Extensions, Constraints, Opportunities, Risks

✅ **[DEFERRED_DECISIONS.md](./DEFERRED_DECISIONS.md)**  
→ Registry of decisions made but deferred to future tranches

✅ **[H.2-SESSION-LOG.md](../../conversation_history/HITL-3-BATCH-H/H.2-SESSION-LOG.md)**  
→ Full session log with all DECOR decisions + implementation phases

✅ **[ARCHITECTURAL-UNDERSTANDING-BATCHES-BRANCHES-AND-RC.md](../ARCHITECTURAL-UNDERSTANDING-BATCHES-BRANCHES-AND-RC.md)**  
→ Context on ECOS/GOV/DX branches and RC roadmap

---

## 🏗️ Implementation Phases (You're Doing These)

### Phase 1: PersonaMetadataValidator (1–2 hours)
**What:** Create validation class + default injection infrastructure

**Deliverables:**
- [ ] PersonaMetadataValidator class
- [ ] VALID_KEYS whitelist (10 keys)
- [ ] DEFAULT_METADATA dictionary (10 defaults)
- [ ] validate() method (key validation, default injection)
- [ ] detect_type_conflict() method
- [ ] load_defaults_from_registry() function
- [ ] Comprehensive docstrings

**Tests to Write:** 8 tests
- Valid key acceptance (✅ passes)
- Invalid key rejection (❌ raises error)
- Type conflict detection (int vs str → error)
- Default value injection (missing keys filled)
- Default override (explicit value wins)
- Registry loading (file exists → load; missing → fallback)
- Malformed registry (invalid JSON → error)
- Comprehensive whitelist coverage

**Acceptance:** All 8 tests pass

---

### Phase 2: Enhanced resolve_personas() (2–3 hours)
**What:** Extend H.1 function with H.2 semantics

**Changes:**
- [ ] Keep H.1 circular inheritance detection
- [ ] Add metadata validation for each persona
- [ ] Add type conflict detection in inheritance chains
- [ ] Apply defaults for missing keys
- [ ] Maintain deterministic ordering (sort all keys)
- [ ] Comprehensive error reporting with recovery hints

**Tests to Write:** 12 tests
- Simple inheritance (from H.1)
- Multi-level inheritance (from H.1)
- Circular inheritance detection (from H.1)
- Missing parent detection (from H.1)
- **NEW:** Invalid key detection (H.2)
- **NEW:** Type conflict detection (H.2)
- **NEW:** Metadata normalization (H.2)
- **NEW:** Default application (H.2)
- Deterministic ordering (sort keys, same output 100x)
- Whitelist enforcement (unknown keys rejected)
- Complex chains (multiple inheritance levels + conflicts)
- Error messages (verify recovery hints present)

**Acceptance:** All 12 tests pass

---

### Phase 3: ScenaIRWithPersonaMetadata Enhancement (1 hour)
**What:** Add normalized PersonaIR objects to scena

**Changes:**
- [ ] Add `personas: Dict[str, PersonaIR]` field (additive)
- [ ] Update to_dict() method
- [ ] Update normalize_scenas() to populate personas field
- [ ] Update all H.1 tests to work with new field

**Tests to Write:** 10 tests
- Scena with simple persona (normalize → attach)
- Scena with inherited persona (inheritance chain → attach)
- Scena persona metadata normalization
- Scena with missing persona reference (❌ error)
- Multiple scenas with different personas
- Persona metadata consistency across scenas
- Round-trip scena → dict → reconstruct
- New field doesn't break old code (backward compat)
- Determinism (same scena → same personas object)
- Multi-persona handling (H.1 style, prepare for H.3)

**Acceptance:** All 10 tests pass + H.1 tests still pass

---

### Phase 4: Comprehensive Test Suite (2–3 hours)
**What:** Write 50+ wired tests covering all H.2 scenarios

**Test Files:**
- Create: `tests/test_assembly_h2_persona_semantics.py`
- Import: H.1 fixtures (personas_dict, scenas_dict, etc.)
- Pattern: All tests call actual functions (no mocks)

**Breakdown:**
| Category | Count | Details |
|----------|-------|---------|
| MetadataValidator | 8 | Validation, conflicts, defaults |
| resolve_personas() extended | 12 | Inheritance, validation, normalization |
| Scena-persona integration | 10 | Binding, normalization, consistency |
| Conflict detection | 8 | Circular, missing, invalid, type |
| Round-trip | 8 | Persona → dict → reconstruct |
| Edge cases | 6 | Empty dicts, None values, large metadata |
| **TOTAL** | **52** | **All wired (0% synthetic)** |

**Acceptance:** All 52 tests pass + 0% synthetic

---

### Phase 5: Design Documentation (1–2 hours)
**What:** Write 3 design documents explaining H.2 semantics

**Files to Create:**
1. **BATCH-H.2-PERSONA-INHERITANCE.md** (300–400 lines)
   - Inheritance rules (single parent, override semantics)
   - Metadata merging algorithm
   - Examples (simple → complex)
   - Error handling + recovery

2. **BATCH-H.2-PERSONA-MERGE-SEMANTICS.md** (300–400 lines)
   - Metadata merging algorithm (with pseudo-code)
   - Conflict detection logic
   - Type validation strategy
   - Default injection algorithm

3. **BATCH-H.2-PERSONA-RESOLUTION.md** (300–400 lines)
   - Full resolution pipeline (H.1 + H.2)
   - Determinism guarantees
   - Performance characteristics
   - Round-trip support

**Acceptance:** All 3 docs complete, reviewed by tech lead

---

### Phase 6: Validation (1 hour)
**What:** Verify all acceptance criteria met

**Checklist:**
- [ ] All 52 tests passing: `pytest tests/test_assembly_h2_persona_semantics.py -v`
- [ ] No import errors: `python -c "from chord.pipeline_v2.assembly_lowering import ..."`
- [ ] H.1 tests still pass: `pytest tests/test_assembly_h1_lowering.py -v`
- [ ] chord-sanity integration: `chord-sanity tests/`
- [ ] chord-test-all integration: `chord-test-all` (all tests passing)
- [ ] No grammar changes: `git diff spec/chord.ebnf` (empty)
- [ ] No AST changes: `git diff chord/parser/ast.py` (empty or surgical only)
- [ ] Determinism verified: Run resolve_personas() 100x, verify output hash identical
- [ ] Documentation complete: All 3 design docs written + reviewed
- [ ] Deferred decisions recorded: All decisions documented in DEFERRED_DECISIONS.md

**Acceptance:** All 12/12 criteria met ✅

---

## ⚠️ Pitfalls from H.1 (Learn From These)

### Pitfall 1: Error Class Initialization ❌
**What Failed:** Used `PersonaResolutionError(..., kind="...")` but ChordParseError doesn't accept `kind`.

**Fix:** Use standard ChordIngestionError params only: `message`, `filename`, `line`, `column`, `underlying`.

**Action:** Don't use `kind=` in error raises.

---

### Pitfall 2: Default Injection Too Early ❌
**What Failed:** Considered applying defaults in H.1, but H.1 is structure, not semantics.

**Fix:** Made `inject_defaults()` separate function; H.1 focuses on persona resolution only.

**Action for H.2:** Apply defaults in resolve_personas() (they're semantic). Keep separate from H.1.

---

### Pitfall 3: Metadata Type Validation Too Strict ❌
**What Failed:** Considered strict type validation (temperature must be 0.0–1.0) but that couples H.2 to H.4.

**Fix:** Keep H.2 permissive (accept any type); defer semantic validation to H.4.

**Action:** Don't add range validation in H.2. Detect type conflicts only (int vs str, not 0.2 vs 1.5).

---

### Pitfall 4: AST Node Overwriting ❌
**What Failed:** Parser regeneration might overwrite `chord/parser/ast.py`.

**Fix:** Don't modify existing AST nodes. Create new nodes only if necessary.

**Action for H.2:** Don't touch `ast.py` at all. Keep all H.2 work in `assembly_lowering.py`.

---

### Pitfall 5: Synthetic Tests (RC Audit Found 90% Synthetic) ❌
**What Failed:** Tests returned mocked outputs instead of calling actual functions.

**Fix:** All H.1 tests are wired (call actual functions, no mocks).

**Action for H.2:** All 52 tests must be wired. Use fixtures for data, call functions directly.

---

### Pitfall 6: Non-Determinism from Unordered Dicts ❌
**What Failed:** Dict iteration order non-deterministic if not explicitly sorted.

**Fix:** H.1 sorted all dicts alphabetically before processing.

**Action for H.2:** Always use `for key in sorted(dict.keys())` for deterministic ordering.

---

## 🚀 Starting Phase 1 Today

### Immediate Checklist
- [ ] Read this summary fully
- [ ] Read BATCH-H.2-KICKOFF-REPORT.md
- [ ] Read BATCH-H.2-ARCHITECTURE-OVERVIEW.md
- [ ] Review H.2-SESSION-LOG.md (decisions + risks)
- [ ] Review DEFERRED_DECISIONS.md (future items)
- [ ] Open `chord/pipeline_v2/assembly_lowering.py` (H.1 foundation)
- [ ] Review H.1 test file: `tests/test_assembly_h1_lowering.py`

### Phase 1 Implementation Checklist
- [ ] Create PersonaMetadataValidator class
- [ ] Define VALID_KEYS whitelist
- [ ] Define DEFAULT_METADATA dictionary
- [ ] Implement validate() method
- [ ] Implement detect_type_conflict() method
- [ ] Implement load_defaults_from_registry() function
- [ ] Write 8 tests
- [ ] Verify all 8 tests passing
- [ ] Verify no import errors
- [ ] Verify H.1 tests still pass
- [ ] Ready to move to Phase 2

---

## 📁 File Locations You'll Use

| Item | Location | Purpose |
|------|----------|---------|
| **Implementation** | `chord/pipeline_v2/assembly_lowering.py` | Extend from H.1 |
| **Tests** | `tests/test_assembly_h2_persona_semantics.py` | 52 wired tests |
| **Design Docs** | `docs/deliverables/BATCH-H.2-*.md` | Architecture + semantics |
| **Session Log** | `conversation_history/HITL-3-BATCH-H/H.2-SESSION-LOG.md` | Decisions + progress |
| **Kickoff** | `docs/deliverables/HITL-3-BatchH/BATCH-H.2-KICKOFF-REPORT.md` | Roadmap + criteria |

---

## 💡 Quick Reference

**Whitelist (VALID_KEYS):**  
model, temperature, max_tokens, top_p, frequency_penalty, presence_penalty, system_prompt, capabilities, governance_tags, provenance_tags

**Defaults (DEFAULT_METADATA):**  
model="gpt-4.1", temperature=0.2, max_tokens=4096, top_p=1.0, frequency_penalty=0.0, presence_penalty=0.0, system_prompt="", capabilities=[], governance_tags=[], provenance_tags=[]

**Three-Tier Default Hierarchy:**  
1. Explicit value (persona { model: "gpt-4" })
2. Registry default (~/.chorais/defaults.json)
3. Built-in DEFAULT_METADATA

**Error Types to Detect:**  
Circular inheritance, missing parent, invalid key, type conflict, duplicate personas, invalid scena reference

**Determinism Rule:**  
Always sort dict keys before iteration: `for k in sorted(dict.keys())`

**Test Coverage:**  
52 wired tests (0% synthetic), 4 categories (validator, resolution, integration, conflicts)

---

## ✅ Acceptance Criteria Checklist

Before declaring H.2 complete, verify:

- [ ] 1. Persona inheritance semantics working (extends, override)
- [ ] 2. Persona metadata normalization working (defaults, validation)
- [ ] 3. Conflict detection working (circular, missing, invalid, type)
- [ ] 4. Persona resolution working (deterministic, stable)
- [ ] 5. Persona → Scena integration working (attach personas)
- [ ] 6. All 52 tests passing (wired, no synthetic)
- [ ] 7. Sanity utility passing (chord-sanity + chord-test-all)
- [ ] 8. Zero breaking changes (backward compatible)
- [ ] 9. Zero grammar changes (spec/chord.ebnf frozen)
- [ ] 10. Zero AST changes outside persona (ast.py untouched)
- [ ] 11. Zero IR schema breaking changes (additive only)
- [ ] 12. Determinism verified (100 cycles → identical output)

---

## 🎬 Next Steps

### NOW (Phase 1 Start)
1. Review all documentation provided above
2. Ask any clarifying questions before starting implementation
3. Set up test fixtures from H.1
4. Begin PersonaMetadataValidator class

### AFTER Phase 1 (Phase 2)
1. Verify Phase 1 complete (8 tests pass)
2. Extend resolve_personas() with H.2 semantics
3. Add 12 new tests

### AFTER Phase 2 (Phase 3)
1. Verify Phase 2 complete (12 tests pass)
2. Enhance ScenaIRWithPersonaMetadata with personas field
3. Add 10 new tests

### AFTER Phase 3 (Phase 4)
1. Verify Phase 3 complete (10 tests pass)
2. Write comprehensive test suite (52 total)
3. Verify 0% synthetic

### AFTER Phase 4 (Phase 5)
1. Verify all 52 tests pass
2. Write 3 design documents

### AFTER Phase 5 (Phase 6)
1. Verify all acceptance criteria met
2. Run full sanity integration (chord-sanity + chord-test-all)
3. Declare H.2 complete
4. Prepare handoff to H.3

---

## 📞 Getting Help

If you get stuck:
1. Check DEFERRED_DECISIONS.md (is this something deferred to H.3+?)
2. Check BATCH-H.2-ARCHITECTURE-OVERVIEW.md (is this in DECOR scope?)
3. Review H.1 implementation (is H.1 handling this already?)
4. Check pitfalls section (did H.1 have this problem?)
5. Review the 12 acceptance criteria (are we still in scope?)

---

**Ready to Start Phase 1?** 🚀

Begin with PersonaMetadataValidator class. You have everything you need.

**Status:** 🟢 **READY FOR IMPLEMENTATION**

**Duration:** 8–10 hours estimated (6 phases)

**Success Metric:** All 12 acceptance criteria met + 50+ wired tests passing

---

**Prepared by:** Calum Shaw-MacKay (Tech Lead)  
**Date:** 2026-09-17  
**Session:** HITL-3-Batch-H.2-Kickoff  
**Next Checkpoint:** After Phase 1 (PersonaMetadataValidator complete + 8 tests pass)

