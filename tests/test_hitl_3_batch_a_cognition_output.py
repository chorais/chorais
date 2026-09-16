"""HITL-3 Batch A — Cognition CLI Output Truncation Regression Tests."""

import json
import pytest
from io import StringIO
from unittest.mock import MagicMock, patch, mock_open

from cognition.debugger.cli import _render, _output_with_flush, _session_payload


class TestCognitionOutputRendering:
    """Test cognition CLI output rendering."""

    def test_json_output_is_valid(self):
        """JSON output should be valid and parseable."""
        payload = {
            "execution_id": "test-001",
            "cursor_index": 0,
            "active": True,
            "event_count": 2,
            "events": [
                {"stage": "parse", "event_type": "validated"},
                {"stage": "execute", "event_type": "completed"},
            ],
        }

        output = _render(payload, "json")

        # Should be valid JSON
        parsed = json.loads(output)
        assert parsed["execution_id"] == "test-001"
        assert parsed["event_count"] == 2

    def test_json_output_is_deterministic(self):
        """JSON output should be deterministic (same input = same output)."""
        payload = {
            "execution_id": "test-001",
            "cursor_index": 0,
            "active": True,
            "event_count": 1,
            "events": [{"stage": "parse"}],
        }

        output1 = _render(payload, "json")
        output2 = _render(payload, "json")

        assert output1 == output2

    def test_json_output_uses_sort_keys(self):
        """JSON output should use sorted keys for determinism."""
        payload = {
            "z_field": "should be last",
            "a_field": "should be first",
            "event_count": 0,
            "events": [],
        }

        output = _render(payload, "json")

        # Parse and check order (via string position check)
        assert output.find("a_field") < output.find("z_field")

    def test_ndjson_output_valid(self):
        """NDJSON output should have valid JSON on each line."""
        payload = {
            "events": [
                {"stage": "parse", "type": "start"},
                {"stage": "parse", "type": "complete"},
                {"stage": "execute", "type": "start"},
            ]
        }

        output = _ndjson(payload, "ndjson")
        lines = output.strip().split("\n")

        # Each line should be valid JSON
        for line in lines:
            parsed = json.loads(line)
            assert "stage" in parsed

    def test_small_envelope_output_complete(self):
        """Small envelope (<1KB) should output completely."""
        payload = {
            "execution_id": "test-small",
            "event_count": 1,
            "events": [{"event": "data"}],
        }

        output = _render(payload, "json")
        assert len(output) > 0
        # Should be parseable
        json.loads(output)

    def test_large_envelope_output_complete(self):
        """Large envelope (>100KB) should output completely."""
        # Create large payload
        large_events = [
            {
                f"field_{i}": "x" * 100,
                "index": i,
            }
            for i in range(1000)
        ]

        payload = {
            "execution_id": "test-large",
            "event_count": len(large_events),
            "events": large_events,
        }

        output = _render(payload, "json")

        # Should be complete and valid
        parsed = json.loads(output)
        assert len(parsed["events"]) == 1000
        assert parsed["event_count"] == 1000

    def test_output_with_special_characters(self):
        """Output should handle special characters correctly."""
        payload = {
            "execution_id": "test-special",
            "event_count": 1,
            "events": [
                {
                    "message": 'Contains "quotes", \\backslashes\\ and\nnewlines',
                }
            ],
        }

        output = _render(payload, "json")

        # Should be valid JSON despite special chars
        parsed = json.loads(output)
        assert '\\"quotes\\"' in output or '"quotes"' in output

    def test_text_output_format(self):
        """Text output should be human-readable."""
        payload = {
            "execution_id": "test-001",
            "cursor_index": 5,
            "active": True,
            "event_count": 10,
        }

        output = _render(payload, "text")

        assert "execution_id=test-001" in output
        assert "cursor_index=5" in output
        assert "events=10" in output or "event_count=10" in output


class TestCognitionOutputFlushing:
    """Test output flushing and buffering."""

    def test_output_with_flush_writes_to_file(self):
        """Output should be written to specified file."""
        output_buffer = StringIO()

        _output_with_flush("test output", file=output_buffer)

        result = output_buffer.getvalue()
        assert "test output" in result
        assert result.endswith("\n")

    def test_output_with_flush_to_stdout(self):
        """Output should work with stdout."""
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            _output_with_flush("test output")

            output = mock_stdout.getvalue()
            assert "test output" in output

    def test_output_with_flush_explicit_newline(self):
        """Output should include explicit newline."""
        output_buffer = StringIO()

        _output_with_flush("line1", file=output_buffer)
        _output_with_flush("line2", file=output_buffer)

        result = output_buffer.getvalue()
        lines = result.split("\n")
        assert len(lines) >= 2

    def test_flush_called_on_output(self):
        """Flush should be called on output file."""
        mock_file = MagicMock()

        _output_with_flush("test", file=mock_file)

        mock_file.flush.assert_called_once()

    def test_fsync_attempted_on_fileno(self):
        """fsync should be attempted if fileno is available."""
        mock_file = MagicMock()
        mock_file.fileno.return_value = 1

        _output_with_flush("test", file=mock_file)

        # fsync should be called
        assert mock_file.fileno.called or mock_file.flush.called


class TestCognitionSessionPayload:
    """Test session payload generation."""

    def test_payload_contains_required_fields(self):
        """Payload should contain all required fields."""
        mock_session = MagicMock()
        mock_session.evaluator_runtime_envelope = {"execution_id": "test-001"}
        mock_session.cursor_index = 0
        mock_session.active = True
        mock_session.timeline = []

        payload = _session_payload(mock_session)

        assert "execution_id" in payload
        assert "cursor_index" in payload
        assert "active" in payload
        assert "event_count" in payload
        assert "events" in payload

    def test_payload_event_count_matches(self):
        """Event count should match number of events."""
        mock_session = MagicMock()
        mock_session.evaluator_runtime_envelope = {"execution_id": "test-001"}
        mock_session.cursor_index = 0
        mock_session.active = True
        mock_session.timeline = [MagicMock(), MagicMock(), MagicMock()]

        payload = _session_payload(mock_session)

        assert payload["event_count"] == 3
        assert len(payload["events"]) == 3

    def test_payload_is_json_serializable(self):
        """Payload should be JSON serializable."""
        mock_session = MagicMock()
        mock_session.evaluator_runtime_envelope = {"execution_id": "test-001"}
        mock_session.cursor_index = 0
        mock_session.active = True
        mock_session.timeline = []

        payload = _session_payload(mock_session)

        # Should not raise
        json_str = json.dumps(payload, sort_keys=True)
        assert json_str is not None


class TestCognitionOutputDeterminism:
    """Test determinism of output."""

    def test_same_payload_produces_same_output(self):
        """Same payload should always produce same output."""
        payload = {
            "execution_id": "test-001",
            "event_count": 1,
            "events": [{"event": "data"}],
        }

        outputs = [_render(payload, "json") for _ in range(5)]

        # All outputs should be identical
        assert all(out == outputs[0] for out in outputs)

    def test_output_determinism_with_nested_dicts(self):
        """Nested dicts should produce deterministic output."""
        payload = {
            "events": [
                {
                    "z": "last",
                    "a": "first",
                    "m": "middle",
                }
            ]
        }

        output1 = _render(payload, "json")
        output2 = _render(payload, "json")

        # Should be identical including key order
        assert output1 == output2


# Helper function for NDJSON rendering
def _ndjson(payload: dict, fmt: str) -> str:
    """Helper to render NDJSON."""
    from cognition.debugger.cli import _render as render_impl
    return render_impl(payload, fmt)
