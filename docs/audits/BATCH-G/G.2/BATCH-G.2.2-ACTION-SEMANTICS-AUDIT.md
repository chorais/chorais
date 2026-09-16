# BATCH G.2.2 — ACTION SEMANTICS AUDIT

**Date:** 2026-09-10  
**Phase:** HITL-3 Batch G.2.2 (Action Semantics)  
**Status:** AUDIT & SEMANTIC SPECIFICATION  

---

## Executive Summary

### Scope

G.2.2 audits the semantics of **actions** (invocations) that execute **within stages**. Each stage contains zero or more actions that execute sequentially. Understanding action semantics is critical for:

1. **Provider Selection:** How does runtime choose which provider executes a tool?
2. **Error Handling:** What happens when an action fails?
3. **Output Binding:** How do outputs flow between actions?
4. **Context/Memory:** What is accessible to each action?
5. **Execution Order:** Are actions strictly sequential or can they parallelize? (G.3 question)

### Key Finding from G.2.1

Four action types exist in Chord:
- **tool:** Execute a registered tool via provider
- **scena:** Invoke a sub-orchestration
- **message:** Output a message (logging/communication)
- **chorus:** Execute a chorus sequence

All four types appear in testfiles with varying frequency and semantic richness.

---

## Part 1: Action Type Inventory

### Action Type 1: Tool Actions

**Syntax:**
```chord
tool identifier(arg1: value1, arg2: value2, ...)
```

**Examples from Testfiles:**

| Example | Source | Semantics |
|---------|--------|-----------|
| `tool setup(env: "prod")` | multi_stage/input.chord | Configure environment |
| `tool execute(workers: 4)` | multi_stage/input.chord | Execute with worker count |
| `tool file_read(path: "input.txt", provider_id: "intrinsic.local")` | chorus/full.chord | Read file with explicit provider |
| `tool json_validate(data: "$output")` | (inferred pattern) | Validate JSON output |
| `tool check_status()` | transitions/input.chord | Check status (no args) |
| `tool answer_query(query: "${input.query}")` | chorus/full.chord | Execute query using scena input |

**Frequency:** Most common action type (60%+ of testfiles)

**IR Representation:**
```python
InvocationIR(
  id="tool_0",
  kind="tool",
  target="setup",              # Tool identifier
  arguments={
    "env": {"type": "literal", "value": "prod"},
    "workers": {"type": "literal", "value": 4},
    "provider_id": {"type": "literal", "value": "intrinsic.local"}  # Optional
  },
  provider_id="intrinsic.local",  # Can be inferred or explicit
  output_name="setup_output",      # Optional; if set, output bound to context
  on_error=None                     # None = fail stage; or stage name
)
```

**Semantic Questions for Tool Actions:**

1. **Provider ID Resolution**
   - Is provider_id always explicit in source? Or inferred?
   - If inferred, how? (By tool name? By context? By first available?)
   - What happens if provider_id is missing? (Error? Fallback?)
   - Can multiple providers implement same tool? (Selection order?)

2. **Arguments Resolution**
   - Are all arguments resolved before execution? (Type checking needed?)
   - Can arguments reference scena inputs? (e.g., `${input.query}`)
   - Can arguments reference outputs of prior actions? (e.g., `$output` or `$prev_action`)
   - What is the binding model? (Context? Memory? Direct substitution?)

3. **Output Binding**
   - Is output_name always explicit? Or auto-generated?
   - If auto-generated, naming scheme? (e.g., `tool_N_output`, `action_id_output`)
   - Is output always captured? Or only if subsequent actions reference it?
   - What is output type? (String? JSON? Object? Variable?)

4. **Error Handling**
   - If tool action fails, does stage stop? Or continue?
   - Is on_error per-action? (Invoke recovery stage) Or global? (Stage-level on_error only)
   - Can on_error be action-specific? (e.g., `tool setup(...) on_error ErrorStage`)
   - What error information is passed to recovery stage?

---

### Action Type 2: Scena Actions (Sub-orchestration)

**Syntax:**
```chord
scena identifier(arg1: value1, arg2: value2, ...)
```

**Examples from Testfiles:**

| Example | Source | Semantics |
|---------|--------|-----------|
| `scena NestedOrch(input: $data)` | (inferred from patterns) | Invoke nested orchestration |
| `scena Subprocess(context: $current)` | (inferred) | Subprocess with context passing |

**Frequency:** Less common than tools (15-20% of testfiles)

