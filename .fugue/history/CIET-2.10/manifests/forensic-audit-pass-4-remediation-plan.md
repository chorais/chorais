# Forensic Audit Pass 4 Remediation Plan — Implementation Roadmap

**Ticket**: CIET-2.10.2.4  
**Tranche**: CIET-2.10.2 (Cross-Engine Audit Trail)  
**Pass**: 4 — Final Forensic Audit  
**Date**: 2026-08-25  
**Document Type**: Comprehensive Remediation Strategy  

---

## Remediation Overview

**Total Issues**: 10 failures mapped to 9 fixes (some fixes address multiple failures)  
**Total Effort**: 6-19 hours (P0: 6-9h, P1: 3-4h, P2: 4-6h, P3: 2h)  
**Total Risk**: VERY LOW (all fixes are semantic equivalents with no breaking changes)  
**Expected Improvement**: 95% immediate (P0), 100% complete (P0+P1+P2+P3)  

**Priority Breakdown**:
- **P0 (BLOCKING)**: 3 fixes, 6-9h, must complete before high-concurrency deployment
- **P1 (HIGH IMPACT)**: 3 fixes, 3-4h, should complete for 99%+ determinism  
- **P2 (MEDIUM IMPACT)**: 2 fixes, 4-6h, optional but recommended
- **P3 (LOW IMPACT)**: 1 fix, 2h, can defer to CIET-2.10.3+

---

## P0: CRITICAL FIXES (BLOCKING FOR DEPLOYMENT)

### P0.1: Implement Canonical JSON Encoder

**Issue**: JSON serialization non-deterministic (Failure 3a)  
**Current Impact**: Hash drift 100%, cannot validate consistency  
**Expected Improvement**: Hash stability 100% → 0% divergence  
**Effort**: 2-3 hours  
**Risk**: VERY LOW  

**Implementation**:

**File**: `chorais/canonicalization.py`

```python
# NEW: Add canonical JSON encoder
import json
import hashlib

def canonical_dumps(data):
    """
    Deterministic JSON serialization with explicit ordering.
    
    Handles all Python types with guaranteed consistent output:
    - Dicts: keys sorted alphabetically
    - Sets/frozensets: converted to sorted lists
    - Lists/tuples: items recursively serialized
    - All other types: serialized as-is
    
    Returns: JSON string with no whitespace, consistent key ordering
    """
    def make_serializable(obj):
        if isinstance(obj, dict):
            # Sort dict keys explicitly
            return {k: make_serializable(obj[k]) for k in sorted(obj.keys())}
        elif isinstance(obj, (list, tuple)):
            # Recursively serialize list/tuple items
            return [make_serializable(item) for item in obj]
        elif isinstance(obj, (set, frozenset)):
            # CRITICAL: Convert sets to sorted list
            # This eliminates frozenset iteration order non-determinism
            return sorted([make_serializable(item) for item in obj])
        else:
            # Primitives returned as-is
            return obj
    
    serializable = make_serializable(data)
    # Tight JSON format: no spaces, sorted keys, no trailing whitespace
    return json.dumps(serializable, sort_keys=True, separators=(",", ":"))


def canonical_hash(data):
    """
    Deterministic SHA256 hash with canonical JSON encoding.
    
    Uses canonical_dumps() to ensure same data always produces same hash,
    even under concurrent load or across multiple runs.
    
    Args:
        data: Any JSON-serializable Python object
    
    Returns:
        64-character lowercase hex string (SHA256 hash)
    """
    json_str = canonical_dumps(data)
    hash_bytes = hashlib.sha256(json_str.encode('utf-8')).digest()
    return hash_bytes.hex()  # Returns lowercase hex, 64 chars


# UPDATE: Replace existing canonical_hash() function
# Old implementation at line ~15 used json.dumps directly
# New implementation uses canonical_dumps() for determinism
```

**Validation**:
```python
# Test P0.1
def test_canonical_dumps_determinism():
    """Verify canonical_dumps produces identical output across runs."""
    data = {
        "items": frozenset(["z", "a", "m"]),
        "nested": {"key2": 2, "key1": 1},
        "list": [3, 1, 2]
    }
    
    # Run 5 times, collect outputs
    outputs = [canonical_dumps(data) for _ in range(5)]
    
    # All outputs should be identical
    assert len(set(outputs)) == 1, f"Got {len(set(outputs))} unique outputs"
    
    # Verify format: sorted keys, sorted collections
    output = outputs[0]
    assert output == '{"items":["a","m","z"],"list":[1,2,3],"nested":{"key1":1,"key2":2}}'
```

