# Concurrency Determinism Tests

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Scena Runtime Pipeline](../../scena/runtime_pipeline.md)
Version: X.5.9.10
Status: Implemented

## Purpose
Validate that all runtime governance, provenance capture, and replay behavior is deterministic under concurrency.

This is not a "thread safety" test suite.  
This is a **semantic determinism** validation that concurrency does not introduce:
- race conditions
- ordering nondeterminism
- provenance drift
- identity drift
- governance drift
- replay drift
- hash instability
- canon confidence instability

## Location
- Test modules: tests/concurrency/test_*.py
- Harness: tests/concurrency/harness.py

## Concurrency Dimensions Tested

### 3.1 Execution Interleaving Determinism
Multiple scena executing concurrently produce:
- identical provenance bundles for identical scena
- no cross-scena contamination
- no nondeterministic event ordering
- no nondeterministic governance decisions

Tests: test_concurrent_execution_x5910.py

### 3.2 Provenance Capture Determinism
Concurrent provenance capture produces:
- identical canonical hashes
- identical event ordering per scena
- identical timestamps (canonicalized)
- no interleaved events across scena

Tests: test_concurrent_provenance_x5910.py

### 3.3 Identity Determinism Under Concurrency
Concurrent scena maintain:
- identical identity chains
- no identity leakage across scena
- deterministic event ordering
- deterministic permission drift behavior

Tests: test_concurrent_identity_x5910.py

### 3.4 Governance Determinism Under Concurrency
Concurrent scena maintain:
- identical governance decision sequences
- deterministic admissibility outcomes
- deterministic ceiling evaluations
- deterministic provider capability decisions

Tests: test_concurrent_governance_x5910.py

### 3.5 Restart/Lowering Determinism
Concurrent scena maintain:
- identical restart event sequences
- identical lowering event sequences
- deterministic authorization level changes
- deterministic level transitions

Tests: test_concurrent_restart_lowering_x5910.py

### 3.6 Replay Determinism Under Concurrency
Concurrent replays produce:
- identical replay provenance
- identical replay results
- identical equivalence reports
- identical canon confidence scores

Tests: test_concurrent_replay_x5910.py

## Stress Tests

### Concurrency Stress (test_concurrency_stress_x5910.py)
- 200 concurrent scena executions
- 200 concurrent replays
- Repeated 10 times
- Interleaved execution + replay
- Provenance corruption detection

## Harness Capabilities

### run_concurrent(task, concurrency=50)
Run a task concurrently N times:
```python
results = run_concurrent(
    lambda index: do_something(index),
    concurrency=50
)
```

### run_concurrent_with_hash_fn(task, hash_fn, concurrency=50)
Run a task with custom hash function:
```python
results = run_concurrent_with_hash_fn(
    lambda index: replay_scena(...),
    hash_provenance_bundle,
    concurrency=50
)
```

### assert_concurrent_determinism(results)
Assert all results are identical:
```python
report = assert_concurrent_determinism(results)
assert report.is_deterministic
```

## Test Execution

All concurrency tests are marked with `use_slow_marker = True` and should be excluded from fast test runs:

```bash
pytest tests/concurrency/ -q  # Run all concurrency tests
pytest -m "not slow" # Exclude slow concurrency tests
```

## Acceptance Criteria Met

✅ Concurrency test harness implemented  
✅ All 6 concurrency determinism dimensions tested  
✅ Stress tests implemented (200 concurrent, 10 repetitions)  
✅ Provenance, identity, governance, restart/lowering determinism validated  
✅ Replay determinism under concurrency validated  
✅ No nondeterminism detected in baseline runs  
✅ Documentation complete  

## Known Limitations

- Tests use golden positive scenarios from X.5.9.9
- Concurrency utilizes Python ThreadPoolExecutor (GIL-aware)
- Stress tests configure to 200 workers (actual OS thread limit applies)
- No explicit deadlock detection beyond test timeout
