"""
Test suite for replay_validator.py - RDBC 1.0 determinism validation.
"""

import pytest

from cognition.replay.replay_envelope import (
    ReplayEnvelope, ReplayEnvelopeBuilder, ProviderDeterminismType, MismatchType
)
from cognition.replay.replay_validator import (
    ReplayValidator, ComprehensiveReplayValidator, ReplayValidationResult,
    MismatchErrorCode
)


class TestMismatchErrorCode:
    """Test mismatch error codes."""
    
    def test_error_codes(self):
        assert MismatchErrorCode.DETERMINISTIC_BYTE_MISMATCH.value == "RDBC_MISMATCH_001"
        assert MismatchErrorCode.NON_DETERMINISTIC_SCHEMA_MISMATCH.value == "RDBC_MISMATCH_002"
        assert MismatchErrorCode.DETERMINISM_VALIDATION_ERROR.value == "RDBC_VALIDATION_001"
        assert MismatchErrorCode.ENVELOPE_VALIDATION_ERROR.value == "RDBC_VALIDATION_002"


class TestReplayValidationResult:
    """Test replay validation result."""
    
    def test_create_valid_result(self):
        result = ReplayValidationResult(valid=True)
        assert result.valid is True
        assert result.error_code is None
        assert bool(result) is True
    
    def test_create_invalid_result(self):
        result = ReplayValidationResult(
            valid=False,
            error_code="RDBC_MISMATCH_001"
        )
        assert result.valid is False
        assert result.error_code == "RDBC_MISMATCH_001"
        assert bool(result) is False
    
    def test_result_to_dict(self):
        result = ReplayValidationResult(
            valid=False,
            error_code="RDBC_MISMATCH_001",
            mismatch_type=MismatchType.BYTE_MISMATCH
        )
        d = result.to_dict()
        assert d["valid"] is False
        assert d["error_code"] == "RDBC_MISMATCH_001"
        assert d["mismatch_type"] == "byte_mismatch"


class TestReplayValidator:
    """Test replay validator."""
    
    def test_validate_deterministic_boundary_match(self):
        valid, error = ReplayValidator.validate_deterministic_boundary(
            "a" * 64, "a" * 64
        )
        assert valid is True
        assert error is None
    
    def test_validate_deterministic_boundary_mismatch(self):
        valid, error = ReplayValidator.validate_deterministic_boundary(
            "a" * 64, "b" * 64
        )
        assert valid is False
        assert error == MismatchErrorCode.DETERMINISTIC_BYTE_MISMATCH.value
    
    def test_validate_non_deterministic_boundary_valid(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="b" * 64
        )
        valid, error = ReplayValidator.validate_non_deterministic_boundary(envelope)
        assert valid is True
        assert error is None
    
    def test_validate_non_deterministic_boundary_invalid_type(self):
        valid, error = ReplayValidator.validate_non_deterministic_boundary("not envelope")
        assert valid is False
        assert error == MismatchErrorCode.NON_DETERMINISTIC_SCHEMA_MISMATCH.value
    
    def test_validate_replay_envelope_valid(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="a" * 64
        )
        result = ReplayValidator.validate_replay_envelope(envelope)
        assert result.valid is True
    
    def test_validate_replay_envelope_invalid_type(self):
        result = ReplayValidator.validate_replay_envelope("not envelope")
        assert result.valid is False
        assert result.error_code == MismatchErrorCode.ENVELOPE_VALIDATION_ERROR.value
    
    def test_validate_replay_envelope_missing_replay_id(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="a" * 64
        )
        envelope.replay_id = ""
        result = ReplayValidator.validate_replay_envelope(envelope)
        assert result.valid is False
    
    def test_detect_mismatch_deterministic_match(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="a" * 64
        )
        has_mismatch, error = ReplayValidator.detect_mismatch(
            envelope, ProviderDeterminismType.DETERMINISTIC
        )
        assert has_mismatch is False
        assert error is None
    
    def test_detect_mismatch_deterministic_fail(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="b" * 64
        )
        has_mismatch, error = ReplayValidator.detect_mismatch(
            envelope, ProviderDeterminismType.DETERMINISTIC
        )
        assert has_mismatch is True
        assert error == MismatchErrorCode.DETERMINISTIC_BYTE_MISMATCH.value
    
    def test_compute_determinism_score_perfect(self):
        score = ReplayValidator.compute_determinism_score_from_mismatch(
            has_mismatch=False, drift_count=0
        )
        assert score == 1.0
    
    def test_compute_determinism_score_mismatch(self):
        score = ReplayValidator.compute_determinism_score_from_mismatch(
            has_mismatch=True, drift_count=0
        )
        assert score == 0.0
    
    def test_compute_determinism_score_drift(self):
        score = ReplayValidator.compute_determinism_score_from_mismatch(
            has_mismatch=False, drift_count=3
        )
        assert 0.0 < score < 1.0