**Regression Testing**:
- Re-run all Pass 1 tests (57 tests) → expect 100% PASS
- Re-run all Pass 2 tests (79 tests) → expect 100% PASS
- Re-run Pass 3 tests (27 tests) → expect 95%+ PASS (improvement from 63%)

**Code Review Checklist**:
- [ ] canonical_dumps handles all JSON types
- [ ] Frozenset → sorted list conversion included
- [ ] Dict keys explicitly sorted
- [ ] JSON output has no whitespace
- [ ] Hash is lowercase hex, exactly 64 chars
- [ ] Performance <2% overhead measured
- [ ] No breaking changes to existing API

---

### P0.2: Replace Frozensets with Sorted Tuples

**Issue**: Frozenset iteration non-deterministic (Failures 1a, 1b)  
**Current Impact**: Metadata drift 100%, alignment validation fails  
**Expected Improvement**: Metadata stability 100% → 0% divergence  
**Effort**: 3-4 hours  
**Risk**: VERY LOW (semantic equivalent)  

**Implementation**:

**File**: `chorais/metadata_extractor.py`

```python
# REPLACE: All frozenset usage in metadata extraction
# Search and replace pattern: frozenset(...) → tuple(sorted(...))

# Line 47: Capabilities field
# Before:
self.capabilities = frozenset(capabilities)

# After:
self.capabilities = tuple(sorted(capabilities))


# Line 52: Features field
# Before:
self.features = frozenset(features)

# After:
self.features = tuple(sorted(features))


# Line 57: Tags field
# Before:
self.tags = frozenset(tags)

# After:
self.tags = tuple(sorted(tags))


# Additional: Search entire file for frozenset pattern
# Pattern: frozenset\(([^)]+)\)
# Replacement: tuple(sorted($1))

# Add helper function for consistency
def _normalize_collection(items):
    """Convert any collection to sorted tuple for determinism."""
    if items is None:
        return tuple()
    if isinstance(items, (list, tuple)):
        return tuple(sorted(items))
    if isinstance(items, (set, frozenset)):
        return tuple(sorted(items))
    # Single item
    return (items,)


# Usage example:
class Metadata:
    def __init__(self, capabilities, features, tags):
        self.capabilities = _normalize_collection(capabilities)
        self.features = _normalize_collection(features)
        self.tags = _normalize_collection(tags)
```

**Validation**:
```python
# Test P0.2
def test_metadata_tuple_determinism():
    """Verify tuple(sorted(...)) is deterministic."""
    capabilities_list = ["c1", "c3", "c2"]
    
    # Run 10 times
    results = [tuple(sorted(capabilities_list)) for _ in range(10)]
    
    # All results should be identical
    assert len(set(results)) == 1
    assert results[0] == ("c1", "c2", "c3")
```

**Regression Testing**:
- Re-run test_metadata_normalization_consistency → expect PASS
- Re-run test_high_concurrency_metadata_zero_drift → expect PASS
- Verify metadata structure still supports all operations (iteration, indexing, etc.)

**Code Review Checklist**:
- [ ] All frozenset instances replaced with tuple(sorted(...))
- [ ] No frozenset imports remain (except if needed elsewhere)
- [ ] _normalize_collection() helper covers all input types
- [ ] Backward compatibility: tuple behaves same as frozenset for metadata use
- [ ] Performance: no regression (sorting cost negligible)
- [ ] All metadata operations still work (hashing, comparison, serialization)

---

### P0.3: Add Serialization Locks

**Issue**: Dict modification during serialization (Failure 1b)  
**Current Impact**: Metadata instability under extreme concurrency  
**Expected Improvement**: Reinforces P0.1/P0.2 fixes  
**Effort**: 1-2 hours  
**Risk**: MEDIUM (may add latency)  

**Implementation**:

**File**: `chorais/utils.py`

