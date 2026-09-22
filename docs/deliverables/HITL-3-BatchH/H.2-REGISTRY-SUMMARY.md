# 🎯 H.2 Defaults Registry Integration: Discovery & Decision Summary

**Date:** 2026-09-17  
**Discovery:** Existing DefaultsRegistry pattern in chord/defaults.py  
**Opportunity:** Unify H.2 persona metadata defaults with existing namespaced registry  
**Status:** Analyzed, Documented, Ready for Decision  

---

## What We Discovered

### Existing System: DefaultsRegistry (chord/defaults.py)
- Namespaced architecture (governance, scena, chorus, memory, cluster, assembly)
- Singleton pattern for global access
- Configuration-driven (chorais.yaml)
- Full structural defaults (not just metadata)
- Deterministic serialization

### H.2 Implementation: PersonaMetadataValidator
- Metadata-level granularity (persona metadata keys only)
- Type validation and conflict detection
- 3-tier default hierarchy
- User home directory support (~/.chorais/defaults.json)
- Injected keys tracking for audit

### The Insight
These are **conceptually the same thing**—a namespaced defaults system—but implemented separately:
- DefaultsRegistry is **broad scope** (all default structures)
- PersonaMetadataValidator is **narrow scope** (persona metadata only)
- They could be unified under one registry pattern

---

## Three Options Analyzed

### Option A: Keep Separate, Defer Unification (RECOMMENDED) ✅

**Do now:**
- Keep H.2 as-is (proven stable, 62/62 tests)
- Add D9 to deferred decisions log
- Document unification plan

**Do later:**
- Extend DefaultsRegistry with persona.metadata namespace (post-RC)
- Migrate from ~/.chorais/defaults.json to ~/.chorais/config.yaml (post-RC)

**Benefits:**
- ✅ Zero risk to H.2 (no refactoring)
- ✅ Clean scope boundary (H.2 = persona inheritance)
- ✅ Works perfectly now
- ✅ Allows better context for future unification

---

### Option B: Refactor H.2 Now (Alternative)

**Do now:**
- Extend DefaultsRegistry with persona.metadata namespace
- Refactor PersonaMetadataValidator to use get_defaults()
- Update tests

**Benefits:**
- ✅ Cleaner architecture immediately
- ✅ Single registry pattern established

**Concerns:**
- ⚠️ Adds scope to H.2 (currently 100% complete)
- ⚠️ Requires changes to chord/defaults.py
- ⚠️ ~3-4 hours of refactoring + testing

---

### Option C: Hybrid (Compromise)

**Do now:**
- Add "prep methods" to DefaultsRegistry (template)
- Create integration test template
- Document integration path

**Benefits:**
- ✅ Lays groundwork
- ✅ Low effort (1-2 hours)

**Concerns:**
- ⚠️ Half-baked solution
- ⚠️ Still has temporary duplication

---

## Recommendation: Option A ✅

**Why Option A is best:**

1. **H.2 is stable**
   - 62/62 tests passing
   - 8/8 design decisions locked
   - Backward compatible with H.1
   - No reason to refactor working code

2. **Unification is bigger than H.2**
   - Affects chord/defaults.py (shared by other components)
   - Requires understanding full DefaultsRegistry usage
   - Better done when H.3/H.4 scope is known

3. **Current system works well**
   - `~/.chorais/defaults.json` perfectly functional
   - Supports org policies
   - Supports user customization
   - No user pain points to fix immediately

4. **Deferred doesn't mean abandoned**
   - D9 documents the opportunity clearly
   - Unification can happen post-RC
   - Phase-based approach is healthy architecture practice
   - More learning from H.3/H.4 will inform design

5. **Low-risk timing**
   - Refactoring after RC is safer
   - Can be done in parallel with other work
   - Gives time for thoughtful design

---

## What This Means

### H.2 Status: UNCHANGED ✅
- No refactoring needed
- All 62 tests continue passing
- PersonaMetadataValidator._load_registry_defaults() stays as-is
- `~/.chorais/defaults.json` continues working
- All users' existing configurations work without migration

### Documentation: EXPANDED ✅
- H.2-DEFAULTS-REGISTRY-INTEGRATION-ANALYSIS.md (created)
- H.2-REGISTRY-DECISION.md (created)
- D9 added to H.2-DEFERRED-DECISIONS.md (updated)

### Future Work: PLANNED 📋
- Post-RC: Extend DefaultsRegistry with persona.metadata namespace
- Post-RC: Support ~/.chorais/config.yaml (YAML format)
- Post-RC: Implement user home override hierarchy
- Post-RC: Migration path from .json to .yaml
- Post-RC: Full registry unification testing

---

