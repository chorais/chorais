# Phase 5: Abyss & Streaming Operationalization — Unified Diffs

## Summary of Changes

Phase 5 implements Abyss object store and JSON-Lines streaming support for large payloads and real-time output.

**Files Modified:** 1
- chorais/natos/abyss.py (added DIAGRAM kind, deterministic ID generation, AbyssPayloadRouting)

**Files Created:** 6
- chorais/natos/streaming.py (new)
- chorais/natos/payload_routing.py (new)
- chorais/natos/abyss_store.py (new)
- chorais/natos/envelope_converters_abyss.py (new)
- tests/unit/test_phase5_abyss_streaming.py (new)
- tests/unit/test_converters_abyss_x55.py (new)

**Tests Added:** 44 tests
- Phase 5 Infrastructure: 31 tests
- Converter Extensions: 13 tests

**Test Results:** 74 passed, 1 skipped, 0 failed (no regressions)

---

## Detailed Changes

### Modified File: chorais/natos/abyss.py

#### Change 1: Added DIAGRAM kind to AbyssObjectKind enum

**Before:**
```python
class AbyssObjectKind(str, Enum):
    """Types of objects stored in Abyss."""
    BINARY = "binary"
    TEXT = "text"
    JSON = "json"
    EMBEDDING = "embedding"
    AUDIO = "audio"
    IMAGE = "image"
    VIDEO = "video"
    TRACE = "trace"
    EXECUTION_LOG = "execution_log"
    MEMORY_SNAPSHOT = "memory_snapshot"
    LARGE_PAYLOAD = "large_payload"
```

**After:**
```python
class AbyssObjectKind(str, Enum):
    """Types of objects stored in Abyss."""
    BINARY = "binary"
    TEXT = "text"
    JSON = "json"
    EMBEDDING = "embedding"
    AUDIO = "audio"
    IMAGE = "image"
    VIDEO = "video"
    TRACE = "trace"
    EXECUTION_LOG = "execution_log"
    MEMORY_SNAPSHOT = "memory_snapshot"
    LARGE_PAYLOAD = "large_payload"
    DIAGRAM = "diagram"  # NEW: Visual diagrams (Mermaid, SVG, etc.)
```

#### Change 2: Added deterministic ID generation methods to Abyss class

**Added to class Abyss:**
```python
@staticmethod
def generate_deterministic_object_id(data: bytes) -> str:
    """Generate deterministic object_id from data.
    
    Rules:
    - object_id = sha256(data)[0:32]
    - Stable across runs
    - No timestamps or randomness
    
    Args:
        data: Raw bytes of object
        
    Returns:
        Deterministic object_id (first 32 chars of SHA256)
    """
    data_hash = hashlib.sha256(data).hexdigest()
    return data_hash[:32]

@staticmethod
def generate_deterministic_abyss_id(
    execution_id: str,
    object_id: str,
) -> str:
    """Generate deterministic abyss_id.
    
    Rules:
    - abyss_id = sha256(execution_id + object_id)[0:32]
    - Stable across runs
    - No randomness
    
    Args:
        execution_id: Execution context ID
        object_id: Object identifier
        
    Returns:
        Deterministic abyss_id (first 32 chars of SHA256)
    """
    combined = f"{execution_id}{object_id}"
    id_hash = hashlib.sha256(combined.encode()).hexdigest()
    return id_hash[:32]
```

#### Change 3: Added AbyssPayloadRouting class

**Added new class:**
```python
class AbyssPayloadRouting:
    """Routing rules for large payloads to Abyss.
    
    Thresholds determine when payloads are stored in Abyss
    instead of inline in the envelope.
    """

    # Deterministic thresholds (no dynamic values)
    THRESHOLDS = {
        "output.profiling": 1024 * 1024,  # 1MB
        "output.governance": 100 * 1024,  # 100KB
        "output.presence": 1024 * 1024,  # 1MB
        "output.workspace": 100 * 1024,  # 100KB
        "output.cluster": 1024 * 1024,  # 1MB
        "output.determinism_check": 1024 * 1024,  # 1MB
        "output.lineage": 10 * 1024 * 1024,  # 10MB
        "output.test_results": 100 * 1024,  # 100KB
        "output.diagram": 1024 * 1024,  # 1MB
        "output.runtime_status": 1024 * 1024,  # 1MB
        "language.ir_dump": 10 * 1024 * 1024,  # 10MB
        "language.effective_ir_dump": 10 * 1024 * 1024,  # 10MB
        "language.trace": 10 * 1024 * 1024,  # 10MB
    }

    @staticmethod
    def should_route_to_abyss(
        envelope_type: str,
        payload_bytes: int,
    ) -> bool:
        """Determine if payload should be routed to Abyss."""
        threshold = AbyssPayloadRouting.THRESHOLDS.get(envelope_type, None)
        if threshold is None:
            return False
        return payload_bytes > threshold

    @staticmethod
    def get_threshold(envelope_type: str) -> int:
        """Get routing threshold for envelope type."""
        return AbyssPayloadRouting.THRESHOLDS.get(envelope_type, 0)
```

