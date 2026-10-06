# Batch H.1 Implementation Plan
## Assembly Grammar + Assembly → Scena Lowering

**Date:** 2026-09-17  
**Status:** Planning Phase  
**Scope:** Minimal Assembly grammar (personas + scenas only)

---

## 🎯 H.1 Scope (Minimal)

### What H.1 Implements

**Assembly block syntax (from H.1 Unified Prompt section 2.1):**

```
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

**Grammar elements to implement:**
- AssemblyDecl
- AssemblyBody (personas + scenas only)
- PersonaDecl
- PersonaMetadata (key: value pairs)
- PersonaExtendsDecl (optional)
- ScenaRef (references existing scenas from Batch G)

### What H.1 Does NOT Implement

- ❌ Graph blocks (that's Assembly infrastructure, not H.1 scope)
- ❌ Nodes (that's Assembly infrastructure, not H.1 scope)
- ❌ Hooks, signals, memory, overrides, etc. (Assembly infrastructure, not H.1 scope)
- ❌ Scena merging (H.3)
- ❌ Persona merging (H.2)
- ❌ Governance envelope (H.4)

---

## 📋 EBNF Changes Required

**Current complex Assembly grammar needs to be simplified for H.1.**

**New minimal EBNF rules for H.1:**

```ebnf
AssemblyDecl     ::= "assembly" _ NameWithVersion _ AssemblyBody ;

AssemblyBody     ::= "{" _ { PersonaDecl _ } { ScenaRef _ } "}" ;

PersonaDecl      ::= "persona" _ Identifier _ [ PersonaExtendsDecl _ ] PersonaMetadataBlock ;

PersonaExtendsDecl
                 ::= "extends" _ Identifier ;

PersonaMetadataBlock
                 ::= "{" _ { PersonaMetadataEntry _ } "}" ;

PersonaMetadataEntry
                 ::= Identifier _ ":" _ Value ;

ScenaRef         ::= "scena" _ NameWithVersion _ ScenaBody ;

ScenaBody        ::= "{" _ { StageDecl _ } "}" ;
```

**Note:** ScenaBody references existing StageDecl from Batch G (no changes to stage grammar).

---

## 🔧 Implementation Strategy

### Phase 1: EBNF Updates
1. Simplify AssemblyField to only include PersonaDecl + ScenaRef
2. Remove non-essential fields (graph, nodes, overrides, hooks, signals, memory)
3. Add PersonaExtendsDecl for inheritance
4. Verify EBNF against Unified Prompt syntax

### Phase 2: G4 Generation/Updates
1. Regenerate Chord.g4 from updated spec/chord.ebnf using generate_chord_g4_from_spec_dynamic.py
2. Verify G4 is equivalent to EBNF
3. Rebuild ANTLR4 parser

### Phase 3: AST Node Implementation
1. Create AssemblyAST dataclass
2. Create PersonaAST dataclass (with optional `extends` field)
3. Create PersonaMetadataAST dataclass
4. Create ScenaRefAST dataclass (reference to existing scena)
5. Add to chord/parser/ast.py

### Phase 4: Parser Integration
1. Update ChordVisitor to handle Assembly nodes
2. Build AST from parsed Assembly blocks
3. Test parsing with assembly_demo.chord

### Phase 5: Lowering Implementation
1. Create chord/lowering/assembly_lowering.py
2. Implement persona_resolution() - inheritance, metadata merging, validation
3. Implement scena_normalization() - attach metadata, validate references
4. Implement assembly_to_scena_lowering() - produces AssemblyIR

### Phase 6: Test Suite
1. Parsing tests (valid/invalid Assembly syntax)
2. AST extraction tests
3. Persona inheritance tests (child overrides parent)
4. Persona metadata validation tests
5. Scena normalization tests
6. Full lowering end-to-end tests
7. Error handling tests (4 error types)

### Phase 7: Documentation
1. BATCH-H.1-ASSEMBLY-GRAMMAR.md
2. BATCH-H.1-ASSEMBLY-AST.md
3. BATCH-H.1-ASSEMBLY-LOWERING.md

---

## ⚠️ Critical Decision Points

### 1. EBNF vs Existing Assembly Grammar
**Current EBNF has complex Assembly with graph, nodes, hooks, etc.**
**H.1 Prompt specifies minimal Assembly with personas + scenas only.**

**Decision:** Start with H.1 minimal scope. Complex Assembly fields can be added in future tranches if needed.

### 2. Persona Metadata Keys
**What keys are valid for persona metadata?**
- From H.1 example: model, temperature, max_tokens

**Decision:** For H.1, accept any string key in metadata (whitelist validation deferred to H.2/H.3 if needed). Fail on structural errors, not semantic validation.

### 3. Scena References
**How do scenas reference personas?**
- From test file: `uses { persona Researcher@1.0 as researcher }`

**Decision:** For H.1, scenas already have `uses` blocks from Batch G. H.1 just validates that referenced personas exist in Assembly.

---

## 🚀 Next Steps

1. **Today:** Finalize EBNF changes (Phase 1)
2. **Tomorrow:** Regenerate G4 and rebuild parser (Phase 2)
3. **Next 3 days:** AST nodes + parser integration (Phases 3-4)
4. **Next 2 days:** Lowering implementation (Phase 5)
5. **Next 1 day:** Test suite (Phase 6)
6. **Final day:** Documentation (Phase 7)

**Total: 5–7 days** (matches H.1 timeline)

---

## 📊 Success Metrics

✅ EBNF updated and verified  
✅ G4 regenerated and parser rebuilt  
✅ AssemblyAST nodes created  
✅ Parser builds AssemblyAST correctly  
✅ Persona resolution working (child overrides parent, validation)  
✅ Scena normalization working (metadata attached, references validated)  
✅ AssemblyIR output correct (personas dict + scenas dict)  
✅ 40+ tests passing (parsing, AST, lowering, errors, round-trip)  
✅ chord-sanity tests/ passing 100%  
✅ chord-test-all passing 100%  
✅ Zero breaking changes  
✅ Zero grammar changes outside Assembly  

---

**Status:** Ready to begin Phase 1 (EBNF updates)

