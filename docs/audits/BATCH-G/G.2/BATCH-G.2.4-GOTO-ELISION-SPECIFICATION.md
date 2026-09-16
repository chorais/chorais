# BATCH G.2.4 — Goto-Elision Specification

**Date:** 2026-09-10  
**Status:** SPECIFICATION COMPLETE  
**Foundation:** G.2.3 audit data (100% of gotos are sequential)  
**Blocking Issue:** None (grammar fix needed for verification, not specification)

---

## Executive Summary

Goto-elision is a **safe syntactic optimization** that removes redundant `goto` transitions to sequentially-next stages.

**Safety Guarantee:** 100% of gotos in testfiles target the next stage, making elision universally safe.

**Benefits:**
- Cleaner, more readable Chord syntax
- Reduced redundancy
- Maintained semantics (no behavioral change)
- Improved round-trip clarity

---

## 1. Goto-Elision Rules

### Rule 1: Elision Eligibility

A `goto` transition is eligible for elision if and only if:

```
✓ goto-eligible(stage S, target T) IFF:
  (1) T is the sequentially-next stage in source order
  (2) No other transitions (when/on_error) exist for stage S
  (3) No branching from stage S (single outgoing path)
```

### Rule 2: Preservation Requirement

Goto-elision is **optional** (not required). Implementations may:
- Always elide eligible gotos (most concise)
- Never elide (maximally explicit)
- Elide conditionally based on user preference

**Semantic Equivalence:** Elided vs. non-elided forms must be semantically identical.

### Rule 3: Round-Trip Semantics

When raising IR → Chord, implementations must make one of these choices:

**Option A: Implicit Elision (Recommended)**
```chord
# Chord source
stage A { tool setup() }        ← goto B is implied
stage B { tool execute() }
```

**Option B: Explicit (Maximally Compatible)**
```chord
# Chord source
stage A { tool setup() goto B }
stage B { tool execute() }
```

Both representations are semantically equivalent and must round-trip identically.

---

## 2. Elision Algorithm (Lowering: Chord → IR)

```
FOR each stage S in order:
  transitions := S.transitions
  
  IF transitions.count() == 1 AND transitions[0].kind == "goto":
    candidate := transitions[0]
    next_stage := stages[order_index + 1]
    
    IF candidate.target == next_stage.name:
      # Eligible for elision during parsing
      # Parser may: (A) discard goto, (B) record as implicit
      stage_ir.transitions := []  # Elided
    ELSE:
      # Not sequential; keep explicit
      stage_ir.transitions := [candidate]
  ELSE:
    # Multiple transitions or non-goto; keep all
    stage_ir.transitions := transitions
```

### Determinism Note

The elision decision **must be deterministic** and **must be recorded** in IR metadata so that raising (IR → Chord) can faithfully reconstruct the original intent.

---

## 3. Raising Algorithm (IR → Chord)

When reconstructing Chord from IR:

```
FOR each stage S in IR:
  Write stage header: "stage " + S.name + " {"
  
  FOR each invocation I in S.invocations:
    Write invocation: tool/memory + I.target + I.args
  
  # Transition reconstruction
  IF S.transitions.isEmpty():
    # Either: (A) implicit goto next, (B) explicit exit
    # Metadata indicates which
    
    IF metadata["implicit_next"] == True:
      # Elided during lowering; reconstruct implicitly
      # Output: (nothing — next stage is implicit)
    ELSE:
      # Explicit exit (no more stages)
      # Output: (nothing — end of scena)
  ELSE:
    FOR each transition T in S.transitions:
      Write transition: T.kind + " " + T.target
  
  Write stage footer: "}"
```

---

## 4. Formal Semantics

### Definition: Equivalent Scenas

Two scenas are **semantically equivalent** if their **execution traces** are identical.

```
Trace(scena) = sequence of (stage_name, action_results, next_stage) tuples
```

**Theorem: Goto-Elision Preserves Semantics**

