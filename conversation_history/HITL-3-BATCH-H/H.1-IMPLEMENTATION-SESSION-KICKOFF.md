# HITL-3 Batch H.1 — Implementation Kickoff
## Assembly Grammar + Assembly → Scena Lowering

**Date Started:** 2026-09-17  
**Target Completion:** 2026-09-24 (5–7 days)  
**Status:** 🟢 Ready for Implementation  
**Scope:** Minimal Assembly grammar (personas + scenas only), deterministic lowering

---

## 🎯 Executive Summary

Batch H.1 implements the **first stage of the lowering pipeline**: Assembly → Scena.

**Input:** Chord files with Assembly blocks  
**Output:** AssemblyIR (personas dict + scenas dict, deterministic)  
**Determinism:** Same input → always same output  
**Backward Compatibility:** All existing Chord files must still work

---

## 📋 What We Know (From Prior Planning)

### ✅ Design Decisions Already Made
1. **Persona Inheritance:** Child overrides parent, validate metadata keys, error on conflict
2. **Lowering Output:** AssemblyIR with `personas: dict[str, PersonaIR]` + `scenas: dict[str, ScenaIR]`
3. **Error Handling:** 4 error types (missing personas, circular inheritance, invalid metadata, duplicate scenas)
4. **Scope:** Minimal — personas + scenas only, no graph/nodes/hooks/signals/memory

### ✅ Key Constraints (HARD)
- ❌ No grammar changes to existing Chord structures
- ❌ No IR schema changes
- ❌ No runtime semantics
- ❌ No scena merging (H.3)
- ❌ No persona merging (H.2)
- ❌ No governance envelope (H.4)
- ✅ Must be deterministic
- ✅ Must be backward compatible

---

## 🏗️ H.1 Implementation Phases

### Phase 1: Examine Current Assembly Grammar (1 hour)
**Goal:** Understand what's already in spec/chord.ebnf

```bash
cd /Users/calum.shaw-mackay/dev/chorais
grep -n "AssemblyDecl" spec/chord.ebnf          # Find Assembly grammar
grep -n "AssemblyField" spec/chord.ebnf         # Find assembly fields
grep -n "PersonaDecl" spec/chord.ebnf           # Find persona syntax
```

**Expected findings:**
- AssemblyDecl already defined
- AssemblyField might have complex fields (graph, nodes, hooks, etc.)
- PersonaDecl may or may not exist
- Need to identify what's minimal vs aspirational

**Deliverable:** Summary of current Assembly grammar in EBNF

---

### Phase 2: Simplify/Confirm EBNF for H.1 (2–3 hours)
**Goal:** Verify minimal Assembly grammar matches H.1 prompt

**Current hypothesis (from H.1 prompt section 2.1):**
```ebnf
assembly AssemblyName@version {
    persona PersonaA {
        model: "gpt-4.1"
        temperature: 0.2
        max_tokens: 4096
    }

    persona PersonaB extends PersonaA {
        temperature: 0.5
    }

    scena MainFlow {
        stage A > parallel {}
        stage B > wait A {}
        stage C > aggregate {}
    }
}
```

**Actions:**
1. Confirm this syntax matches spec/chord.ebnf
2. If not, identify gaps or extra complexity
3. If extra complexity, scope it out for H.2/H.3
4. Document the exact grammar rules for H.1

**Deliverable:** Confirmed EBNF rules for H.1 (or updated EBNF with minimal Assembly)

---

### Phase 3: Regenerate Parser (G4) if Needed (1–2 hours)
**Goal:** Ensure ANTLR4 grammar matches EBNF

**Note:** Parser regeneration was discussed in prior context; may already be done.

**Actions:**
1. Check if scripts/generate_chord_g4_from_spec_dynamic.py works
2. If not, use scripts/generate_chord_g4_from_spec.py (the backup)
3. Regenerate chord/grammar/Chord.g4 from spec/chord.ebnf
4. Rebuild ANTLR4 parser

**Deliverable:** Working ANTLR4 parser that handles Assembly + existing Chord constructs

---

### Phase 4: Design Assembly AST Nodes (2–3 hours)
**Goal:** Define Python dataclasses for Assembly/Persona/Metadata

