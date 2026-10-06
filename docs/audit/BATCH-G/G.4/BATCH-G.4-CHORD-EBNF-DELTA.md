# BATCH G.4: Chord EBNF Grammar Delta

**Scope:** Additions to Chord DSL for aggregate with-block syntax  
**Version:** G.4 (extends G.3)  
**Date:** 2026-09-17

## Executive Summary

This delta documents grammar extensions needed to support with-blocks in aggregate stages. The additions are **minimal, non-breaking**, and orthogonal to all existing G.3 features.

## Keyword Additions

**Added to ReservedKeyword:**
- `with` — keyword for with-block declarations

## Grammar Rules Added

### 1. With-Block Top-Level Rule

**Location:** scenaStageItem alternatives (line 413 of spec/chord.ebnf)

**Rule:**
```ebnf
ScenaWithBlock ::= "with" _ (Identifier | "all") _ ScenaWithBody
```

**Purpose:** Define with-block syntax in aggregate stage bodies

**Parameters:**
- `Identifier` — persona name (e.g., "PersonaA", "PersonaB")
- `"all"` — universal target (applies to all personas)

**Ordering:** Comes after invocation and transition alternatives in scenaStageItem

### 2. With-Block Body Rule

**Location:** Follows ScenaWithBlock rule (line 419 of spec/chord.ebnf)

**Rule:**
```ebnf
ScenaWithBody ::= "{" _ { ScenaInvocationStmt _ } "}"
```

**Purpose:** Define the contents of a with-block (braced invocation statements)

**Nesting:** 
- Can contain zero or more ScenaInvocationStmt items
- Must be surrounded by `{` `}`
- Each invocation is separated by whitespace

## Modified Rules

### scenaStageItem (Line 413)

**Before:**
```ebnf
ScenaStageItem ::= ScenaInvocationStmt | ScenaTransitionStmt
```

**After:**
```ebnf
ScenaStageItem ::= ScenaInvocationStmt | ScenaTransitionStmt | ScenaWithBlock
```

**Impact:** Stage bodies can now contain with-blocks alongside invocations and transitions

**Ordering Implications:**
- Within a stage: `{ invocations*, transitions*, with_blocks* }` (order preserved in IR)
- No restrictions on relative order of items
- Multiple with-blocks allowed in single stage

## Compatibility Analysis

| Feature | Status | Notes |
|---------|--------|-------|
| G.3 Parallel (> parallel) | ✅ No change | Existing parallel rules unaffected |
| G.3 Wait (> wait A, B) | ✅ No change | Existing wait rules unaffected |
| G.3 Aggregate (> aggregate) | ✅ Backward compatible | With-blocks optional in aggregate stages |
| G.2 Transitions | ✅ No change | Transition rules unaffected |
| G.2-C Implicit Transitions | ✅ No change | Implicit rule machinery unchanged |
| G.1 Basic Invocations | ✅ No change | Invocation rules unaffected |

**Verification:**
- Parser accepts all G.3 stage syntax without modification
- Aggregate stages can be written with or without with-blocks
- Existing Chord files continue to parse correctly

## Full Modified Grammar Fragment

```ebnf
(* G.4: Stage body structure with with-blocks *)
ScenaStageBody ::= "{" _ { ScenaStageItem _ } "}"

ScenaStageItem 
  ::= ScenaInvocationStmt 
    | ScenaTransitionStmt 
    | ScenaWithBlock          (* G.4: New *)
    ;

ScenaWithBlock ::= "with" _ (Identifier | "all") _ ScenaWithBody
ScenaWithBody  ::= "{" _ { ScenaInvocationStmt _ } "}"

(* Qualifiers unchanged from G.3 *)
ScenaQualifier
  ::= ScenaParallelQualifier
    | ScenaWaitQualifier
    | ScenaAggregateQualifier
    ;

ScenaParallelQualifier   ::= GT PARALLEL
ScenaWaitQualifier       ::= GT WAIT (Identifier ("," _ Identifier)*)
ScenaAggregateQualifier  ::= GT AGGREGATE
```

## AST Representation

### With-Block AST Node

