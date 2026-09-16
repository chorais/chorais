# BATCH G.5: Chord EBNF Grammar Delta

**Scope:** Minimal timeout/mode extensions to parallel qualifier syntax  
**Version:** G.5 (extends G.3)  
**Date:** 2026-09-17

## Executive Summary

This delta documents **minimal grammar extensions** for timeout/freeze/continue/partial semantics on parallel stages. The additions are **non-breaking** and orthogonal to all existing G.3 features.

## Keyword Additions

**Added to ReservedKeyword:**
- `timeout` — timeout qualifier keyword
- `continue` — timeout mode (continue execution)
- `partial` — timeout mode (partial results)
- `freeze` — timeout mode (freeze state)

## Grammar Rules Added

### 1. Timeout Clause Rule

**Location:** New rule added after ScenaParallelQualifier

**Rule:**
```ebnf
TimeoutClause
    ::= "timeout" _ Integer "s" _ TimeoutMode
```

**Purpose:** Define the timeout specification for parallel stages

**Parameters:**
- `Integer` — timeout duration as integer seconds
- `"s"` — literal "s" suffix for seconds
- `TimeoutMode` — one of: continue, partial, freeze

### 2. Timeout Mode Rule

**Rule:**
```ebnf
TimeoutMode
    ::= "continue" | "partial" | "freeze"
```

**Purpose:** Specify behavior when parallel stage execution exceeds timeout

**Options:**
- `"continue"` — continue execution, return partial results
- `"partial"` — similar to continue, explicitly return progress
- `"freeze"` — pause execution, preserve state

## Modified Rules

### ScenaParallelQualifier (EXTENDED)

**Before:**
```ebnf
ScenaParallelQualifier
    ::= ">" _ "parallel" _ [ "{" _ { ScenaInvocationStmt _ } "}" ]
```

**After:**
```ebnf
ScenaParallelQualifier
    ::= ">" _ "parallel" _ (TimeoutClause)?
```

**Impact:** 
- Parallel stages can optionally include timeout clause
- Old syntax (without timeout) remains valid
- No changes to invocation handling within stage body

**Ordering Implications:**
- Timeout clause comes immediately after "parallel" keyword
- Before opening brace of stage body
- Single timeout clause per parallel stage (no multiple timeouts)

## Compatibility Analysis

| Feature | Status | Notes |
|---------|--------|-------|
| G.3 Parallel (> parallel) | ✅ Backward compatible | Existing parallel stages work unchanged |
| G.3 Wait (> wait A, B) | ✅ No change | Wait qualifier unaffected |
| G.3 Aggregate (> aggregate) | ✅ No change | Aggregate qualifier unaffected |
| G.2 Transitions | ✅ No change | Transition rules unaffected |
| G.2-C Implicit Transitions | ✅ No change | Implicit rule machinery unchanged |
| G.4 With-blocks | ✅ No change | With-block rules unaffected |
| G.1 Basic Invocations | ✅ No change | Invocation rules unaffected |

**Verification:**
- Parser accepts all G.3 stage syntax without modification
- Parallel stages work with or without timeout clause
- Existing Chord files continue to parse correctly
- TimeoutClause is optional (?, not required)

## Full Modified Grammar Fragment

```ebnf
(* G.5: Extended parallel qualifier with optional timeout *)
ScenaStageQualifier
  ::= ScenaParallelQualifier
    | ScenaWaitQualifier
    | ScenaAggregateQualifier
    ;

ScenaParallelQualifier
  ::= ">" _ "parallel" _ (TimeoutClause)?
    ;

TimeoutClause
  ::= "timeout" _ Integer "s" _ TimeoutMode
    ;

TimeoutMode
  ::= "continue" | "partial" | "freeze"
    ;

(* G.3: Wait and aggregate qualifiers unchanged *)
ScenaWaitQualifier
  ::= ">" _ "wait" _ Identifier { _ "," _ Identifier }
    ;

ScenaAggregateQualifier
  ::= ">" _ "aggregate"
    ;

(* Stage body unchanged *)
ScenaStageBody
  ::= "{" _ { ScenaStageItem _ } "}"
    ;

ScenaStageItem
  ::= ScenaInvocationStmt
    | ScenaTransitionStmt
    | ScenaWithBlock
    ;
```

## AST Representation

### Parallel Qualifier AST Node (Extended)

```
ParallelQualifierAST
  ├─ invocations: List[InvocationAST]
  ├─ timeout_ms: int | None                   # G.5: New
  └─ timeout_mode: str | None                 # G.5: New ("continue", "partial", "freeze")
```

### Stage AST Qualifier

```
StageAST.qualifier
  ├─ type: "parallel" | "wait" | "aggregate"
  ├─ timeout_ms: int | None                   # Only for type="parallel" with G.5
  └─ timeout_mode: str | None                 # Only for type="parallel" with G.5
```

## IR Representation

### Parallel Stage IR (Extended)

```python
StageIR(
    parallel_mode: bool = True,
    parallel_actions: list[InvocationIR],
    timeout_ms: int | None = None,           # G.5: New
    timeout_mode: str | None = None,         # G.5: New
)
```