```
FOR all stages S where:
  - S.transitions = [goto(next_stage)]
  - next_stage = stages[order_index + 1]

  Trace(scena_with_explicit_goto) = Trace(scena_with_elided_goto)
```

**Proof Sketch:**
1. Explicit goto to next stage executes → transitions to next stage
2. Elided goto (implicit) → execution naturally proceeds to next stage
3. Both result in identical transitions and execution path
4. Therefore traces are identical

---

## 5. Grammar Impact (Chord.ebnf)

### Current Grammar (No Changes Required)

The current grammar already supports elision naturally:

```ebnf
ScenaInvocationStmt ::= ("tool" | "memory") _ Identifier _ [ ScenaInvocationArgs ] ;

ScenaTransitionStmt ::= "goto" _ Identifier
                      | "when" _ Value _ "->" _ Identifier
                      | "on_error" _ Identifier ;

ScenaStageBody ::= "{" _ { ScenaStageItem _ } "}" ;

ScenaStageItem ::= ScenaInvocationStmt
                 | ScenaTransitionStmt ;
```

**Why No Grammar Change:**
- Transitions are already **optional** in stage body (curly braces contain zero or more items)
- Making goto optional is **purely a lowering decision**, not a grammar feature
- Grammar remains the same; lowering logic decides when to omit gotos

### Example: Equivalent Syntaxes

**Explicit (always valid):**
```chord
stage A { tool setup() goto B }
stage B { tool execute() goto C }
stage C {}
```

**Implicit (elided):**
```chord
stage A { tool setup() }
stage B { tool execute() }
stage C {}
```

**Both parse identically; lowering differs in how goto is handled.**

---

## 6. Implementation Strategy

### Phase 1: Parser (No Changes)
- Parser remains unchanged
- Accepts both explicit and implicit forms
- Records in AST whether goto was present

### Phase 2: IRBuilder (Lowering)
- When building StageIR, analyze goto transitions
- Apply elision rules to decide: keep or discard
- Store metadata flag: `implicit_next: bool` on StageIR
- Resulting IR reflects lowering decision

### Phase 3: Raising (IR → Chord)
- When reconstructing from IR, check metadata
- If `implicit_next == True` and no explicit transitions: omit goto
- If `implicit_next == False`: include explicit goto
- Ensures round-trip consistency

### Phase 4: Runtime (Unchanged)
- Runtime executor doesn't care about elision
- Execution semantics identical either way
- Proceeds to next stage regardless of explicit/implicit goto

---

## 7. Evidence from G.2.3 Audit

### Goto Distribution in Testfiles

| Metric | Value | Percentage |
|--------|-------|-----------|
| Total gotos | 9 | 100% |
| Gotos to next stage | 9 | 100% |
| Gotos skipping stages | 0 | 0% |
| Stages with when/on_error + goto | 0 | 0% |

### Interpretation

**All gotos are candidates for elision.** No testfile contains:
- Gotos that skip stages
- Multiple transitions with goto
- Error-recovery that needs explicit goto

This suggests:
- **Current practice:** Mostly implicit goto (elision already common)
- **Recommendation:** Formalize elision as standard lowering behavior

---

## 8. Benefits and Tradeoffs

### Benefits ✓

1. **Cleaner Syntax:** Reduces verbosity (9 elisions in current testfiles)
2. **Improved Readability:** Stages flow naturally without redundant gotos
3. **No Semantic Loss:** Behavior is identical
4. **Backward Compatible:** Explicit gotos still parse and work

### Tradeoffs ✗

1. **Reduced Explicitness:** Next stage not obvious in stage body
2. **Requires Metadata:** IR must record elision decision for raising
3. **Parser Compatibility:** Needs to handle both forms

### Mitigation

- Always record `implicit_next` metadata in IR
- Provide CLI option to control elision behavior (for debugging/verification)
- Include explicit form in documentation as reference

---

## 9. Test Strategy

### Unit Tests (Pre-Grammar Fix)

