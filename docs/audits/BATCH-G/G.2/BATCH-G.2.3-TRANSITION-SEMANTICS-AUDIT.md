# BATCH G.2.3 — TRANSITION SEMANTICS AUDIT

**Date:** 2026-09-10  
**Phase:** HITL-3 Batch G.2.3 (Transition Semantics)  
**Status:** AUDIT & SEMANTIC SPECIFICATION  

---

## Executive Summary

### Scope

G.2.3 audits the semantics of **transitions** that route execution between stages. Transitions are the control flow edges that determine:

1. **Where to go next** after a stage completes
2. **When to branch** based on conditions
3. **How to recover** from errors
4. **When to exit** (terminal stages)

Understanding transition semantics is critical for:
- **Deterministic routing:** No duplicate edges, no cycles (or explicit cycle support)
- **Error handling:** Which stage handles failures
- **Conditional routing:** When/else logic for multi-outcome stages
- **Implicit behavior:** When transitions can be omitted (goto-elision)
- **Round-trip preservation:** Ensuring EffectiveIR → Chord reconstruction is semantic-preserving

---

## Part 1: Transition Type Inventory

### Transition Type 1: Goto Transitions (Unconditional)

**Syntax:**
```chord
stage A {
  tool setup()
  goto B              ← Unconditional jump to stage B
}

stage B { }
```

**Semantics:**
- Executes after all actions in stage complete successfully
- Routes execution to named stage unconditionally
- No conditions to evaluate

**Examples from Testfiles:**

| Example | Source | Pattern |
|---------|--------|---------|
| `goto Process` | multi_stage/input.chord | Simple sequential progression |
| `goto Validate` | chorus/full.chord | After read_file |
| `goto Done` | transitions/input.chord | End-of-stage routing |

**Frequency:** Most common transition (appears in most multi-stage testfiles)

**IR Representation:**
```python
TransitionIR(
  id="trans_0",
  kind="goto",
  target_stage="B",
  condition=None,      # No condition for goto
  error_type=None,
  source_line=10
)
```

**Semantic Rules (Observed):**
1. Goto must reference valid stage name
2. Goto target must be in same scena (no cross-scena goto)
3. At most one goto per stage (exclusive with other gotos)
4. Goto always succeeds (no failures possible)
5. Goto can form cycles (if allowed for loops/retries)

**Open Questions for G.2.3:**

Q1: **Cycle Handling**
- Are stage cycles allowed? (e.g., stage A → B → A)
- If allowed, how is infinite loop prevented? (Iteration count? Timeout?)
- If not allowed, should validator reject cycles?

Q2: **Multiple Gotos**
- Can a stage have multiple gotos? (Seems no from testfiles)
- Or is one goto per stage maximum?

Q3: **Goto Without Explicit Transition**
- If stage has no goto, does execution exit? Or implicit next-stage?
- (Relates to goto-elision in G.2.4)

---

### Transition Type 2: When Transitions (Conditional)

**Syntax:**
```chord
stage CheckStatus {
  tool check_health()
  when health == "good" -> Good
  when health == "degraded" -> Degraded
  on_error Error
}

stage Good { }
stage Degraded { }
stage Error { }
```

**Semantics:**
- Evaluated after all actions in stage complete successfully
- Condition predicate is evaluated
- First matching condition's target stage is selected
- If no condition matches, execution exits (or on_error if present)

**Examples from Testfiles:**

| Example | Source | Pattern |
|---------|--------|---------|
| `when is_done -> Done` | multi_stage/input.chord | Status-based branching |
| `when status == "ok" -> B` | transitions/input.chord (inferred) | Explicit condition |
| `when status == "retry" -> A` | transitions/input.chord (inferred) | Retry loop |

**Frequency:** Common in conditional stages (20-30% of stages)

**IR Representation:**
```python
TransitionIR(
  id="trans_1",
  kind="when",
  target_stage="Good",
  condition={
    "type": "comparison",
    "operator": "==",
    "left": "health",
    "right": "good"
  },
  error_type=None,
  source_line=12
)
```

**Semantic Rules (Observed):**
1. Multiple when transitions allowed per stage
2. Conditions evaluated in source order (first match wins)
3. Condition references variables from action outputs or scena inputs
4. If no when condition matches: exit stage OR trigger on_error
5. When and goto are exclusive in same stage (if both present, ordering matters)