**AST structure (from H.1 design doc):**
```python
class AssemblyAST:
    name: str
    version: str
    personas: dict[str, PersonaAST]  # name -> PersonaAST
    scenas: dict[str, ScenaIR]       # name -> existing ScenaIR

class PersonaAST:
    name: str
    extends: Optional[str]           # parent persona name
    metadata: dict[str, Any]         # key-value pairs

class PersonaMetadataAST:
    key: str
    value: Any
```

**Actions:**
1. Review existing AST nodes in chord/parser/ast.py
2. Design new Assembly AST nodes (minimal)
3. Add constructors for parsing
4. Document AST structure

**Deliverable:** AST node definitions + constructors

---

### Phase 5: Implement Persona Resolution Logic (3–4 hours)
**Goal:** Persona inheritance + metadata merging + validation

**Core algorithm:**
```
for each persona in assembly:
    if persona has `extends`:
        parent = assembly.personas[persona.extends]
        if parent not found: ERROR
        merged_metadata = {parent.metadata + persona.metadata}
            # child overrides parent
        if conflicts detected in keys: ERROR
    else:
        merged_metadata = persona.metadata
    
    validate all metadata keys (known keys only)
    
    output: PersonaIR(name, extends, metadata=merged_metadata)
```

**Error handling:**
1. Missing parent persona
2. Circular inheritance (A extends B, B extends A)
3. Invalid metadata keys
4. Duplicate persona names

**Actions:**
1. Create chord/lowering/assembly_lowering.py
2. Implement persona_resolution() function
3. Add error detection + human-readable messages
4. Test with simple examples

**Deliverable:** Persona resolution module with error handling

---

### Phase 6: Implement Scena Normalization (2–3 hours)
**Goal:** Scena metadata attachment + validation

**Core algorithm:**
```
for each scena in assembly:
    # Validate scena structure (name, version, stages)
    if scena references personas in `uses` block:
        for each persona ref:
            if persona not in assembly.personas: ERROR
    
    # Attach assembly-level persona metadata
    scena_output = ScenaIR(
        name=scena.name,
        version=scena.version,
        stages=scena.stages,  # existing StageIR
        persona_metadata={
            persona_name: assembly.personas[persona_name].metadata
            for each persona used by scena
        }
    )
    
    output: scena_output
```

**Error handling:**
1. Scena references non-existent persona
2. Duplicate scena names
3. Invalid stage references

**Actions:**
1. Implement scena_normalization() function in assembly_lowering.py
2. Add persona metadata attachment
3. Add error detection
4. Test with examples

**Deliverable:** Scena normalization module with error handling

---

### Phase 7: Implement Assembly → AssemblyIR Lowering (2–3 hours)
**Goal:** Produce deterministic AssemblyIR output

**Core algorithm:**
```
def assemble_to_ir(assembly_ast):
    personas_ir = {}
    scenas_ir = {}
    
    # Step 1: Resolve all personas
    try:
        personas_ir = persona_resolution(assembly_ast.personas)
    except PersonaError as e:
        raise AssemblyLoweringError(e)
    
    # Step 2: Normalize all scenas
    try:
        scenas_ir = scena_normalization(
            assembly_ast.scenas,
            personas_ir
        )
    except ScenaError as e:
        raise AssemblyLoweringError(e)
    
    # Step 3: Produce AssemblyIR
    output = AssemblyIR(
        name=assembly_ast.name,
        version=assembly_ast.version,
        personas=personas_ir,
        scenas=scenas_ir
    )
    
    return output
```

**Determinism:** Use sorted dicts, consistent ordering, no randomness

**Actions:**
1. Implement assembly_to_ir() in assembly_lowering.py
2. Add determinism validation (consistent ordering)
3. Add round-trip support (can reconstruct Chord from AssemblyIR)
4. Test with existing Chord files

**Deliverable:** Complete Assembly → AssemblyIR lowering module

---

### Phase 8: Create Test Suite (4–6 hours)
**Goal:** 40+ tests covering parsing, AST, lowering, errors, round-trip

**Test categories:**

1. **Parsing Tests (8–10):**
   - Valid Assembly syntax
   - Invalid Assembly syntax
   - Persona with metadata
   - Persona with extends
   - Persona without extends

2. **AST Tests (6–8):**
   - AssemblyAST construction
   - PersonaAST with/without extends
   - Metadata extraction
   - Scena references

3. **Persona Inheritance Tests (10–12):**
   - Child overrides parent metadata
   - Child extends parent metadata
   - Multiple levels of inheritance
   - Circular inheritance detection
   - Missing parent detection