class TestComprehensiveReplayValidator:
    """Test comprehensive replay validator."""
    
    def test_validate_complete_replay_deterministic_match(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="a" * 64,
            provider_type=ProviderDeterminismType.DETERMINISTIC
        )
        result = ComprehensiveReplayValidator.validate_complete_replay(
            envelope, ProviderDeterminismType.DETERMINISTIC
        )
        assert result.valid is True
    
    def test_validate_complete_replay_deterministic_mismatch(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="b" * 64,
            provider_type=ProviderDeterminismType.DETERMINISTIC
        )
        result = ComprehensiveReplayValidator.validate_complete_replay(
            envelope, ProviderDeterminismType.DETERMINISTIC
        )
        assert result.valid is False
        assert result.error_code == MismatchErrorCode.DETERMINISTIC_BYTE_MISMATCH.value
    
    def test_validate_complete_replay_non_deterministic(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="b" * 64,
            provider_type=ProviderDeterminismType.NON_DETERMINISTIC
        )
        result = ComprehensiveReplayValidator.validate_complete_replay(
            envelope, ProviderDeterminismType.NON_DETERMINISTIC
        )
        assert result.valid is True
    
    def test_validate_complete_replay_updates_score(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="a" * 64,
            determinism_score=0.5  # Will be updated
        )
        result = ComprehensiveReplayValidator.validate_complete_replay(
            envelope, ProviderDeterminismType.DETERMINISTIC
        )
        assert result.valid is True
        assert envelope.determinism_score == 1.0  # Perfect match


@pytest.mark.slow
class TestReplayValidationIntegration:
    """Integration tests for replay validation."""
    
    def test_complete_validation_pipeline_deterministic(self):
        # Create envelope via builder
        envelope = (ReplayEnvelopeBuilder()
                   .with_trace_hashes("abc123def" + "a" * 55, "abc123def" + "a" * 55)
                   .with_provider_type(ProviderDeterminismType.DETERMINISTIC)
                   .with_envelope_id("env_1")
                   .build())
        
        # Validate
        result = ReplayValidator.validate_replay_envelope(envelope)
        assert result.valid is True
        
        # Comprehensive validation
        comp_result = ComprehensiveReplayValidator.validate_complete_replay(
            envelope, ProviderDeterminismType.DETERMINISTIC
        )
        assert comp_result.valid is True
    
    def test_validation_with_drift_indicators(self):
        from cognition.replay.replay_envelope import DriftIndicator
        
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="a" * 64,
            provider_type=ProviderDeterminismType.DETERMINISTIC
        )
        
        # Add drift indicators
        indicator = DriftIndicator(
            indicator_type="latency",
            original_value=100.0,
            replay_value=110.0,
            variance_percent=10.0
        )
        envelope.drift_indicators.append(indicator)
        
        result = ReplayValidator.validate_replay_envelope(envelope)
        assert result.valid is True
        assert envelope.has_drift()