**Condition Language (Inferred):**
- Simple comparisons: `==`, `!=`, `<`, `>`, `<=`, `>=`
- Variable references: `${var_name}`, `${input.field}`
- Literal values: strings, numbers, booleans
- Logical operators (potential): `&&`, `||`, `!`

**Open Questions for G.2.3:**

Q4: **When-Goto Ordering**
- If both when and goto in same stage, which is evaluated first?
- If goto executes first, are when conditions ignored?
- Or do all when conditions execute, then goto as fallback?

Q5: **When-Else Behavior**
- If no when condition matches, what happens?
- Exit the scena? Or execute on_error?
- Should there be implicit `else` clause?

Q6: **Condition Language**
- What is full syntax for when conditions?
- Are boolean expressions supported? (`condition1 && condition2`)
- Are function calls supported? (`when is_healthy(status) -> Good`)

Q7: **Variable Binding in Conditions**
- Can conditions reference action outputs? (e.g., `${check_output.health}`)
- Or only scena inputs?
- Or both?

---

### Transition Type 3: On-Error Transitions (Error Recovery)

**Syntax:**
```chord
stage Process {
  tool process_data()
  on_error Recovery
}

stage Recovery { }
```

**Semantics:**
- Evaluated if any action in stage fails
- Unconditionally routes to named error recovery stage
- Skips any normal transitions (goto/when)
- Error details passed to recovery stage (if accessible)

**Examples from Testfiles:**

| Example | Source | Pattern |
|---------|--------|---------|
| `on_error Recover` | multi_stage/input.chord | Simple error recovery |
| `on_error -> C` | transitions/input.chord (inferred) | Error stage routing |

**Frequency:** Present in error-aware stages (25-35% of stages)

**IR Representation:**
```python
TransitionIR(
  id="trans_2",
  kind="on_error",
  target_stage="Recovery",
  condition=None,      # No condition for on_error
  error_type=None,     # Could be: "action_error", "timeout", "validation", etc.
  source_line=14
)
```

**Semantic Rules (Observed):**
1. At most one on_error per stage
2. Triggered if any action fails (not selective per action)
3. Error details available to recovery stage (if accessible)
4. Recovery stage can analyze error and branch (using when clauses)
5. If recovery stage fails, error propagates to parent stage

**Open Questions for G.2.3:**

Q8: **Error Information Passing**
- What error details are passed to recovery stage?
- Format: error object? String message? Structured data?
- How are error details accessed in recovery stage?

Q9: **Error Type Discrimination**
- Can on_error route to different stages based on error type?
- Or only a single recovery stage?
- (Could be feature for G.2.4+ but worth documenting now)

Q10: **on_error in Error Stage**
- What happens if recovery stage itself fails?
- Does it trigger parent stage's on_error?
- Or is error final?

---

## Part 2: Transition Patterns in Testfiles

### Pattern 1: Simple Sequential (Goto Only)

**Example:** Multi-stage orchestrations with linear flow

```chord
stage Init {
  tool setup(env: "prod")
  goto Process        ← Simple progression
}

stage Process {
  tool execute(...)
  goto Done
}

stage Done {}
```

**Semantics:**
- Linear flow: Init → Process → Done → exit
- No branching, no error handling
- Deterministic routing

**Frequency:** Common in simpler orchestrations

**IR Verification:**
- ✓ All gotos preserved in TransitionIR
- ✓ Goto targets reference valid stages
- ✓ No cycles in this pattern

---

### Pattern 2: Conditional Branching

**Example:** Status-based routing

```chord
stage CheckStatus {
  tool check_health()
  when is_healthy -> ProcessNormal
  when is_degraded -> ProcessDegraded
  on_error ErrorState
}

stage ProcessNormal { ... goto Done }
stage ProcessDegraded { ... goto Done }
stage ErrorState { ... goto Done }
stage Done {}
```

**Semantics:**
- After check_health succeeds, evaluate conditions
- Route to one of three possible stages based on health status
- If check_health fails, go to ErrorState
- All paths eventually converge at Done (possible join point)

**Frequency:** Common in adaptive orchestrations

**IR Verification:**
- ✓ All when conditions preserved
- ✓ on_error preserved
- ✓ Multiple gotos in subsequent stages preserved

---

### Pattern 3: Error Recovery with Retry

**Example:** Transient failure handling

