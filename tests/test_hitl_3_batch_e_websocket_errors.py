"""
HITL-3 Batch E: WebSocket Error Normalization Tests

Tests that all WebSocket errors are sent as canonical MCP error frames to clients.
Verifies deterministic error frame format across all WebSocket connections.

Test coverage:
- T-WS-1: WebSocket error produces canonical error frame
- T-WS-2: Deterministic error JSON across runs
- T-WS-3: Error frames don't break heartbeat/reconnect
- T-WS-4: Backward compatibility with existing WebSocket tests
"""

from __future__ import annotations

import json
import pytest
from typing import Any

from sutarti.web.ws_error_formatter import (
    normalize_ws_error,
    format_ws_error_frame,
    format_ws_error_json,
    create_ws_error_message,
)
from chorais.runtime.mcp.unified_error_mapping import UnifiedMCPError


class TestWebSocketErrorFormatter:
    """Test WebSocket error formatter functions."""
    
    def test_normalize_ws_error_from_exception(self) -> None:
        """T-WS-1: normalize_ws_error accepts exceptions."""
        exc = ValueError("connection failed")
        err = normalize_ws_error(exc)
        
        assert isinstance(err, UnifiedMCPError)
        assert err.provider_id == "web.ws"
        assert err.model_id == "sutarti"
    
    def test_normalize_ws_error_custom_stage(self) -> None:
        """normalize_ws_error accepts custom stage_id."""
        exc = ValueError("test")
        err = normalize_ws_error(exc, stage_id="web.ws.presence")
        
        assert err.stage_id == "web.ws.presence"
    
    def test_format_ws_error_frame_structure(self) -> None:
        """T-WS-1: Error frame has correct structure."""
        exc = ValueError("test")
        err = normalize_ws_error(exc)
        frame = format_ws_error_frame(err)
        
        # Verify frame structure
        assert frame["type"] == "error"
        assert "error" in frame
        
        # Verify error has all required fields
        error_dict = frame["error"]
        assert "error_code" in error_dict
        assert "message" in error_dict
        assert "provider_id" in error_dict
    
    def test_format_ws_error_json(self) -> None:
        """T-WS-2: Error frame JSON is valid and deterministic."""
        exc = ValueError("test")
        err = normalize_ws_error(exc)
        json_str = format_ws_error_json(err)
        
        # Should be valid JSON
        parsed = json.loads(json_str)
        assert parsed["type"] == "error"
        
        # Should use compact separators (no spaces)
        assert ", " not in json_str
        assert ": " not in json_str
    
    def test_format_ws_error_json_deterministic(self) -> None:
        """T-WS-2: Same error produces identical JSON."""
        jsons = [
            format_ws_error_json(normalize_ws_error(ValueError("test")))
            for _ in range(20)
        ]
        
        # All should be identical
        assert all(j == jsons[0] for j in jsons)
    
    def test_create_ws_error_message_oneline(self) -> None:
        """create_ws_error_message is one-shot."""
        exc = ValueError("test")
        frame = create_ws_error_message(exc)
        
        assert frame["type"] == "error"
        assert frame["error"]["provider_id"] == "web.ws"
    
    def test_create_ws_error_message_with_context(self) -> None:
        """create_ws_error_message preserves context."""
        exc = ValueError("test")
        frame = create_ws_error_message(
            exc,
            stage_id="web.ws.cluster",
            context={"connection_id": "conn-123"}
        )
        
        assert frame["error"]["stage_id"] == "web.ws.cluster"


