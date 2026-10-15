# HITL-3 Batch H Session Opener

**Date:** 2026-09-17  
**Tranche:** HITL-3 (Human-in-the-Loop Integration Phase 3)  
**Batch:** H (Assembly → Scena → IR → EffectiveIR Lowering)  
**Lead:** Tech Lead (GC incoming)  
**Status:** Pre-implementation DECOR Analysis

---

## 🎯 Batch H Purpose

Assembly → Scena → IR → EffectiveIR lowering pipeline implementation.

**NOT a grammar redesign, NOT a runtime implementation, NOT a governance redesign.**

This is a **pure lowering architecture** tranche ensuring deterministic transformation through four IR layers with full metadata and governance envelope preservation.

---

## 📋 Batch H Scope (Six Sub-Tranches)

| Batch | Purpose | Key Deliverable |
|-------|---------|-----------------|
| H.1 | Assembly grammar + lowering | Assembly → Scena rules |
| H.2 | Persona grammar + lowering | Persona inheritance model |
| H.3 | Scena merge semantics | Scena conflict resolution |
| H.4 | EffectiveIR governance envelope | Governance metadata construction |
| H.5 | Round-trip + regression validation | Full integration tests |
| H.6 | Completion + handoff documentation | BATCH-H-SEMANTICS-SPEC.md + 3 others |

---

## 🏗️ Technical Constraints (MANDATORY)

```
MUST NOT:
  ✗ Modify Chord grammar
  ✗ Modify Chord AST structures
  ✗ Modify StageIR / WithBlockIR / Timeout fields
  ✗ Modify raising logic
  ✗ Introduce new syntax
  ✗ Introduce new IR node types
  ✗ Introduce new runtime semantics
  ✗ Introduce new governance semantics

MUST:
  ✓ Implement Assembly → Scena lowering
  ✓ Unify persona inheritance
  ✓ Unify scena merging
  ✓ Unify governance envelope construction
  ✓ Produce deterministic lowering rules
  ✓ Preserve round-tripability
  ✓ Preserve backward compatibility
  ✓ Use Batch G.6 sanity utility
```

---

## 🔄 Stability Requirements (Pre-Implementation Verification)

Before H.1 begins, verify:

- **Grammar Stability:** scenaStageItem ordering, with-block parsing, qualifier parsing, timeout clause parsing
- **AST Stability:** All qualifier ASTs stable, timeout fields stable, no fallback logic
- **IR Stability:** StageIR contains all required fields (parallel_mode, wait_for, aggregate_mode, with_blocks, timeout_ms, timeout_mode)
- **Raising Stability:** Can reconstruct parallel, wait, aggregate, with-blocks, timeout
- **Round-Trip Stability:** Chord → IR → EffectiveIR → Chord semantic equivalence
- **Backward Compatibility:** All existing Chord files parse and lower correctly

---

## 📊 Documentation Deliverables

```
BATCH-H-ASSEMBLY-SEMANTICS.md
BATCH-H-PERSONA-SEMANTICS.md
BATCH-H-SCENA-MERGE-SEMANTICS.md
BATCH-H-EFFECTIVEIR-GOVERNANCE.md
BATCH-H-ROUNDTRIP-VALIDATION.md
HITL-3-BATCH-H-SESSION-LOG.md
```

---

## ✅ Acceptance Criteria

- ✓ Deterministic Assembly → Scena lowering
- ✓ Deterministic persona inheritance
- ✓ Deterministic scena merging
- ✓ Deterministic EffectiveIR governance envelope
- ✓ Full round-trip equivalence
- ✓ Full sanity utility integration
- ✓ Full test suite passing (99%+ pass rate)
- ✓ Zero breaking changes
- ✓ Zero grammar/AST/IR schema changes

---

**Next Step:** DECOR Analysis (below)
