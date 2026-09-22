# HITL-3 Batch H.1 Design Clarification
## Unified Prompt Response & Architectural Understanding

**Date:** 2026-09-17  
**Status:** ✅ Ready for H.1 Implementation  
**Based On:** HITL-3 Batch H.1 Unified Prompt (Assembly Grammar + Assembly → Scena Lowering)

---

## 🎯 What the Unified Prompt Answers

### ✅ Question 1: Assembly Inheritance Model
**Answer from Prompt (Section 5.1):**
- Child overrides parent metadata
- Child extends parent metadata
- Conflicts produce errors
- Metadata keys must be known

**Implementation guidance:**
- Deterministic override rules (child > parent)
- Validation that all keys are known (no arbitrary metadata)
- Explicit error on conflicts

**Implication for Batch H.2:** Persona merging (H.2) will extend this with scena-level overrides.

---

### ✅ Question 2: Scena Merging / Persona Binding
**Answer from Prompt (Section 5.4 & 4.2):**
- Scena inherits assembly-level persona metadata
- Scena may override persona metadata
- Scena must reference valid personas

**Scena normalization rules:**
- Scena metadata normalized
- Scena name validated
- Scena version validated

**Implementation guidance:**
- H.1 doesn't implement scena merging (that's H.3)
- H.1 implements persona binding at assembly → scena level
- Scena references personas by name; errors if not found

**Implication for Batch H.3:** Scena merging (when scenas extend other scenas) deferred to H.3.

---

### ✅ Question 3: Governance Envelope Structure
**Answer from Prompt:**
- **Explicitly out of scope for H.1** (Section 1 & global constraints)
- Governance envelope deferred to H.4
- H.1 produces AssemblyIR + ScenaIR (no sealing)

**What H.1 delivers:**
```
AssemblyIR {
    personas: dict[str, PersonaIR]
    scenas: dict[str, ScenaIR]
}

PersonaIR: normalized persona metadata
ScenaIR: scena AST with persona metadata attached
```

**Implication for H.4:** H.4 will wrap AssemblyIR in EffectiveIR with governance envelope (sealing, metadata locking, audit hooks).

---

### ✅ Question 4: Round-Trip Equivalence
**Answer from Prompt (Section 6.3):**
- Assembly → Scena → IR → EffectiveIR → Chord (full round-trip)
- Chord → IR → EffectiveIR → Chord (reverse round-trip)

**Test strategy:**
- Round-trip tests verify semantic equivalence
- H.5 will handle detailed round-trip validation and reconstruction proofs

**Implementation guidance:**
- H.1 ensures lowering is deterministic and preserves semantics
- H.1 preserves round-tripability (no loss of information)
- H.5 will prove round-trip correctness

---

## 🏗️ H.1 Scope (Exact & Minimal)

### What H.1 Implements ✅
1. Assembly grammar (spec/chord.ebnf)
2. Assembly AST (AssemblyAST, PersonaAST, PersonaExtendsAST, PersonaMetadataAST)
3. Assembly inheritance model (child overrides parent, validate metadata keys)
4. Assembly → Scena lowering (persona resolution, scena normalization)
5. Persona resolution (inheritance, metadata merging, conflict detection)
6. Default persona metadata (fill missing values)
7. Error handling (missing personas, circular inheritance, invalid metadata, duplicate scenas)
8. Deterministic lowering rules (same input → same output)
9. Full test suite (parsing, AST, lowering, error handling, round-trip)
10. Sanity utility integration (chord-sanity, chord-test-all pass)

### What H.1 Does NOT Implement ❌
- ❌ Scena merging (H.3)
- ❌ Persona merging (H.2)
- ❌ Governance envelope construction (H.4)
- ❌ Runtime semantics
- ❌ Any grammar changes to existing Chord structures
- ❌ Any modifications to StageIR, WithBlockIR, Timeout, stage/scena/qualifier ASTs

---

## 📋 H.1 Deliverables (Exact List)

### Code
1. Assembly grammar implementation (Python parser or integration with existing parser)
2. Assembly AST nodes + constructors
3. Assembly → Scena lowering module
4. Persona resolution logic
5. Error handling + human-readable error messages
6. Full test suite (40+ tests expected)

### Documentation
1. `BATCH-H.1-ASSEMBLY-GRAMMAR.md` (syntax, rules, constraints)
2. `BATCH-H.1-ASSEMBLY-AST.md` (AST structure, node types, construction)
3. `BATCH-H.1-ASSEMBLY-LOWERING.md` (lowering rules, algorithm, examples)
4. `HITL-3-BATCH-H.1-SESSION-LOG.md` (updated with decisions and progress)

### Acceptance Criteria (Must-Have)
- ✅ Assembly grammar working
- ✅ Assembly AST complete
- ✅ Persona inheritance working (child overrides parent, metadata merging)
- ✅ Persona metadata merging working (merge + validate + defaults)
- ✅ Scena normalization working (attach metadata, validate references)
- ✅ Assembly → Scena lowering working (deterministic, preserves semantics)
- ✅ Error handling working (all 4 error types detected)
- ✅ Full test suite passing (parsing, AST, lowering, errors, round-trip)
- ✅ `chord-sanity tests/` passing 100%
- ✅ `chord-test-all` passing 100%
- ✅ Zero breaking changes (all existing Chord files still work)
- ✅ Zero grammar changes (only additive Assembly grammar)

