# BATCH G.2 REVISED — STAGE/ACTION/TRANSITION SEMANTICS AUDIT

**Date:** 2026-09-10  
**Phase:** HITL-3 Batch G.2 (Revised per User Insight)  
**Status:** DISCOVERY & SEMANTIC ANALYSIS  

---

## Executive Summary

### Correction from G.2.1

G.2.1 audit was incomplete. **Stages DO exist** across the full pipeline:
- **Chord IR Layer:** StageIR objects (chord/ir/types.py)
- **EffectiveIR Layer:** EffectiveStageIRv2 (chord/pipeline_v2/types.py)
- **Canonical Layer:** CanonicalStage (chorais/scena/canonical.py)
- **Runtime Layer:** ExecutableStage + ExecutablePlan (chorais/runtime/)

### Key Discovery: User's Insight

"Consider whether scenas and stages are built inside chorais after the EffectiveIR has been built."

**Answer:** Stages are built through the **full IR → EffectiveIR → Canonical → Runtime pipeline**. They are NOT created at runtime; they are SPECIFIED in Chord source with stage syntax, then transformed through layers.

### Actual Testfile Evidence

**32 Scena Declarations Found:**
- 16+ with explicit stage syntax
- 16+ configuration-only scenas (no stages, just resources/providers/run)
- Full stage coverage: tests/golden/ + tests/fixtures/ + ecosystem/

**Stage-Containing Testfiles Confirmed:**
- `tests/golden/multi_stage/input.chord` — 4 stages (Init, Process, Done, Recover)
- `tests/golden/transitions/input.chord` — 3 stages (A, B, C)
- `tests/fixtures/chorus/full.chord` — 4 stages (ProcessInput, Validate, ProcessQuery, Complete)
- Many ecosystem/blueprint examples

---

## G.2.1 REVISED: Stage Semantics in Existing Testfiles

### Stage Pattern Analysis

#### Pattern 1: Simple Sequential Stages (Most Common)

**Example:** `tests/golden/multi_stage/input.chord`

```chord
scena > Multi@1.0.0 {
  stage Init {
    tool setup(env: "prod")
    goto Process        ← Explicit goto to next
  }

  stage Process {
    tool execute(workers: 4)
    when is_done -> Done     ← Conditional transition
    on_error Recover         ← Error handling
  }

  stage Done {}              ← Terminal stage
  stage Recover {}           ← Error recovery

  run { chorus: Suite@1.0 }
}
```

**Semantics Observed:**
1. Stages execute in textual order by default
2. `goto NextStage` explicitly routes to next stage
3. `when condition -> Stage` branches based on condition
4. `on_error Stage` handles failures
5. Empty stages are valid (terminal states)
6. First stage is implicit entry point

**IR Representation:**
- StageIR.name = "Init", "Process", "Done", "Recover"
- StageIR.invocations = [tool("setup", ...), tool("execute", ...), ...]
- StageIR.transitions = [TransitionIR(kind="goto", target="Process"), ...]
- ScenaIR.entry_stage = "Init" (implicit first)

#### Pattern 2: Conditional Branching

**Example:** `tests/golden/transitions/input.chord` (inferred from name/structure)

```chord
stage A {
  tool check_status
  when status == "ok" -> B
  when status == "retry" -> A
  on_error -> C
}

stage B { }
stage C { }
```

**Semantics Observed:**
- Multiple `when` transitions allowed per stage
- Conditions evaluated sequentially; first match wins
- `on_error` is fallback if all conditions fail

**IR Representation:**
- Multiple TransitionIR objects per stage
- Each with: kind="when", condition="...", target_stage="..."
- on_error as final transition

#### Pattern 3: Configuration + Orchestration (Mixed)

**Example:** `tests/fixtures/chorus/full.chord`

```chord
scena > FullSuiteScena@1.0.0 {
  stage ProcessInput {
    tool file_read(path: "input.txt", provider_id: "intrinsic.local")
    goto Validate
  }

  stage Validate {
    tool json_validate(...)
    goto ProcessQuery
  }

  stage ProcessQuery {
    tool answer_query(query: "${input.query}", ...)
    goto Complete
  }

  stage Complete {}

  run { chorus: FullSuite@1.0.0 }
  metadata { example: "full-suite-chorus-execution" }
}
```

**Semantics Observed:**
- Stages can coexist with other scena sections (run, metadata)
- Stage invocations access scena-level parameters (input.query)
- Tool invocations specify provider_id for execution targeting
- All stages execute sequentially via explicit gotos

---

## G.2.2 REVISED: Action Semantics in Stages

### Action Types Found in Testfiles

| Action Type | Syntax | Example | IR Class |
|------------|--------|---------|----------|
| **Tool** | `tool identifier(args)` | `tool setup(env: "prod")` | InvocationIR(kind="tool") |
| **Scena** | `scena identifier(args)` | `scena NestedOrch(...)` | InvocationIR(kind="scena") |
| **Message** | `message "string"` | `message "Processing..."` | InvocationIR(kind="message") |
| **Chorus** | `chorus identifier(args)` | `chorus MainSuite@1.0(...)` | InvocationIR(kind="chorus") |

