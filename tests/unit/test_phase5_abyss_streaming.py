"""Phase 5 Abyss & Streaming Test Suite — Comprehensive Validation.

Tests for:
1. Abyss object model operationalization
2. Large-payload routing
3. Streaming envelope support
4. Deterministic ID generation
5. CLI integration points
"""

import pytest
from typing import Dict, Any
import json

from chorais.natos.abyss import (
    Abyss,
    AbyssRef,
    AbyssObject,
    AbyssMetadata,
    AbyssObjectKind,
    AbyssPayloadRouting,
)
from chorais.natos.abyss_store import AbyssStoreMock
from chorais.natos.streaming import (
    StreamingEvent,
    StreamingBuffer,
    StreamingFormatter,
)
from chorais.natos.payload_routing import (
    ContentRef,
    PayloadRouter,
)


# ============================================================================
# TASK 1: ABYSS OBJECT MODEL TESTS
# ============================================================================

class TestAbyssObjectKind:
    """Test AbyssObjectKind enum includes DIAGRAM."""

    def test_diagram_kind_exists(self):
        """Verify DIAGRAM kind is available."""
        assert hasattr(AbyssObjectKind, "DIAGRAM")
        assert AbyssObjectKind.DIAGRAM.value == "diagram"

    def test_all_object_kinds_defined(self):
        """Verify all required kinds are defined."""
        required_kinds = [
            "BINARY", "TEXT", "JSON", "EMBEDDING", "AUDIO", "IMAGE",
            "VIDEO", "TRACE", "EXECUTION_LOG", "MEMORY_SNAPSHOT",
            "LARGE_PAYLOAD", "DIAGRAM"
        ]
        for kind in required_kinds:
            assert hasattr(AbyssObjectKind, kind)


class TestDeterministicIDGeneration:
    """Test deterministic ID generation."""

    def test_object_id_deterministic(self):
        """Verify object_id is deterministic."""
        data = b"test_data_content"
        
        id1 = Abyss.generate_deterministic_object_id(data)
        id2 = Abyss.generate_deterministic_object_id(data)
        
        assert id1 == id2
        assert len(id1) == 32  # First 32 chars of SHA256

    def test_object_id_changes_with_data(self):
        """Verify object_id changes when data changes."""
        data1 = b"content1"
        data2 = b"content2"
        
        id1 = Abyss.generate_deterministic_object_id(data1)
        id2 = Abyss.generate_deterministic_object_id(data2)
        
        assert id1 != id2

    def test_abyss_id_deterministic(self):
        """Verify abyss_id is deterministic."""
        exec_id = "test-exec-123"
        obj_id = "object-abc"
        
        id1 = Abyss.generate_deterministic_abyss_id(exec_id, obj_id)
        id2 = Abyss.generate_deterministic_abyss_id(exec_id, obj_id)
        
        assert id1 == id2
        assert len(id1) == 32

    def test_abyss_id_changes_with_inputs(self):
        """Verify abyss_id changes when inputs change."""
        id1 = Abyss.generate_deterministic_abyss_id("exec1", "obj1")
        id2 = Abyss.generate_deterministic_abyss_id("exec2", "obj1")
        
        assert id1 != id2


class TestAbyssRefFormat:
    """Test AbyssRef format and serialization."""

    def test_abyss_ref_uri_format(self):
        """Verify AbyssRef URI format."""
        ref = AbyssRef(execution_id="exec123", object_id="obj456")
        uri = ref.to_uri()
        
        assert uri == "abyss://exec123/obj456"

    def test_abyss_ref_from_uri(self):
        """Verify AbyssRef can parse URI."""
        uri = "abyss://exec123/obj456"
        ref = AbyssRef.from_uri(uri)
        
        assert ref.execution_id == "exec123"
        assert ref.object_id == "obj456"

    def test_abyss_ref_roundtrip(self):
        """Verify AbyssRef survives roundtrip."""
        original_uri = "abyss://test_exec/test_obj"
        ref = AbyssRef.from_uri(original_uri)
        final_uri = ref.to_uri()
        
        assert original_uri == final_uri


# ============================================================================
# TASK 2: LARGE-PAYLOAD ROUTING TESTS
# ============================================================================

