# HITL-3 Batch H — Session Log & Opening Context

**Session Started:** 2026-09-17  
**Branch:** HITL-3 (Human-in-the-Loop Tranche 3)  
**Tranche:** Batch H (Assembly → Scena → IR → EffectiveIR Lowering)  
**Status:** Opening & Planning Phase

---

## 🎯 Batch H Purpose

Implement the **complete lowering pipeline** that transforms high-level Chord declarations (Assembly, Persona, Scena) into runtime-ready intermediate representations (IR, EffectiveIR). This is the **prerequisite foundation** for ECOS, GOV, DX branches before RC-0.

---

## 📋 Batch H Structure

**Six sub-tranches:**
- **H.1:** Assembly Grammar + Lowering
- **H.2:** Persona Grammar + Lowering  
- **H.3:** Scena Inheritance + Merge Semantics
- **H.4:** EffectiveIR Governance Envelope
- **H.5:** Round-Trip + Regression Testing
- **H.6:** Completion Summary + Handoff

**Total Estimated Effort:** 4–6 weeks  
**Team:** GC (agent), Calum (tech lead oversight)

---

## 🏗️ Initial DECOR Analysis

### High-Level Design Questions (Must Answer)

1. **Assembly Inheritance:**
   - Can assemblies inherit from other assemblies?
   - What metadata flows down?
   - What can be overridden at scena level?

2. **Scena Merging:**
   - When a scena extends another, how do stages merge?
   - What's the conflict resolution strategy (first-wins, error, override)?
   - Can stages be removed or only extended?

3. **Governance Envelope:**
   - What metadata gets sealed at EffectiveIR?
   - When does sealing happen (ingress, lowering, runtime)?
   - What's the structure of the envelope (metadata dict, version cache, audit hooks)?

4. **Round-Trip Equivalence:**
   - Must Chord → IR → EffectiveIR → Chord be textually identical or semantically equivalent?
   - What's the test strategy?

### High-Level Extensions (Nice-to-Have)

1. **Persona Qualifiers:** Can personas have multiple qualifiers (e.g., `persona > cognition specialist`)?
2. **Provider Binding Scope:** Where are providers bound—assembly, scena, or stage?
3. **Metadata Propagation:** Which metadata flows all the way to runtime?

### Hard Constraints (MUST-HAVE)

1. **No Grammar Changes:** Batch H is lowering-only; grammar is frozen
2. **Backward Compatibility:** All CIET-era Chord files must parse/lower correctly
3. **Determinism:** All lowering must be deterministic (same input → same output)
4. **Single-Node:** Distributed features deferred to v1.1+

### Key Opportunities

1. **Governance Scaffolding:** Pre-design envelope structure so GOV doesn't retrofit
2. **Provider Versioning:** Build infrastructure extensible for ECOS
3. **Metadata Sealing:** Prepare for GOV's audit seals
4. **Replay Validation:** Design IR to be hashable for GOV

### Critical Risks

1. **Round-Trip Lossy:** Lost information (formatting, comments) may cause divergence
2. **Persona Conflicts:** Unresolved conflicts break provider binding
3. **Metadata Explosion:** EffectiveIR may become too large
4. **Test Coverage Gaps:** Synthetic tests hide bugs discovered in ECOS/GOV integration
5. **Sanity Tool Gaps:** Current `chord-sanity` misses some errors; must fix
6. **Grammar Drift:** EBNF ↔ ANTLR4 divergence causes unclear parse errors

---

## 📊 Dependency Map

```
CIET-2.10 (Complete)
  ↓ [provides: frozen grammar, basic registry, error taxonomy]
  
BATCH H (In Progress)
  ↓ [provides: lowering pipeline, IR schema, EffectiveIR metadata]
  
ECOS Design (2–3 weeks, starts mid-Batch H)
  ↓ [consumes: EffectiveIR structure, provider versioning semantics]
  
GOV Design (2–3 weeks, parallel with ECOS impl)
  ↓ [consumes: metadata layer, governance envelope structure]
  
ECOS/GOV/DX Implementation (parallel, 6–8 weeks)
  ↓ [all depend on Batch H being stable]
  
Integration Tests (3–4 weeks)
  ↓
RC-0 Stabilization (2–3 weeks)
  ↓
RC-0 Release (Q4 2026, estimated)
```

**Critical Path:** Batch H on schedule = ECOS/GOV/DX on schedule = RC-0 on schedule

---

## 🛠️ Known Issues to Fix (Part of H.5)