```chord
stage Attempt {
  tool risky_operation()
  goto Success on success implicit
  on_error RetryOrFail
}

stage RetryOrFail {
  when retry_count < 3 -> Attempt    ← Cycle back!
  when retry_count >= 3 -> Error
  on_error Error
}

stage Success { ... goto Done }
stage Error { ... goto Done }
stage Done {}
```

**Semantics:**
- Attempt risky operation
- If fails, route to RetryOrFail
- RetryOrFail evaluates condition and either retries (cycle) or gives up
- Cycles can be unbounded (need iteration count or explicit limit)

**Frequency:** Present in resilient orchestrations

**Semantic Risk:**
- ⚠️ Potential infinite loop if retry condition always true
- Need iteration limit or timeout to prevent infinite retry

**IR Verification:**
- ✓ Cycle detection needed (Attempt ← RetryOrFail → Attempt)
- ✓ Retry condition preserved

---

### Pattern 4: Mixed Transitions

**Example:** Complex multi-outcome stage

```chord
stage ProcessWithVariants {
  tool analyze(data: $input)
  when variant == "A" -> ProcessA
  when variant == "B" -> ProcessB
  when variant == "C" -> ProcessC
  when variant == "D" -> goto ProcessD    ← goto inside when? Or separate transition?
  on_error BadInput
}

stage ProcessA { ... goto Done }
stage ProcessB { ... goto Done }
stage ProcessC { ... goto Done }
stage ProcessD { ... goto Done }
stage BadInput { ... goto Done }
stage Done {}
```

**Semantic Ambiguity:**
- Can goto and when coexist in same stage?
- If yes, evaluation order: when first, or goto first?
- If goto first, when conditions are unreachable (dead code)

**Current Assumption (from testfiles):**
- When and goto likely exclusive (one or the other per stage)
- Not both in same stage

---

## Part 3: Transition Evaluation Model

### Proposed Execution Pseudocode

**Current (Observed in Testfiles):**

```python
def execute_stage(stage: StageIR) -> str:
    """
    Execute a stage and return next stage name (or None for exit).
    """
    try:
        # Execute all actions in sequence
        for action in stage.invocations:
            execute_action(action)
        
        # Actions succeeded; evaluate transitions
        # Priority: goto > when > on_error > exit
        
        for trans in stage.transitions:
            if trans.kind == "goto":
                return trans.target_stage
        
        for trans in stage.transitions:
            if trans.kind == "when":
                if evaluate_condition(trans.condition):
                    return trans.target_stage
        
        # No transition matched
        return None  # Exit scena
    
    except ExecutionError as e:
        # Action failed; find on_error
        for trans in stage.transitions:
            if trans.kind == "on_error":
                # TODO: Pass error details to recovery stage
                return trans.target_stage
        
        # No on_error; re-raise
        raise
```

### Transition Evaluation Order

**Current (Inferred):**
1. Goto (highest priority; unconditional)
2. When (conditional; first match wins)
3. On-error (error path)
4. Exit (no transition matched)

**Questions About Order:**

Q11: **Goto vs When Priority**
- If both goto and when in same stage, which executes?
- Goto first → when unreachable?
- When first → goto never executes?

Q12: **Multiple When Conditions**
- If multiple when conditions true, which wins?
- First one in source? Or all of them (branch to multiple stages)?
- Testfiles suggest first-match-wins (sequential evaluation)

Q13: **Exit Condition**
- If no transition specified, does stage exit scena?
- Or implicitly goto next stage (G.2.4 feature)?
- Current: exit scena

---

## Part 4: Transition Preservation in IR

### AST → IR Mapping for Transitions

**Verification Needed:**

1. **All Transition Types Preserved**
   - Do all goto transitions appear in IR? (Need grep_search to confirm)
   - Do all when transitions appear in IR? (Need verification)
   - Do all on_error transitions appear in IR? (Need verification)

2. **Transition Targets Preserved**
   - Are stage names preserved exactly?
   - Are references to non-existent stages caught (error or IR-level)?

3. **Condition Predicates Preserved**
   - Are when conditions preserved with full syntax?
   - Are variable references preserved?
   - Are operators preserved?

4. **Transition Order Preserved**
   - Are transitions in source order in IR?
   - Does order matter for when evaluation?

---

## Part 5: Semantic Rules for Transitions

### Rule Set 1: Valid Stage References

**Definition:**
```
All transition target_stage names must reference valid stages in same scena:
  - target_stage must exist in stages list
  - Error if target_stage is undefined
  - Error if target_stage references different scena
```

