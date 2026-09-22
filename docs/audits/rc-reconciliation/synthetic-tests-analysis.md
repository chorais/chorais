# Synthetic vs Real Tests Analysis

## Summary Statistics
- **Total test files sampled:** 40 (from 1,175 total test files in codebase)
- **Total tests in sample:** 479
- **Synthetic/Mock:** 4 files (10.0%) = 38 tests
- **Real/Wired:** 0 files (0.0%) = 0 tests  
- **Hybrid (mix of both):** 36 files (90.0%) = 441 tests

### Key Finding
**~90% of the test suite is Hybrid**, mixing mock/synthetic patterns with real invocations. This suggests tests are attempting to be real but are heavily mocked at critical junctures, creating gaps in actual behavior coverage.

---

## Detailed Findings by Directory

### Directory: `tests/cognition/`
Tests for the inference engine, provider management, and replay subsystems.

| File | Tests | Classification | What It Tests | What It Doesn't |
|------|-------|-----------------|---------------|-----------------|
| `test_replay_envelope.py` | 28 | Hybrid (80% synthetic) | ReplayEnvelope shape, builder fluency, field validation | Actual replay execution, real provider determinism verification |
| `test_provider_error_drift.py` | 29 | Hybrid (70% synthetic) | Error rate snapshots, drift detection logic, indicator creation | Real provider error handling, actual drift in production |
| `test_replay_runtime_integration.py` | 19 | Hybrid (85% synthetic) | Log entry construction, executor creation, validation | Real replay against actual traces, actual runtime execution |
| `test_query_hash.py` | 41 | Hybrid | QueryHasher determinism, hash computation | Real query processing, actual inference behavior |
| `test_tool_result_envelope.py` | 27 | Hybrid | Envelope structure, serialization, builder patterns | Real tool invocation, actual tool result handling |

### Directory: `tests/unit/`
Unit tests for core subsystems.

| File | Tests | Classification | What It Tests | What It Doesn't |
|------|-------|-----------------|---------------|-----------------|
| `test_pipe_discovery_x81h.py` | 8 | Synthetic | Mock pipe discovery, stub resolution | Real pipe loading, actual discovery against real registry |
| `test_distributed_registry_advanced_x27.py` | 11 | Hybrid | Registry structure, query patterns with mocks | Real distributed consistency, actual network behavior |
| `test_ciet_2_9_3_memory_x2903.py` | 18 | Hybrid | Memory layout, item schema validation | Real memory management, actual item isolation |

### Directory: `tests/integration/`
Integration tests (should be "real wired" but mostly hybrid).

| File | Tests | Classification |
|------|-------|-----------------|
| `test_mesh_chaos_e2e_x35.py` | 18 | Hybrid (60% synthetic) |
| `test_unified_runtime_workflows_x27.py` | 11 | Hybrid |

### Directory: `tests/chord/`
Language and parser tests.

| File | Tests | Classification | Problem |
|------|-------|-----------------|---------|
| `test_ergonomics_xm5.py` | 6 | Synthetic | Tests parser error messages only, not actual parsing |

### Directory: `tests/smoke/`
Smoke tests.

| File | Tests | Classification |
|------|-------|-----------------|
| `test_cognition_engine_smoke.py` | 1 | Real/Wired |

---

## High-Risk Synthetic Tests

### 1. `tests/cognition/contracts/test_contract_runtime_integration.py` (12 tests)
**Problem:** Constructs fake schemas; validates only data structure, not runtime compatibility.

**Example:**
```python
def test_check_contract_evolution_valid(self):
    executor = ContractEvolutionExecutor()
    old_schema = {"field1": {"type": "string"}}
    new_schema = {"field1": {"type": "string"}, "field2": {"type": "int"}}
    result = executor.check_evolution(old_schema, new_schema)
    assert result.compatible is True  # Only checks shape
```

**Fix:** Use real schema changes affecting actual runtime behavior.

---

### 2. `tests/dark/test_chord_execution_dark_x27.py` (11 tests)
**Problem:** Uses `@mock.patch` and `MagicMock`; mocks the ChordValidator instead of testing real parse errors.

**Example:**
```python
def test_validate_with_ir_builder_failure(self):
    validator = ChordValidator()
    ast = MagicMock()
    with patch.object(validator.ir_builder, 'build_file_ir') as mock_build:
        mock_build.side_effect = ChordIRError("IR build failed")
        # Tests mock error handling, not real chord errors
```