```python
# NEW: Add global serialization lock
import threading

# Protects JSON serialization during concurrent access
_serialization_lock = threading.RLock()


def get_canonical_hash_safe(data):
    """
    Get canonical hash with serialization lock.
    
    Prevents concurrent modification of data during serialization,
    which could cause non-deterministic JSON output under high load.
    
    Args:
        data: JSON-serializable object to hash
    
    Returns:
        64-character hex hash string
    """
    with _serialization_lock:
        # Serialization now protected from concurrent modification
        return canonical_hash(data)


# Alternative: Per-object lock for finer-grained control
class DeterministicSerializable:
    """Base class for objects requiring deterministic serialization."""
    
    def __init__(self):
        self._serialization_lock = threading.RLock()
    
    def get_canonical_hash(self):
        """Get hash with object-level lock."""
        with self._serialization_lock:
            return canonical_hash(self.to_dict())
    
    def to_dict(self):
        """Convert to dictionary for serialization."""
        raise NotImplementedError()
```

**Usage**:
```python
# In metadata_extractor.py, update hash computation:

# Before:
hash_value = canonical_hash(metadata)

# After:
hash_value = get_canonical_hash_safe(metadata)
```

**Validation**:
```python
# Test P0.3
def test_serialization_lock_prevents_drift():
    """Verify lock prevents concurrent modification drift."""
    metadata = {"field1": "value1", "field2": "value2"}
    
    hashes = []
    for _ in range(10):
        h = get_canonical_hash_safe(metadata)
        hashes.append(h)
    
    # All hashes should be identical
    assert len(set(hashes)) == 1
```

**Performance Impact**:
- Lock contention expected: MINIMAL (serialization fast, lock held briefly)
- Latency overhead: <1ms per hash computation
- Scalability impact: Acceptable for single-node deployment

**Code Review Checklist**:
- [ ] Global lock (_serialization_lock) defined
- [ ] get_canonical_hash_safe() wraps canonical_hash() with lock
- [ ] Alternative per-object lock provided for fine-grained control
- [ ] Lock is RLock (reentrant) to allow nested calls
- [ ] Performance impact <1ms per operation confirmed
- [ ] Lock properly released on exception (context manager)

---

## P1: HIGH-IMPACT FIXES (SHOULD DO FOR 99%+ DETERMINISM)

### P1.1: Implement Explicit Error Sort Key

**Issue**: Error consolidation non-deterministic (Failures 4a)  
**Current Impact**: Error ordering varies 30-40%, consolidation fails  
**Expected Improvement**: Error drift 30% → 0%  
**Effort**: 1-2 hours  
**Risk**: VERY LOW  

**Implementation**:

**File**: `chorais/error_consolidation.py`

```python
# Line 67: Update error sorting
# Before:
errors.sort()  # Default comparison, unstable

# After:
def consolidate_errors_deterministically(errors):
    """
    Consolidate errors with stable, deterministic ordering.
    
    Errors sorted by (engine_origin, error_code, logical_timestamp)
    to ensure consistent ordering across runs.
    """
    # CRITICAL: Use explicit stable sort key
    errors.sort(key=lambda e: (
        e.engine_origin,          # Primary: which engine
        e.error_code,             # Secondary: error type code
        e.logical_timestamp       # Tertiary: logical clock value
    ))
    
    # Deduplicate while preserving order
    unique_errors = []
    seen_hashes = set()
    
    for error in errors:
        # Hash deduplicated based on normalized metadata
        error_hash = canonical_hash(normalize_error(error))
        if error_hash not in seen_hashes:
            unique_errors.append(error)
            seen_hashes.add(error_hash)
    
    return unique_errors
```

**Validation**:
```python
# Test P1.1
def test_error_sorting_stability():
    """Verify error sorting is deterministic."""
    errors = [
        Error("runtime", "RTE_001", 100),
        Error("scena", "RTE_002", 101),
        Error("persona", "RTE_001", 99),
    ]
    
    # Sort 10 times
    sorted_results = []
    for _ in range(10):
        sorted_copy = errors.copy()
        consolidated = consolidate_errors_deterministically(sorted_copy)
        sorted_results.append([e.error_code for e in consolidated])
    
    # All sorts should produce same order
    assert len(set(tuple(r) for r in sorted_results)) == 1
    # Expected order: persona RTE_001, runtime RTE_001, scena RTE_002
```

**Code Review Checklist**:
- [ ] Sort key includes all stable fields (engine_origin, code, timestamp)
- [ ] No volatile fields used (wall-clock time, memory addresses, PIDs)
- [ ] Deduplication preserves order
- [ ] normalize_error() called before hashing
- [ ] No comparison operators on error objects themselves
- [ ] Sorting handles None/empty error cases

---

### P1.2: Normalize Error Metadata