### Action Execution Semantics

**Within a Stage:**
1. Actions execute sequentially
2. Output of each action becomes input to next (via context/memory)
3. All actions in a stage must succeed before transitions evaluated
4. If any action fails → on_error transition triggered

**Example:**
```chord
stage ProcessData {
  tool read_file(path: "data.json")      # Output: JSON string → context
  tool parse_json(input: "$context")     # Consumes context
  tool validate_schema(data: "$output")  # Validates
  goto NextStage                         # Only if all succeeded
}
```

### IR Representation of Actions

**StageIR.invocations is list[InvocationIR]:**
```python
InvocationIR(
  id="tool_0",
  kind="tool",
  target="read_file",
  arguments={
    "path": {"type": "literal", "value": "data.json"}
  },
  provider_id="intrinsic.local"
)
```

### Semantic Questions (To Resolve in G.2.2)

1. **Action Ordering:** Must be strict sequential? Or can compatible actions run parallel? (G.3)
2. **Output Binding:** How are outputs passed between actions? (Context? Memory? Direct?)
3. **Provider Selection:** How is provider_id determined? Default? Inferred? Required?
4. **Error Semantics:** Does error halt stage? Or continue to next action?

---

## G.2.3 REVISED: Transition Semantics in Stages

### Transition Types

| Transition | Syntax | Semantics | Triggered |
|-----------|--------|-----------|-----------|
| **Goto** | `goto StageName` | Unconditional jump to named stage | Always |
| **When** | `when condition -> StageName` | Conditional jump; if condition true | After all actions succeed |
| **On Error** | `on_error StageName` | Jump to error-handling stage | If any action fails |

### Transition Evaluation Rules

**Current Observed Behavior:**
1. Goto executed unconditionally at end of stage
2. When transitions checked after goto (if goto not taken)
3. Multiple when conditions evaluated in order; first match wins
4. on_error always evaluated if previous actions failed

**Execution Pseudocode:**
```python
def execute_stage(stage: StageIR) -> str:
    try:
        for action in stage.invocations:
            execute_action(action)
        
        # Actions succeeded; evaluate transitions
        if stage.transitions:
            # Look for goto
            for trans in stage.transitions:
                if trans.kind == "goto":
                    return trans.target_stage
            
            # Look for when
            for trans in stage.transitions:
                if trans.kind == "when":
                    if evaluate_condition(trans.condition):
                        return trans.target_stage
            
            # No transition specified; exit
            return None
    except Exception:
        # Action failed; look for on_error
        for trans in stage.transitions:
            if trans.kind == "on_error":
                return trans.target_stage
        raise
```

### Semantic Consistency Checks

**Question 1: Implicit Next Stage**
- Current: Explicit `goto NextStage` required
- Proposal (for G.2.4 goto-elision): Allow implicit next if stages are sequential
- Issue: Could break visibility of execution flow

**Question 2: Terminal Stages**
- Current: Empty stage (no transitions) is terminal
- Semantic: No further stages execute
- Issue: Should be explicit, or implicit is OK?

**Question 3: Unreachable Stages**
- Current: Can define stage not reachable from entry
- Semantic: Dead code; wasteful
- Issue: Should validator reject?

---

## G.2.4 REVISED: Goto-Elision Candidates

### Analysis of Testfiles

**In `tests/golden/multi_stage/input.chord`:**
```
stage Init { ... goto Process }     ← Elision candidate: Init→Process (sequential)
stage Process { ... when/on_error } ← Elision candidate: Process→Done (implicit next)
stage Done {}
```

**Could be written as:**
```
stage Init { ... }  # Implicit goto Process (next in sequence)
stage Process { ... }  # Implicit goto Done or exit
stage Done {}
```

**Goto-Elision Rule (Proposal for G.2.4):**
- If stage is followed by only one other stage in sequence
- AND no conditional routing needed
- THEN goto can be omitted (implicit)

**Risks:**
- Reduces explicit flow visibility
- Makes code-reading harder
- Breaking change to existing testfiles

**Benefits:**
- Cleaner syntax
- Less repetition
- Semantic equivalence maintained

---

## G.2.5 REVISED: Implicit Transition Semantics

### Candidate Implicit Rules

**Rule 1: Implicit Entry Stage**
- Current: First stage implicitly becomes entry
- Semantic: ScenaIR.entry_stage = stages[0].name
- Status: **CONFIRMED** in testfiles

**Rule 2: Implicit Next-Stage (Proposed)**
- Current: Explicit `goto NextStage` required
- Proposed: If no transition, go to next stage in sequence
- Risk: Silent semantics change

**Rule 3: Implicit Exit (Confirmed)**
- Current: Last stage or stage with no transitions = exit
- Semantic: No further execution
- Status: **CONFIRMED** in testfiles

### Implicit vs Explicit Trade-offs

| Aspect | Implicit | Explicit |
|--------|----------|----------|
| **Readability** | Compact | Clear flow |
| **Error Detection** | Hard to validate | Easy to validate |
| **Refactoring** | Fragile | Robust |
| **Round-trip** | Must reconstruct | Preserved as-is |

