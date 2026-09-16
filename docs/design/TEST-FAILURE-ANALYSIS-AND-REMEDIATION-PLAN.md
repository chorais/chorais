# Test Failure Analysis & Remediation Plan
**HITL-3 Batch G.6 - Full Test Suite Analysis**

**Date:** 2026-09-16  
**Total Test Results:** 15,127 tests  
**Pass Rate:** 98.9% (14,962 passed)  
**Failures to Fix:** 163 (122 failed + 41 errors)  
**Timeouts (Ignored):** 2

---

## Executive Summary

The test suite has a **98.9% pass rate**, which is excellent. However, the 163 failing/error tests fall into distinct categories, many of which appear to be related to:

1. **System Evolution** - Tests written against earlier versions of APIs/systems
2. **Missing Implementations** - Parser functions not exported, features not yet implemented
3. **API Drift** - Function signatures changed, parameters added/removed
4. **Legacy Test Infrastructure** - Tests using deprecated patterns or modules

The failures are **NOT distributed evenly** - they cluster around specific subsystems. This suggests targeted fixes in key areas can dramatically reduce overall failure count.

---

## Failure Distribution by Category

### By Error Type

| Error Type | Count | Severity | Root Cause |
|-----------|-------|----------|-----------|
| **AssertionError** | 71 | Medium | Logic/behavior mismatches |
| **Other** (Generic) | 67 | Low-High | Varies; needs analysis |
| **AttributeError** | 15 | High | Missing/changed attributes |
| **ValueError** | 5 | High | Invalid enum/data values |
| **TypeError** | 3 | High | Function signature changes |
| **ImportError** | 1 | Critical | Missing exports |
| **KeyError** | 1 | Medium | Changed data structure |

### By System/Module

| System | Failures | Priority | Impact |
|--------|----------|----------|--------|
| **Unit Tests** | 60 | HIGH | Core infrastructure |
| **MVP** | 42 | HIGH | Frontend/example code |
| **Parser/DSL** | 15 | CRITICAL | Chord language core |
| **Distributed** | 13 | HIGH | System scaling |
| **Cognition** | 11 | MEDIUM | AI/LLM features |
| **FastLane** | 9 | MEDIUM | Performance pipeline |
| **Web/Live** | 7 | MEDIUM | Real-time features |
| **Examples** | 4 | LOW | Documentation |
| **Governance** | 2 | MEDIUM | Policy enforcement |

---

## Detailed Analysis by Category

### 1. CRITICAL: Parser/DSL Failures (15 failures)

**Files Affected:**
- `tests/test_g5_timeout_semantics.py` (22 failed tests)
- `tests/test_g3_parallel_aggregate.py`
- `tests/test_g4_with_blocks.py`
- `tests/chord/ergonomics/test_ergonomics_xm5.py`
- And 11 more

**Root Causes:**

#### 1a. ImportError: Cannot Import Parser Functions
```
Error: ImportError: cannot import name 'parse_chord_text' from 'chord.parser'
File: tests/test_g5_timeout_semantics.py (22 tests fail)
```
**Analysis:** The parser module exists but functions are not exported in `__init__.py`

**Fix Required:**
- [ ] Verify `chord/parser/__init__.py` exports `parse_chord_text`, `parse_chord_file`
- [ ] If functions are named differently, update imports in test file
- [ ] Add these functions to `__all__` if missing

**Priority:** CRITICAL - Blocks entire G.5 timeout test suite

---

#### 1b. AssertionError: CLI Help Text Changed
```
Error: AssertionError: 'chord run path/to/file.chord' not found in usage text
File: tests/chord/ergonomics/test_ergonomics_xm5.py
```
**Analysis:** CLI help text has been updated but test expectations haven't

**Fix Required:**
- [ ] Review current CLI help output: `python3 -m chord --help`
- [ ] Update test assertions to match current help text
- [ ] Consider this test as regression prevention

**Priority:** HIGH - Part of DSL specification

---

#### 1c. AttributeError in DSL Components
Multiple tests in `test_g3_parallel_aggregate.py`, `test_g4_with_blocks.py`, etc.

**Common Pattern:** Object structure changed but tests expect old attributes

**Fix Required:**
- [ ] Review G.3 and G.4 DSL evolution documentation
- [ ] Update test fixtures to use current object structure
- [ ] Verify IR schema changes are reflected in tests

**Priority:** HIGH

---

### 2. HIGH: Unit/Infrastructure Tests (60 failures)

**Files Affected:** Distributed across many subsystems

**Common Root Causes:**

#### 2a. Mock/Stub Signature Changes (FastLane CLI Tests - 9 failures)
```
Error: TypeError: got an unexpected keyword argument 'generate_golden'
File: tests/fastlane/cli_unification/test_cli_unification_fastlane.py
```
**Analysis:** Test harness functions updated their signatures but test mocks weren't updated

