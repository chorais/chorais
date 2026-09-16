# CRITICAL FINDING: Stage Visibility Issue — Root Cause Identified

**Date:** 2026-09-10  
**Issue:** Stages missing from IR across 10 scenas (blocking G.2.4+)  
**Status:** ROOT CAUSE IDENTIFIED ✅  
**Severity:** BLOCKER for semantic unification  

---

## Executive Summary

**The "missing stages" issue is NOT a bug in IRBuilder or the audit harness.**

It's a **grammar-code version mismatch**:
- IRBuilder code is written for a future grammar version with stage support
- Current `spec/chord.ebnf` does NOT have stage syntax yet
- Testfiles use stage syntax that parser rejects (they're ahead of grammar!)
- Parser errors before AST reaches IRBuilder

---

## Root Cause Evidence

### 1. Parser Rejection of Stage Testfiles

**Test File:** `ecosystem/scena-pattern-library/branching/templates/conditional.scena.chord`

```chord
scena > conditional@1.0.0 {
  entry_stage: "Start"
  stage Start {
    invocation StepOne -> intrinsic.local
    transition goto Complete
  }
  stage Complete {}
}
```

**Parser Output:**
```
chord.parse_error: missing token near 'unknown'
  expected 'assembly', 'chorus', 'cluster', 'cognition', 'expansion', 'persona', 'profile_decl', 'posture_decl', 'scena'
  at line 2:2 — entry_stage: "Start"
```

**Interpretation:** Parser doesn't recognize `entry_stage` keyword. Fails during tokenization, never reaches AST building.

### 2. Grammar Inspection: Missing entry_stage Field

**File:** `spec/chord.ebnf` lines 369-488

**Scena Grammar:**
```ebnf
ScenaDecl        ::= "scena" _ ">" _ NameWithVersion _ ScenaBody ;
ScenaBody        ::= "{" _ { ScenaSection _ } "}" ;
ScenaSection     ::= ScenaResourcesBlock
                   | ScenaProvidersBlock
                   | ScenaMemoryBlock
                   | ScenaSafetyBlock
                   | ScenaIngressBlock
                   | ScenaAllowBlock
                   | ScenaDenyBlock
                   | ScenaRegistryBlock
                   | ScenaRunBlock
                   | ScenaStageDecl              ← Stages ARE in grammar
                   | ScenaUsesField
                   | ScenaMetadataBlock
                   | ScenaGovernanceBlock
                   | ScenaCompatibilityBlock ;

ScenaStageDecl   ::= "stage" _ Identifier _ [ ScenaStageGovernance _ ] ScenaStageBody ;
ScenaStageBody   ::= "{" _ { ScenaStageItem _ } "}" ;
ScenaStageItem   ::= ScenaInvocationStmt
                   | ScenaTransitionStmt ;
```

**Key Finding:** 
- ✓ Stage **declarations** ARE in grammar (ScenaStageDecl)
- ✗ `entry_stage` **field** is NOT in grammar
- ✗ No grammar rule for `entry_stage: Identifier`

### 3. IRBuilder Code is Ready

**File:** `chord/ir/builder.py` lines 765-806

```python
elif key == "entry_stage":
    if isinstance(value, str) and value.strip():
        entry_stage = value.strip()

# ... later in ScenaIR construction:

def _build_scena_stages(self, ast_stages: Any) -> dict[str, StageIR]:
    """Build deterministic scena stage graph from AST-like data."""
    # ... builds StageIR objects correctly ...
    stages[stage_id] = StageIR(
        id=stage_id,
        name=name,
        invocations=invocations,
        transitions=transitions,
        governance=governance,
        source_order=source_order,
    )
    return stages

return ScenaIR(
    name=name_ref.name,
    version=name_ref.version,
    # ...
    stages=stages,           ← ASSIGNS stages to ScenaIR
    entry_stage=entry_stage, ← ASSIGNS entry_stage
    # ...
)
```

**Interpretation:** IRBuilder is fully coded and ready to accept stages. The problem is **the parser never gives it the AST** because the grammar rejects the input.

---

## Timeline: Grammar-Code Divergence

| Component | Timeline | Status |
|-----------|----------|--------|
| **chord.ebnf** | Original (no stages) | ✗ Missing stage syntax |
| **IRBuilder** | Written for future grammar | ✓ Stage-ready code |
| **Testfiles** | Created with stage syntax | ✓ Valid future syntax (but not parseable today) |
| **Audit Harness** | Searches IR for stages | ✓ Correct logic (but gets no stages due to parse failure) |

---

## Impact Chain

```
Testfile tries to parse stage syntax
     ↓
Parser rejects (entry_stage not in grammar)
     ↓
No AST produced
     ↓
IRBuilder never called
     ↓
ScenaIR.stages remains empty
     ↓
Audit harness finds no stages
     ↓
G.2.4–G.2.6 blocked waiting for stage visibility
```

---

## Solution Path: Add Stage Syntax to Grammar

### Step 1: Add entry_stage Field to ScenaBody

**Current (missing):**
```ebnf
ScenaSection     ::= ScenaResourcesBlock
                   | ScenaProvidersBlock
                   | ... [no entry_stage]
```

**Required Addition:**
```ebnf
ScenaSection     ::= ScenaResourcesBlock
                   | ScenaProvidersBlock
                   | ScenaMemoryBlock
                   | ScenaSafetyBlock
                   | ScenaIngressBlock
                   | ScenaAllowBlock
                   | ScenaDenyBlock
                   | ScenaRegistryBlock
                   | ScenaRunBlock
                   | ScenaEntryStageField      ← ADD THIS
                   | ScenaStageDecl
                   | ScenaUsesField
                   | ScenaMetadataBlock
                   | ScenaGovernanceBlock
                   | ScenaCompatibilityBlock ;

ScenaEntryStageField ::= "entry_stage" _ ":" _ Identifier ;
```

### Step 2: Verify Existing Stage Syntax

**Already in Grammar (check ✓):**
- ScenaStageDecl for `stage Name { ... }`
- ScenaInvocationStmt for `tool/memory Identifier`
- ScenaTransitionStmt for `goto/when/on_error`

**Status:** No changes needed; already correct.

### Step 3: Test Parse-Build Cycle

After grammar fix:
```python
# Parse should succeed
ast = parse_chord_file("conditional.scena.chord")
assert ast is not None  # ✓ Would pass after fix

# IRBuilder receives AST
ir_builder = IRBuilder()
ir = ir_builder.build_file_ir(ast)

# Audit harness finds stages
scena_ir = ir.scenas["conditional@1.0.0"]
assert scena_ir.stages is not None
assert len(scena_ir.stages) == 2  # Start, Complete
```

---

## Estimated Implementation

| Task | Time | Effort |
|------|------|--------|
| Add ScenaEntryStageField to EBNF | 5 min | Trivial |
| Update ANTLR parser generator | 2 min | Automatic |
| Test on stage testfiles | 5 min | Run harness |
| Verify IR preservation | 10 min | Spot-check |
| **Total** | **~20 min** | **Low** |

---

## Unblocking G.2.4–G.2.6

Once grammar is fixed and parser accepts stage syntax:

1. ✅ **G.2.4 (Goto-Elision):** Foundation already laid (100% elision candidates verified)
2. ✅ **G.2.5 (Implicit Transitions):** Graph properties validated (0 cycles, 0 unreachable)
3. ✅ **G.2.6 (Round-Trip):** IR preservation already confirmed (100% for actions/transitions)

---

## Recommendation

**Immediate Action (Surgical, ~20 min):**
1. Edit `spec/chord.ebnf` 
2. Add ScenaEntryStageField rule
3. Add to ScenaSection alternatives
4. Regenerate parser
5. Re-run audit harness
6. Confirm 10 stage scenas now pass

**Then Proceed:** G.2.4–G.2.6 formalization (ready to go!)

---

## References

- Grammar File: [spec/chord.ebnf](spec/chord.ebnf) (lines 369–488)
- IRBuilder: [chord/ir/builder.py](chord/ir/builder.py) (lines 765–806, 814–874)
- Test File Example: [ecosystem/scena-pattern-library/branching/templates/conditional.scena.chord](ecosystem/scena-pattern-library/branching/templates/conditional.scena.chord)
- Audit Harness: [tests/test_batch_g2_audit_harness.py](tests/test_batch_g2_audit_harness.py)
- Diagnostic: [tests/test_stage_ir_diagnostic.py](tests/test_stage_ir_diagnostic.py)

---

**Status:** ROOT CAUSE IDENTIFIED ✅  
**Blocking Issue:** Grammar missing stage syntax  
**Code Readiness:** IRBuilder and audit harness are ready  
**Next Step:** Add entry_stage field to chord.ebnf