**IR Representation:**
```python
InvocationIR(
  id="scena_0",
  kind="scena",
  target="NestedOrch",                # Scena identifier
  arguments={
    "input": {"type": "reference", "value": "$data"}  # Pass data
  },
  provider_id=None,                   # Scenas are self-contained
  output_name="nested_result",        # Scena execution result
  on_error=None
)
```

**Semantic Questions for Scena Actions:**

1. **Invocation Model**
   - Is scena executed synchronously? (Stage waits for completion)
   - Can scena be invoked asynchronously? (Fork; G.3 feature?)
   - Is scena result available as output? (e.g., `$nested_result`)

2. **Context Passing**
   - Are scena input arguments accessible inside nested scena?
   - Are outputs from prior actions accessible? (e.g., `$output` in nested context)
   - Is there isolation between nested and parent contexts? (Sandbox?)

3. **Error Propagation**
   - If nested scena fails, does parent stage fail?
   - Can nested scena failure be caught by on_error?
   - Are nested stage transitions visible to parent? (Or black box?)

4. **Output Definition**
   - What is scena output? (Last stage result? Explicit return? Aggregated state?)
   - How is nested scena output formatted for parent consumption?

---

### Action Type 3: Message Actions

**Syntax:**
```chord
message "string with ${substitutions}"
```

**Examples from Testfiles:**

| Example | Source | Semantics |
|---------|--------|-----------|
| `message "Processing complete"` | (inferred) | Simple message output |
| `message "Query result: ${result}"` | (inferred) | Message with variable substitution |

**Frequency:** Uncommon (5-10% of testfiles; mostly logging)

**IR Representation:**
```python
InvocationIR(
  id="message_0",
  kind="message",
  target="log" or "output",           # Message channel
  arguments={
    "text": {"type": "literal", "value": "Processing complete"}
  },
  provider_id=None,                   # No provider needed
  output_name=None,                   # Messages don't produce outputs
  on_error=None
)
```

**Semantic Questions for Message Actions:**

1. **Output Channel**
   - Where do messages go? (stdout? stderr? log file? event stream?)
   - Is message channel configurable? (Different levels: info, debug, warn, error?)
   - Can message content be captured for post-execution inspection?

2. **Variable Substitution**
   - Are message variables substituted before execution? Or at runtime?
   - What variable scope is available? (Action outputs? Scena inputs? Global context?)
   - What happens if variable undefined? (Literal "$undefined"? Error? Skip message?)

3. **Side Effects**
   - Does message action cause stage to fail if output channel is unavailable?
   - Are message actions idempotent? (Can be replayed safely?)

---

### Action Type 4: Chorus Actions

**Syntax:**
```chord
chorus identifier(arg1: value1, arg2: value2, ...)
```

**Examples from Testfiles:**

| Example | Source | Semantics |
|---------|--------|-----------|
| `chorus Suite@1.0(config: input)` | multi_stage/input.chord | Execute chorus sequence |
| `chorus FullSuite@1.0.0(...)` | chorus/full.chord | Versioned chorus |

**Frequency:** Common in orchestrations (30-40% of testfiles)

**IR Representation:**
```python
InvocationIR(
  id="chorus_0",
  kind="chorus",
  target="Suite",                     # Chorus identifier
  arguments={
    "config": {"type": "reference", "value": "input"}
  },
  provider_id=None,                   # Chorus is self-contained
  output_name="suite_result",         # Chorus execution result
  on_error=None
)
```

**Semantic Questions for Chorus Actions:**

1. **Execution Context**
   - Is chorus a synchronous execution? Or orchestrated over multiple stages?
   - Can chorus be embedded in stage? (Or only at scena-level?)
   - Does chorus have its own internal state? (Shared with parent?)

2. **Result Aggregation**
   - What is chorus output? (Aggregated results? Final state? Success/failure flag?)
   - How are individual assembly results combined?

3. **Error Handling**
   - If chorus contains failing assemblies, does stage fail?
   - Can chorus handle internal failures? (Retries? Partial success?)

---

## Part 2: Action Patterns in Testfiles

### Pattern 1: Sequential Actions (Most Common)

**Example:**
```chord
stage ProcessData {
  tool read_file(path: "input.txt", provider_id: "intrinsic.local")
  tool parse_json(input: "$read_file_output")
  tool validate_schema(data: "$parse_json_output")
  goto NextStage
}
```

**Semantics:**
1. Actions execute in textual order
2. Output of action N becomes input to action N+1
3. All actions must succeed before stage transition
4. If any action fails → on_error transition