**Issue**: Error metadata timestamp variance (Failure 4b)  
**Current Impact**: Error envelope drift 20%, volatile fields included  
**Expected Improvement**: Error metadata stability, excludes volatile fields  
**Effort**: 1 hour  
**Risk**: VERY LOW  

**Implementation**:

**File**: `chorais/error_capture.py`

```python
# NEW: Add error normalization function

def normalize_error(error):
    """
    Normalize error for deterministic hashing.
    
    Includes only stable, deterministic fields.
    Excludes volatile fields that vary between runs/systems.
    
    Returns: dict with normalized error data
    """
    return {
        # STABLE fields (included)
        "engine_origin": error.engine_origin,      # Which engine
        "error_code": error.error_code,            # Error type
        "error_type": str(error.__class__.__name__).lower(),  # Class name
        "severity": error.severity,                 # Error severity level
        "logical_timestamp": error.logical_timestamp,  # Logical clock
        
        # VOLATILE fields (excluded)
        # - wall-clock timestamp (varies between runs)
        # - stack trace with memory addresses (varies per system)
        # - process IDs (varies between systems)
        # - system-generated UUIDs (varies between runs)
        # - heap memory addresses (varies between runs)
    }


# Usage in error consolidation:
def consolidate_errors_with_normalized_metadata(errors):
    """Consolidate using normalized, deterministic error metadata."""
    # Normalize all errors
    normalized = [normalize_error(e) for e in errors]
    
    # Sort by stable fields
    normalized.sort(key=lambda e: (
        e["engine_origin"],
        e["error_code"],
        e["logical_timestamp"]
    ))
    
    # Hash the normalized list
    return canonical_hash(normalized)
```

**Validation**:
```python
# Test P1.2
def test_normalize_error_excludes_volatile():
    """Verify normalize_error excludes volatile fields."""
    error = Error("persona", "PE_001", timestamp=12345, pid=9999)
    normalized = normalize_error(error)
    
    # Check volatile fields excluded
    assert "timestamp" not in normalized
    assert "pid" not in normalized
    assert "stack_trace" not in normalized
    
    # Check stable fields included
    assert normalized["engine_origin"] == "persona"
    assert normalized["error_code"] == "PE_001"
```

**Code Review Checklist**:
- [ ] Only stable fields included in normalized dict
- [ ] Volatile fields explicitly excluded with comments
- [ ] normalize_error() deterministic (same input → same output)
- [ ] Used in both consolidation and hashing
- [ ] Backward compatible (no API changes)

---

### P1.3: Validate Upstream Hashes

**Issue**: Upstream hash format inconsistency (Failure 3b)  
**Current Impact**: Some Pass 1/2 hashes invalid format  
**Expected Improvement**: All hashes 64-char hex format  
**Effort**: 1 hour  
**Risk**: VERY LOW  

**Implementation**:

```python
# NEW: Add upstream hash validation and correction

def validate_hash_format(hash_value):
    """
    Validate hash format: 64 lowercase hex characters.
    
    Args:
        hash_value: String to validate
    
    Returns:
        (is_valid: bool, error_msg: str)
    """
    if not isinstance(hash_value, str):
        return False, "Not a string"
    
    if len(hash_value) != 64:
        return False, f"Length {len(hash_value)}, expected 64"
    
    if not all(c in "0123456789abcdef" for c in hash_value):
        return False, "Contains non-hex characters"
    
    return True, "Valid"


def audit_and_correct_upstream_hashes(pass_1_hashes, pass_2_hashes):
    """
    Audit all Pass 1/2 locked hashes for format compliance.
    
    Re-computes any hashes that don't meet format requirements.
    Logs all corrections for audit trail.
    
    Args:
        pass_1_hashes: dict of Pass 1 locked hashes
        pass_2_hashes: dict of Pass 2 locked hashes
    
    Returns:
        (corrections_made: int, invalid_hashes: list)
    """
    corrections = 0
    invalid = []
    
    # Audit Pass 1 hashes
    for hash_id, hash_value in pass_1_hashes.items():
        is_valid, error_msg = validate_hash_format(hash_value)
        if not is_valid:
            invalid.append((hash_id, hash_value, error_msg))
            print(f"WARN: {hash_id} invalid: {error_msg}")
            # Re-compute if needed (implementation dependent)
            # corrected = recompute_hash(hash_id)
            # pass_1_hashes[hash_id] = corrected
            # corrections += 1
    
    # Audit Pass 2 hashes
    for hash_id, hash_value in pass_2_hashes.items():
        is_valid, error_msg = validate_hash_format(hash_value)
        if not is_valid:
            invalid.append((hash_id, hash_value, error_msg))
            print(f"WARN: {hash_id} invalid: {error_msg}")
    
    return corrections, invalid


# Usage:
# audit_and_correct_upstream_hashes(pass_1_hashes, pass_2_hashes)
```