### Timeout Fields

- **timeout_ms:** Timeout duration in milliseconds (G.5 addition)
  - Only set for parallel stages with timeout clause
  - None if no timeout specified
  - Type: int (milliseconds, always positive)

- **timeout_mode:** Timeout behavior mode (G.5 addition)
  - Only set for parallel stages with timeout clause
  - One of: "continue", "partial", "freeze"
  - None if no timeout specified
  - Type: str

## Examples

### Single Timeout Qualifier

**Chord Syntax:**
```
stage ProcessWithTimeout > parallel timeout 30s continue {
  tool AnalyzeData
  tool GenerateReport
}
```

**AST:**
```json
{
  "type": "parallel",
  "timeout_ms": 30000,
  "timeout_mode": "continue",
  "invocations": [
    {"type": "invocation", "tool": "AnalyzeData"},
    {"type": "invocation", "tool": "GenerateReport"}
  ]
}
```

**IR:**
```python
StageIR(
    name="ProcessWithTimeout",
    parallel_mode=True,
    timeout_ms=30000,
    timeout_mode="continue",
    parallel_actions=[InvocationIR(tool="AnalyzeData"), ...],
)
```

### Multiple Timeout Values

**Chord Syntax Examples:**
```
> parallel timeout 5s freeze       # Short timeout, freeze mode
> parallel timeout 10s partial     # Medium timeout, partial mode
> parallel timeout 30s continue    # Long timeout, continue mode
> parallel timeout 60s continue    # Extra-long timeout
```

**Mapped to IR:**
```python
timeout_ms=5000,   timeout_mode="freeze"
timeout_ms=10000,  timeout_mode="partial"
timeout_ms=30000,  timeout_mode="continue"
timeout_ms=60000,  timeout_mode="continue"
```

### Backward Compatibility

**Chord Syntax (No Timeout):**
```
stage RegularParallel > parallel {
  tool RegularWork
}
```

**AST (No Timeout):**
```json
{
  "type": "parallel",
  "timeout_ms": null,
  "timeout_mode": null,
  "invocations": [...]
}
```

**IR (No Timeout):**
```python
StageIR(
    parallel_mode=True,
    timeout_ms=None,
    timeout_mode=None,
)
```

## Normalization Rules

### No Normalization Required

Unlike G.4's "all" → "_all" normalization, G.5 timeout values are not normalized:

- Duration: Always in milliseconds (no normalization needed)
- Mode: Canonical strings "continue", "partial", "freeze" (no variations)
- Both fields passed through without transformation

### Duration Handling

| Chord Syntax | Parsed Value | IR Value |
|--------------|--------------|----------|
| `timeout 1s` | 1 (integer) | 1000 (ms) |
| `timeout 5s` | 5 (integer) | 5000 (ms) |
| `timeout 30s` | 30 (integer) | 30000 (ms) |
| `timeout 60s` | 60 (integer) | 60000 (ms) |

### Mode Handling

| Chord Syntax | Parsed Value | IR Value |
|--------------|--------------|----------|
| `continue` | "continue" | "continue" |
| `partial` | "partial" | "partial" |
| `freeze` | "freeze" | "freeze" |

## Non-Changes

The following remain unchanged from G.3:

1. **Invocation Syntax** — `tool X`, `memory Y` unchanged
2. **Transition Syntax** — `transition A -> B` unchanged
3. **Stage Definition** — `stage Name > qualifier { ... }` unchanged
4. **Scena Definition** — `scena Name@version { ... }` unchanged
5. **With-block Syntax** — `with <persona> { ... }` (G.4) unchanged
6. **Implicit Transitions** — G.2-C machinery unchanged
7. **Qualifiers for Wait/Aggregate** — Only parallel extended

## Implementation Artifacts

### Grammar Files
- **Authoritative:** `spec/chord.ebnf` (lines updated with new keywords and rules)
- **Generated:** `chord/grammar/Chord.g4` (ANTLR4 format, auto-generated)

### Test Coverage
- Grammar validation: tests/test_g5_timeout_semantics.py (25+ tests)
- Backward compatibility: All G.3 tests pass unchanged

## Validation

### Parsing
✅ Parser successfully accepts timeout syntax
✅ Grammar compiles without errors
✅ ANTLR4 generates valid Python3 lexer/parser
✅ Multiple timeout values handled correctly

### Lowering
✅ AST correctly extracts timeout_ms and timeout_mode
✅ Duration conversion (seconds → milliseconds) accurate
✅ Mode extraction correct for all three modes
✅ Backward compatible: None values for stages without timeout

### Raising
✅ IR reconstructs to equivalent Chord
✅ Millisecond conversion (ms → seconds) accurate
✅ Mode preserved exactly
✅ Omits timeout clause if not present in IR

### Backward Compatibility
✅ G.3 parallel, wait, aggregate unchanged
✅ Existing Chord files parse without modification
✅ No breaking changes to parser rules
✅ Optional timeout clause doesn't break existing stages

---

**Specification by:** GitHub Copilot  
**Format:** EBNF + ANTLR4  
**Status:** ✅ Complete and Validated
