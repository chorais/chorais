# HITL-3 Batch H: Lowering Pipeline Implementation
## Complete Directory & Navigation Guide

**Status:** Ready to Begin H.1  
**Date:** 2026-09-17  
**Team:** GC (Agent), Calum (Tech Lead Oversight)

---

## 📚 Directory Contents

This directory contains all planning, design, and strategic documents for Batch H (Assembly → Scena → IR → EffectiveIR Lowering).

### Documents

| Document | Purpose | Read First? |
|----------|---------|------------|
| **README.md** | This file — navigation guide | 👈 Start here |
| **ARCHITECTURAL_UNDERSTANDING.md** | Complete architectural context for Batch H | 👍 Essential |
| **BRANCH_VISION_AND_DEPENDENCIES.md** | ECOS/GOV/RC vision and how Batch H gates them | 📖 Reference |

---

## 🎯 Quick Reference: What Is Batch H?

**Batch H implements the complete lowering pipeline:**

```
High-Level Declarations (Assembly, Persona, Scena)
    ↓ [Batch H Lowering]
Intermediate Representation (IR)
    ↓ [Batch H Lowering]
Effective Intermediate Representation (EffectiveIR)
    ↓ [Metadata Sealing, Governance Envelope Construction]
Runtime-Ready Execution Context
```

**Why it matters:** Batch H gates ECOS, GOV, DX, and RC-0.

---

## 🏗️ The Six Sub-Tranches (H.1–H.6)

| Phase | Focus | Duration | Deliverables |
|-------|-------|----------|--------------|
| **H.1** | Assembly grammar & lowering | 5–7 days | AST, rules, tests |
| **H.2** | Persona inheritance & merging | 5–7 days | Inheritance model, tests |
| **H.3** | Scena merging semantics | 5–7 days | Merge rules, conflict resolution |
| **H.4** | EffectiveIR governance envelope | 5–7 days | Envelope structure, metadata sealing |
| **H.5** | Round-trip validation & sanity | 5–7 days | Test conversion, tool fixes |
| **H.6** | Completion summary & handoff | 2–3 days | Documentation, acceptance |

**Total Effort:** 4–6 weeks

---

## 📊 Critical Dependencies

### Batch H Depends On
- ✅ CIET-2.10 (Core Runtime) — Complete
- ✅ Batch G (Concurrency Semantics) — Complete
- ✅ Chord Grammar — Frozen (no more changes)

### ECOS Depends On Batch H
- EffectiveIR metadata layer must be stable
- Provider versioning must be serializable
- Scena acceptance gates must work

### GOV Depends On Batch H
- Governance envelope structure must be in place
- Provider/version capture for replay validation
- Audit hooks ready for GOV to use

### DX Depends On Batch H
- IR structure must be navigable
- Determinism properties documented
- Provider/persona resolution working

---

## ✅ Success Criteria for Batch H

**Code Quality:**
- ✅ Zero grammar changes from CIET baseline
- ✅ All lowering deterministic (same input → same output)
- ✅ Backward compatibility with all CIET Chord files

**Test Coverage:**
- ✅ `chord-sanity tests/` passes 100%
- ✅ `chord-test-all` passes 100%
- ✅ Real wired tests (not synthetic mocks)

**Governance Readiness:**
- ✅ EffectiveIR metadata layer stable
- ✅ Governance envelope structure in place
- ✅ Governance hooks ready for GOV branch

**Documentation:**
- ✅ Assembly semantics documented
- ✅ Persona inheritance rules documented
- ✅ Scena merging semantics documented
- ✅ Governance envelope structure documented

---

## 🛠️ Known Issues to Address (H.5 Sprint)

### 1. chord-sanity Default Scena Detection
**Problem:** "not a scena declaration" error is vague  
**Action:** Fix error message or implement auto-fill for default scena

### 2. Parser Grammar Drift
**Problem:** EBNF vs ANTLR4 misalignment; `timeout` keyword breaks old files  
**Action:** Reconcile specs; improve error messages

### 3. Test Coverage is 90% Synthetic
**Problem:** Tests mock outputs instead of calling real lowering  
**Action:** Convert high-risk tests to real wired tests in H.5

### 4. Parse Errors Lack Context
**Problem:** Error messages don't explain grammar violations  
**Action:** Improve error diagnostics with line/column/suggestions

---

## 🎬 How to Use This Directory

### For Batch H Team (GC Agent)

1. **Today:** Read ARCHITECTURAL_UNDERSTANDING.md (full context)
2. **Today:** Read BRANCH_VISION_AND_DEPENDENCIES.md (downstream dependencies)
3. **Tomorrow:** Begin H.1 kickoff
4. **Weekly:** Refer to `conversation_history/HITL-3-Batch-H/HITL-3-BATCH-H-SESSION-LOG.md` for decisions and progress

### For Tech Lead (Calum)

1. **Weekly reviews:** Check session log for blockers
2. **Design checkpoints:** H.1, H.2, H.3 must be unblocked before H.4 (critical path)
3. **H.4 review:** Governance envelope structure (gates ECOS/GOV)
4. **H.5 review:** Test strategy and sanity tool fixes

### For ECOS Design Phase (Future)