---

## 🔑 Key Design Decisions Made by Prompt

### 1. Persona Inheritance Strategy
**Decision:** Child overrides parent
- Deterministic (no ambiguity)
- Fails fast on conflicts (error, don't merge silently)
- All metadata keys must be known (whitelist validation)

**Implication:** No permissive merging; strict validation.

---

### 2. Lowering Output Format
**Decision:** AssemblyIR contains personas dict + scenas dict

```python
AssemblyIR {
    name: str
    version: str
    personas: dict[str, PersonaIR]
    scenas: dict[str, ScenaIR]
}

PersonaIR {
    name: str
    extends: Optional[str]
    metadata: dict[str, Any]  # normalized, validated
}

ScenaIR {
    # Scena AST (from Batch G) with metadata attached
    name: str
    version: str
    stages: dict[str, StageIR]  # existing StageIR structure
    persona_metadata: dict[str, Any]  # inherited from Assembly
}
```

**Implication:** ScenaIR is scena AST + persona context, not a new IR layer. EffectiveIR layer comes in H.4.

---

### 3. Error Handling Strategy
**Decision:** Detect and report 4 error types:
1. Missing personas
2. Circular persona inheritance
3. Invalid metadata keys
4. Invalid scena references (duplicate names)

**Implication:** Strict validation, fail fast, human-readable errors.

---

## 🔗 How H.1 Fits into Batch H

```
H.1: Assembly → Scena
├─ Input: Chord file with assembly block
├─ Output: AssemblyIR (personas dict + scenas dict)
└─ Deterministic lowering rules

H.2: Persona → Persona (merging)
├─ Input: AssemblyIR personas
├─ Output: Merged personas (scena-level overrides)
└─ Handles persona merging semantics

H.3: Scena → Scena (merging)
├─ Input: AssemblyIR scenas
├─ Output: Merged scenas (inheritance, extension, conflict resolution)
└─ Handles scena merging semantics

H.4: IR → EffectiveIR
├─ Input: Merged personas + scenas + stage IR
├─ Output: EffectiveIR with governance envelope
└─ Seals metadata, constructs audit hooks

H.5: Round-trip validation
├─ Input: All IR structures from H.1–H.4
├─ Output: Proof of semantic equivalence
└─ Fixes sanity tools, tests, converts synthetic tests
```

**H.1's role:** Foundation. Gets persona resolution right, outputs deterministic AssemblyIR.

---

## ✅ Readiness Confirmation

### Questions from ARCHITECTURAL_UNDERSTANDING.md — NOW ANSWERED ✅

| Question | Answer |
|----------|--------|
| **Assembly Inheritance** | Child overrides parent; validate metadata keys; errors on conflict |
| **Scena Merging** | Not in H.1; defer to H.3. H.1 does persona binding only. |
| **Governance Envelope** | Not in H.1; defer to H.4. H.1 outputs AssemblyIR (no sealing). |
| **Round-Trip** | H.1 preserves determinism & semantics; H.5 proves round-trip |

### Implementation Strategy — CLEAR ✅

1. **Parse Assembly block** from Chord file (using existing Chord parser or extend it)
2. **Build AssemblyAST** (personas + scenas)
3. **Resolve personas** (inheritance, metadata merging, validation)
4. **Normalize scenas** (attach persona metadata, validate references)
5. **Produce AssemblyIR** (deterministic output)
6. **Test thoroughly** (parsing, AST, lowering, errors)
7. **Document semantics** (3 design docs)

### Scope — PRECISE ✅

**H.1 is minimal and focused:**
- Only assembly grammar + lowering
- No merging (H.2 & H.3)
- No governance (H.4)
- No runtime (H.5+)
- Deterministic + backward compatible

---

## 🚀 Ready for H.1 Implementation

**I understand:**
- ✅ Exact scope (assembly grammar + persona resolution + scena normalization)
- ✅ Output format (AssemblyIR with personas dict + scenas dict)
- ✅ Error handling (4 error types, human-readable)
- ✅ Inheritance model (child overrides, validate, error on conflict)
- ✅ Testing strategy (40+ tests, chord-sanity integration)
- ✅ Documentation (3 design docs + session log)
- ✅ Acceptance criteria (all listed, clear pass/fail)

**Next steps:**
1. Review spec/chord.ebnf for Assembly grammar (identify where it fits)
2. Design Assembly AST nodes (persona, metadata, inheritance)
3. Implement persona resolution logic (inheritance, merge, validate)
4. Implement scena normalization (metadata attachment, reference validation)
5. Build test suite (parsing → AST → lowering → validation)
6. Document semantics and lowering algorithm

**Estimated H.1 duration:** 5–7 days (as per timeline)

**Blocker status:** None. Ready to begin.

---

**Status:** ✅ H.1 Ready for Implementation  
**Date:** 2026-09-17  
**Prepared By:** GC (Implementation Agent)  
**Reviewed By:** Calum (Tech Lead, via Unified Prompt)