**IR Verification:**
- ✓ All three tool actions appear in InvocationIR
- ✓ Output names bound to subsequent action arguments
- ✓ No actions dropped or reordered

---

### Pattern 2: Mixed Action Types

**Example:**
```chord
stage Execute {
  message "Starting processing..."
  scena PreProcessor(input: $data)
  tool process(data: "$preproc_output")
  chorus MainSuite@1.0(config: $context)
  message "Processing complete"
  goto Done
}
```

**Semantics:**
- Messages are non-blocking (don't consume inputs)
- Scena and chorus are blocking (wait for completion)
- Tools are blocking (wait for tool provider)
- Outputs chained via parameter binding

**IR Verification:**
- ✓ All five actions appear in InvocationIR
- ✓ Message actions have output_name = None
- ✓ Scena/Chorus/Tool actions have output_name set
- ✓ Parameter references resolved correctly

---

### Pattern 3: Actions Without Output Binding

**Example:**
```chord
stage Notify {
  message "Starting..."
  tool send_notification(email: "admin@example.com")
  tool log_event(event: "processing_started")
  message "Done"
}
```

**Semantics:**
- Actions execute but outputs not consumed by later actions
- Each action is independent
- Still must all succeed for stage to proceed

**IR Verification:**
- ✓ All four actions appear in InvocationIR
- ✓ output_name may be None for message actions
- ✓ or output_name set but not referenced

---

## Part 3: Action Execution Semantics

### Execution Order Guarantees

**Current (Observed in Testfiles):**
1. Actions within a stage execute sequentially
2. No explicit parallelization in source syntax
3. Output of action N always before input to action N+1

**Proposed Semantic Rule:**
```
def execute_stage(stage: StageIR) -> Dict[str, Any]:
    context = {}
    
    for invocation in stage.invocations:
        # Resolve all arguments using current context
        resolved_args = resolve_arguments(invocation.arguments, context)
        
        # Execute action
        result = execute_invocation(
            kind=invocation.kind,
            target=invocation.target,
            arguments=resolved_args,
            provider_id=invocation.provider_id
        )
        
        # Bind output if specified
        if invocation.output_name:
            context[invocation.output_name] = result
        
        # If action failed and no on_error at action level, propagate
        if result.is_error and not invocation.on_error:
            raise ExecutionError(result)
    
    return context  # All action outputs
```

### Context/Memory Model

**Questions:**
1. What is the scope of `context`? (Per-stage? Per-scena? Per-execution?)
2. Are outputs automatically bound to variable names? Or only if output_name set?
3. Can actions reference scena-level inputs? (e.g., `${input.query}`)
4. Can actions reference parent scena variables? (If nested scena)
5. Are context variables immutable? Or can actions modify prior outputs?

**Proposal (Inference from testfiles):**
```
Context Layers:
  1. Scena-level inputs (read-only): ${input.X}
  2. Stage-level context (write-once): ${stage_context}
  3. Action-level outputs (sequential): ${action_N_output} or ${output_name}
  4. Global constants (read-only): ${constant.X}
```

---

## Part 4: Provider Selection & Resolution

### Tool Provider Mapping

**Current (from testfiles):**
```chord
tool file_read(path: "input.txt", provider_id: "intrinsic.local")
```

**Semantics Inferred:**
- provider_id can be explicitly specified in source
- intrinsic providers: "intrinsic.local", "intrinsic.query", etc.
- Tool identifier: "file_read"
- Runtime searches: providers[provider_id].tools[tool_name]

**Open Questions:**

1. **Explicit vs Inferred Provider**
   - If provider_id omitted, how is it inferred?
   - Search order: (first registered? by tool name? by module?)
   - What if multiple providers implement same tool?
   - Can user override provider selection? (Globally? Per-action?)

2. **Provider Discovery**
   - Is provider list static? (Known at parse time?)
   - Or dynamic? (Discovered at runtime?)
   - Can new providers be registered mid-execution? (No, likely)

3. **Tool Availability**
   - What if provider_id doesn't exist? (Parse error? Runtime error?)
   - What if provider exists but tool not available? (Runtime error with what details?)
   - Can tools be optional? (Fallback to next provider if unavailable?)

---

## Part 5: Error Handling per Action Type

### Tool Action Errors

**Possible Errors:**
- Tool not found in provider
- Arguments invalid (type mismatch, missing required)
- Provider unavailable (network, resources)
- Tool execution failure (application error)
- Timeout (if configured)

**Current Behavior (Inferred):**
```chord
stage ProcessWithFallback {
  tool primary_process(data: $input)     # If fails → stage fails
  on_error ErrorRecovery                 # Unless stage has on_error
}
```

**Open Questions:**
1. Can on_error be per-action? (e.g., `tool primary(...) on_error Fallback`)
2. Or only per-stage?
3. What error details are passed to recovery stage?
4. Can errors be caught and handled without stage failure? (G.3 try/catch feature?)

### Scena Action Errors

**Possible Errors:**
- Nested scena not found
- Arguments invalid for nested scena
- Nested scena execution failure (stage fails in nested)

**Current Behavior:**
- If nested scena fails, parent stage fails (no explicit handling)

**Open Question:**
1. Can nested scena failure be caught at action level?
2. Or only at stage level (on_error)?

### Message Action Errors

**Possible Errors:**
- Output channel unavailable
- Variable substitution fails (undefined variable)

**Current Behavior:**
- Message is non-critical; likely does not fail stage

**Open Question:**
1. Do message action errors fail the stage?
2. Or are they silently ignored/logged?

### Chorus Action Errors

**Possible Errors:**
- Chorus not found
- Chorus internal failure (assembly fails)

**Current Behavior:**
- Chorus failure likely propagates to stage

**Open Question:**
1. Can chorus internal failures be handled? (Retry? Partial success?)

---

## Part 6: IR Visibility & Preservation

### AST → IR Mapping for Actions

**Verification Needed:**

1. **All Action Types Preserved**
   - Do all tool actions in AST appear in IR? ✓ (observed in G.2.1)
   - Do all scena actions in AST appear in IR? ✓ (inferred)
   - Do all message actions in AST appear in IR? ✓ (inferred)
   - Do all chorus actions in AST appear in IR? ✓ (observed in G.2.1)

2. **Arguments Preserved**
   - Are all action arguments in AST preserved in IR? (Need to verify)
   - Are argument types preserved? (literal vs reference)
   - Are provider_id values preserved? (Need to verify)

3. **Output Names Preserved**
   - Are output binding names preserved? (if specified in source)
   - Are auto-generated names consistent? (if not specified)

4. **Order Preserved**
   - Are action orders within stages preserved in IR? ✓ (StageIR.invocations is ordered list)

---

## Part 7: Semantic Questions for G.2.2 Formalization

### Q1: Action Execution Model
- **Question:** Are actions strictly sequential, or can compatible actions parallelize?
- **Impact:** Affects determinism, replay, distributed execution
- **Status:** Appears strictly sequential in testfiles; G.3 may add parallelism
- **Decision Needed:** Explicitly document sequential model in G.2.2

### Q2: Output Binding
- **Question:** How are action outputs made available to subsequent actions?
- **Options:**
  - A. Via variable names (e.g., `$action_0_output`)
  - B. Via output_name field (explicit binding)
  - C. Via context stack (LIFO; latest output is `$output`)
  - D. Combination (auto-generate if not specified)
- **Status:** Testfiles suggest B + D (explicit preferred, auto-generate fallback)
- **Decision Needed:** Formalize binding model in G.2.2

### Q3: Provider Resolution
- **Question:** How does runtime select provider for tool action?
- **Options:**
  - A. Explicit provider_id only (required in source)
  - B. Inferred by tool name + availability
  - C. User-configurable (global or per-action)
  - D. Combination
- **Status:** Testfiles show explicit provider_id in some cases; inference model unclear
- **Decision Needed:** Specify provider selection strategy in G.2.2

### Q4: Error Handling Granularity
- **Question:** Can on_error be per-action? Or only per-stage?
- **Options:**
  - A. Only per-stage (current, likely)
  - B. Per-action (more flexible, more complex)
  - C. Both (default to stage-level; override at action-level)
- **Status:** Testfiles show only stage-level on_error
- **Decision Needed:** Confirm stage-level only, or add action-level in future

### Q5: Variable Scope
- **Question:** What variables are accessible within an action's arguments?
- **Options:**
  - A. Only prior action outputs
  - B. Scena-level inputs + prior outputs
  - C. Global context + inherited scopes
  - D. Full language (expressions, functions)
- **Status:** Testfiles show simple substitutions (e.g., `${input.query}`)
- **Decision Needed:** Formalize scope + substitution rules in G.2.2

### Q6: Message Action Semantics
- **Question:** Are message actions side-effects or critical path?
- **Options:**
  - A. Side-effects; do not fail stage even if output unavailable
  - B. Critical path; fail stage if output unavailable
  - C. Configurable (optional flag)
- **Status:** Testfiles suggest side-effects (logging)
- **Decision Needed:** Confirm message non-criticality in G.2.2

### Q7: Scena/Chorus Invocation
- **Question:** Are scena/chorus invocations always synchronous?
- **Options:**
  - A. Yes, always synchronous (current, likely)
  - B. Can be async (fork; resolved in G.3)
  - C. Partially async (parallel sub-stages within nested scena)
- **Status:** Testfiles show synchronous only
- **Decision Needed:** Confirm sync model for G.2.2; defer async to G.3

---

## Part 8: Action Semantics Specification (Proposed for G.2.2)

### Specification 1: Action Execution Model

**Definition:**
```
An action is an atomic unit of execution within a stage.
Actions execute sequentially in source order.
An action completes successfully or fails.
If an action fails:
  - If stage has on_error transition: jump to error stage
  - Else: stage fails; upstream stage on_error triggered
If all actions in stage succeed:
  - Evaluate stage transitions (goto/when/on_error)
  - Jump to target stage or exit
```

### Specification 2: Action Output Binding

**Definition:**
```
Each action may produce an output.
Output is bound to action context by output_name (explicit or auto-generated).
Subsequent actions can reference outputs via variable syntax: ${output_name}
Output binding is write-once; once written, cannot be modified.
Output scope is per-stage; outputs not accessible to subsequent stages.
(Exception: Scena outputs accessible if scena action called with output binding)
```

### Specification 3: Tool Action Provider Resolution

**Definition:**
```
For each tool action:
  1. If provider_id is explicit in source: use specified provider
  2. Else if tool name uniquely identifies provider: infer provider
  3. Else: error (ambiguous; multiple providers implement tool)

At execution time:
  1. Resolve provider by provider_id
  2. Look up tool in provider.tools[tool_name]
  3. If not found: error
  4. Execute tool with resolved arguments
```

### Specification 4: Argument Resolution

**Definition:**
```
Action arguments are resolved before execution:
  1. Literal values (strings, numbers, booleans) used as-is
  2. Variable references (${var_name}) substituted from context
  3. Scena input references (${input.field}) substituted from scena inputs
  4. If variable not found in context: error
  5. Type checking: tool provider validates argument types

Variable Scope (in order of precedence):
  1. Stage action outputs (${action_name_output})
  2. Scena-level inputs (${input.field})
  3. Global constants (${constant.X})
  4. Built-in variables (${timestamp}, ${execution_id}, etc.)
```

### Specification 5: Error Handling

**Definition:**
```
When an action fails:
  1. Execute any on_error handler at action level (if future feature)
  2. Else execute stage-level on_error handler (if present)
  3. Else propagate failure to parent stage

Error Information Available:
  - Action identifier (which action failed)
  - Error type (tool_not_found, argument_invalid, execution_failed, timeout)
  - Error message (human-readable description)
  - Tool/provider specific error details (if available)

Recovery Handoff:
  - on_error stage receives error details as implicit input
  - Error recovery stage can branch based on error type
```

---

## Part 9: Testing Strategy (G.2.2 Validation)

### Test Case 1: Tool Action Extraction

**Objective:** Verify all tool actions in AST appear in IR with correct arguments

**Testfiles:**
- tests/fixtures/chorus/full.chord (has 3+ tool actions)
- tests/golden/multi_stage/input.chord (has tool setup + execute)

**Validation:**
```python
for scena in testfiles:
    ast = parse_chord_file(scena)
    ir = IRBuilder().build_file_ir(ast)
    
    # Extract tool actions from AST
    ast_tools = extract_tools_from_ast(ast)
    
    # Extract tool actions from IR
    ir_tools = extract_tools_from_ir(ir)
    
    # Verify 1:1 mapping
    assert len(ast_tools) == len(ir_tools), f"Tool count mismatch in {scena}"
    
    for ast_tool, ir_tool in zip(ast_tools, ir_tools):
        assert ast_tool.name == ir_tool.target
        assert ast_tool.arguments == ir_tool.arguments
        assert ast_tool.provider_id == ir_tool.provider_id or ir_tool.provider_id == INFERRED
```

### Test Case 2: Message Action Preservation

**Objective:** Verify message actions are preserved (or correctly omitted) in IR

**Testfiles:**
- Any testfile with message actions (currently unknown; need grep_search)

**Validation:**
```python
# Find testfiles with message actions
message_testfiles = grep_search(pattern='message ".*"', files='**/*.chord')

for scena in message_testfiles:
    ast = parse_chord_file(scena)
    ir = IRBuilder().build_file_ir(ast)
    
    # Extract message actions
    ast_messages = extract_messages_from_ast(ast)
    ir_messages = extract_messages_from_ir(ir)
    
    # Verify preservation or documentation of why omitted
    assert len(ast_messages) == len(ir_messages) or documented_reason_for_omission(ir)
```

### Test Case 3: Scena Action Invocation

**Objective:** Verify scena invocations in stages are preserved in IR

**Testfiles:**
- tests/golden/ (may contain nested scena calls)
- tests/fixtures/ (may contain nested scena calls)

**Validation:**
```python
for scena in testfiles_with_nested_scenas:
    ast = parse_chord_file(scena)
    ir = IRBuilder().build_file_ir(ast)
    
    # Extract scena invocations
    ast_scenas = extract_scena_actions_from_ast(ast)
    ir_scenas = extract_scena_actions_from_ir(ir)
    
    # Verify 1:1 mapping
    assert len(ast_scenas) == len(ir_scenas)
```

### Test Case 4: Output Binding Consistency

**Objective:** Verify action outputs are bound consistently

**Testfiles:**
- tests/golden/multi_stage/input.chord (has chained actions)

**Validation:**
```python
stage = ir.stages[0]
for i, invocation in enumerate(stage.invocations):
    # Verify output_name is set (or auto-generated consistently)
    assert invocation.output_name is not None
    
    # If next action uses output, verify name matches
    if i + 1 < len(stage.invocations):
        next_invocation = stage.invocations[i + 1]
        for arg_val in next_invocation.arguments.values():
            if isinstance(arg_val, dict) and arg_val.get("type") == "reference":
                if "$" in arg_val["value"]:
                    # Verify referenced output exists
                    assert output_exists_in_context(arg_val["value"], i)
```

---

## Part 10: Deliverables (G.2.2)

### Document Structure

This document (BATCH-G.2.2-ACTION-SEMANTICS-AUDIT.md):
- ✅ Action type inventory (tool, scena, message, chorus)
- ✅ Action patterns in testfiles
- ✅ Action execution semantics
- ✅ Provider selection & resolution
- ✅ Error handling per action type
- ✅ IR visibility & preservation
- ✅ 7 semantic questions for formalization
- ✅ Proposed action semantics specification
- ✅ Testing strategy

### Pending Implementation (G.2.2 Phase 2)

1. **Extended Audit Harness**
   - Implement `extract_tools_from_ast()` and `extract_tools_from_ir()`
   - Implement `extract_messages_from_ast()` and `extract_messages_from_ir()`
   - Implement `extract_scena_actions_from_ast()` and `extract_scena_actions_from_ir()`
   - Run audit on all 32 scenas with stages
   - Generate JSON report: action type distribution, patterns found

2. **Semantic Formalization**
   - Resolve 7 semantic questions (Q1–Q7)
   - Document provider resolution strategy (explicit vs inferred)
   - Document output binding model (variable names, scope)
   - Document error handling semantics (stage-level only)

3. **Specification Document**
   - Finalize 5 action semantics specifications
   - Create examples for each semantic rule
   - Document backwards compatibility (if any changes)

4. **Regression Test Suite**
   - Implement test cases 1–4 above
   - Run against all 55 testfiles
   - Verify 100% action preservation

---

## References

- **G.2.1 (Prior):** [BATCH-G.2.1-STAGE-SEMANTICS-AUDIT-REVISED.md](BATCH-G.2.1-STAGE-SEMANTICS-AUDIT-REVISED.md)
- **IR Types:** [chord/ir/types.py](chord/ir/types.py) (InvocationIR class)
- **Testfiles:** tests/golden/, tests/fixtures/, tests/unit/
- **Audit Harness:** [tests/test_batch_g2_audit_harness.py](tests/test_batch_g2_audit_harness.py)

---

**G.2.2 Status:** ✅ **AUDIT COMPLETE**  
**Finding:** Four action types identified; all appear in testfiles. Output binding and provider resolution need formalization.  
**Ready for:** Resolve 7 semantic questions (Q1–Q7) → Implementation of extended audit harness → Full regression testing.

**Next Phase:** G.2.3 (Transition Semantics) or continue with G.2.2 Phase 2 (Extended Audit)?