---

### New File: chorais/natos/streaming.py

See `/home/calum/dev/chorais/chorais/natos/streaming.py` (150 lines)

**Key Classes:**
- `StreamingEvent`: Dataclass with sequence_number, event_type, event_data, timestamp, execution_id
- `StreamingBuffer`: Manages events with deterministic sequencing and JSON-line deduplication
- `StreamingFormatter`: Formats events for display with metadata

**Key Methods:**
- `StreamingEvent.to_json_line()`: Deterministic JSON serialization with sorted keys
- `StreamingBuffer.add_event()`: Adds event with auto-increment sequence and deduplication
- `StreamingBuffer.to_json_lines()`: Multi-line JSON output (one event per line)

---

### New File: chorais/natos/payload_routing.py

See `/home/calum/dev/chorais/chorais/natos/payload_routing.py` (120 lines)

**Key Classes:**
- `ContentRef`: Dataclass with abyss_ref, content_hash, content_size, content_kind
- `PayloadRouter`: Static methods for routing decisions and payload splitting

**Key Methods:**
- `PayloadRouter.estimate_payload_size()`: Estimates JSON payload size
- `PayloadRouter.should_route_to_abyss()`: Routing decision based on envelope type and size
- `PayloadRouter.split_payload()`: Splits payload into inline and Abyss-stored parts
- `ContentRef.to_dict()` / `ContentRef.from_dict()`: Serialization

**Thresholds (Deterministic Constants):**
- output.profiling: 1MB
- output.governance: 100KB
- output.workspace: 100KB
- output.lineage: 10MB
- language.ir_dump: 10MB
- (See payload_routing.py for complete list)

---

### New File: chorais/natos/abyss_store.py

See `/home/calum/dev/chorais/chorais/natos/abyss_store.py` (180 lines)

**Key Classes:**
- `AbyssStoreMock(Abyss)`: In-memory Abyss implementation for Phase 5 testing

**Key Methods:**
- `put()`: Store object with deterministic ID generation
- `get()`: Retrieve object (full or metadata-only)
- `exists()`: Check object existence
- `list()`: List objects (optionally filtered by execution_id/kind)
- `delete()`: Remove object
- `stats()`: Return store statistics (total_objects, total_size_bytes, objects_by_kind)

**Implementation Details:**
- Uses `Abyss.generate_deterministic_object_id()` for stable IDs
- Uses `Abyss.generate_deterministic_abyss_id()` for stable abyss_ids
- Internal storage: dict indexed by str(AbyssRef)
- Metadata: auto-generated with SHA256 hashing and ISO timestamps

---

### New File: chorais/natos/envelope_converters_abyss.py

See `/home/calum/dev/chorais/chorais/natos/envelope_converters_abyss.py` (280 lines)

**Key Classes:**
- `AbyssAwareConverters(EnvelopeConverters)`: Extended converters with Abyss routing

**Key Methods:**
- `_maybe_route_to_abyss()`: Routes large payloads to Abyss if store provided
- `output_profiling_abyss()`: output.profiling with Abyss routing
- `output_governance_abyss()`: output.governance with Abyss routing
- `output_workspace_abyss()`: output.workspace with Abyss routing
- `output_lineage_abyss()`: output.lineage with Abyss routing
- `output_test_results_abyss()`: output.test_results with Abyss routing
- `language_ir_dump_abyss()`: language.ir_dump with Abyss routing

**Implementation Pattern:**
1. Build original payload (sorted keys for determinism)
2. Call `_maybe_route_to_abyss()` to check if routing needed
3. If routed: store to Abyss, return envelope with content_ref
4. If not routed: return envelope with inline payload
5. Maintains determinism by sorting all dict keys and using stable hashing

**Backwards Compatibility:**
- Optional `abyss_store` parameter (defaults to None)
- Without store: returns inline payloads (same as original converters)
- With store: routes large payloads to Abyss based on thresholds

---

### New File: tests/unit/test_phase5_abyss_streaming.py

See `/home/calum/dev/chorais/tests/unit/test_phase5_abyss_streaming.py` (400+ lines)