1. **chord-sanity Missing Default Scena Detection**
   - Current: Parse error "not a scena declaration" is vague
   - Expected: Should either auto-fill default scena or give clear guidance
   - **Action:** Investigate lowering behavior + fix error message

2. **Parser Grammar Drift**
   - EBNF spec (`spec/chord.ebnf`) vs ANTLR4 grammar (`chord/grammar/Chord.g4`) are drifting
   - BATCH-G concurrency semantics made this worse
   - Example: `timeout` now reserved keyword, breaks old Chord files
   - **Action:** Reconcile EBNF ↔ ANTLR4; regenerate parser if needed

3. **Parse Errors Lack Detail**
   - Example: `"mismatched input near 'timeout' expected '[', '}'"` doesn't explain why
   - **Action:** Improve error context (line, column, grammar rule, suggestions)

4. **Test Coverage is 90% Synthetic**
   - RC audit found tests are mostly mocked/builder-pattern
   - Batch H tests must be real wired tests (call lowering, not mock output)
   - **Action:** H.5 design must account for this

---

## 📝 Deliverables (H.6 Completion)

### Documentation
- [ ] `BATCH-H-ASSEMBLY-SEMANTICS.md` — Assembly inheritance & lowering rules
- [ ] `BATCH-H-PERSONA-SEMANTICS.md` — Persona qualification & merging
- [ ] `BATCH-H-SCENA-MERGE-SEMANTICS.md` — Stage merging, conflict resolution
- [ ] `BATCH-H-EFFECTIVEIR-GOVERNANCE.md` — Envelope structure & sealing
- [ ] `BATCH-H-ROUNDTRIP-VALIDATION.md` — Round-trip test strategy
- [ ] `HITL-3-BATCH-H-SESSION-LOG.md` — This document + updates

### Code
- [ ] Assembly AST + lowering rules
- [ ] Persona inheritance + merging logic
- [ ] Scena merging + conflict resolution
- [ ] EffectiveIR governance envelope construction
- [ ] Full test suite (real wired tests, not synthetic)
- [ ] Updated sanity utilities

### Acceptance
- [ ] All CIET Chord files parse/lower correctly
- [ ] `chord-sanity tests/` passes
- [ ] `chord-test-all` passes
- [ ] Zero grammar changes
- [ ] Zero breaking changes to IR schema
- [ ] Round-trip tests pass

---

## ✅ Acceptance Criteria (Before Handoff to Batch I)

1. ✅ **Deterministic Lowering:** Same input → same output, always
2. ✅ **Backward Compatibility:** No existing Chord files break
3. ✅ **Sanity Passing:** Both `chord-sanity` and `chord-test-all` green
4. ✅ **Metadata Preserved:** All decisions flow through to EffectiveIR
5. ✅ **Governance Ready:** Structure in place for GOV to hook into
6. ✅ **Real Tests:** H.5 test suite uses real wired tests, not synthetic
7. ✅ **Documentation:** All semantics documented, no ambiguity

---

## 📅 Timeline Estimate

| Phase | Duration | Deliverables |
|-------|----------|--------------|
| **H.1: Assembly** | 5–7 days | AST, grammar, lowering rules, tests |
| **H.2: Persona** | 5–7 days | Inheritance, merging, conflict resolution, tests |
| **H.3: Scena Merge** | 5–7 days | Merge semantics, stage resolution, tests |
| **H.4: EffectiveIR** | 5–7 days | Governance envelope, metadata propagation, tests |
| **H.5: Round-Trip** | 5–7 days | Sanity fixes, test conversion, regression testing |
| **H.6: Completion** | 2–3 days | Documentation, handoff summary |
| **Total** | 4–6 weeks | Full lowering pipeline stable & verified |

---

## 🎬 Next Steps (Immediate)

1. **Today:** Review this session log + BRANCH_VISION_AND_DEPENDENCIES.md
2. **Today:** Answer critical design questions (section "Design Questions")
3. **Tomorrow:** Kick off H.1 (Assembly grammar)
4. **Weekly:** Sync on blockers, DECOR risks, test strategy

---

## 📍 Session Log Maintenance

This log will be updated at each sub-tranche completion (H.1 → H.2 → ... → H.6) with:
- Decisions made
- Design patterns established
- Risks realized / mitigated
- Test coverage gaps found
- Changes to timeline

**Last Updated:** 2026-09-17 (Opening)

---

**Prepared By:** Tech Lead (Calum)  
**For:** GC (Batch H Implementation Agent)  
**Scope:** HITL-3 Batch H Lowering Tranche

