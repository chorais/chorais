# HITL-3 Batch H — Complete Planning Index
## All Documents, Decisions, and Resources in One Place

**Date:** 2026-09-17  
**Scope:** Full Batch H planning (H.1–H.6), with H.1 ready for immediate implementation  
**Status:** ✅ All planning complete; H.1 execution can begin any time

---

## 📚 Documentation Structure

### Level 1: Executive Summary (Start Here)
| Document | Length | Purpose |
|----------|--------|---------|
| **This index** | ~500 lines | Navigate all Batch H resources |
| `HITL-3-BATCH-H-SESSION-LOG.md` | 217 lines | Top-level overview + timeline |
| `H.1-READY-TO-EXECUTE.md` | ~300 lines | H.1 status + final confirmation |

### Level 2: Strategic Planning
| Document | Length | Purpose |
|----------|--------|---------|
| `00-SESSION-OPENER.md` | ~200 lines | Batch H framing + purpose |
| `01-DECOR-ANALYSIS.md` | 541 lines | Design/Extension/Constraint/Opportunity/Risk analysis |
| `ARCHITECTURAL-UNDERSTANDING-ECOS-GOV-DX-RC.md` | ~400 lines | Three-branch context (ECOS/GOV/DX) + RC-0 definition |

### Level 3: H.1 Design & Implementation
| Document | Length | Purpose |
|----------|--------|---------|
| `H.1-DESIGN-CLARIFICATION.md` | 288 lines | H.1 prompt response + scope clarification |
| `H.1-IMPLEMENTATION-PLAN.md` | 186 lines | 7-phase high-level implementation plan |
| `H.1-IMPLEMENTATION-SESSION-KICKOFF.md` | ~700 lines | 10-phase detailed runbook (THE PLAYBOOK) |

---

## 🎯 Quick Navigation

### "I want to understand Batch H at a glance"
→ Read `HITL-3-BATCH-H-SESSION-LOG.md` (5 min)

### "I want to understand what ECOS/GOV/DX mean"
→ Read `ARCHITECTURAL-UNDERSTANDING-ECOS-GOV-DX-RC.md` (15 min)

### "I want to understand H.1 design decisions"
→ Read `H.1-DESIGN-CLARIFICATION.md` (10 min)

### "I'm ready to implement H.1 and want the playbook"
→ Read `H.1-IMPLEMENTATION-SESSION-KICKOFF.md` (20 min)  
→ Then start Phase 1

### "I want to understand all the risks and design choices"
→ Read `01-DECOR-ANALYSIS.md` (30 min)

### "I need to make a decision about persona inheritance or governance"
→ Grep for the specific topic in `01-DECOR-ANALYSIS.md` or `H.1-DESIGN-CLARIFICATION.md`

---

## ✅ Key Decisions Already Made

### Assembly Grammar & Scope
| Decision | Value | Rationale |
|----------|-------|-----------|
| Assembly contains | Personas + Scenas only | Minimal scope for H.1 |
| Persona inheritance | Child overrides parent | Deterministic, fail-fast |
| Scena definition | Both definition + reference | Flexible, no grammar redesign |
| Metadata validation | Permissive (any key) | Strict validation in H.2+ |
| Round-trip format | Immutable dataclass | Type-safe, auditable, deterministic |

### Error Handling
| Error Type | Detection | Message |
|-----------|-----------|---------|
| Missing parent persona | Name lookup fails | "Persona X extends undefined persona Y" |
| Circular inheritance | Graph traversal | "Circular inheritance: A → B → ... → A" |
| Invalid metadata key | Whitelist check | (deferred to H.2) |
| Duplicate scena name | Name set conflict | "Duplicate scena name X in assembly" |

### Lowering Output Format
```python
AssemblyIR {
    name: str
    version: str
    personas: dict[str, PersonaIR]  # deterministic ordering
    scenas: dict[str, ScenaIR]      # deterministic ordering
}

PersonaIR {
    name: str
    extends: Optional[str]
    metadata: dict[str, Any]  # normalized, validated
}

ScenaIR {
    name: str
    version: str
    stages: dict[str, StageIR]          # existing from Batch G
    persona_metadata: dict[str, Any]    # inherited from Assembly
}
```

---

## 🔗 Batch H.1 Deliverables (Pre-Defined)

### Code Deliverables
- [ ] Assembly AST nodes (AssemblyAST, PersonaAST, PersonaMetadataAST)
- [ ] Assembly grammar integration (EBNF + ANTLR4)
- [ ] Persona resolution module (persona_resolution.py)
- [ ] Scena normalization module (scena_normalization.py)
- [ ] Assembly → AssemblyIR lowering (assembly_to_ir.py)
- [ ] Error handling + validation
- [ ] 40+ tests (parsing, AST, lowering, errors, round-trip)