4. **Scena Normalization Tests (8–10):**
   - Scena metadata attachment
   - Persona reference validation
   - Missing persona detection
   - Duplicate scena detection

5. **Full Lowering Tests (6–8):**
   - End-to-end Assembly → AssemblyIR
   - Determinism check (same input → same output)
   - Round-trip validation

6. **Error Handling Tests (6–8):**
   - All 4 error types covered
   - Human-readable error messages
   - Proper error reporting

**Actions:**
1. Create tests/test_assembly_parsing.py
2. Create tests/test_assembly_ast.py
3. Create tests/test_assembly_lowering.py
4. Create tests/test_assembly_errors.py
5. Add fixtures in tests/fixtures/assembly/
6. Run tests; ensure 40+ passing

**Deliverable:** Comprehensive test suite with 40+ tests

---

### Phase 9: Documentation (2–3 hours)
**Goal:** 3 design docs + updated session log

**Deliverables:**
1. **BATCH-H.1-ASSEMBLY-GRAMMAR.md**
   - Syntax (BNF notation)
   - Examples
   - Constraints

2. **BATCH-H.1-ASSEMBLY-AST.md**
   - AST node definitions
   - Construction examples
   - Relationships to existing AST nodes

3. **BATCH-H.1-ASSEMBLY-LOWERING.md**
   - Lowering algorithm (pseudo-code)
   - Persona inheritance rules
   - Scena normalization rules
   - Error handling
   - Round-trip guarantees

4. **HITL-3-BATCH-H.1-SESSION-LOG.md** (updated)
   - Decisions made
   - Design patterns
   - Risks realized/mitigated
   - Test coverage notes
   - Timeline adjustments

**Actions:**
1. Write design docs (technical reference, not marketing)
2. Update session log with progress
3. Link to code examples
4. Add diagrams if helpful

**Deliverable:** Complete documentation package

---

### Phase 10: Sanity Tool Integration & Validation (2–3 hours)
**Goal:** Ensure chord-sanity and chord-test-all pass

**Actions:**
1. Run `chord-sanity tests/`
2. Fix any grammar drift issues
3. Run `chord-test-all`
4. Verify all CIET Chord files parse correctly
5. Check for breaking changes

**Deliverable:** All sanity tests passing, zero breaking changes

---

## 🔍 Implementation Decisions to Make

### Decision 1: Persona Metadata Validation
**Question:** What metadata keys are allowed in personas?

**Options:**
- A) Accept any key (permissive, validate structure only)
- B) Whitelist known keys (strict, fail on unknown)
- C) Allow custom keys with validation hook

**Recommendation:** Option A for H.1 (scope minimal, metadata semantics in H.2)

---

### Decision 2: Scena Definition in Assembly
**Question:** Can scenas be defined inside Assembly, or just referenced?

**From H.1 prompt example:**
```
assembly Main@1.0 {
    persona Worker { ... }
    
    scena MainFlow {
        stage A > parallel {}
    }
}
```

**Interpretation:** Scenas can be defined OR they can reference existing scenas.

**Recommendation:** Support both for H.1 (make it flexible)

---

### Decision 3: Round-Trip Format
**Question:** How should AssemblyIR be structured for round-tripping?

**Options:**
- A) Flat dict (easy to serialize, hard to reconstruct)
- B) Nested structure (mirrors Chord syntax, easier round-trip)
- C) Immutable dataclass (type-safe, audit-friendly)

**Recommendation:** Option C (dataclass) for determinism + auditability

---

## ✅ Success Criteria (Acceptance Gate)

Before marking H.1 complete, verify:

- [ ] ✅ Assembly grammar working (parses valid/invalid syntax correctly)
- [ ] ✅ Assembly AST complete (all nodes created, constructors work)
- [ ] ✅ Persona inheritance working (child overrides parent, metadata merging)
- [ ] ✅ Persona metadata validation (invalid keys rejected, defaults applied)
- [ ] ✅ Scena normalization working (metadata attached, references validated)
- [ ] ✅ Assembly → Scena lowering working (deterministic, preserves semantics)
- [ ] ✅ Error handling working (all 4 error types detected, clear messages)
- [ ] ✅ Full test suite passing (40+ tests, chord-sanity 100%, chord-test-all 100%)
- [ ] ✅ Zero breaking changes (all existing Chord files still work)
- [ ] ✅ Zero grammar changes (only additive Assembly grammar)
- [ ] ✅ Round-trip preserves semantics (Chord → AST → IR → Chord equivalent)
- [ ] ✅ Documentation complete (3 design docs + session log)