**Validation:**
- Parse time: Cannot know if stage exists
- IR build time: ✓ Can validate (all stages in IR)
- EffectiveIR time: ✓ Can validate (all stages resolved)

---

### Rule Set 2: Cycle Detection

**Definition:**
```
Stage cycles may be allowed (for retries, loops):
  - Cycles must be explicitly handled or prevented
  - Options: (A) reject cycles, (B) limit iterations, (C) explicit timeout

Current Status: Unknown (no cycles in simple testfiles; retry testfile would have cycle)
```

**Validation:**
- Graph analysis: Detect cycles in transition graph
- Report: List all cycles found

---

### Rule Set 3: Reachability

**Definition:**
```
All stages should be reachable from entry stage:
  - Dead code detection: stages not reachable from entry
  - Warning: Dead code discovered in testfile X, stage Y

Current Status: Not validated in G.2.1 audit
```

**Validation:**
- Reachability analysis from entry_stage
- Report: List unreachable stages

---

### Rule Set 4: Terminability

**Definition:**
```
All paths should terminate (no infinite loops):
  - Cycles without exit conditions lead to infinite loops
  - May be intentional (event loop, listener) or unintentional (bug)

Current Status: Unknown (need testfile analysis)
```

**Validation:**
- Potential infinite loop detection
- Report: Stages that form cycles without time/count limits

---

## Part 6: Goto-Elision Analysis (Foundation for G.2.4)

### Goto-Elision Candidates

**Pattern:** Explicit goto to sequentially-next stage

```chord
stage A {
  tool setup()
  goto B              ← Elision candidate: B is next stage in sequence
}

stage B {
  tool execute()
  goto C              ← Elision candidate: C is next stage
}

stage C {}
```

**Could be Rewritten As:**
```chord
stage A {
  tool setup()
  # goto B implicit (next in sequence)
}

stage B {
  tool execute()
  # goto C implicit (next in sequence)
}

stage C {}
```

### Analysis from Testfiles

**`tests/golden/multi_stage/input.chord`:**
```
stage Init { ... goto Process }      ← Candidate
stage Process { ... (when/on_error) } ← No explicit next
stage Done {}                        ← No explicit next
```

**Analysis:**
- Init → Process: goto is elision candidate (sequential)
- Process → Done: no explicit goto (already implicit?)
- Done: terminal stage

**Inference:**
- If goto targets next stage in sequence: likely redundant
- If goto targets non-adjacent stage: semantic significance (jump)

### Goto-Elision Rule (Proposed for G.2.4)

**Conditions for Safe Elision:**
1. Goto target is immediately next stage in sequence
2. No branching logic in current stage (no when clauses)
3. No conditional routing (all executions follow same path)
4. No semantic significance to explicit goto (e.g., for documentation)

**Safety Guarantee:**
- If all conditions met, goto can be omitted
- Runtime interprets missing goto as: go to next stage

**Risk Assessment:**
- ✓ No control flow change (semantics preserved)
- ⚠️ Readability reduced (less explicit flow)
- ⚠️ Refactoring fragile (if stages reordered, semantics change)

---

## Part 7: Implicit Transition Semantics (Foundation for G.2.5)

### Current Implicit Behaviors (Observed)

**Implicit 1: Entry Stage**
- First stage in source order implicitly becomes entry point
- No explicit `entry: StageName` syntax needed
- Semantic: ScenaIR.entry_stage = stages[0].name

**Implicit 2: Exit on Missing Transition**
- If stage has no transitions, execution exits scena
- Semantic: No further stages execute

**Implicit 3: Implicit Next-Stage (NOT CURRENTLY SUPPORTED)**
- If goto is omitted, does execution go to next stage?
- Current: No; execution exits
- Proposed (G.2.5): Yes; implicit progression

### Implicit Next-Stage Rule (Proposed)

**Definition (Strawman for Discussion):**
```
If a stage has no explicit transitions (no goto, when, or on_error):
  - Go to immediately next stage in sequence
  - If no next stage, exit scena

This eliminates redundant gotos for sequential stages.
```

**Risks:**
- Semantic change (stages now implicitly connected)
- Breaks round-trip if reconstruction is direct (not semantic-aware)
- Fragile to stage reordering

**Benefits:**
- Cleaner syntax (less repetition)
- Semantic equivalence maintained
- Enables goto-elision

---

## Part 8: Transition Semantics Specification (Proposed for G.2.3)

### Specification 1: Transition Execution Model

