# H.2 Defaults Registry Unification Decision

**Date:** 2026-09-17  
**Context:** Integration opportunity discovered during H.2 completion  
**Status:** Ready for Tech Lead decision  
**Recommendation:** Option A (Defer, Document, Plan Phase-Based Unification)

---

## 🎯 Three Options Analyzed

### Option A: Keep H.2 Separate, Defer Unification (RECOMMENDED)

**Action:**
1. Keep current PersonaMetadataValidator implementation ✅
2. Add D9 to H.2-DEFERRED-DECISIONS.md ✅
3. Document unification plan for H.4/Post-RC ✅

**Pros:**
- ✅ Zero changes to H.2 (proven stable, 62/62 tests)
- ✅ Minimal risk (no refactoring)
- ✅ Clean scope boundary (H.2 = persona inheritance, not registry unification)
- ✅ Allows DefaultsRegistry to be extended independently of H.2
- ✅ Can be done post-RC when more context exists

**Cons:**
- ⚠️ Temporary duplication (two defaults loading mechanisms)
- ⚠️ Defers architectural cleanup
- ⚠️ Users need to understand both systems (temporarily)

**Timeline:** Implement after H.3, likely in H.4 or post-RC

**Effort:** TBD (estimated 1-2 person-days when done)

---

### Option B: Refactor H.2 Now (Alternative)

**Action:**
1. Extend DefaultsRegistry with persona.metadata namespace
2. Refactor PersonaMetadataValidator to use get_defaults()
3. Update tests to verify registry integration
4. All within H.2 scope

**Pros:**
- ✅ Cleaner architecture immediately
- ✅ Single registry pattern established
- ✅ Fewer moving parts long-term
- ✅ Better aligned with existing code patterns

**Cons:**
- ⚠️ Adds scope to H.2 (currently 100% complete)
- ⚠️ Requires changes to chord/defaults.py (broader impact)
- ⚠️ Needs deeper understanding of DefaultsRegistry usage
- ⚠️ Risk of breaking existing defaults system
- ⚠️ ~3-4 hours of work (refactoring + testing)

**Timeline:** Do now, extend Phase 6 of H.2

**Effort:** Estimated 3-4 person-hours

---

### Option C: Hybrid (Compromise)

**Action:**
1. Keep H.2 implementation as-is (no refactoring)
2. Add "prep work" in chord/defaults.py for future extension
3. Document integration path clearly
4. Create minimal integration test (template only)

**Pros:**
- ✅ Zero breaking changes to H.2 or existing systems
- ✅ Lays groundwork for future unification
- ✅ Good for team knowledge sharing
- ⚠️ Deferred complexity (not full unification)

**Cons:**
- ⚠️ Half-baked solution (not fully integrated)
- ⚠️ Extra work without full benefit
- ⚠️ Still has temporary duplication

**Timeline:** Do now as light-weight extension

**Effort:** Estimated 1-2 person-hours

---

## 📊 Decision Matrix

| Factor | Option A | Option B | Option C |
|--------|----------|----------|----------|
| **H.2 Risk** | ✅ Minimal | ⚠️ Medium | ✅ Minimal |
| **Architecture Quality** | ⚠️ Deferred | ✅ Immediate | ⚠️ Partial |
| **Scope Creep** | ✅ None | ⚠️ Moderate | ⚠️ Light |
| **Timeline** | ✅ H.4+ | ⚠️ Now | ✅ Now |
| **Effort** | ✅ Later | ⚠️ 3-4h | ✅ 1-2h |
| **Breaking Changes** | ✅ None | ✅ None | ✅ None |
| **User Impact** | ⚠️ Deferred | ✅ Improved | ⚠️ Unchanged |
| **Documentation** | ✅ Complete | ✅ Complete | ✅ Complete |
| **Testing** | ✅ Sufficient | ✅ Full | ✅ Partial |

---

## 🎬 What To Do Next

### If You Choose Option A (RECOMMENDED)
1. ✅ Add D9 to H.2-DEFERRED-DECISIONS.md
2. ✅ Publish H.2-DEFAULTS-REGISTRY-INTEGRATION-ANALYSIS.md
3. ✅ Mark H.2 as COMPLETE
4. 📋 Create issue for post-RC unification
5. 🚀 Proceed to H.3

**No code changes needed now.**

### If You Choose Option B
1. ⚠️ Extend DefaultsRegistry in chord/defaults.py
2. ⚠️ Refactor PersonaMetadataValidator to integrate
3. ✅ Re-run all 62 tests
4. ✅ Update documentation
5. 🚀 Proceed to H.3 after integration validated

**Estimated 3-4 hours of work.**

### If You Choose Option C
1. ✅ Add "prep methods" to chord/defaults.py (template)
2. ✅ Create integration test template (not implemented, just comments)
3. ✅ Add D9 with more detail on prep work
4. 🚀 Proceed to H.3