---

## 🚨 Known Risks & Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|-----------|
| Grammar drift (EBNF ↔ ANTLR4) | HIGH | Parsing breaks | Regenerate G4, verify equivalence |
| Persona conflict resolution ambiguity | MEDIUM | Silent bugs | Strict error handling, fail fast |
| Round-trip loses information | MEDIUM | IR non-equivalent | Test round-trip, document lossy edges |
| Metadata explosion in EffectiveIR | LOW | Performance | Monitor size, defer to H.4 if needed |
| Test coverage gaps | MEDIUM | Bugs found in integration | Wired tests, not synthetic |

---

## 📅 Timeline (5–7 days)

| Phase | Time | Owner | Status |
|-------|------|-------|--------|
| 1. Examine Assembly grammar | 1h | GC | ⬜ Not started |
| 2. Confirm/update EBNF | 2-3h | GC | ⬜ Not started |
| 3. Regenerate parser (G4) | 1-2h | GC | ⬜ Not started |
| 4. Design AST nodes | 2-3h | GC | ⬜ Not started |
| 5. Persona resolution logic | 3-4h | GC | ⬜ Not started |
| 6. Scena normalization | 2-3h | GC | ⬜ Not started |
| 7. Assembly → AssemblyIR lowering | 2-3h | GC | ⬜ Not started |
| 8. Test suite (40+ tests) | 4-6h | GC | ⬜ Not started |
| 9. Documentation (3 docs) | 2-3h | GC | ⬜ Not started |
| 10. Sanity tool validation | 2-3h | GC | ⬜ Not started |
| **Total** | **22-35h** | GC | ⬜ Blocked on start |

**Critical path:** Phases 1-2 (grammar confirmation) → Phase 3 (parser regeneration) → rest in parallel-friendly sequence

---

## 🔗 Links to Key Resources

### Grammar & Parser
- `/Users/calum.shaw-mackay/dev/chorais/spec/chord.ebnf` — Source of truth for grammar
- `/Users/calum.shaw-mackay/dev/chorais/chord/grammar/Chord.g4` — ANTLR4 grammar
- `/Users/calum.shaw-mackay/dev/chorais/scripts/generate_chord_g4_from_spec_dynamic.py` — Parser regeneration

### Existing AST Nodes
- `/Users/calum.shaw-mackay/dev/chorais/chord/parser/ast.py` — Existing AST definitions
- `/Users/calum.shaw-mackay/dev/chorais/chord/parser/chord_visitor.py` — AST construction from parse tree

### Lowering Infrastructure
- `/Users/calum.shaw-mackay/dev/chorais/chord/lowering/` — Existing lowering modules
- `/Users/calum.shaw-mackay/dev/chorais/chord/ir/` — IR definitions

### Test Infrastructure
- `/Users/calum.shaw-mackay/dev/chorais/tests/test_*.py` — Existing test patterns
- `/Users/calum.shaw-mackay/dev/chorais/tests/fixtures/` — Chord file fixtures

### Documentation
- `/Users/calum.shaw-mackay/dev/chorais/docs/design/` — Design patterns
- `/Users/calum.shaw-mackay/dev/chorais/docs/adr/` — Architectural decision records

---

## 📝 Session Log Updates

This document will be updated after each phase with:
- **Decisions made** (what we chose and why)
- **Blockers discovered** (what stopped us)
- **Design patterns** (what worked well)
- **Test findings** (coverage gaps, synthetic vs wired tests)
- **Timeline adjustments** (if phases take longer/shorter than expected)

**Update schedule:** After each 1-2 day phase block

---

## 🚀 Ready to Start

**Status:** ✅ Ready for implementation  
**Blocker status:** None  
**Next action:** Phase 1 — Examine Assembly grammar

**Implementation owner:** GC (agent) / Calum (oversight)  
**Date started:** 2026-09-17  
**Estimated completion:** 2026-09-24

---

**Prepared by:** Calum (Tech Lead, from prior planning)  
**For:** GC (Implementation Agent)  
**Document status:** Final Kickoff (ready to execute)