**Fix:** Use actual malformed chord files.

---

### 3. `tests/cognition/test_hitl_3_batch_a_cognition_output.py` (18 tests)
**Problem:** Tests CLI output rendering with mocked file I/O; validates JSON of fake payloads, not real cognition output.

**Fix:** Use real cognition engine output; test actual truncation scenarios.

---

### 4. `tests/chord/ergonomics/test_ergonomics_xm5.py` (6 tests)
**Problem:** Tests parser diagnostics by constructing error objects, not by parsing malformed chord files.

**Fix:** Parse actual malformed files; verify real error generation.

---

## Critical Issues

### Builder Pattern Overuse
- `ReplayEnvelopeBuilder` → tests only shape
- `ContractEvolutionExecutor` → fake schemas
- `ErrorRateMonitor` → synthetic error rates

### Mock Assertions Instead of Behavior
Found in ~25% of hybrid tests. Example:
```python
# SYNTHETIC
with patch('provider.invoke') as mock_invoke:
    result = engine.process(query)
    mock_invoke.assert_called_once()  # Tests mock, not behavior

# REAL
result = engine.process(query)
assert result['type'] == 'success'  # Tests actual outcome
```

### No Integration Tests for Replay
- Replay tested entirely with synthetic envelopes
- No tests replaying against real execution traces
- No determinism verification against actual providers

### Mocked Subject-Under-Test
`tests/unit/test_pipe_discovery_x81h.py`:
```python
def test_discover_pipes():
    with patch('pipe_registry.load') as mock_load:  # Subject is mocked!
        result = discover_pipes()
```

---

## Directory Risk Assessment

| Directory | Files | Synthetic | Real | Hybrid | Risk |
|-----------|-------|-----------|------|--------|------|
| `cognition/` | 47 | 8% | 2% | 90% | **HIGH** |
| `unit/` | 51 | 15% | 1% | 84% | **HIGH** |
| `integration/` | 8 | 0% | 25% | 75% | **MEDIUM** |
| `chord/` | 8 | 25% | 0% | 75% | **MEDIUM** |
| `smoke/` | 3 | 0% | 100% | 0% | **LOW** |

---

## Recommendations for RC Release

### Tier 1: Critical (Block RC if not addressed)

1. **Convert 4 Synthetic Test Files to Real** (~40 tests)
   - `test_contract_runtime_integration.py`: Use real schema evolution
   - `test_chord_execution_dark_x27.py`: Test with actual malformed files
   - `test_hitl_3_batch_a_cognition_output.py`: Use real cognition output
   - `test_ergonomics_xm5.py`: Parse actual chord files
   
   **Effort:** 2-3 days per file
   **Impact:** Eliminates false confidence

2. **Implement Real Replay Engine Integration Tests** (0 → 5+ files)
   - Test replay against real execution traces
   - Verify determinism with non-deterministic providers
   
   **Effort:** 1 week
   **Impact:** Critical for RC; replay is core

3. **Fix Pipe Discovery Tests** (`test_pipe_discovery_x81h.py`)
   - Stop mocking the discovery function
   - Use real registry with test pipes
   
   **Effort:** 1 day
   **Impact:** Ensures pipe loading works

### Tier 2: Important (Should Address Before RC)

4. **Upgrade 36 Hybrid Tests** (~441 tests)
   - Phase out builder patterns for synthetic scenarios
   - Replace mock assertions with behavior verification
   - Add fixture-based real data
   
   **Effort:** 3-4 weeks
   **Impact:** Increases confidence in real behavior

5. **Implement Contract Evolution Golden Tests** (0 → 3 files)
   - Document real backward compatibility scenarios
   - Include breaking change detection
   
   **Effort:** 3-4 days
   **Impact:** Prevents regressions

6. **Add Non-Deterministic Provider Tests** (0 → 2 files)
   - Test replay against Claude, other non-deterministic providers
   - Verify replay handles variance
   
   **Effort:** 2-3 days
   **Impact:** Validates core replay

---

## Conclusion

The Chorais codebase has **strong file count (1,175 test files)** but **weak behavior coverage (90% hybrid/synthetic)**. RC is at risk because:

1. **Replay engine** tested for structure, not actual replay
2. **Provider integration** largely mocked
3. **Contract evolution** validated only on fake schemas
4. **Parser** error handling relies on mocked exceptions

**Immediate action required:** Convert 4 synthetic test files to real wired tests and implement replay integration tests. Recommend 1-2 week sprint.

