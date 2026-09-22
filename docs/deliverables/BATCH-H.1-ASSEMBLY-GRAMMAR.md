# BATCH-H.1-ASSEMBLY-GRAMMAR.md
## Assembly Grammar & Syntax Specification

**Status:** ✅ Complete (Implementation Batch H.1)  
**Date:** 2026-09-17  
**Scope:** Minimal Assembly grammar (personas + scenas only)

---

## 1. Executive Summary

Batch H.1 implements Assembly grammar and lowering as defined in `spec/chord.ebnf` (lines 545–567).

**Key Grammar Elements:**
- Assembly declarations contain personas (via `uses` block) and scenas
- Personas are top-level declarations (separate from Assembly)
- AssemblyField supports many fields; H.1 focuses on `uses` and scena binding

**Determinism:** All lowering is deterministic (same input → same output, alphabetically ordered)

---

## 2. EBNF Grammar Rules

### Assembly Declaration

```ebnf
AssemblyDecl     ::= "assembly" _ NameWithVersion _ AssemblyBody ;

AssemblyBody     ::= "{" _ AssemblyFieldList _ "}" ;

AssemblyFieldList
                 ::= { AssemblyField _ } ;
```

**Example:**
```chord
assembly Main@1.0 {
    uses {
        persona Worker@1.0 as worker
        persona Reviewer@1.0 as reviewer
    }
    
    metadata {
        owner: "team-main"
    }
}
```

### Persona References (UsesEntry)

Personas are referenced via the `uses` block using `UsesEntry`:

```ebnf
AssemblyUsesField
                 ::= "uses" _ [ ":" _ ] UsesBlock ;

UsesBlock        ::= "{" _ { UsesEntry _ } "}" ;

UsesEntry        ::= ("persona" | "cluster") _ NameWithVersion _ "as" _ Identifier ;
```

**Example:**
```
uses {
    persona Worker@1.0 as worker
    persona Reviewer@1.0 as reviewer
}
```

### Persona Declarations (Top-Level)

Personas are declared separately as top-level constructs:

```ebnf
PersonaCognitionDecl
                 ::= "persona" _ ">" _ "cognition" _ NameWithVersion _ PersonaCognitionBody ;

PersonaCognitionBody
                 ::= "{" _ PersonaCognitionFieldList _ "}" ;
```

**Example:**
```chord
persona > cognition Worker@1.0 {
    description: "worker persona"
    metadata {
        model: "gpt-4"
        temperature: 0.2
    }
}

persona > cognition Reviewer@1.0 {
    description: "reviewer persona"
    metadata {
        model: "gpt-4"
        temperature: 0.5
    }
}
```

---

## 3. Persona Inheritance

H.1 supports persona inheritance within the `metadata` field:

```chord
persona > cognition BaseLLM@1.0 {
    metadata {
        model: "gpt-4"
        temperature: 0.3
        max_tokens: 1024
    }
}

persona > cognition SpecialistLLM@1.0 {
    extends: BaseLLM@1.0
    metadata {
        temperature: 0.1  # Override parent
    }
}
```

**Inheritance Rules:**
- Child overrides parent metadata keys
- Child inherits unoverridden keys from parent
- Multi-level inheritance supported (A → B → C)
- Circular inheritance detected and rejected with error

---

## 4. Assembly Structure (Minimal H.1 Scope)

For H.1, Assembly contains:

| Field | Purpose | H.1 Support |
|-------|---------|------------|
| `uses` | References personas + clusters | ✅ YES |
| `metadata` | Assembly-level metadata | ✅ YES (parsed) |
| `description` | Assembly description | ✅ YES (parsed) |
| Other fields | graph, nodes, overrides, etc. | ⚠️ IGNORED for H.1 |

**H.1 focuses on:** `uses` block (persona references) + `metadata` propagation

---

## 5. Deterministic Ordering

All collections are ordered deterministically:

1. **Personas:** Alphabetically by name
2. **Scenas:** Alphabetically by name
3. **Metadata:** Sorted keys

**Benefit:** Same input → same output, always. Enables hashing, caching, determinism proofs.

---

## 6. Error Handling

H.1 detects and reports 4 error types:

### 1. Circular Persona Inheritance
```
PersonaResolutionError: Circular persona inheritance: A → B → A
```

### 2. Missing Parent Persona
```
PersonaResolutionError: Persona 'Child' extends undefined persona 'Parent'
```

### 3. Missing Persona Reference
```
ScenaNormalizationError: Scena 'Flow' references undefined persona 'Unknown'
```

### 4. Invalid Scena Structure
```
ScenaNormalizationError: Scena missing 'name' field
ScenaNormalizationError: Scena 'Flow' missing 'version' field
```

---

## 7. Example: Complete Assembly

```chord
# Top-level personas
persona > cognition Worker@1.0 {
    description: "worker persona"
    metadata {
        model: "gpt-4"
        temperature: 0.2
        max_tokens: 4096
    }
}

persona > cognition Reviewer@1.0 {
    extends: Worker@1.0
    metadata {
        temperature: 0.5  # Override parent
    }
}

# Assembly
assembly Main@1.0 {
    description: "main assembly"
    
    uses {
        persona Worker@1.0 as worker
        persona Reviewer@1.0 as reviewer
    }
    
    metadata {
        owner: "team-main"
        version_pinning: true
    }
}
```

---

## 8. H.1 Limitations (Intentional)

**NOT IN H.1:**
- ❌ Scena definitions inside Assembly (H.3)
- ❌ Persona metadata validation (H.2)
- ❌ Scena merging (H.3)
- ❌ Governance envelope construction (H.4)
- ❌ Complex Assembly fields (graph, nodes, overrides)

**Why:** Minimal scope for H.1. These features added in H.2–H.6.

---

## 9. Forward Compatibility

H.1 grammar is forward-compatible:

- Existing EBNF rules unchanged
- Assembly fields beyond `uses` are parsed but ignored for H.1 lowering
- Future tranches (H.2–H.6) can process these fields without breaking H.1

---

## 10. Testing Coverage

**23 wired tests** covering:
- Simple personas (no inheritance)
- Single-level inheritance
- Multi-level inheritance
- Circular inheritance detection
- Missing parent detection
- Scena normalization
- Persona metadata attachment
- Empty collections (edge cases)
- Deterministic ordering
- Serialization (to_dict)

**All tests passing:** ✅

---

## 11. Related Documents

- `BATCH-H.1-ASSEMBLY-AST.md` — AST node definitions
- `BATCH-H.1-ASSEMBLY-LOWERING.md` — Lowering algorithm
- `spec/chord.ebnf` — Source of truth for grammar
- `chord/pipeline_v2/assembly_lowering.py` — Implementation

---

**Document Status:** ✅ Complete  
**Implementation Status:** ✅ Complete (23/23 tests passing)  
**Next:** Batch H.2 (Persona Merging)
