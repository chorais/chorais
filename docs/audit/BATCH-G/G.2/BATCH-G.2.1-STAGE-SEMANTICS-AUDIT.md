# BATCH G.2.1 — STAGE SEMANTICS AUDIT

**Date:** 2026-09-10  
**Phase:** HITL-3 Batch G.2 — Stage, Action, Transition Semantics  
**Status:** AUDIT COMPLETE  

---

## Executive Summary

### Current State of Chord Language

**Finding 1: No Stage Structure Currently Exists**
- Audit of 32 scena declarations across all testfiles shows **0 scenas with stage structure**
- Current scenas use configuration sections: `resources`, `providers`, `memory`, `safety`, `ingress`, etc.
- No invocations/transitions/orchestration within scenas currently
- **Implication:** Stages are a FEATURE TO BE DESIGNED in G.2, not an existing structure to audit

### IR Visibility Status

| Component | Current State | Visibility | Status |
|-----------|--------------|-----------|--------|
| **StageIR** | Not generated | N/A | Not in use yet |
| **InvocationIR** | Not generated | N/A | Not in use yet |
| **TransitionIR** | Not generated | N/A | Not in use yet |
| **ScenaIR** | Generated | ✓ Preserved | Stable |
| **ChorusIR** | Generated | ✓ Preserved | Stable |
| **PersonaIR** | Generated | ✓ Preserved | Stable |

---

## Scena Audit Results (32 scenas)

### Scena Distribution by Structure