## Decision Checkpoints

### ✅ Technical Soundness
- Both systems are technically sound
- H.2 implementation is proven (62 tests passing)
- DefaultsRegistry is proven (existing production code)
- Unification is technically feasible (low-risk refactoring)

### ✅ User Impact
- Current users: Zero impact (no changes to H.2)
- Future users: Better UX (single config file)
- Migration path: Clear (documented in D9)
- Backward compatibility: Maintained (JSON stays supported)

### ✅ Architectural Alignment
- H.2 focuses on persona inheritance (in scope) ✅
- Registry unification is broader (out of scope) ⚠️
- Clean separation of concerns ✅
- Follows existing design patterns ✅

### ✅ Risk Assessment
- H.2 refactoring risk: Medium (touches chord/defaults.py)
- H.2 scope creep risk: Medium (adds ~3-4 hours work)
- Post-RC refactoring risk: Low (done carefully, with more context)
- User impact risk: Low (optional improvements, backward compatible)

---

## Documents Created

1. **H.2-DEFAULTS-REGISTRY-INTEGRATION-ANALYSIS.md**
   - Full analysis of both systems
   - Three options with pros/cons
   - Implementation plan for each
   - Reference documentation

2. **H.2-REGISTRY-DECISION.md**
   - Decision matrix comparing options
   - Timeline impact analysis
   - Recommendation with rationale
   - Next steps for each option

3. **H.2-DEFERRED-DECISIONS.md** (UPDATED)
   - Added D9: Registry unification
   - Updated status tracking
   - Updated cross-reference matrix

---

## Next Steps (By Option)

### If Option A is Approved ✅ (RECOMMENDED)

**Do immediately:**
1. ✅ Keep H.2 as-is (no changes)
2. ✅ Confirm D9 in deferred decisions log
3. ✅ Mark H.2 as FINAL
4. ✅ Move to H.3

**Effort:** 0 (no work needed)

**Timeline:** Now

---

### If Option B is Approved

**Do immediately:**
1. ⚠️ Extend DefaultsRegistry in chord/defaults.py
2. ⚠️ Refactor PersonaMetadataValidator
3. ✅ Re-run all 62 tests
4. ✅ Update documentation
5. ✅ Move to H.3

**Effort:** 3-4 person-hours

**Timeline:** Today/Tomorrow

---

### If Option C is Approved

**Do immediately:**
1. ✅ Add prep methods to chord/defaults.py (template)
2. ✅ Create integration test template
3. ✅ Add D9 with more detail on prep work
4. ✅ Move to H.3

**Effort:** 1-2 person-hours

**Timeline:** Today

---

## Questions for Decision

1. **Does this align with your architectural vision?**
   - Should we unify now or later?
   - Is post-RC the right time?

2. **Are there other DefaultsRegistry considerations I should know?**
   - Are other teams working on it?
   - Will H.4 governance work affect it?

3. **Should we create a GitHub issue for post-RC work?**
   - Track as epic?
   - Link to H.4 and GOV branches?

4. **Any concerns about temporary duplication?**
   - Is `~/.chorais/defaults.json` good enough short-term?
   - Or should we migrate to YAML now?

---

## Summary Table

| Aspect | Option A (Defer) | Option B (Refactor) | Option C (Hybrid) |
|--------|------------------|-------------------|-------------------|
| **H.2 Risk** | ✅ Minimal | ⚠️ Medium | ✅ Minimal |
| **Architecture** | ⚠️ Deferred | ✅ Immediate | ⚠️ Partial |
| **User Impact** | ✅ None (now) | ✅ Improved (now) | ✅ None (now) |
| **Effort** | ✅ 0h | ⚠️ 3-4h | ✅ 1-2h |
| **Timing** | ✅ Later | ⚠️ Now | ✅ Now |
| **Breaking Changes** | ✅ None | ✅ None | ✅ None |
| **Recommendation** | ✅ BEST | ⚠️ Good | ⚠️ OK |

---

## 🎉 Bottom Line

**Batch H.2 is complete and stable. We discovered an opportunity for future architectural improvement and have documented a clear path forward.**

- **Now:** Keep H.2 as-is, move to H.3 ✅
- **Later:** Unify registry system post-RC 📋

This is healthy architecture planning, not technical debt.

---

## Recommendation: **Option A**

**Status:** Ready for your approval

**What to do:**
1. Approve Option A (defer + document)
2. Confirm D9 in deferred decisions
3. Mark H.2 as FINAL
4. Proceed to H.3

---

**Prepared for:** Calum Shaw-Mackay (Tech Lead)  
**By:** GC (Agent)  
**Date:** 2026-09-17  
**Status:** Ready for decision