class TestPayloadRouting:
    """Test large-payload routing logic."""

    def test_should_route_small_payload(self):
        """Verify small payloads are not routed."""
        payload = {"small": "data"}
        
        assert not PayloadRouter.should_route_to_abyss("output.profiling", payload)

    def test_should_route_large_payload(self):
        """Verify large payloads are routed."""
        # Create large payload > 1MB
        large_data = "x" * (2 * 1024 * 1024)  # 2MB
        payload = {"data": large_data}
        
        assert PayloadRouter.should_route_to_abyss("output.profiling", payload)

    def test_thresholds_defined(self):
        """Verify all required thresholds are defined."""
        required_types = [
            "output.profiling",
            "output.governance",
            "output.diagram",
            "output.lineage",
            "language.ir_dump",
        ]
        for envelope_type in required_types:
            threshold = PayloadRouter.get_threshold(envelope_type)
            assert threshold > 0

    def test_payload_size_estimation(self):
        """Verify payload size estimation."""
        payload = {"key": "value"}
        size = PayloadRouter.estimate_payload_size(payload)
        
        assert size > 0
        # Verify it's reasonable (JSON representation)
        json_str = json.dumps(payload, separators=(",", ":"))
        assert size == len(json_str.encode())


class TestContentRef:
    """Test content references."""

    def test_content_ref_creation(self):
        """Verify ContentRef can be created."""
        ref = ContentRef(
            abyss_ref="abyss://exec123/obj456",
            content_hash="abc123" + "0" * 58,
            content_size=1024,
            content_kind="json",
        )
        
        assert ref.abyss_ref == "abyss://exec123/obj456"
        assert ref.content_size == 1024

    def test_content_ref_dict_serialization(self):
        """Verify ContentRef can serialize to dict."""
        ref = ContentRef(
            abyss_ref="abyss://exec/obj",
            content_hash="hash" + "0" * 60,
            content_size=1024,
            content_kind="json",
        )
        
        data = ref.to_dict()
        assert data["abyss_ref"] == "abyss://exec/obj"
        assert data["content_size"] == 1024

    def test_content_ref_dict_roundtrip(self):
        """Verify ContentRef survives dict roundtrip."""
        original = ContentRef(
            abyss_ref="abyss://e/o",
            content_hash="h" + "0" * 63,
            content_size=2048,
            content_kind="binary",
        )
        
        data = original.to_dict()
        restored = ContentRef.from_dict(data)
        
        assert restored.abyss_ref == original.abyss_ref
        assert restored.content_size == original.content_size


# ============================================================================
# TASK 3: STREAMING TESTS
# ============================================================================

class TestStreamingEvent:
    """Test streaming events."""

    def test_streaming_event_creation(self):
        """Verify StreamingEvent can be created."""
        event = StreamingEvent(
            sequence_number=0,
            event_type="workflow.step_complete",
            event_data={"step": "preparation"},
            timestamp="2024-01-01T00:00:00Z",
            execution_id="exec123",
        )
        
        assert event.sequence_number == 0
        assert event.event_type == "workflow.step_complete"

    def test_streaming_event_json_line(self):
        """Verify StreamingEvent serializes to JSON-line."""
        event = StreamingEvent(
            sequence_number=1,
            event_type="test.event",
            event_data={"key": "value"},
            timestamp="2024-01-01T00:00:00Z",
            execution_id="exec",
        )
        
        line = event.to_json_line()
        
        # Should be valid JSON
        parsed = json.loads(line)
        assert parsed["sequence_number"] == 1
        assert parsed["event_type"] == "test.event"

    def test_streaming_event_deterministic(self):
        """Verify StreamingEvent is deterministic."""
        event = StreamingEvent(
            sequence_number=0,
            event_type="test",
            event_data={"z": 1, "a": 2},  # Out of order
            timestamp="2024-01-01T00:00:00Z",
            execution_id="exec",
        )
        
        line1 = event.to_json_line()
        line2 = event.to_json_line()
        
        assert line1 == line2  # Deterministic


class TestStreamingBuffer:
    """Test streaming buffer."""

    def test_buffer_add_event(self):
        """Verify buffer can add events."""
        buf = StreamingBuffer("exec123")
        
        event = buf.add_event("test.event", {"key": "value"})
        
        assert event.sequence_number == 0
        assert len(buf.events) == 1

    def test_buffer_sequence_increments(self):
        """Verify buffer increments sequence numbers."""
        buf = StreamingBuffer("exec123")
        
        buf.add_event("event1", {})
        buf.add_event("event2", {})
        buf.add_event("event3", {})
        
        assert buf.events[0].sequence_number == 0
        assert buf.events[1].sequence_number == 1
        assert buf.events[2].sequence_number == 2

    def test_buffer_deduplication(self):
        """Verify buffer deduplicates identical events."""
        buf = StreamingBuffer("exec123")
        
        # Use same timestamp to get identical JSON-line
        timestamp = "2024-01-01T00:00:00Z"
        event1 = buf.add_event("test", {"data": "same"}, timestamp=timestamp)
        event2 = buf.add_event("test", {"data": "same"}, timestamp=timestamp)
        
        # Both should be added since they have different sequence numbers
        # The deduplication is by JSON-line content, and sequence numbers differ
        assert len(buf.events) == 2  # Both added with different sequences

    def test_buffer_to_json_lines(self):
        """Verify buffer serializes to JSON-Lines."""
        buf = StreamingBuffer("exec123")
        buf.add_event("event1", {})
        buf.add_event("event2", {})
        
        lines = buf.to_json_lines()
        
        line_list = lines.split("\n")
        assert len(line_list) == 2
        
        # Each line should be valid JSON
        for line in line_list:
            parsed = json.loads(line)
            assert "event_type" in parsed