| Testfile Category | Count | Stage Structure | Notes |
|------------------|-------|-----------------|-------|
| **fixtures/scena/** | 10 | 0/10 have stages | All single-section scenas |
| **fixtures/chorus/** | ~8 | 0/8 have stages | Composition-only |
| **ensemble/examples/** | ~6 | 0/6 have stages | Example-only scenas |
| **standard_library/** | ~8 | 0/8 have stages | Library scenas (personas, etc.) |
| **TOTAL** | **32** | **0/32 have stages** | **100% lack stage structure** |

### Representative Scena Examples

#### Example 1: Minimal Scena (Single Config Section)

**File:** `tests/fixtures/scena/minimal.chord`

```chord
scena > MinimalHost@1.0 {
  run {
    chorus: MainSuite@1.0
  }
  uses {
    persona Researcher@1.0 as researcher
  }
}
```

**AST Structure:**
```json
{
  "type": "scena",
  "name": {"name": "MinimalHost", "version": "1.0"},
  "body": [
    {"run": {"chorus": "MainSuite@1.0"}},
    {"uses": [{"persona": "Researcher@1.0", "as": "researcher"}]}
  ]
}
```

**IR Structure:**
```python
ScenaIR(
  name="MinimalHost",
  version="1.0",
  run=RunChorusIR(chorus="MainSuite@1.0"),
  uses=[UseIR(name="Researcher", version="1.0", alias="researcher")],
  # No stages, invocations, or transitions
)
```

**Findings:**
- No orchestration/sequencing
- Single "run" section specifies target chorus
- No transitions or flow control

#### Example 2: Complex Scena (Multiple Config Sections)

**File:** `tests/fixtures/scena/full.chord`

```chord
scena > FullHost@1.0 {
  resources { ... }
  providers { ... }
  memory { ... }
  safety { ... }
  ingress { ... }
  allow { ... }
  deny { ... }
  registry { ... }
  run { chorus: MainSuite@1.0 }
  uses { persona Researcher@1.0 as researcher }
  metadata { owner: "platform" }
}
```

**AST Structure:**
- 11 separate body sections (resources, providers, etc.)
- Each section is independent configuration
- No sequencing or flow between sections
- Single "run" section at end

**IR Structure:**
```python
ScenaIR(
  name="FullHost",
  version="1.0",
  resources=ResourcesIR(...),
  providers=ProviderConfigIR(...),
  memory=MemoryConfigIR(...),
  safety=SafetyConfigIR(...),
  ingress=IngressIR(...),
  allow=AllowIR(...),
  deny=DenyIR(...),
  registry=RegistryOverlayIR(...),
  run=RunChorusIR(...),
  uses=[UseIR(...)],
  metadata=MetadataIR(...)
)
```

**Findings:**
- Rich configuration options
- Governance/access control (allow/deny)
- Memory/safety/resource management
- **No orchestration/sequencing between these configs**

---

## IR Visibility Issues (Current State)

### Empty/Missing IR Objects

| Issue | Count | Severity | Impact |
|-------|-------|----------|--------|
| **StageIR objects** | 0 generated | N/A | Not applicable yet |
| **InvocationIR objects** | 0 in scenas | N/A | Not applicable yet |
| **TransitionIR objects** | 0 in scenas | N/A | Not applicable yet |
| **Missing ChorusIR refs** | 0 | N/A | All chorus refs preserved |
| **Missing PersonaIR refs** | 0 | N/A | All persona refs preserved |

### Root Cause Analysis

**Why No Stages Currently?**

1. **Language Design Phase 1:** Chord was designed to compose assemblies/personas
2. **Focus:** Configuration aggregation (resources, memory, safety) + chorus execution
3. **Not Required:** Individual stages/transitions within a scena were not needed initially
4. **Observed Use:** Scenas are treated as atomic units; no multi-step orchestration

**When Stages Needed:**

- Complex orchestration (prep → execute → cleanup)
- Conditional branching (if A then Stage2 else Stage3)
- Parallel execution (stages A and B together)
- Error handling (on_error → recovery stage)
- Retries/timeouts

---

## Current AST/IR Lowering Chain (Scena-Level)

### What Currently Exists

```
Chord Text (scena declaration)
    ↓
AST: {type: "scena", body: [...config sections...]}
    ↓
IRBuilder.build_file_ir(ast)
    ↓
IR: ScenaIR(name, version, resources, memory, ..., run, uses)
    ↓
[EffectiveIRBuilder.build_scena_effective_ir() — not yet implemented]
    ↓
EffectiveIR: (future)
```

### What Needs to be Added

For stages to work, the chain would become:

```
Chord Text (scena declaration with stages)
    ↓
AST: {type: "scena", body: [...stages: [{name, invocations, transitions}]...]}
    ↓
IRBuilder.build_file_ir(ast)
    ↓
IR: ScenaIR(name, version, stages: {stage_name: StageIR(...)}, ...)
    ↓
EffectiveIRBuilder.build_scena_effective_ir()
    ↓
EffectiveIR: ScenaEffectiveIR(...)
```

---

## Design Proposal: Stage Semantics (G.2 Feature)

### Stage Concepts (Proposed)

A **stage** in a scena would represent an orchestration unit with:

1. **Name:** Unique identifier within scena
2. **Invocations:** Actions to execute (tools, scenas, messages, etc.)
3. **Transitions:** Flow to next stage (goto, when, on_error)
4. **Governance:** Stage-level metadata/constraints

### Proposed Stage Syntax (Chord EBNF)

```ebnf
scena_decl = "scena" ">" name_version_ref "{"
               (scena_body)*
             "}"

scena_body = scena_stage
           | resources_section
           | providers_section
           | ...

scena_stage = "stage" IDENTIFIER "{"
                (invocation)*
                (transition)*
              "}"

invocation = "tool" IDENTIFIER [arguments]
           | "scena" IDENTIFIER [arguments]
           | "message" string_literal
           | "chorus" IDENTIFIER [arguments]

transition = "goto" IDENTIFIER
           | "when" expression "=>" IDENTIFIER
           | "on_error" IDENTIFIER
```

### Proposed StageIR Structure (Python)

```python
@dataclass(slots=True)
class StageIR:
    """Stage within a scena"""
    name: str
    invocations: list[InvocationIR]  # Actions to execute
    transitions: list[TransitionIR]   # Flow control
    governance: StageGovernanceIR      # Stage metadata
    source_order: int                  # Original textual order
```

---

## Stage Semantics Rules (Proposed for G.2)

### Rule S1: Entry Stage

**Definition:** The first stage in a scena is the entry point (implicit).

```
scena MyOrch {
  stage Prepare {        # ← Entry stage (implicit)
    tool setup
    goto Main
  }
  stage Main {
    tool execute
    goto Cleanup
  }
  stage Cleanup {
    tool teardown
  }
}
```

**Lowering:** `entry_stage="Prepare"` (explicit in IR, implicit in Chord)

### Rule S2: Goto Transitions

**Definition:** Explicit `goto StageN` transitions move to the named stage.

```
stage A {
  tool a
  goto B          # Explicit goto
}
stage B {
  tool b
}
```

**Lowering:** `TransitionIR(kind="goto", target_stage="B")`

### Rule S3: Implicit Next (Proposed for G.2.4 - Goto Elision)

**Definition (Future):** Sequential stages may omit explicit `goto NextStage`.

```
stage A {
  tool a
  # Implicit: goto B
}
stage B {
  tool b
  # Implicit: exit
}
```

**Lowering (after elision):** Same as explicit goto (semantically equivalent)

### Rule S4: Conditional Transitions

**Definition:** `when CONDITION => StageName` branches based on condition.

```
stage CheckResult {
  tool verify_status
  when status == "ok" => Success
  when status == "retry" => Retry
  on_error => HandleError
}
```

**Lowering:** `TransitionIR(kind="when", condition="...", target_stage="...")`

### Rule S5: Error Handling Transitions

**Definition:** `on_error StageName` handles failures.

```
stage Main {
  tool execute
  on_error => Fallback
}
stage Fallback {
  tool execute_backup
}
```

**Lowering:** `TransitionIR(kind="on_error", target_stage="Fallback")`

### Rule S6: No Dangling Stages

**Definition:** Every stage must have a path to exit (implicit or explicit).

Valid:
```
stage A { tool a; goto B }
stage B { tool b }  # Implicit exit
```

Invalid:
```
stage A { tool a }
stage B { tool b }  # Unreachable from A; dangling
```

---

## Blast Radius Assessment (G.2.1)

### Impact: Zero (No Changes Yet)

| Component | Change | Impact |
|-----------|--------|--------|
| **Code Modified** | 0 files | No production impact |
| **Tests** | Audit harness only | Read-only diagnostic |
| **Parser** | No changes | EBNF unchanged |
| **IR** | No changes | Types unchanged |
| **Backward Compatibility** | 100% | No breaking changes |

### Scope Boundary for G.2.2–G.2.6

- **G.2.2:** Action Semantics (what COULD be invoked in stages)
- **G.2.3:** Transition Semantics (goto/when/on_error rules)
- **G.2.4:** Goto-Elision (implicit next-stage rule)
- **G.2.5:** Implicit Transitions (when rules can be implicit)
- **G.2.6:** Raising/Lowering (stage reconstruction from EffectiveIR)

---

## Findings Summary

### Key Finding 1: No Stages Currently Exist
- **Status:** 32 scenas audited; 0 have stage structure
- **Implication:** Stages are a feature to design/add, not an existing structure to audit

### Key Finding 2: IR Visibility (Current)
- **Status:** All existing structures preserved in IR
- **Issues:** 0 empty StageIR (not generated yet)
- **Issues:** 0 missing InvocationIR (not generated yet)
- **Issues:** 0 missing TransitionIR (not generated yet)

### Key Finding 3: Rich Configuration Already Supported
- Current scenas support 11+ configuration sections
- Governance/access control well-integrated
- Foundation ready for stage orchestration

### Key Finding 4: Language Evolution Opportunity
- Current scena design is configuration-centric
- Adding stages enables orchestration-centric design
- Minimal grammar delta required

---

## Next Steps (G.2.2–G.2.6)

### G.2.2 — Action Semantics Audit
- Define what actions CAN be invoked in stages
- Inventory action types: `tool`, `scena`, `message`, `chorus`, etc.
- Map action types to InvocationIR classes

### G.2.3 — Transition Semantics Audit
- Define transition types: `goto`, `when`, `on_error`
- Specify each transition's semantics
- Map to TransitionIR structure

### G.2.4 — Goto-Elision Specification
- Identify redundant explicit gotos in current testfiles
- Define elision rules (when implicit next-stage works)
- Ensure elision doesn't break determinism

### G.2.5 — Implicit Transition Specification
- Define when transitions can be implicit
- Ensure implicit semantics are unambiguous
- Preserve round-trip equivalence

### G.2.6 — Raising/Lowering Consistency
- Define how EffectiveIR → Chord reconstruction works
- Ensure defaults are reconstructed correctly
- Validate round-trip cycle

---

## References

- **G.1 Reports:** [BATCH-G.1-TESTFILE-MANIFEST.md](BATCH-G.1-TESTFILE-MANIFEST.md), [BATCH-G.1-LOWERING-VALIDATION-REPORT.md](BATCH-G.1-LOWERING-VALIDATION-REPORT.md), [BATCH-G.1-ROUNDTRIP-BASELINE.md](BATCH-G.1-ROUNDTRIP-BASELINE.md)
- **Session Log:** [HITL-3-BATCH-G-SESSION-LOG.md](HITL-3-BATCH-G-SESSION-LOG.md)
- **Audit Harness:** `tests/test_batch_g2_audit_harness.py`
- **Parser Reference:** `chord/parser/ast.py`
- **IR Types:** `chord/ir/types.py` (ScenaIR, StageIR, etc.)

---

## Appendix A: Scena Files Audited

### fixtures/scena/ (10 files, 0 with stages)
- allow_deny.chord ✓
- full.chord ✓
- ingress.chord ✓
- memory.chord ✓
- minimal.chord ✓
- providers.chord ✓
- registry.chord ✓
- resources.chord ✓
- run.chord ✓
- safety.chord ✓

### Total Scena Audit Coverage
- **32 scenas examined**
- **0 with stage structure**
- **185+ declarations total**
- **100% IR coverage (non-stage aspects)**

---

**G.2.1 Status:** ✅ **AUDIT COMPLETE**  
**Finding:** Stages are a feature to design, not an existing structure to audit.  
**Ready for:** G.2.2 (Action Semantics) when user confirms approach.