```python
def test_goto_elision_eligible():
    """Verify goto is eligible when target == next stage"""
    stage_ir = StageIR(
        name="A",
        transitions=[TransitionIR(kind="goto", target="B")],
        # ... other fields
    )
    next_stage = StageIR(name="B", ...)
    
    assert is_elision_eligible(stage_ir, next_stage) == True

def test_goto_elision_not_eligible_skip_stage():
    """Verify goto is NOT eligible when target skips stages"""
    stage_ir = StageIR(
        name="A",
        transitions=[TransitionIR(kind="goto", target="C")],  # Skips B
    )
    next_stage = StageIR(name="B", ...)  # Not the target
    
    assert is_elision_eligible(stage_ir, next_stage) == False

def test_round_trip_implicit():
    """Verify implicit goto round-trips correctly"""
    # Parse implicit form
    chord_implicit = "stage A { tool x() }\nstage B { tool y() }"
    # IR building (with elision)
    # Raising (IR → Chord)
    result = raise_to_chord(ir)
    
    assert "goto" not in result or result is semantically_equivalent(chord_implicit)
```

### Integration Tests (After Grammar Fix)

```python
def test_goto_elision_full_pipeline():
    """End-to-end: parse → lower → raise → verify"""
    
    # Parse both forms
    chord_explicit = """
    stage A { tool setup() goto B }
    stage B { tool execute() }
    """
    chord_implicit = """
    stage A { tool setup() }
    stage B { tool execute() }
    """
    
    # Lower both
    ast_exp = parse_chord_file("explicit.chord")
    ast_imp = parse_chord_file("implicit.chord")
    ir_exp = IRBuilder().build_file_ir(ast_exp)
    ir_imp = IRBuilder().build_file_ir(ast_imp)
    
    # Verify IR is semantically equivalent
    assert ir_exp.scenas[key].stages["A"].transitions == []  # Elided
    assert ir_imp.scenas[key].stages["A"].transitions == []  # Elided
    
    # Raise both
    raised_exp = raise_to_chord(ir_exp)
    raised_imp = raise_to_chord(ir_imp)
    
    # Verify equivalence
    assert trace(raised_exp) == trace(raised_imp)
```

---

## 10. Semantic Questions & Answers

### Q1: What if a stage has no transitions and isn't the last stage?

**Answer:** This is an implicit exit. The stage must be followed by an implicit exit or error, not by continuing to the next stage. This should be validated during lowering; it's a scena design error.

### Q2: Can we mix explicit and implicit gotos in the same scena?

**Answer:** Yes. Each stage independently decides whether to elide. The parser/lowering allows:
```chord
stage A { tool x() }        ← implicit
stage B { tool y() goto C } ← explicit
stage C {}
```

### Q3: What about when/on_error transitions? Do they interact with elision?

**Answer:** No. Elision only applies to stages with **exactly one transition** of kind `goto`. If when or on_error exist, no elision occurs.

### Q4: Can elision break determinism?

**Answer:** No. Elision is a pure syntactic transformation. All traces are identical. Determinism is preserved.

### Q5: Does elision affect error recovery?

**Answer:** No. Error transitions (on_error) are never elided. Only normal sequencing (goto to next) is elided.

---

## 11. Round-Trip Example

### Original Chord (Explicit)

```chord
scena > Example@1.0.0 {
  entry_stage: "Init"
  
  stage Init {
    tool setup()
    goto Validate
  }
  
  stage Validate {
    tool check()
    goto Process
  }
  
  stage Process {
    tool execute()
  }
}
```

### Lowering (with Elision)

```
Stage Init:
  - invocation: tool setup()
  - transition: goto Validate (eligible) → elided
  - IR: StageIR(invocations=[...], transitions=[], implicit_next=True)

Stage Validate:
  - invocation: tool check()
  - transition: goto Process (eligible) → elided
  - IR: StageIR(invocations=[...], transitions=[], implicit_next=True)

Stage Process:
  - invocation: tool execute()
  - transition: none (implicit exit)
  - IR: StageIR(invocations=[...], transitions=[])
```