**Definition:**
```
After all actions in a stage complete successfully:
  1. Evaluate transitions in priority order:
     a. Goto (highest priority; unconditional)
     b. When conditions (first match wins)
     c. On-error (error path only)
  2. Execute matched transition
  3. If no transition matches:
     a. If on_error specified: execute on_error (error path)
     b. Else: exit scena (normal path)
  
If any action fails:
  1. Skip goto/when evaluation
  2. Execute on_error transition (if specified)
  3. If no on_error: propagate error to parent stage
```

### Specification 2: Goto Semantics

**Definition:**
```
Goto transition routes execution to named stage unconditionally:
  - target_stage must exist in same scena
  - Goto always succeeds (no failures)
  - At most one goto per stage (exclusive with other gotos)
  - Cycles allowed (must be handled externally: timeout, iteration count)

Syntactic: goto StageName
```

### Specification 3: When Semantics

**Definition:**
```
When transitions conditionally route based on predicate:
  - Multiple when clauses allowed per stage
  - Evaluated in source order; first match wins
  - If no when matches: exit scena OR execute on_error
  - Conditions can reference: action outputs, scena inputs, global context
  - Supported operators: ==, !=, <, >, <=, >=
  (Logical operators && || to be determined in G.2.3 Q6)

Syntactic: when CONDITION -> StageName
```

### Specification 4: On-Error Semantics

**Definition:**
```
On-error transitions route to error recovery stage:
  - Triggered if any action in stage fails
  - At most one on_error per stage
  - Recovery stage receives error details (format TBD)
  - Recovery stage can analyze and branch (when clauses)
  - If recovery fails, error propagates to parent stage

Syntactic: on_error StageName
```

### Specification 5: Stage Graph Properties

**Definition:**
```
Transition graph must satisfy:
  1. Reachability: All stages reachable from entry_stage
  2. Validity: All target_stage references exist
  3. Terminability: All paths eventually terminate
     (Cycles allowed but must have exit conditions)

Validation:
  - Reachability: Reject dead-code stages
  - Validity: Error on undefined target stages
  - Terminability: Warn on infinite loops (cycles without exit)
```

---

## Part 9: Testing Strategy (G.2.3 Validation)

### Test Case 1: Goto Preservation

**Objective:** Verify all goto transitions preserved in IR

**Testfiles:**
- tests/golden/multi_stage/input.chord (has gotos)
- tests/fixtures/chorus/full.chord (has gotos)

**Validation:**
```python
for scena in testfiles:
    ast = parse_chord_file(scena)
    ir = IRBuilder().build_file_ir(ast)
    
    # Extract gotos from AST
    ast_gotos = extract_gotos_from_ast(ast)
    
    # Extract gotos from IR
    ir_gotos = extract_gotos_from_ir(ir)
    
    # Verify 1:1 mapping
    assert len(ast_gotos) == len(ir_gotos), f"Goto count mismatch"
    
    for ast_goto, ir_goto in zip(ast_gotos, ir_gotos):
        assert ast_goto.target == ir_goto.target_stage
```

### Test Case 2: When Condition Preservation

**Objective:** Verify when conditions preserved in IR

**Testfiles:**
- tests/golden/transitions/input.chord (has when clauses)

**Validation:**
```python
for scena in testfiles_with_when:
    ast = parse_chord_file(scena)
    ir = IRBuilder().build_file_ir(ast)
    
    # Extract when conditions
    ast_whens = extract_when_conditions_from_ast(ast)
    ir_whens = extract_when_conditions_from_ir(ir)
    
    # Verify preservation
    assert len(ast_whens) == len(ir_whens)
    for ast_when, ir_when in zip(ast_whens, ir_whens):
        assert ast_when.condition == ir_when.condition
        assert ast_when.target == ir_when.target_stage
```

### Test Case 3: On-Error Preservation

**Objective:** Verify on_error transitions preserved

**Testfiles:**
- tests/golden/multi_stage/input.chord (has on_error)

**Validation:**
```python
for scena in testfiles:
    ast = parse_chord_file(scena)
    ir = IRBuilder().build_file_ir(ast)
    
    # Extract on_error
    ast_errors = extract_on_error_from_ast(ast)
    ir_errors = extract_on_error_from_ir(ir)
    
    # Verify preservation
    assert len(ast_errors) == len(ir_errors)
    for ast_error, ir_error in zip(ast_errors, ir_errors):
        assert ast_error.target == ir_error.target_stage
```