**Fix Strategy:**
- [ ] Run: `grep -r "generate_golden" chord/ | grep -v ".pyc"`
- [ ] Update test mocks to match current signature
- [ ] Consider making these smoke tests more resilient to signature changes

**Priority:** HIGH - 4+ tests per file affected

---

#### 2b. Web/Live Real-Time Tests (7 failures)
```
Files: tests/unit/web/live/test_live_*.py
```
**Analysis:** WebSocket/event stream behavior may have changed with system updates

**Likely Causes:**
- Event subscription model changed
- Message format updated
- Connection lifecycle modified

**Investigation Needed:**
- [ ] Compare with recent web/live module changes
- [ ] Check if these tests are marked as flaky
- [ ] Review WebSocket event schema evolution

**Priority:** MEDIUM - Non-critical to core functionality

---

### 3. HIGH: MVP Integration Tests (42 failures)

**Files Affected:**
- `tests/mvp/cli/test_cli_dark_x104.py`
- `tests/mvp/cli/test_cli_golden_x104.py`
- `tests/mvp/docs/test_docs_site_dark_x106.py`
- `tests/mvp/examples/test_examples_golden_x107.py`

**Root Causes:**

#### 3a. Visual/Output Regression (Most common)
```
Error: AssertionError: expected X but got Y
```
**Analysis:** MVP code generates slightly different output (layout, formatting, content order)

**Why This Happens:**
- Small CSS/formatting tweaks change snapshot
- Example code output updated (version numbers, timestamps)
- UI component refactoring

**Fix Strategy:**
- [ ] Review changes in MVP modules
- [ ] Update golden files/snapshots with new baseline
- [ ] For deterministic tests, ensure reproducibility
- [ ] Use `pytest --snapshot-update` if pytest-snapshot is used

**Priority:** MEDIUM - Many tests but non-blocking

---

#### 3b. Documentation Examples (3 failures in examples/)
```
Files: tests/examples/test_*.py
```
**Analysis:** Example Chord files or output changed but documentation tests expected old format

**Fix:**
- [ ] Update example files to match current DSL syntax
- [ ] Update expected output in tests
- [ ] Verify examples can be run end-to-end

**Priority:** LOW - Documentation/examples only

---

### 4. MEDIUM: Cognition/AI Features (11 failures)

**Files Affected:**
- `tests/cognition/test_e2e_pipeline.py` (4 failures)
- `tests/cognition/test_execution_wrapper.py` (1 error)
- `tests/cognition/test_provider_error_*.py` (5 failures)
- And more

**Root Causes:**

#### 4a. AttributeError: Expected Attribute Missing
```
Error: AttributeError: 'NoneType' object has no attribute 'get'
File: tests/cognition/test_e2e_pipeline.py:166
```
**Analysis:** Response object is None instead of expected dict; likely API contract changed

**Investigation:**
- [ ] Check if function returns None in new code
- [ ] Add defensive checks for None
- [ ] Verify test setup is initializing objects correctly

**Priority:** HIGH - Logic errors in critical path

---

#### 4b. ValueError: Invalid Enum/Category Value
```
Error: ValueError: Unknown category prefix: UNKNOWN
File: tests/cognition/test_provider_error_classifier.py
```
**Analysis:** Test is using invalid enum value; enum definition likely changed

**Fix:**
- [ ] Review `error_envelope.py` and valid category prefixes
- [ ] Update test to use valid categories
- [ ] Add validation for new categories

**Priority:** HIGH

---

### 5. MEDIUM: Distributed Systems Tests (13 failures)

**Likely Causes:**
- Mesh routing protocol changed
- Consistency guarantees modified
- Endpoint contract evolved

**Investigation Needed:**
- [ ] Review DISTRIBUTED_CONSISTENCY_* documentation
- [ ] Check Phase 8B.9 backend systems implementation
- [ ] Verify mesh propagation model matches tests

**Priority:** MEDIUM - Critical for scaling but non-blocking

---

### 6. LOW: Other Categories

- **Governance (2):** Bootstrap and contract-related - low impact
- **Examples (4):** Documentation - low priority
- **Timeouts (2):** Explicitly ignored per requirements

---

## Recommended Fix Order (By Impact & Effort)

### Phase 1: Quick Wins (HIGH Impact / LOW Effort)
**Estimated Time:** 2-4 hours  
**Impact:** Fix 30-40 tests

1. **ImportError in Parser** (1 file, 22 tests)
   - Add missing exports to `chord/parser/__init__.py`
   - Time: 15 minutes
   - Impact: 22 tests

2. **CLI Help Text** (1 file, 1 test → many pass once fixed)
   - Update ergonomics test expectations
   - Time: 30 minutes
   - Impact: Fix all related CLI tests

3. **TypeError in FastLane Tests** (2-3 files, 8 tests)
   - Update test mocks to match current signatures
   - Time: 1 hour
   - Impact: 8-12 tests

