"""
Test suite for HITL-2 Batch D: Debugging, Trace/Replay & Governance CLI.

Tests:
- Envelope I/O (save/load/determinism)
- Governance utils (summary, defaults, inspection)
- Debug command help and examples
- Governance CLI clarity and validation
- Round-trip determinism for envelopes
"""

from __future__ import annotations

import json
import pytest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch, MagicMock

from chorais.cli.envelope_io import EnvelopeIO, EnvelopeMetadata
from chorais.cli.governance_utils import GovernanceInspector, GovernanceDefaults


class TestEnvelopeIO:
    """Test envelope I/O operations."""
    
    def test_save_envelope_creates_file(self):
        """Test saving envelope creates deterministic file."""
        with TemporaryDirectory() as tmpdir:
            envelope = {
                "execution_id": "exec-001",
                "trace": [
                    {"timestamp": "2026-09-07T10:00:00Z", "event": "start"},
                    {"timestamp": "2026-09-07T10:00:01Z", "event": "end"},
                ]
            }
            
            path = Path(tmpdir) / "envelope.json"
            EnvelopeIO.save_envelope(envelope, path)
            
            assert path.exists()
            
            # Load and verify
            loaded = EnvelopeIO.load_envelope(path)
            assert loaded["execution_id"] == "exec-001"
            assert len(loaded["trace"]) == 2
    
    def test_envelope_determinism(self):
        """Test envelope save/load produces identical JSON."""
        with TemporaryDirectory() as tmpdir:
            envelope = {
                "z_field": 1,
                "a_field": 2,
                "m_field": 3,
                "trace": [
                    {"z": 1, "a": 2},
                    {"m": 3, "b": 4},
                ]
            }
            
            path = Path(tmpdir) / "envelope.json"
            
            # Save twice
            EnvelopeIO.save_envelope(envelope, path)
            json1 = path.read_text()
            
            EnvelopeIO.save_envelope(envelope, path)
            json2 = path.read_text()
            
            # Should be identical
            assert json1 == json2
            
            # Should have sorted keys
            assert json1.index('"a_field"') < json1.index('"z_field"')
    
    def test_load_envelope_from_disk(self):
        """Test loading envelope from disk."""
        with TemporaryDirectory() as tmpdir:
            envelope = {"execution_id": "test", "trace": []}
            path = Path(tmpdir) / "env.json"
            
            EnvelopeIO.save_envelope(envelope, path)
            loaded = EnvelopeIO.load_envelope(path)
            
            assert loaded["execution_id"] == "test"
            assert isinstance(loaded["trace"], list)
    
    def test_validate_envelope_valid(self):
        """Test envelope validation accepts valid envelopes."""
        envelope = {
            "execution_id": "exec-001",
            "trace": [{"event": "start"}]
        }
        
        is_valid, error = EnvelopeIO.validate_envelope(envelope)
        assert is_valid
        assert error is None
    
    def test_validate_envelope_invalid_type(self):
        """Test envelope validation rejects non-dict."""
        is_valid, error = EnvelopeIO.validate_envelope("not a dict")
        assert not is_valid
        assert "must be a dictionary" in error
    
    def test_validate_envelope_invalid_trace(self):
        """Test envelope validation checks trace structure."""
        envelope = {"execution_id": "test", "trace": "not a list"}
        
        is_valid, error = EnvelopeIO.validate_envelope(envelope)
        assert not is_valid
        assert "list" in error.lower()
    
    def test_merge_envelopes(self):
        """Test merging two envelopes."""
        env1 = {
            "execution_id": "exec-001",
            "trace": [{"event": "step1"}],
            "metadata": {"key1": "value1"}
        }
        env2 = {
            "execution_id": "exec-002",
            "trace": [{"event": "step2"}],
            "metadata": {"key2": "value2"}
        }
        
        merged = EnvelopeIO.merge_envelopes(env1, env2)
        
        # Primary takes precedence
        assert merged["execution_id"] == "exec-001"
        
        # Traces are merged
        assert len(merged["trace"]) == 2
        
        # Metadata is merged
        assert merged["metadata"]["key1"] == "value1"
        assert merged["metadata"]["key2"] == "value2"
    
    def test_to_deterministic_json(self):
        """Test JSON serialization is deterministic."""
        envelope = {"z": 1, "a": 2, "m": 3}
        
        json1 = EnvelopeIO.to_deterministic_json(envelope)
        json2 = EnvelopeIO.to_deterministic_json(envelope)
        
        # Should be identical strings
        assert json1 == json2
        
        # Should have sorted keys
        assert json1.index('"a"') < json1.index('"z"')
    
    def test_from_json_string(self):
        """Test parsing envelope from JSON string."""
        json_str = '{"execution_id": "test", "trace": []}'
        
        envelope = EnvelopeIO.from_json_string(json_str)
        
        assert envelope["execution_id"] == "test"
        assert isinstance(envelope["trace"], list)


