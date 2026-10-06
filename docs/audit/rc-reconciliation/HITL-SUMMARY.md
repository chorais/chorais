# HITL Private Developer Tranche — Summary & Quick Start

**Generated:** 2026-09-17  
**Your Role:** Single-instance developer acceptance testing  
**Duration:** 2-3 weeks, ~70 hours effort  
**Outcome:** Local CLI validation + defect discovery → RC decision

---

## 🎯 What You're Doing

You're running **HITL acceptance testing** — testing Chorais locally as a developer to ensure advertised CLI tools and startup commands actually work as documented.

This is NOT about distributed systems or fancy features. It's about:
- ✅ Do the CLI commands in the README actually work?
- ✅ Can I configure Chorais locally with ~/.chorais/config.yaml?
- ✅ Can I run cognition with ollama provider?
- ✅ Are the tests actually testing real behavior or just mocking data?

---

## 🚨 Critical Finding: chord-sanity Bug

### The Issue

Running `chord-sanity` on test files that **don't have an explicit scena declaration** fails with:

```
Error: Failed to build IR: not a scena declaration
```

But the system **should auto-generate a default scena** for backward compatibility.

### The Root Cause

**The code HAS the fix** (`chord/bootstrap/chord_to_scena.py` lines 225-236):

```python
if not file_ir.scenas:
    # Backward compatibility: generate a default scena if none declared
    default_scena = _generate_default_scena(file_ir)
    scena_ir = default_scena
```

**But `chord_sanity.py` doesn't use this bridge.** It directly calls the IR builder without the fallback.

### Your First Task (1-2 days)

Fix `chord/tools/chord_sanity.py` to use the default scena generator. See Phase 1 in **HITL-TRANCHE-PLAN.md** for exact code changes.

**After fix:**
```bash
python -m chord.tools.chord_sanity tests/fixtures/expansions/valid/
# Result: assembly_defaults.chord should PASS
```

---

## 📋 5-Phase Work Plan

| Phase | Task | Effort | Blocker? | Details |
|-------|------|--------|----------|---------|
| **1** | Fix chord-sanity default scena | 1-2 days | ❌ No | HITL-TRANCHE-PLAN.md § Phase 1 |
| **2** | Setup ~/.chorais config system | 3-5 days | ❌ No | Config loader + ollama defaults |
| **3** | Cognition integration tests | 5-7 days | ❌ No (parallel with 2) | Real wired tests, not synthetic |
| **4** | CLI command validation | 3-5 days | ❌ No (parallel with 3) | Verify all README commands work |
| **5** | Defect discovery (ongoing) | Per issue | ✅ Yes | Drives RC decisions |

**Total:** ~70 hours, 2-3 weeks

---

## ✅ Success Criteria for Tranche Completion

- [ ] chord-sanity passes on all `tests/fixtures/expansions/valid/` files
- [ ] ~/.chorais/config.yaml auto-creates with ollama defaults
- [ ] `python -m cognition.cli --query "test" --provider ollama` works
- [ ] 10+ real integration tests pass (not synthetic)
- [ ] All advertised CLI commands from README work
- [ ] Presence dashboard starts and shows metrics
- [ ] 0 Critical defects blocking local development
- [ ] Defect list documented with RC impact

---

## 🔧 Where to Start

### Step 1: Understand the Problem (30 mins)

Read these sections in **HITL-TRANCHE-PLAN.md**:
1. "Analysis: The chord-sanity / Default Scena Issue" (root cause)
2. "Phase 1: Fix chord-sanity Tool" (exact code changes)

### Step 2: Make the Fix (1-2 hours)

Edit `chord/tools/chord_sanity.py`:
1. Import `_generate_default_scena`
2. Modify IR builder section (lines 95-106)
3. Add fallback for missing scena

### Step 3: Test the Fix (30 mins)

```bash
python -m chord.tools.chord_sanity tests/fixtures/expansions/valid/
```

Expected: `assembly_defaults.chord` should pass.

### Step 4: Phase 2 — Configuration (Next 3-5 days)

- Create `~/.chorais/config.yaml` schema (copy from HITL-TRANCHE-PLAN.md)
- Implement `chorais/config/loader.py` (copy template from plan)
- Update cognition CLI to use config
- Write tests for config system

### Step 5: Phase 3 — Integration Tests (Parallel, 5-7 days)

- Create `tests/integration/test_cognition_e2e_pipeline_x5540.py` (copy template)
- Add CLI integration tests
- Verify real behavior, not synthetic data

### Step 6: Phase 4 — CLI Validation (Parallel, 3-5 days)

- Test all commands: `chord run`, `chord test`, `chord explain`, etc.
- Test `sutarti exec --query`
- Test presence dashboard startup
- Document any failures