4. **ValueError in Cognition** (2 files, 2 tests)
   - Add/update valid enum values
   - Time: 30 minutes
   - Impact: 2-3 tests

### Phase 2: Medium Effort (HIGH Impact / MEDIUM Effort)
**Estimated Time:** 4-6 hours  
**Impact:** Fix 40-60 tests

5. **DSL Evolution Updates** (G.3, G.4, G.5 - 12 files, ~30 tests)
   - Review DSL changes documentation
   - Update test fixtures and assertions
   - Time: 3-4 hours
   - Impact: 30+ tests

6. **Cognition E2E Pipeline** (1 file, 4 tests)
   - Fix AttributeError (None handling)
   - Time: 1 hour
   - Impact: 4 tests

### Phase 3: Higher Effort (MEDIUM Impact / MEDIUM-HIGH Effort)
**Estimated Time:** 6-10 hours  
**Impact:** Fix 40-60 tests

7. **MVP Snapshot Updates** (25+ files, ~40 tests)
   - Review expected output changes
   - Update golden files or snapshots
   - Time: 3-4 hours
   - Impact: 40+ tests

8. **Web/Live Real-Time Tests** (6 files, 7 tests)
   - Review WebSocket event changes
   - Update mocks and expectations
   - Time: 2-3 hours
   - Impact: 7 tests

9. **Distributed System Tests** (8+ files, 13 tests)
   - Review mesh/consistency documentation
   - Update test expectations
   - Time: 3-4 hours
   - Impact: 13 tests

### Phase 4: Remaining / Complex (MEDIUM Impact / HIGH Effort)
**Estimated Time:** 4-6 hours  
**Impact:** Fix 20-30 tests

10. **Governance/Bootstrap** (2 files, 2 tests)
11. **Examples/Documentation** (4 files, 4 tests)
12. **Other Miscellaneous** (15+ files, ~20 tests)

---

## Investigation Checklist

Before implementing fixes, gather information:

- [ ] **Parser Module Status**
  ```bash
  python3 -c "from chord.parser import parse_chord_text" 2>&1 | head -5
  ```

- [ ] **Current CLI Help**
  ```bash
  python3 -m chord --help | head -20
  ```

- [ ] **DSL Version**
  ```bash
  grep -r "G\.5\|G\.4\|G\.3" CHANGELOG.md | head -10
  ```

- [ ] **Error Enum Values**
  ```bash
  grep -r "category_prefix\|UNKNOWN" chord/cognition/provider/
  ```

- [ ] **Test Execution**
  ```bash
  # Run a sample from each category to verify failures
  pytest tests/test_g5_timeout_semantics.py -v 2>&1 | head -50
  pytest tests/chord/ergonomics/test_ergonomics_xm5.py -v 2>&1 | head -50
  ```

---

## Summary & Recommendations

### Key Insights

1. **High Pass Rate (98.9%) indicates core systems are stable** - failures are edge cases
2. **Failures cluster by system** - fixing one area often fixes multiple tests
3. **Many failures are due to test infrastructure**, not core logic
4. **ImportError in parser is critical blocker** - must fix first
5. **MVP/Documentation failures are lowest priority** - don't block core functionality

### Recommended Approach

1. **Start with Phase 1** (Quick Wins) - build momentum with fast wins
2. **Address Parser ImportError immediately** - it's a known blocker
3. **Batch DSL fixes together** - all G.3/G.4/G.5 changes in one PR
4. **Use snapshot testing carefully** - beware of updating baselines without review
5. **Consider marking flaky tests** - some may fail intermittently due to timing

### Success Metrics

- **Target:** Reach 99.5%+ pass rate (≤8 failing tests)
- **Timeline:** 1-2 days for Phase 1-2, 3-4 days for Phase 3
- **Verification:** Run full suite before/after each phase

### Known Gotchas

⚠️ **Don't blindly update snapshots** - verify output changes are intentional  
⚠️ **Timeouts may hide other issues** - investigate if timeout pattern appears  
⚠️ **System evolution may require architectural updates** - not just test fixes  
⚠️ **Some "failures" might be old tests for deprecated features** - evaluate necessity

---

## Implementation Notes

### For Each Fix:

1. Create isolated test run: `pytest [test_file] -v`
2. Capture full error output
3. Implement fix
4. Verify fix with: `pytest [test_file] -v --tb=short`
5. Run related tests to ensure no regression
6. Document why the fix was needed in commit message

### Priority Order in Implementation:

1. Parser ImportError (HIGH/CRITICAL)
2. CLI Ergonomics (HIGH)
3. FastLane TypeErrors (HIGH)
4. Cognition ValueErrors (HIGH)
5. DSL Evolution (HIGH)
6. Cognition E2E (HIGH)
7. Snapshots (MEDIUM)
8. Web/Live (MEDIUM)
9. Distributed (MEDIUM)
10. Others (LOW)

---

**Next Step:** Run Phase 1 investigation checks and begin with ImportError fix.