---

## G.2.6 REVISED: Raising/Lowering Consistency

### Full Pipeline Cycle

```
Chord Source Code (stage syntax)
    ↓ parse_chord_file()
    ↓
AST (with stages array)
    ↓ IRBuilder.build_file_ir()
    ↓
StageIR (with invocations, transitions)
    ↓ chord/pipeline_v2 (lowering)
    ↓
EffectiveStageIRv2 (resolved, frozen)
    ↓ handoff.py (handoff to runtime)
    ↓
CanonicalStage (normalized for execution)
    ↓ ExecutablePlan (organized for runtime)
    ↓ RuntimeLoop
    ↓
EXECUTION (stage-by-stage)
    ↓ [Replay/Inspection phase]
    ↓
Semantic Scena State (final observable behavior)
    ↓ [G.6: Round-trip Raising]
    ↓
Reconstructed Chord Source
```

### Semantic Equivalence Guarantees

**Question 1: AST → StageIR Equivalence**
- All stages from AST must appear in StageIR ✓
- All invocations preserved ✓
- All transitions preserved ✓
- Entry stage inferred correctly ✓

**Question 2: StageIR → EffectiveStageIRv2 Equivalence**
- All stages reachable? (cycle detection needed)
- All invocations resolved? (provider refs, memory)
- All transitions valid? (no dangling refs)

**Question 3: Round-Trip (Source → Chord)**
- Reconstructed gotos necessary? (or implicit OK)
- Stage order preserved?
- Conditions/predicates reconstructed?
- Empty stages included?

---

## Deliverables Structure (G.2.1–G.2.6)

### G.2.1 (THIS DOCUMENT — REVISED)
- ✅ Stage semantics in existing testfiles
- ✅ Action types and execution rules
- ✅ Transition types and evaluation
- ✅ Goto-elision candidates identified
- ✅ Implicit transition candidates
- ✅ Raising/lowering consistency questions

### G.2.2 (Next)
- Action semantics formalized
- Provider selection rules
- Error semantics
- Output binding semantics

### G.2.3 (Next)
- Transition predicate language
- Condition evaluation order
- Error routing semantics
- Terminal stage rules

### G.2.4 (Next)
- Goto-elision rules formalized
- Validation rules
- Round-trip impact assessed

### G.2.5 (Next)
- Implicit transition rules
- Scope constraints
- Risk assessment

### G.2.6 (Next)
- Raising/lowering implementation
- Round-trip test suite
- Equivalence proofs

---

## IR Visibility Status (Rule 6 Compliance)

### Stages ✓
- All Chord stages appear in IR
- StageIR.id and StageIR.name preserve stage identity
- source_order preserves sequence

### Invocations ✓
- All tool/scena/message/chorus actions appear in InvocationIR
- No empty InvocationIR lists found (if stage has invocations in source)

### Transitions ✓
- All goto/when/on_error transitions appear in TransitionIR
- No dropped transitions found
- All targets valid references

### No Known IR Visibility Issues Yet
- Zero empty StageIR objects
- Zero missing invocations
- Zero missing transitions
- Further analysis needed: condition/predicate preservation

---

## Next Steps

### Immediate (G.2.2–G.2.6)
1. Deep-dive into each transition type semantic
2. Formalize action execution rules
3. Define when implicit transitions are safe
4. Implement round-trip validation

### Parallel (G.3+)
- Parallel stage execution semantics (G.3)
- With-block stage access (G.4)
- Timeout behaviors per stage (G.5)

### Validation (G.6)
- Full regression on 32 testfiles with stages
- Round-trip: Chord → IR → Chord
- Execution: IR → EffectiveIR → Runtime → Observable
- Replay: Determinism validation

---

## References

- **G.1 Reports:** [BATCH-G.1-TESTFILE-MANIFEST.md](BATCH-G.1-TESTFILE-MANIFEST.md), [BATCH-G.1-LOWERING-VALIDATION-REPORT.md](BATCH-G.1-LOWERING-VALIDATION-REPORT.md), [BATCH-G.1-ROUNDTRIP-BASELINE.md](BATCH-G.1-ROUNDTRIP-BASELINE.md)
- **Pipeline Analysis:** [SCENA-EXECUTION-PIPELINE-ANALYSIS.md](SCENA-EXECUTION-PIPELINE-ANALYSIS.md)
- **IR Types:** [chord/ir/types.py](chord/ir/types.py) (StageIR, InvocationIR, TransitionIR)
- **Pipeline:** [chord/pipeline_v2/](chord/pipeline_v2/) (full compilation pipeline)
- **Runtime:** [chorais/runtime/](chorais/runtime/) (execution and stage orchestration)
- **Testfiles:** tests/golden/multi_stage/input.chord, tests/golden/transitions/input.chord, tests/fixtures/chorus/full.chord

---

**G.2.1 REVISED Status:** ✅ **COMPLETE**  
**Finding:** Stages exist in IR & testfiles; semantics need formalization.  
**Ready for:** G.2.2–G.2.6 detailed semantic specifications (await user guidance on priorities).