1. Read **ARCHITECTURAL_UNDERSTANDING.md** → Section 4 (Batch H → ECOS flow)
2. Understand EffectiveIR metadata layer and version pinning mechanism
3. Design provider contracts with governance hooks baked in

### For GOV Design Phase (Future)

1. Read **ARCHITECTURAL_UNDERSTANDING.md** → Section 4 (Batch H → GOV flow)
2. Understand governance envelope structure from H.4 deliverables
3. Design audit hooks and sealing mechanisms

### For DX Implementation Phase (Future)

1. Read **ARCHITECTURAL_UNDERSTANDING.md** → Section 4 (Batch H → DX flow)
2. Understand IR structure and navigability
3. Plan debugger UI based on IR schema

---

## 📋 DECOR Analysis Summary

### Designs (Must Answer)
1. **Assembly Inheritance:** Can assemblies inherit? What flows down?
2. **Scena Merging:** Conflict resolution strategy (first-wins, error, override)?
3. **Governance Envelope:** What metadata gets sealed? When?
4. **Round-Trip:** Textual or semantic equivalence?

### Extensions (Nice-to-Have)
1. Persona qualifier composability
2. Provider binding scope (assembly/scena/stage)
3. Metadata propagation policy

### Constraints (MUST-HAVE)
1. No grammar changes
2. Backward compatibility (all CIET files parse/lower)
3. Deterministic lowering (no randomization)
4. Single-node only (distributed deferred to v1.1+)

### Opportunities
1. Governance hook scaffolding (pre-design for GOV)
2. Provider versioning infrastructure (extensible for ECOS)
3. Metadata sealing groundwork (prepare for GOV audit seals)
4. Replay validation infrastructure (IR must be hashable)

### Risks (Mitigations in Place)
1. Round-trip lossy → Divergence: Accept semantic equivalence, test semantics
2. Persona conflicts → Binding breaks: Define clear conflict resolution
3. Metadata explosion → Storage issues: Be selective, compress metadata
4. Synthetic tests → Hidden bugs: Use real wired tests in H.5
5. Sanity tool gaps → Blocker: Fix tools in H.5
6. Grammar drift → Parse errors: Reconcile EBNF ↔ ANTLR4

---

## 🚀 Next Steps (Immediate)

### Before H.1 Begins
- [ ] Calum: Answer 4 critical design questions (ARCHITECTURAL_UNDERSTANDING.md section 8)
- [ ] GC: Review both documents and ask clarifying questions
- [ ] Team: Prepare Chord test fixtures and sanity tool

### H.1 Kickoff (Tomorrow)
- [ ] GC: Design Assembly grammar and AST
- [ ] GC: Implement Assembly lowering rules
- [ ] GC: Build H.1 test suite (real wired tests)
- [ ] GC: Document Assembly semantics

### Weekly Checkpoints
- [ ] Monday: Review blockers and DECOR risks
- [ ] Wednesday: Design decisions recorded in session log
- [ ] Friday: Test coverage and timeline adjustments

---

## 📝 Related Documentation

| Document | Location | Purpose |
|----------|----------|---------|
| **RC-0 Roadmap** | `docs/deliverables/rc-0/RC-0_ROADMAP.md` | ECOS/GOV/DX vision |
| **Session Log** | `conversation_history/HITL-3-Batch-H/HITL-3-BATCH-H-SESSION-LOG.md` | Progress tracking |
| **Batch G Summary** | `conversation_history/BATCH-G/` | Previous tranche reference |
| **ADRs** | `docs/adr/` | Architecture decisions (0001–0027) |

---

## 📚 Glossary

| Term | Meaning |
|------|---------|
| **Batch H** | Assembly → Scena → IR → EffectiveIR lowering pipeline |
| **Assembly** | High-level declarative persona definitions |
| **Scena** | Persona-scoped execution graph (stages, transitions, tools) |
| **IR** | Normalized intermediate representation (stage IR, with blocks) |
| **EffectiveIR** | Runtime-ready representation with governance envelope sealed |
| **Governance Envelope** | Metadata structure capturing versioning, audit hooks, sealing |
| **Lowering** | Transformation: Assembly → Scena → IR → EffectiveIR |
| **Determinism** | Property: identical inputs + versions = identical outputs, always |

---

## ✨ Architectural Principles

1. **Determinism First** — All lowering must be deterministic
2. **Metadata Preservation** — All decisions flow through to EffectiveIR
3. **Backward Compatibility** — No breaking changes to existing files
4. **Single-Node MVP** — Distributed features deferred to v1.1+
5. **Governance-Ready** — Pre-design envelope so GOV doesn't retrofit
6. **Real Tests** — Use wired tests, not synthetic mocks

---

## 🎯 Readiness Status

**✅ Ready to Begin Batch H.1**

- [x] Preconditions met (CIET complete, Batch G complete, grammar frozen)
- [x] Known issues identified and planned for H.5
- [x] DECOR analysis complete
- [x] Architecture clarity achieved
- [x] Handoff documentation ready

---

**Document Status:** Ready for Batch H.1 Kickoff  
**Prepared By:** Tech Lead (Calum)  
**For:** GC Agent & Batch H Team  
**Date:** 2026-09-17