### Documentation Deliverables
- [ ] BATCH-H.1-ASSEMBLY-GRAMMAR.md
- [ ] BATCH-H.1-ASSEMBLY-AST.md
- [ ] BATCH-H.1-ASSEMBLY-LOWERING.md
- [ ] HITL-3-BATCH-H.1-SESSION-LOG.md (updated with progress)

### Acceptance Criteria
- [ ] ✅ Assembly grammar working
- [ ] ✅ Assembly AST complete
- [ ] ✅ Persona inheritance working (child overrides parent)
- [ ] ✅ Persona metadata merging working
- [ ] ✅ Scena normalization working
- [ ] ✅ Assembly → AssemblyIR lowering deterministic
- [ ] ✅ Error handling complete (4 error types)
- [ ] ✅ 40+ tests passing (real wired tests, not synthetic)
- [ ] ✅ chord-sanity tests/ 100% passing
- [ ] ✅ chord-test-all 100% passing
- [ ] ✅ Zero breaking changes (all existing Chord files work)
- [ ] ✅ Zero grammar changes (additive only)
- [ ] ✅ Documentation complete

---

## 📅 Batch H Full Timeline

| Phase | Owner | Duration | Status |
|-------|-------|----------|--------|
| **H.1: Assembly** | GC | 5–7 days | ⬜ Ready to start |
| **H.2: Persona** | GC | 5–7 days | ⬜ Blocked on H.1 |
| **H.3: Scena Merge** | GC | 5–7 days | ⬜ Blocked on H.2 |
| **H.4: EffectiveIR** | GC | 5–7 days | ⬜ Blocked on H.3 |
| **H.5: Round-Trip** | GC | 5–7 days | ⬜ Blocked on H.4 |
| **H.6: Completion** | GC | 2–3 days | ⬜ Blocked on H.5 |
| **Total** | | 4–6 weeks | ⬜ On critical path |

**Critical path:** H.1 → H.2 → H.3 → H.4 → H.5 → H.6 (sequential, not parallel)

---

## 🏗️ How Batch H Enables ECOS/GOV/DX

```
Batch H Output (Stable)
├─ AssemblyIR schema
├─ EffectiveIR metadata layer
├─ Governance envelope structure
├─ Round-trip equivalence proofs
└─ Error taxonomy

Used by ECOS Design:
├─ Provider versioning pinned at EffectiveIR level
├─ Plugin contracts match AssemblyIR structure
├─ Registry metadata follows Batch H patterns
└─ Governance hooks follow Batch H envelope

Used by GOV Design:
├─ Audit seals wrap EffectiveIR structures
├─ Metadata layer supports provenance fields
├─ Error taxonomy enables governed error handling
└─ Round-trip proofs validate determinism

Used by DX Implementation:
├─ IDE understands frozen grammar (from Batch G)
├─ Debugger understands IR schema (from Batch H)
├─ CLI tools use AssemblyIR for execution
└─ Trace viewer renders EffectiveIR + governance envelope
```

---

## 🚨 Known Risks & Mitigations

### High-Risk Items (Must Watch)
| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|-----------|
| Grammar drift (EBNF ↔ ANTLR4) | HIGH | Parsing breaks | Regenerate G4, verify equivalence |
| Metadata loss during lowering | HIGH | Non-determinism | Test preservation end-to-end |
| Round-trip non-equivalence | MEDIUM | Failed H.5 tests | Early wired tests of round-trip |

### Medium-Risk Items (Monitor)
| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|-----------|
| Persona conflict resolution ambiguity | MEDIUM | Silent bugs | Strict error handling, fail-fast |
| Scena merge semantics undefined (H.3) | MEDIUM | H.3 blocked | Document assumptions in H.1 |
| Synthetic tests hide bugs | MEDIUM | Integration failure | Wired tests only, no mocks |

### Low-Risk Items (Plan For)
| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|-----------|
| Implementation scope creep | LOW | Timeline slip | Strict H.1 scope (personas + scenas) |
| Performance degradation | LOW | Runtime slow | Profile after each phase |

---

## 📞 When to Escalate

During H.1 implementation, escalate to Calum if:

1. **Grammar ambiguity discovered** (EBNF unclear, G4 divergent)
2. **Design question arises** (not covered in H.1 prompt or design docs)
3. **Test coverage gap** (synthetic test discovered, can't make wired)
4. **Timeline risk** (phase taking 2x estimated time)
5. **Blocker on existing infrastructure** (AST nodes don't extend, lowering infrastructure absent, etc.)

**Otherwise:** Proceed per playbook, update session log after each phase.

---

## 💾 Session Log Maintenance Schedule

- [ ] **After Phase 1:** Record grammar findings
- [ ] **After Phase 2:** Record EBNF confirmation/updates
- [ ] **After Phase 3:** Record parser regeneration status
- [ ] **After Phase 4:** Record AST node designs
- [ ] **After Phase 5:** Record persona resolution logic
- [ ] **After Phase 6:** Record scena normalization logic
- [ ] **After Phase 7:** Record lowering algorithm
- [ ] **After Phase 8:** Record test coverage + any synthetic tests converted
- [ ] **After Phase 9:** Record documentation quality + examples
- [ ] **After Phase 10:** Record sanity tool validation + final status

**Final update:** Complete H.1 summary + handoff to H.2

---

## 🎯 Success = All Criteria Passing

H.1 is **DONE** when:

1. ✅ Assembly grammar working (parses valid/invalid, gives clear errors)
2. ✅ Assembly AST complete (all nodes defined, constructors work)
3. ✅ Persona inheritance working (child overrides parent, validates)
4. ✅ Persona metadata merging working (merge + validate + defaults)
5. ✅ Scena normalization working (metadata attached, refs validated)
6. ✅ Assembly → AssemblyIR lowering working (deterministic output)
7. ✅ Error handling working (4 error types detected, clear messages)
8. ✅ Test suite passing (40+ tests, real wired tests)
9. ✅ chord-sanity tests/ passing 100%
10. ✅ chord-test-all passing 100%
11. ✅ Zero breaking changes (all existing Chord files work)
12. ✅ Zero grammar changes (additive only)
13. ✅ Documentation complete (3 design docs + session log)

---

## 📋 Pre-Implementation Checklist (Before Phase 1)

- [ ] Have access to `/Users/calum.shaw-mackay/dev/chorais`
- [ ] Have terminal ready with `cd` access
- [ ] Have read `H.1-READY-TO-EXECUTE.md` (5 min)
- [ ] Have read `H.1-IMPLEMENTATION-SESSION-KICKOFF.md` (20 min)
- [ ] Understand 10 phases (can reference runbook while implementing)
- [ ] Know success criteria (can self-check after each phase)
- [ ] Have folder structure for: tests/fixtures/assembly/, chord/lowering/assembly_*, etc.
- [ ] Understand existing AST patterns (read chord/parser/ast.py)
- [ ] Understand existing lowering patterns (read chord/lowering/ir_lowering.py or similar)

---

## 🚀 How to Start

**Step 1:** Read this index (5 min)  
**Step 2:** Read `H.1-READY-TO-EXECUTE.md` (10 min)  
**Step 3:** Read `H.1-IMPLEMENTATION-SESSION-KICKOFF.md` (20 min)  
**Step 4:** Start Phase 1 (examine Assembly grammar)

**Phase 1 command:**
```bash
cd /Users/calum.shaw-mackay/dev/chorais
grep -n "AssemblyDecl" spec/chord.ebnf
# Then explore related rules...
```

**Estimated total:** 35–40 min planning + first 1 hour of execution = ready to deliver H.1 in 5–7 days.

---

## 📍 Master File Locations

```
/Users/calum.shaw-mackay/dev/chorais/

Documentation (conversation_history):
├── HITL-3-BATCH-H/
│   ├── 00-SESSION-OPENER.md
│   ├── 01-DECOR-ANALYSIS.md
│   ├── H.1-DESIGN-CLARIFICATION.md
│   ├── H.1-IMPLEMENTATION-PLAN.md
│   ├── H.1-IMPLEMENTATION-SESSION-KICKOFF.md ← START HERE
│   ├── H.1-READY-TO-EXECUTE.md
│   ├── HITL-3-BATCH-H-SESSION-LOG.md
│   └── HITL-3-BATCH-H-INDEX.md ← THIS FILE
│
Documentation (deliverables):
├── ARCHITECTURAL-UNDERSTANDING-ECOS-GOV-DX-RC.md

Code to Extend:
├── spec/chord.ebnf (source of truth for grammar)
├── chord/grammar/Chord.g4 (ANTLR4 grammar)
├── chord/parser/ast.py (extend with Assembly AST nodes)
├── chord/lowering/ (add assembly_lowering.py here)
├── tests/test_assembly_*.py (create test suite)
└── tests/fixtures/assembly/ (create Chord fixtures for testing)
```

---

## ✨ Final Status

**🟢 BATCH H.1 READY TO EXECUTE**

All planning complete. All decisions recorded. All success criteria defined. All playbooks written.

**No blockers. Ready to start.**

---

**Prepared by:** GC (Agent) + Calum (Tech Lead)  
**Date:** 2026-09-17  
**Status:** ✅ Complete Planning, Ready for Execution

---

## Next Document to Read

After this index:
1. **H.1-READY-TO-EXECUTE.md** (final confirmation before Phase 1)
2. **H.1-IMPLEMENTATION-SESSION-KICKOFF.md** (the detailed playbook)

Then start Phase 1.

**Estimated time to first code line:** 45 min (planning + setup)

---

**Ready to begin?**