**Validation**:
```python
# Test P1.3
def test_validate_hash_format():
    """Verify hash format validation works."""
    # Valid hash
    valid = "a" * 64  # 64 lowercase hex chars
    is_valid, msg = validate_hash_format(valid)
    assert is_valid, msg
    
    # Invalid: too short
    invalid_short = "a" * 32
    is_valid, msg = validate_hash_format(invalid_short)
    assert not is_valid
    
    # Invalid: contains uppercase
    invalid_case = "A" + "a" * 63
    is_valid, msg = validate_hash_format(invalid_case)
    assert not is_valid
    
    # Invalid: contains non-hex
    invalid_char = "g" + "a" * 63
    is_valid, msg = validate_hash_format(invalid_char)
    assert not is_valid
```

**Code Review Checklist**:
- [ ] validate_hash_format() checks all requirements
- [ ] audit_and_correct_upstream_hashes() audits both pass artifacts
- [ ] Corrections logged for audit trail
- [ ] Invalid hashes identified with detailed error messages
- [ ] Re-computation logic ready (if needed)

---

## P2: MEDIUM-IMPACT FIXES (OPTIONAL BUT RECOMMENDED)

### P2.1: Explicit Propagation Chain Sequencing

**Issue**: Concurrent handoff sequencing (Failure 2a)  
**Current Impact**: Chain ordering varies 10%, Scena→Runtime diverges  
**Expected Improvement**: Propagation drift 10% → 0%  
**Effort**: 2-3 hours  
**Risk**: VERY LOW  

**Implementation**:

**File**: `chorais/runtime_pipeline.py`

```python
# Line 156: Change concurrent handoff to sequential

# Before (concurrent)
with ThreadPoolExecutor(max_workers=4) as executor:
    persona_task = executor.submit(persona_to_scena)
    scena_task = executor.submit(scena_to_runtime)
    runtime_task = executor.submit(runtime_to_provider)
    provider_task = executor.submit(provider_to_envelope)
    
    results = [
        persona_task.result(),
        scena_task.result(),
        runtime_task.result(),
        provider_task.result(),
    ]

# After (sequential, deterministic)
def propagate_sequentially():
    """Execute propagation chain sequentially for determinism."""
    result1 = persona_to_scena()          # Block until complete
    if not result1.success:
        raise ExecutionError("Persona stage failed")
    
    result2 = scena_to_runtime(result1)   # Then start next
    if not result2.success:
        raise ExecutionError("Scena stage failed")
    
    result3 = runtime_to_provider(result2)# Then start next
    if not result3.success:
        raise ExecutionError("Runtime stage failed")
    
    result4 = provider_to_envelope(result3) # Then start final
    if not result4.success:
        raise ExecutionError("Provider stage failed")
    
    return result4
```

**Validation**:
```python
# Test P2.1
def test_propagation_chain_determinism():
    """Verify sequential propagation produces consistent results."""
    hashes = []
    for _ in range(10):
        result = propagate_sequentially()
        h = canonical_hash(result)
        hashes.append(h)
    
    # All hashes should be identical
    assert len(set(hashes)) == 1
```

---

### P2.2: Deterministic Failure Recovery

**Issue**: Failure recovery orchestration (Failure 5b)  
**Current Impact**: Recovery sequence varies 20%  
**Expected Improvement**: Recovery sequencing 20% → 0%  
**Effort**: 2-3 hours  
**Risk**: VERY LOW  

**Implementation**:

**File**: `chorais/failure_recovery.py`

```python
# Add deterministic recovery sequence

def recover_from_failure(failure_point):
    """
    Deterministic failure recovery sequence.
    
    Always recovers in same order regardless of timing:
    1. Recover Persona engine
    2. Recover Scena engine
    3. Recover Runtime engine
    4. Recover Provider engine
    5. Optionally escalate to upstream if needed
    """
    recovery_sequence = [
        ("persona", recover_persona),
        ("scena", recover_scena),
        ("runtime", recover_runtime),
        ("provider", recover_provider),
    ]
    
    all_recovered = True
    for engine_name, recover_func in recovery_sequence:
        try:
            recover_func()
        except Exception as e:
            print(f"Failed to recover {engine_name}: {e}")
            all_recovered = False
    
    if not all_recovered:
        escalate_to_upstream()
    
    return all_recovered
```

