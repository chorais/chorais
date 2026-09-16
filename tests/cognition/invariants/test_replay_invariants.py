"""Test suite for replay_invariants.py - SIT 1.0 replay checks."""

import pytest
from cognition.invariants.replay_invariants import ReplayInvariantChecker, ReplayInvariant
from cognition.invariants.invariant_base import InvariantType, InvariantSeverity


class TestReplayInvariantChecker:
    """Test replay invariant checker."""
    
    def test_check_deterministic_replay_byte_equality_match(self):
        hash1 = "a" * 64
        hash2 = "a" * 64
        valid, error = ReplayInvariantChecker.check_deterministic_replay_byte_equality(hash1, hash2)
        assert valid is True
        assert error is None
    
    def test_check_deterministic_replay_byte_equality_mismatch(self):
        hash1 = "a" * 64
        hash2 = "b" * 64
        valid, error = ReplayInvariantChecker.check_deterministic_replay_byte_equality(hash1, hash2)
        assert valid is False
        assert error == "SIT_REPLAY_001"
    
    def test_check_non_deterministic_replay_schema_validity_valid(self):
        envelope = {
            "replay_trace_hash": "b" * 64,
            "mismatch_type": "none",
            "determinism_score": 0.95
        }
        valid, error = ReplayInvariantChecker.check_non_deterministic_replay_schema_validity(envelope)
        assert valid is True
        assert error is None
    
    def test_check_drift_detection_stability_valid(self):
        variance = 15.5
        valid, error = ReplayInvariantChecker.check_drift_detection_stability(variance)
        assert valid is True
        assert error is None
    
    def test_check_drift_detection_stability_out_of_range(self):
        variance = 150.0  # Over 100
        valid, error = ReplayInvariantChecker.check_drift_detection_stability(variance)
        assert valid is False
        assert error == "SIT_REPLAY_005"


class TestReplayInvariant:
    """Test replay invariant class."""
    
    def test_replay_invariant_deterministic_passed(self):
        invariant = ReplayInvariant()
        result = invariant.check(
            original_trace_hash="a" * 64,
            replay_trace_hash="a" * 64,
            provider_type="deterministic"
        )
        
        assert result.passed is True
        assert result.invariant_type == InvariantType.REPLAY
    
    def test_replay_invariant_deterministic_failed(self):
        invariant = ReplayInvariant()
        result = invariant.check(
            original_trace_hash="a" * 64,
            replay_trace_hash="b" * 64,
            provider_type="deterministic"
        )
        
        assert result.passed is False
        assert result.error_code == "SIT_REPLAY_001"
        assert result.severity == InvariantSeverity.CRITICAL


@pytest.mark.slow
class TestReplayInvariantIntegration:
    """Integration tests for replay invariants."""
    
    def test_deterministic_replay_lifecycle(self):
        # Original execution
        original_hash = "abc123" + "0" * 58
        
        # Replay execution
        replay_hash = "abc123" + "0" * 58  # Same hash
        
        # Validate determinism
        valid, error = ReplayInvariantChecker.check_deterministic_replay_byte_equality(
            original_hash, replay_hash
        )
        assert valid is True
    
    def test_non_deterministic_replay_lifecycle(self):
        # Original execution
        original_hash = "abc123" + "0" * 58
        
        # Replay execution (different but valid)
        replay_hash = "def456" + "0" * 58
        
        # Validate schema
        envelope = {
            "replay_trace_hash": replay_hash,
            "mismatch_type": "none",
            "determinism_score": 0.85
        }
        
        valid, error = ReplayInvariantChecker.check_non_deterministic_replay_schema_validity(envelope)
        assert valid is True