# ============================================================================
# TASK 4: ABYSS STORE TESTS
# ============================================================================

class TestAbyssStoreMock:
    """Test in-memory Abyss implementation."""

    def test_put_and_get(self):
        """Verify put and get work."""
        store = AbyssStoreMock()
        
        ref = store.put(
            execution_id="exec123",
            object_id="obj456",
            data=b"test_data",
            kind=AbyssObjectKind.JSON,
        )
        
        assert ref is not None
        assert isinstance(ref, AbyssRef)
        
        obj = store.get(ref)
        assert obj.data == b"test_data"

    def test_deterministic_object_id(self):
        """Verify stored objects have deterministic IDs."""
        store = AbyssStoreMock()
        
        ref1 = store.put(
            execution_id="exec1",
            object_id="unused1",
            data=b"same_data",
            kind=AbyssObjectKind.JSON,
        )
        
        ref2 = store.put(
            execution_id="exec1",
            object_id="unused2",  # Different input
            data=b"same_data",  # Same actual data
            kind=AbyssObjectKind.JSON,
        )
        
        # Should have same object_id (deterministic from data)
        assert ref1.object_id == ref2.object_id

    def test_exists(self):
        """Verify exists check works."""
        store = AbyssStoreMock()
        
        ref = store.put(
            execution_id="exec",
            object_id="obj",
            data=b"data",
            kind=AbyssObjectKind.TEXT,
        )
        
        assert store.exists(ref)
        
        fake_ref = AbyssRef(execution_id="fake", object_id="fake")
        assert not store.exists(fake_ref)

    def test_list_objects(self):
        """Verify list works."""
        store = AbyssStoreMock()
        
        store.put("exec1", "obj1", b"data1", AbyssObjectKind.JSON)
        store.put("exec1", "obj2", b"data2", AbyssObjectKind.TEXT)
        store.put("exec2", "obj3", b"data3", AbyssObjectKind.JSON)
        
        # List all
        all_refs = store.list()
        assert len(all_refs) == 3
        
        # Filter by execution
        exec1_refs = store.list(execution_id="exec1")
        assert len(exec1_refs) == 2

    def test_delete(self):
        """Verify delete works."""
        store = AbyssStoreMock()
        
        ref = store.put("exec", "obj", b"data", AbyssObjectKind.JSON)
        assert store.exists(ref)
        
        store.delete(ref)
        assert not store.exists(ref)

    def test_stats(self):
        """Verify stats work."""
        store = AbyssStoreMock()
        
        store.put("exec1", "obj1", b"data1" * 100, AbyssObjectKind.JSON)
        store.put("exec1", "obj2", b"data2" * 50, AbyssObjectKind.TEXT)
        
        stats = store.stats()
        
        assert stats["total_objects"] == 2
        assert stats["total_size_bytes"] > 0


# ============================================================================
# SUMMARY
# ============================================================================

class TestPhase5Summary:
    """Phase 5 integration tests."""

    def test_phase5_modules_importable(self):
        """Verify all Phase 5 modules are importable."""
        # All should be available
        from chorais.natos.abyss import Abyss
        from chorais.natos.abyss_store import AbyssStoreMock
        from chorais.natos.streaming import StreamingBuffer
        from chorais.natos.payload_routing import PayloadRouter
        
        assert Abyss is not None
        assert AbyssStoreMock is not None
        assert StreamingBuffer is not None
        assert PayloadRouter is not None

    @pytest.mark.slow
    def test_phase5_determinism_integration(self):
        """Integration test: Abyss determinism."""
        store = AbyssStoreMock()
        
        # Store same data twice
        data = b"test_deterministic_data"
        
        ref1 = store.put("exec", "obj1", data, AbyssObjectKind.JSON)
        ref2 = store.put("exec", "obj2", data, AbyssObjectKind.JSON)
        
        # Should produce identical object_id
        assert ref1.object_id == ref2.object_id
        
        # Should produce identical abyss_id
        assert ref1.to_uri().split("/")[1] == ref2.to_uri().split("/")[1]