### Step 7: Phase 5 — Defect Discovery (Ongoing)

- Use `docs/audits/hitl-defects-discovery.md` template
- Log all issues you discover
- Mark whether each blocks RC or is deferred to v1.1

---

## 📊 Key Files & Locations

| File | Purpose | Status |
|------|---------|--------|
| `docs/audits/rc-reconciliation/HITL-TRANCHE-PLAN.md` | Full phase-by-phase breakdown | ✅ Ready |
| `chord/tools/chord_sanity.py` | Tool to fix (Phase 1) | 🔧 To be fixed |
| `chorais/config/loader.py` | Config system (Phase 2) | 📝 Template in plan |
| `tests/integration/test_cognition_e2e_pipeline_x5540.py` | Real integration tests (Phase 3) | 📝 Template in plan |
| `docs/audits/hitl-defects-discovery.md` | Defect tracking | 📝 Create as issues arise |

---

## 🎯 What "Real Wired Tests" Means

### ❌ Synthetic Test (Current Problem)

```python
def test_cognition_invoke():
    # Build fake data structures
    request = {"query": "test", "model": "llama2"}
    expected = {"response": "expected output"}
    
    # Compare shapes, never call actual code
    self.assertEqual(request["query"], "test")
    self.assertEqual(expected["response"], "expected output")
    # ← This tests nothing real
```

### ✅ Real Wired Test (What You'll Write)

```python
def test_cognition_invoke_with_real_request():
    # Create REAL request object
    request = CognitionInvokeRequest(
        persona_id="test_persona",
        query="What is the capital of France?",
        model="llama2",
    )
    
    # Mock ONLY the provider boundary (not subject-under-test)
    with patch('cognition.providers.ollama.OllamaProvider.invoke') as mock:
        mock.return_value = {"response": "Paris."}
        
        # Invoke ACTUAL cognition engine code
        response = self.runtime.invoke(request)
        
        # Verify ACTUAL response structure
        self.assertIn("response", response)
        self.assertEqual(response["response"], "Paris.")
    # ← This tests real code paths
```

**Key difference:** Mock the **provider boundary**, not the **subject-under-test**.

---

## 🚀 Expected Outcomes

### What You'll Discover

1. **Chord-sanity bug** — Already identified; fixable in Phase 1
2. **Configuration missing** — System has no ~/.chorais support yet; you'll add it
3. **Synthetic tests** — 90% of cognition tests are fake; you'll write real ones
4. **CLI gaps** — Some advertised commands may not work as documented
5. **Defects** — Things that break, error messages that confuse, missing features

### What You'll Deliver

1. ✅ Fixed chord-sanity tool (all test files pass)
2. ✅ ~/.chorais configuration system (auto-creates on first run)
3. ✅ Real cognition integration tests (10+, testing actual code)
4. ✅ Validated CLI commands (all README commands verified working)
5. ✅ Defect report (RC blockers vs v1.1 deferral)

### What Happens Next

- **If defects are minor:** RC-ready, proceed to next tranche
- **If defects are blockers:** RC scope adjustment, deferral decisions
- **If distributed features needed:** Decision to implement or defer to v1.1

---

## 🤔 FAQ

### Q: Do I need to implement the cognition engine?

**A:** No. It's stubbed (returns NotImplementedError). You're writing tests that verify the **shell** works (request → response structure), with mocked provider at the boundary.

### Q: What if I find the ollama provider isn't installed?

**A:** That's fine — document it as a defect. Add to ~/.chorais setup docs. Not a blocker (it's local optional).

### Q: Should I fix distributed registry issues now?

**A:** No. Scope is **single-instance local only**. Distributed issues are deferred.

### Q: What if a CLI command doesn't work?

**A:** Log it in defect report with reproduction steps. Mark severity (Critical / High / Medium / Low). Let RC planning decide if it blocks release.

### Q: How do I know when a phase is done?

**A:** All tests pass (real tests, not synthetic). Commands work as documented. No Critical defects blocking that phase.

---

## 📞 Next Steps

1. **Read HITL-TRANCHE-PLAN.md** carefully (834 lines, ~30 mins)
2. **Start Phase 1** — Fix chord-sanity (1-2 days)
3. **Run chord-sanity after fix**
4. **Proceed to Phase 2** (parallel with 3 & 4)
5. **Log defects as you discover them**
6. **Complete tranche** — Defect report + RC impact assessment

---

**Status:** Ready to Execute  
**Owner:** You  
**Duration:** 2-3 weeks  
**Target Completion:** Early October 2026  
**RC Impact:** Defects discovered here may adjust release scope

---

**Questions?** See HITL-TRANCHE-PLAN.md for full details on each phase.