class TestEnvelopeMetadata:
    """Test envelope metadata extraction."""
    
    def test_extract_trace_hash(self):
        """Test extracting trace hash."""
        envelope = {
            "metadata": {
                "trace_hash": "abc123def456"
            }
        }
        
        hash_val = EnvelopeMetadata.extract_trace_hash(envelope)
        assert hash_val == "abc123def456"
    
    def test_extract_execution_id(self):
        """Test extracting execution ID."""
        envelope = {"execution_id": "exec-001"}
        
        exec_id = EnvelopeMetadata.extract_execution_id(envelope)
        assert exec_id == "exec-001"
    
    def test_extract_truncation_info(self):
        """Test extracting truncation metadata."""
        envelope = {
            "metadata": {
                "truncation": {
                    "was_truncated": True,
                    "reason": "token_limit"
                }
            }
        }
        
        trunc = EnvelopeMetadata.extract_truncation_info(envelope)
        assert trunc["was_truncated"] is True
    
    def test_has_error_true(self):
        """Test error detection in envelope."""
        envelope = {"error": "Something went wrong"}
        assert EnvelopeMetadata.has_error(envelope)
    
    def test_has_error_false(self):
        """Test envelope without error."""
        envelope = {"execution_id": "test"}
        assert not EnvelopeMetadata.has_error(envelope)
    
    def test_extract_errors_from_field(self):
        """Test extracting error from error field."""
        envelope = {"error": "Test error"}
        
        errors = EnvelopeMetadata.extract_errors(envelope)
        assert len(errors) == 1
        assert errors[0]["error"] == "Test error"
    
    def test_extract_errors_from_trace(self):
        """Test extracting errors from trace events."""
        envelope = {
            "trace": [
                {"event_type": "error", "message": "Error 1"},
                {"event_type": "error", "message": "Error 2"},
                {"event_type": "start", "message": "Start"},
            ]
        }
        
        errors = EnvelopeMetadata.extract_errors(envelope)
        assert len(errors) == 2
    
    def test_get_summary(self):
        """Test getting envelope summary."""
        envelope = {
            "execution_id": "exec-001",
            "metadata": {
                "trace_hash": "abc123",
                "custom": "value"
            },
            "trace": [{"event": "start"}],
            "error": "Test error"
        }
        
        summary = EnvelopeMetadata.get_summary(envelope)
        
        assert summary["execution_id"] == "exec-001"
        assert summary["trace_hash"] == "abc123"
        assert summary["trace_events"] == 1
        assert summary["has_error"] is True
        assert summary["error_count"] == 1