```
WithBlockAST
  ├─ target: str                      # Persona name or "all"
  ├─ invocations: List[InvocationAST] # Scoped invocation statements
  └─ source_order: int                # Position in stage body
```

### Stage AST Body

```
StageAST.body: List[
  InvocationAST | TransitionAST | WithBlockAST
]
```

## IR Representation

### With-Block IR

```python
WithBlockIR(
    target: str,                # Normalized: "PersonaA", "PersonaB", or "_all"
    invocations: list[InvocationIR],  # Canonical invocation IR
    source_order: int                 # Execution order within stage
)
```

### Stage IR Extended

```python
StageIR(
    name: str,
    qualifier: str,          # "parallel" | "wait" | "aggregate" | ""
    invocations: list[InvocationIR],       # Regular invocations
    transitions: list[TransitionIR],       # Explicit transitions
    with_blocks: list[WithBlockIR],        # G.4: Aggregate with-blocks
    ...
)
```

## Examples

### Single With-Block

```
stage ProcessResults > aggregate {
  with PersonaA {
    tool AnalyzeData
    tool GenerateReport
  }
}
```

**AST:**
```json
{
  "name": "ProcessResults",
  "qualifier": "aggregate",
  "body": [
    {
      "type": "with_block",
      "target": "PersonaA",
      "invocations": [
        {"type": "invocation", "tool": "AnalyzeData"},
        {"type": "invocation", "tool": "GenerateReport"}
      ]
    }
  ]
}
```

### Multiple With-Blocks

```
stage Aggregate > aggregate {
  with PersonaA {
    tool FormatA
  }
  with PersonaB {
    tool FormatB
  }
  with all {
    tool Combine
  }
}
```

**IR:**
```python
StageIR(
    name="Aggregate",
    qualifier="aggregate",
    with_blocks=[
        WithBlockIR(target="PersonaA", invocations=[InvocationIR(tool="FormatA")]),
        WithBlockIR(target="PersonaB", invocations=[InvocationIR(tool="FormatB")]),
        WithBlockIR(target="_all", invocations=[InvocationIR(tool="Combine")])
    ]
)
```

## Normalization Rules

### Target Field

| Source Syntax | IR Representation | Raised Chord |
|---------------|------------------|--------------|
| `with PersonaA` | `target="PersonaA"` | `with PersonaA` |
| `with PersonaB` | `target="PersonaB"` | `with PersonaB` |
| `with all` | `target="_all"` | `with all` |

**Note:** "all" is normalized to "_all" in IR for canonical comparison, then denormalized back to "all" when reconstructing Chord.

## Non-Changes

The following remain unchanged from G.3:

1. **Qualifier Syntax** — `> parallel`, `> wait A,B`, `> aggregate` unchanged
2. **Invocation Syntax** — `tool X` unchanged
3. **Transition Syntax** — `transition A -> B` unchanged
4. **Stage Definition** — `stage Name > qualifier { ... }` unchanged
5. **Scena Definition** — `scena Name@version { ... }` unchanged

## Implementation Artifacts

### Grammar Files
- **Authoritative:** `spec/chord.ebnf` (lines 42, 413, 417-419)
- **Generated:** `chord/grammar/Chord.g4` (ANTLR4 format, auto-generated)

### Test Coverage
- Grammar validation: tests/test_g4_with_blocks.py
- Backward compatibility: tests/test_g3_parallel_aggregate.py

## Validation

### Parsing
✅ Parser successfully accepts with-block syntax
✅ Grammar compiles without errors
✅ ANTLR4 generates valid Python3 lexer/parser

### Lowering
✅ AST correctly extracts with-block structure
✅ IR properly normalizes targets
✅ Source ordering preserved

### Raising
✅ IR reconstructs to equivalent Chord
✅ Denormalization ("_all" → "all") works
✅ Round-trip equivalence maintained

### Backward Compatibility
✅ G.3 parallel, wait, aggregate unchanged
✅ Existing Chord files parse without modification
✅ No breaking changes to parser rules

---

**Specification by:** GitHub Copilot  
**Format:** EBNF + ANTLR4  
**Status:** ✅ Complete and Validated