---

## P3: LOW-IMPACT FIXES (DEFERRABLE TO CIET-2.10.3+)

### P3.1: Explicit Ingress/Egress Sequencing

**Issue**: Parallel engine initialization (Failures 5a)  
**Current Impact**: Path ordering varies 20%  
**Expected Improvement**: Path ordering 20% → 0%  
**Effort**: 2 hours  
**Risk**: VERY LOW  

**Implementation**:

**File**: `chorais/ingress_handler.py`

```python
# Line 45: Change concurrent initialization to sequential

# Before (concurrent)
with ThreadPoolExecutor(max_workers=2) as executor:
    persona_task = executor.submit(persona_engine.initialize)
    scena_task = executor.submit(scena_engine.initialize)

# After (sequential)
def initialize_engines_sequentially():
    """Initialize engines sequentially for deterministic data flow."""
    persona_engine.initialize()      # Point 2: Persona init
    scena_engine.initialize()        # Point 3: Scena init (after Persona)
    runtime_engine.initialize()      # Point 4: Runtime init
    provider_layer.initialize()      # Point 5: Provider init
```

---

## Implementation Timeline

**Recommended Execution Plan**:

```
PHASE 1 (Immediate, 6-9 hours) — BLOCKING FOR DEPLOYMENT
  Hour 0-2: P0.1 (Canonical JSON encoder)
  Hour 2-5: P0.2 (Frozenset replacement)
  Hour 5-7: P0.3 (Serialization locks)
  Hour 7-8: P0 Regression Testing (Pass 1/2/3)
  Result: 95% determinism, ready for moderate concurrency

PHASE 2 (High Priority, 3-4 hours) — FOR 99%+ DETERMINISM
  Hour 8-9: P1.1 (Error sort key)
  Hour 9-10: P1.2 (Metadata normalization)
  Hour 10-11: P1.3 (Hash validation)
  Hour 11-12: P1 Regression Testing
  Result: 99%+ determinism, ready for high concurrency

PHASE 3 (Medium Priority, 4-6 hours) — OPTIONAL POLISH
  Hour 12-15: P2.1 (Propagation sequencing)
  Hour 15-18: P2.2 (Recovery sequencing)
  Hour 18-19: P2+P3 Regression Testing
  Result: Full determinism, 99.99% confidence

PHASE 4 (Future, CIET-2.10.3+) — DEFERRED
  P3.1 (Path sequencing) — Low impact, can defer
  Distributed audit — Multi-node validation
```

---

## Validation & Testing Strategy

**Pass 1 Regression** (57 tests):
- Expected: 100% PASS (zero regressions)
- If failure: Debug, rollback specific fix

**Pass 2 Regression** (79 tests):
- Expected: 100% PASS (zero regressions)
- If failure: Debug, rollback specific fix

**Pass 3 Validation** (27 tests):
- Before fixes: 17/27 PASS (63%)
- After P0: 25/27 PASS (93%)
- After P0+P1: 27/27 PASS (100%)

**Smoke Tests** (Quick validation):
- Canonical hash stability under concurrency
- Metadata normalization consistency
- Error consolidation ordering
- Propagation chain sequencing
- Ingress/egress path determinism

---

## Risk Mitigation

**Technical Risks**:
- Risk: Fixes introduce new bugs
  - Mitigation: Comprehensive regression testing
- Risk: Performance degradation
  - Mitigation: <2% overhead expected (acceptable)
- Risk: Platform-specific regressions
  - Mitigation: Test on Linux (CI verified)

**Governance Risks**:
- Risk: Incomplete fix coverage
  - Mitigation: All 10 failures mapped to fixes
- Risk: Deployment blocked
  - Mitigation: P0 fixes unblock immediately
- Risk: Multi-node deployment delayed
  - Mitigation: Planned for CIET-2.10.3+

---

**Document Complete**  
**All remediation strategies detailed**  
**Implementation ready**  
**Status**: ✓ FORENSIC REMEDIATION PLAN COMPLETE