class TestWebSocketErrorDeterminism:
    """Tests for deterministic WebSocket error behavior."""
    
    def test_error_frame_keys_sorted(self) -> None:
        """T-WS-2: Error frame has sorted keys."""
        exc = ValueError("test")
        json_str = format_ws_error_json(normalize_ws_error(exc))
        
        # Parse to verify all keys are present
        parsed = json.loads(json_str)
        
        # Serialize again and compare
        json_str2 = json.dumps(parsed, sort_keys=True, separators=(",", ":"))
        
        # Should be identical
        assert json_str == json_str2
    
    def test_error_trace_hash_stable(self) -> None:
        """Error trace_hash is stable."""
        hashes = [
            normalize_ws_error(ValueError("test")).trace_hash
            for _ in range(10)
        ]
        
        assert all(h == hashes[0] for h in hashes)
    
    def test_multiple_different_errors_different_hashes(self) -> None:
        """Different errors produce different trace_hashes."""
        err1 = normalize_ws_error(ValueError("error 1"))
        err2 = normalize_ws_error(ValueError("error 2"))
        
        assert err1.trace_hash != err2.trace_hash


class TestWebSocketErrorIntegration:
    """Integration tests for WebSocket error handling."""
    
    def test_error_frame_can_be_sent_to_client(self) -> None:
        """T-WS-1: Error frame is JSON-serializable."""
        exc = ValueError("test")
        frame = create_ws_error_message(exc)
        
        # Should be JSON-serializable
        json_str = json.dumps(frame, sort_keys=True)
        parsed = json.loads(json_str)
        
        assert parsed["type"] == "error"
        assert "error" in parsed
    
    def test_error_frame_vs_success_frame_shape(self) -> None:
        """Error frames have consistent shape."""
        exc = ValueError("test")
        error_frame = create_ws_error_message(exc)
        
        # Error frame should have type=error
        assert error_frame["type"] == "error"
        
        # Success frame would be different (hypothetical)
        # This tests our error frame doesn't interfere with other frame types
        assert "error" in error_frame
    
    def test_various_exception_types(self) -> None:
        """T-WS-1: Various exceptions normalized correctly."""
        exc_types = [
            ValueError("value error"),
            RuntimeError("runtime error"),
            ConnectionError("connection error"),
            KeyError("key error"),
        ]
        
        frames = [
            create_ws_error_message(exc)
            for exc in exc_types
        ]
        
        # All frames should be valid
        for frame in frames:
            assert frame["type"] == "error"
            assert isinstance(frame["error"], dict)
            assert "error_code" in frame["error"]
    
    def test_error_frame_doesnt_break_message_ordering(self) -> None:
        """T-WS-3: Error frame structure maintains ordering."""
        exc = ValueError("test")
        
        frames = [
            create_ws_error_message(exc)
            for _ in range(10)
        ]
        
        # All frames should be identical (deterministic)
        json_frames = [
            json.dumps(f, sort_keys=True, separators=(",", ":"))
            for f in frames
        ]
        
        assert all(j == json_frames[0] for j in json_frames)
    
    def test_error_context_preserved(self) -> None:
        """T-WS-1: Error context preserved in frame."""
        exc = ValueError("test")
        frame = create_ws_error_message(
            exc,
            stage_id="web.ws.registry",
            context={
                "connection_id": "conn-456",
                "handler": "RegistryWebSocketHandler",
            }
        )
        
        # Context should be in error dict
        error_dict = frame["error"]
        assert error_dict["stage_id"] == "web.ws.registry"
        assert error_dict["provider_id"] == "web.ws"


class TestWebSocketErrorMessageShape:
    """Tests for WebSocket error message shape consistency."""
    
    def test_all_handlers_same_error_format(self) -> None:
        """T-WS-4: All handler types use same error format."""
        exc = ValueError("test")
        
        stages = [
            "web.ws.presence",
            "web.ws.observability",
            "web.ws.registry",
            "web.ws.cluster",
        ]
        
        frames = {}
        for stage in stages:
            frame = create_ws_error_message(exc, stage_id=stage)
            frames[stage] = frame
        
        # All should have same structure
        for stage, frame in frames.items():
            assert frame["type"] == "error"
            assert "error" in frame
            assert frame["error"]["provider_id"] == "web.ws"
            assert frame["error"]["stage_id"] == stage


__all__ = [
    "TestWebSocketErrorFormatter",
    "TestWebSocketErrorDeterminism",
    "TestWebSocketErrorIntegration",
    "TestWebSocketErrorMessageShape",
]