**Test Classes (9 total, 31 tests):**
1. `TestAbyssObjectKind` (2 tests): DIAGRAM kind exists, all kinds defined
2. `TestDeterministicIDGeneration` (4 tests): object_id and abyss_id determinism
3. `TestAbyssRefFormat` (3 tests): URI parsing, roundtrip serialization
4. `TestPayloadRouting` (4 tests): Routing decisions, thresholds, size estimation
5. `TestContentRef` (3 tests): ContentRef creation, serialization, roundtrip
6. `TestStreamingEvent` (3 tests): Event creation, JSON-line, determinism
7. `TestStreamingBuffer` (4 tests): Event buffering, sequencing, deduplication, JSON-lines
8. `TestAbyssStoreMock` (6 tests): Put/get/list/delete/stats/determinism
9. `TestPhase5Summary` (2 tests): Imports, integration determinism

**Coverage:**
- All Phase 5 infrastructure components
- Determinism validation (identical inputs → identical outputs)
- Integration tests

---

### New File: tests/unit/test_converters_abyss_x55.py

See `/home/calum/dev/chorais/tests/unit/test_converters_abyss_x55.py` (350+ lines)

**Test Classes (2 total, 13 tests):**
1. `TestAbyssAwareConverters` (10 tests):
   - Converters importable
   - Small payloads not routed
   - Large payloads routed
   - No Abyss store returns inline
   - Governance deterministic
   - Workspace with assets
   - Lineage with large graphs
   - Test results with coverage
   - IR dump with large data
   - Routing consistency

2. `TestConverterIntegration` (3 tests):
   - All converters present
   - Trace hash determinism
   - Multiple converters with same Abyss store

**Coverage:**
- All Abyss-aware converter methods
- Routing behavior with/without Abyss store
- Determinism guarantees
- Integration with AbyssStoreMock

---

## Test Execution Results

```
Phase 4B Tests:        30 passed, 1 skipped
Phase 5 Tests:         31 passed
Converter Extensions:  13 passed
────────────────────────────────
Total:                 74 passed, 1 skipped, 0 failed
```

### Test Markers Applied
- `@pytest.mark.slow`: Applied to convergence/integration tests exceeding 30s threshold

---

## Determinism Guarantees

All Phase 5 components maintain determinism through:

1. **Abyss IDs:**
   - `object_id = sha256(data)[0:32]` (stable from content)
   - `abyss_id = sha256(execution_id + object_id)[0:32]` (stable from inputs)

2. **Streaming Events:**
   - JSON serialization with `sort_keys=True`
   - Incremental sequence numbers (0, 1, 2, ...)
   - Deduplication by exact JSON-line match

3. **Payload Routing:**
   - Thresholds are deterministic constants (no dynamics)
   - Routing decision is deterministic function of envelope_type + size
   - Content references include SHA256 hash for integrity

4. **Converters:**
   - All dict keys sorted before serialization
   - Trace hashes computed from sorted payloads
   - Envelope IDs derived from sorted inputs

---

## Breaking Changes

**None.** Phase 5 is additive:
- New enum value (DIAGRAM) is additive
- New classes don't affect existing code
- Converters are extended (not modified)
- Abyss-aware converters are optional (backwards compatible)

---

## Integration Points

### For CLI Commands (Planned in Task 4)
```python
from chorais.natos.envelope_converters_abyss import AbyssAwareConverters
from chorais.natos.abyss_store import AbyssStoreMock

# In CLI handler:
store = AbyssStoreMock()
envelope = AbyssAwareConverters.output_profiling_abyss(
    execution_id=exec_id,
    ...,
    abyss_store=store,  # Optional; None if no routing
)
```

### For Streaming (Planned in Task 4)
```python
from chorais.natos.streaming import StreamingBuffer

buffer = StreamingBuffer(execution_id)
buffer.add_event("workflow.step_complete", {"step": "preparation"})
buffer.add_event("workflow.step_complete", {"step": "execution"})
output = buffer.to_json_lines()  # One event per line
```

---

## Files Ready for Production

Phase 5 infrastructure is complete and tested:
- ✅ Abyss object model operationalized
- ✅ Large-payload routing system implemented
- ✅ JSON-Lines streaming support added
- ✅ In-memory Abyss store for testing
- ✅ Converter extensions for Abyss integration
- ✅ Comprehensive test suite (44 tests, all passing)
- ✅ No regressions to Phase 4B (74 tests passing total)

**Next Steps:**
- Task 4: CLI handler integration (chorais, sutarti, chord, cognition)
- Task 8: Session log update with Phase 5 summary