**Estimated 1-2 hours of work.**

---

## 💡 My Recommendation

### **Option A: Defer to Post-RC**

**Reasoning:**

1. **H.2 is proven stable:**
   - 62/62 tests passing
   - 8/8 design decisions locked
   - 12/12 acceptance criteria met
   - Backward compatible with H.1
   - No reason to refactor working code

2. **Unification requires broader context:**
   - Need to understand full DefaultsRegistry usage
   - May affect other systems (H.4 governance, etc.)
   - Better to do when H.3 and H.4 scope is known
   - Less risky to do in post-RC phase

3. **Clean separation of concerns:**
   - H.2 = Persona inheritance semantics ✅ DONE
   - Registry unification = Broader architecture issue
   - Don't mix them; keep H.2 focused

4. **User experience is already good:**
   - `~/.chorais/defaults.json` works perfectly
   - Minor Chord support enabled
   - Org policies supported
   - No user pain point to fix immediately

5. **Deferred decisions are healthy:**
   - D9 documents the opportunity clearly
   - Phase-based approach allows learning from H.3/H.4
   - Post-RC gives time for thoughtful design
   - Isn't technical debt; it's **planned architecture work**

---

## 📝 Implementation If You Choose Option A

**Add to H.2-DEFERRED-DECISIONS.md:**

```markdown
### D9: Defaults Registry Unification → **H.4 or Post-RC**

**What was deferred:**
Persona metadata defaults currently loaded via PersonaMetadataValidator._load_registry_defaults()
from ~/.chorais/defaults.json (JSON format, isolated implementation).

Existing DefaultsRegistry (chord/defaults.py) already supports namespaced structure
(governance, scena, chorus, memory, cluster, assembly) and singleton pattern.

**Proposal:** Unify into single system:
1. Add "persona.metadata" namespace to DefaultsRegistry
2. Load from chorais.yaml (project + user home ~/.chorais/config.yaml)
3. Support both JSON (backward compat) and YAML (preferred)
4. Maintain current 3-tier hierarchy (explicit → registry → built-in)

**Why defer?**
- H.2 scope = persona inheritance only; registry unification is broader architecture
- DefaultsRegistry changes affect other components; requires coordination
- Current implementation already supports org policies + user home config
- Can be done post-RC without breaking H.2 or user workflows
- More context available after H.3 and H.4 design complete

**Handoff details in:** docs/deliverables/HITL-3-BatchH/H.2-DEFAULTS-REGISTRY-INTEGRATION-ANALYSIS.md

**Effort estimate:** 1-2 person-days (after H.3)
```

---

## ⏱️ Timeline Impact

### Option A (DEFER)
```
H.2: COMPLETE ✅ (no changes)
  ↓
H.3: Scena merge semantics (planned)
  ↓
H.4: Governance envelope (planned)
  ↓
Post-RC: Registry unification (deferred D9)
```

### Option B (REFACTOR NOW)
```
H.2: Extended (add DefaultsRegistry integration, 3-4 hours)
  ↓
H.3: Scena merge semantics (planned)
  ↓
H.4: Governance envelope (planned)
  ↓
Post-RC: Polish, complete unification
```

---

## 🎯 Final Recommendation

**I recommend Option A: Defer to Post-RC**

**Why:**
1. ✅ H.2 is stable and complete (no need to refactor)
2. ✅ Low user pain (defaults system works well now)
3. ✅ Allows thoughtful design (more context after H.3/H.4)
4. ✅ Reduces H.2 scope creep
5. ✅ Documented as D9 for future reference
6. ✅ Maintains architectural separation

**Next action:**
1. Add D9 to H.2-DEFERRED-DECISIONS.md
2. Publish H.2-DEFAULTS-REGISTRY-INTEGRATION-ANALYSIS.md
3. Mark H.2 as FINAL and move to H.3

---

## 📞 Questions for Tech Lead

1. **Does this align with your architectural vision for the registry system?**
2. **Would you prefer the unification to happen before or after RC?**
3. **Are there other DefaultsRegistry-related work I should be aware of?**
4. **Should we create a GitHub issue for post-RC unification tracking?**

---

## ✅ If Approved, Do Now

1. Add D9 to H.2-DEFERRED-DECISIONS.md ✅
2. Keep H.2-DEFAULTS-REGISTRY-INTEGRATION-ANALYSIS.md in deliverables ✅
3. Mark H.2 as FINAL ✅
4. Proceed to H.3 ✅

---

**Document Status:** Ready for approval  
**Recommendation:** Option A (Defer, Document as D9, Proceed to H.3)  
**Awaiting:** Tech Lead decision

---

**Created by:** GC (Agent)  
**For:** Calum Shaw-Mackay (Tech Lead)  
**Date:** 2026-09-17