class TestGovernanceInspector:
    """Test governance inspection utilities."""
    
    def test_governance_summary_structure(self):
        """Test governance summary has expected structure."""
        inspector = GovernanceInspector()
        summary = inspector.get_governance_summary()
        
        assert "active_posture" in summary
        assert "policies" in summary
        assert "provenance_chain" in summary
        assert "metadata" in summary
    
    def test_governance_defaults_structure(self):
        """Test governance defaults has expected structure."""
        inspector = GovernanceInspector()
        defaults = inspector.get_governance_defaults()
        
        assert "default_profile" in defaults
        assert "stdlib_profiles" in defaults
        assert "workspace_profiles" in defaults
        assert "plugin_profiles" in defaults
    
    def test_validate_governance_metadata_valid(self):
        """Test governance metadata validation accepts valid metadata."""
        inspector = GovernanceInspector()
        metadata = {
            "posture": "protected",
            "immutable": True,
        }
        
        is_valid, errors = inspector.validate_governance_metadata(metadata)
        assert is_valid
        assert len(errors) == 0
    
    def test_validate_governance_metadata_missing_posture(self):
        """Test validation requires posture field."""
        inspector = GovernanceInspector()
        metadata = {"immutable": True}
        
        is_valid, errors = inspector.validate_governance_metadata(metadata)
        assert not is_valid
        assert any("posture" in e.lower() for e in errors)
    
    def test_validate_governance_metadata_invalid_posture(self):
        """Test validation checks posture value."""
        inspector = GovernanceInspector()
        metadata = {"posture": "invalid_value"}
        
        is_valid, errors = inspector.validate_governance_metadata(metadata)
        assert not is_valid
        assert any("invalid" in e.lower() or "posture" in e.lower() for e in errors)


class TestGovernanceDefaults:
    """Test governance defaults."""
    
    def test_stdlib_defaults(self):
        """Test stdlib has protected posture by default."""
        defaults = GovernanceDefaults.STDLIB_DEFAULTS
        
        assert defaults["posture"] == "protected"
        assert defaults["immutable"] is True
    
    def test_workspace_defaults(self):
        """Test workspace has default posture by default."""
        defaults = GovernanceDefaults.WORKSPACE_DEFAULTS
        
        assert defaults["posture"] == "default"
        assert defaults["immutable"] is False
    
    def test_get_defaults_structure(self):
        """Test get_defaults returns all defaults."""
        defaults = GovernanceDefaults.get_defaults()
        
        assert "stdlib" in defaults
        assert "workspace" in defaults
        assert "plugins" in defaults
        assert "active_profile" in defaults
    
    def test_get_posture_for_namespace(self):
        """Test getting default posture by namespace."""
        assert GovernanceDefaults.get_posture_for_namespace("stdlib") == "protected"
        assert GovernanceDefaults.get_posture_for_namespace("workspace") == "default"
        assert GovernanceDefaults.get_posture_for_namespace("plugins") == "trusted"
        assert GovernanceDefaults.get_posture_for_namespace("unknown") == "default"


class TestEnvelopeRoundTrip:
    """Test envelope round-trip determinism."""
    
    def test_save_load_determinism(self):
        """Test saving and loading produces identical JSON."""
        with TemporaryDirectory() as tmpdir:
            envelope = {
                "execution_id": "exec-001",
                "trace": [
                    {"timestamp": "2026-09-07T10:00:00Z", "event": "start"},
                    {"timestamp": "2026-09-07T10:00:01Z", "event": "end"},
                ],
                "metadata": {
                    "trace_hash": "abc123def456",
                    "source": "test"
                }
            }
            
            path = Path(tmpdir) / "envelope.json"
            
            # Save
            EnvelopeIO.save_envelope(envelope, path)
            json1 = path.read_text()
            
            # Load
            loaded = EnvelopeIO.load_envelope(path)
            
            # Save again
            EnvelopeIO.save_envelope(loaded, path)
            json2 = path.read_text()
            
            # JSONs should be identical
            assert json1 == json2
            
            # Metadata should be preserved
            assert loaded["metadata"]["trace_hash"] == "abc123def456"
            assert loaded["metadata"]["source"] == "test"
    
    def test_multiple_round_trips(self):
        """Test multiple round-trips maintain determinism."""
        with TemporaryDirectory() as tmpdir:
            envelope = {"execution_id": "test", "trace": [{"event": "start"}]}
            path = Path(tmpdir) / "envelope.json"
            
            # Do multiple round trips
            jsons = []
            for i in range(5):
                EnvelopeIO.save_envelope(envelope, path)
                jsons.append(path.read_text())
                envelope = EnvelopeIO.load_envelope(path)
            
            # All JSONs should be identical
            assert all(j == jsons[0] for j in jsons)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