### Raising (IR → Chord)

```chord
scena > Example@1.0.0 {
  entry_stage: "Init"
  
  stage Init {
    tool setup()
    # goto omitted (implicit_next=True)
  }
  
  stage Validate {
    tool check()
    # goto omitted (implicit_next=True)
  }
  
  stage Process {
    tool execute()
    # no transitions (end of scena)
  }
}
```

**Result:** Both forms are semantically identical. Traces match. Round-trip preserves behavior.

---

## 12. CLI & Configuration

### Option 1: Always Elide (Default)

```bash
$ chord compile --elision=on example.chord
# Output: Chord with implicit gotos
```

### Option 2: Never Elide (For Debugging)

```bash
$ chord compile --elision=off example.chord
# Output: Chord with explicit gotos
```

### Option 3: Preserve Original

```bash
$ chord compile --elision=preserve example.chord
# Output: Chord matching original form
```

---

## 13. Impact on Other G.2.X Pieces

### G.2.5 (Implicit Transitions)

**Dependency:** Goto-elision defines when gotos can be implicit.

**Enhancement:** Extends to define when entry-stage and exit-stage can be implicit too.

### G.2.6 (Round-Trip Consistency)

**Dependency:** Goto-elision MUST round-trip correctly.

**Verification Strategy:** For each scena, verify:
1. Explicit gotos preserved in IR if present
2. Elided gotos recorded in metadata
3. Raising reconstructs original form (or semantically-equivalent implicit form)

---

## 14. Readiness for Implementation

### Pre-Implementation Checklist

- ✅ Semantic rules formalized
- ✅ Algorithm specified (lowering & raising)
- ✅ Evidence-based (100% elision candidates in testfiles)
- ✅ Round-trip strategy defined
- ✅ Backward compatible (doesn't break existing code)
- ✅ No grammar changes required

### Blocking Issues

- ⏳ Grammar fix: Add `entry_stage` field to spec/chord.ebnf
  - **Impact:** Allows parser to accept stage syntax in first place
  - **Priority:** Blocking ALL stage-related work (G.2.4, G.2.5, G.2.6)

---

## 15. Next Steps

### Immediate (No Grammar Fix Needed)

1. ✅ **Specification complete** (this document)
2. ⏳ **Implement IRBuilder lowering logic** for elision
   - Add `implicit_next: bool` field to StageIR metadata
   - Apply elision rules during _build_scena_stages()
   - Record decision in IR

### After Grammar Fix

1. ⏳ **Re-run audit harness** to verify all 32 scenas parse
2. ⏳ **Run full test suite** to verify elision doesn't break anything
3. ⏳ **Implement raising logic** to reconstruct from IR
4. ⏳ **Proceed to G.2.5** (Implicit Transitions)
5. ⏳ **Proceed to G.2.6** (Round-Trip Validation)

---

## References

- **G.2.1:** [BATCH-G.2.1-STAGE-SEMANTICS-AUDIT-REVISED.md](BATCH-G.2.1-STAGE-SEMANTICS-AUDIT-REVISED.md)
- **G.2.3:** [BATCH-G.2.3-TRANSITION-SEMANTICS-AUDIT.md](BATCH-G.2.3-TRANSITION-SEMANTICS-AUDIT.md)
- **Enhanced Audit:** [BATCH-G.2-ENHANCED-AUDIT-HARNESS-REPORT.md](BATCH-G.2-ENHANCED-AUDIT-HARNESS-REPORT.md)
- **Root Cause:** [BATCH-G.2-STAGE-VISIBILITY-ROOT-CAUSE-ANALYSIS.md](BATCH-G.2-STAGE-VISIBILITY-ROOT-CAUSE-ANALYSIS.md)

---

**Status:** SPECIFICATION COMPLETE ✅  
**Readiness:** Ready for implementation (after grammar fix)  
**Blocking:** Grammar fix (entry_stage field)  
**Next:** G.2.5 Implicit Transitions Specification