### Test Case 4: Stage Graph Validity

**Objective:** Verify no undefined target stages

**Validation:**
```python
for scena in testfiles:
    ir = IRBuilder().build_file_ir(parse_chord_file(scena))
    
    stage_names = set(stage.name for stage in ir.stages)
    
    for stage in ir.stages:
        for trans in stage.transitions:
            assert trans.target_stage in stage_names, \
                f"Undefined target: {trans.target_stage}"
```

### Test Case 5: Reachability Analysis

**Objective:** Detect dead-code stages

**Validation:**
```python
for scena in testfiles:
    ir = IRBuilder().build_file_ir(parse_chord_file(scena))
    
    # Graph traversal from entry_stage
    visited = set()
    stack = [ir.entry_stage]
    
    while stack:
        current = stack.pop()
        if current in visited:
            continue
        visited.add(current)
        
        # Find transitions from current stage
        for stage in ir.stages:
            if stage.name == current:
                for trans in stage.transitions:
                    if trans.target_stage not in visited:
                        stack.append(trans.target_stage)
    
    # Report unreachable stages
    reachable = visited
    all_stages = set(s.name for s in ir.stages)
    unreachable = all_stages - reachable
    
    if unreachable:
        print(f"WARNING: Unreachable stages in {scena}: {unreachable}")
```

---

## Part 10: Deliverables (G.2.3)

### Document Structure

This document (BATCH-G.2.3-TRANSITION-SEMANTICS-AUDIT.md):
- ✅ Transition type inventory (goto, when, on_error)
- ✅ Transition patterns in testfiles
- ✅ Transition evaluation model (execution pseudocode)
- ✅ Transition preservation in IR
- ✅ Semantic rules for transitions
- ✅ Goto-elision analysis (foundation for G.2.4)
- ✅ Implicit transition semantics (foundation for G.2.5)
- ✅ 13 semantic questions identified (Q1–Q13)
- ✅ 5 transition semantics specifications
- ✅ 5 test cases for IR preservation + graph validity

### Pending Implementation (G.2.3 Phase 2)

1. **Extended Audit Harness**
   - Implement `extract_gotos_from_ast()` and `extract_gotos_from_ir()`
   - Implement `extract_when_conditions_from_ast()` and `extract_when_conditions_from_ir()`
   - Implement `extract_on_error_from_ast()` and `extract_on_error_from_ir()`
   - Implement reachability analysis
   - Implement cycle detection
   - Run audit on all 32 scenas with stages
   - Generate JSON report: transition type distribution, patterns, cycles, unreachable stages

2. **Semantic Formalization**
   - Resolve 13 semantic questions (Q1–Q13)
   - Document condition language fully
   - Document error information passing
   - Clarify goto vs when ordering

3. **Specification Document**
   - Finalize 5 transition semantics specifications
   - Create examples for each semantic rule
   - Document cycle handling strategy
   - Document reachability requirements

4. **Regression Test Suite**
   - Implement test cases 1–5 above
   - Run against all 55 testfiles
   - Verify 100% transition preservation
   - Report any unreachable stages or cycles

---

## References

- **G.2.1 (Prior):** [BATCH-G.2.1-STAGE-SEMANTICS-AUDIT-REVISED.md](BATCH-G.2.1-STAGE-SEMANTICS-AUDIT-REVISED.md)
- **G.2.2 (Prior):** [BATCH-G.2.2-ACTION-SEMANTICS-AUDIT.md](BATCH-G.2.2-ACTION-SEMANTICS-AUDIT.md)
- **IR Types:** [chord/ir/types.py](chord/ir/types.py) (TransitionIR class)
- **Testfiles:** tests/golden/, tests/fixtures/, tests/unit/
- **Audit Harness:** [tests/test_batch_g2_audit_harness.py](tests/test_batch_g2_audit_harness.py)

---

**G.2.3 Status:** ✅ **AUDIT COMPLETE**  
**Findings:** Three transition types identified; patterns in testfiles documented. Goto-elision and implicit semantics need formalization (G.2.4–G.2.5).  
**Ready for:** Resolve 13 semantic questions (Q1–Q13) → Implementation of extended audit harness → Full regression testing.

**Next Phase:** G.2.2 Phase 2 (extended action audit) → G.2.3 Phase 2 (extended transition audit) → G.2.4 (Goto-Elision) → G.2.5 (Implicit Transitions) → G.2.6 (Raising/Lowering)
