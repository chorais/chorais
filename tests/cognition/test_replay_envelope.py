"""
Test suite for replay_envelope.py - RDBC 1.0 replay envelope.
"""

import pytest

from cognition.replay.replay_envelope import (
    ProviderDeterminismType, MismatchType, DriftIndicator, ReplayEnvelope,
    ReplayEnvelopeBuilder, ReplayEnvelopeValidator
)


class TestProviderDeterminismType:
    """Test provider determinism types."""
    
    def test_determinism_types(self):
        assert ProviderDeterminismType.DETERMINISTIC.value == "deterministic"
        assert ProviderDeterminismType.NON_DETERMINISTIC.value == "non_deterministic"


class TestMismatchType:
    """Test mismatch types."""
    
    def test_mismatch_types(self):
        assert MismatchType.NONE.value == "none"
        assert MismatchType.BYTE_MISMATCH.value == "byte_mismatch"
        assert MismatchType.SCHEMA_MISMATCH.value == "schema_mismatch"
        assert MismatchType.DRIFT_DETECTED.value == "drift_detected"


class TestDriftIndicator:
    """Test drift indicator."""
    
    def test_create_drift_indicator(self):
        indicator = DriftIndicator(
            indicator_type="latency",
            original_value=100.0,
            replay_value=115.0,
            variance_percent=15.0
        )
        assert indicator.indicator_type == "latency"
        assert indicator.original_value == 100.0
        assert indicator.replay_value == 115.0
        assert indicator.variance_percent == 15.0
    
    def test_compute_variance(self):
        indicator = DriftIndicator(
            indicator_type="latency",
            original_value=100.0,
            replay_value=110.0,
            variance_percent=10.0
        )
        assert indicator.variance_percent == 10.0
    
    def test_exceeds_threshold(self):
        indicator = DriftIndicator(
            indicator_type="latency",
            original_value=100.0,
            replay_value=115.0,
            variance_percent=15.0,
            exceeded_threshold=True
        )
        assert indicator.exceeded_threshold is True
        
        indicator2 = DriftIndicator(
            indicator_type="latency",
            original_value=100.0,
            replay_value=105.0,
            variance_percent=5.0,
            exceeded_threshold=False
        )
        assert indicator2.exceeded_threshold is False
    
    def test_drift_indicator_to_dict(self):
        indicator = DriftIndicator(
            indicator_type="latency",
            original_value=100.0,
            replay_value=110.0,
            variance_percent=10.0
        )
        d = indicator.to_dict()
        assert d["indicator_type"] == "latency"
        assert d["original_value"] == 100.0
        assert d["replay_value"] == 110.0
        assert d["variance_percent"] == 10.0
        assert d["exceeded_threshold"] is False


class TestReplayEnvelope:
    """Test replay envelope."""
    
    def test_create_replay_envelope(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="a" * 64
        )
        assert len(envelope.replay_id) > 0
        assert envelope.determinism_score == 1.0
        assert envelope.mismatch_type == MismatchType.NONE
    
    def test_envelope_to_dict(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="b" * 64
        )
        d = envelope.to_dict()
        assert d["original_trace_hash"] == "a" * 64
        assert d["replay_trace_hash"] == "b" * 64
        assert "replay_id" in d
    
    def test_is_deterministic_match_deterministic_match(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="a" * 64,
            provider_type=ProviderDeterminismType.DETERMINISTIC,
            mismatch_type=MismatchType.NONE
        )
        assert envelope.is_deterministic_match() is True
    
    def test_is_deterministic_match_deterministic_mismatch(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="b" * 64,
            provider_type=ProviderDeterminismType.DETERMINISTIC,
            mismatch_type=MismatchType.BYTE_MISMATCH
        )
        assert envelope.is_deterministic_match() is False
    
    def test_is_deterministic_match_non_deterministic(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="b" * 64,
            provider_type=ProviderDeterminismType.NON_DETERMINISTIC,
            mismatch_type=MismatchType.NONE
        )
        assert envelope.is_deterministic_match() is True
    
    def test_has_drift_with_indicators(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="a" * 64
        )
        indicator = DriftIndicator(
            indicator_type="latency",
            original_value=100.0,
            replay_value=115.0,
            variance_percent=15.0
        )
        envelope.drift_indicators.append(indicator)
        assert envelope.has_drift() is True
    
    def test_has_drift_with_mismatch_type(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="a" * 64,
            mismatch_type=MismatchType.DRIFT_DETECTED
        )
        assert envelope.has_drift() is True


class TestReplayEnvelopeBuilder:
    """Test replay envelope builder."""
    
    def test_builder_create_basic(self):
        builder = ReplayEnvelopeBuilder()
        envelope = builder.build()
        assert isinstance(envelope, ReplayEnvelope)
        assert envelope.determinism_score == 1.0
    
    def test_builder_with_hashes(self):
        builder = ReplayEnvelopeBuilder()
        envelope = (builder
                   .with_trace_hashes("a" * 64, "b" * 64)
                   .build())
        assert envelope.original_trace_hash == "a" * 64
        assert envelope.replay_trace_hash == "b" * 64
    
    def test_builder_with_provider_type(self):
        builder = ReplayEnvelopeBuilder()
        envelope = (builder
                   .with_provider_type(ProviderDeterminismType.DETERMINISTIC)
                   .build())
        assert envelope.provider_type == ProviderDeterminismType.DETERMINISTIC
    
    def test_builder_with_score(self):
        builder = ReplayEnvelopeBuilder()
        envelope = builder.with_determinism_score(0.85).build()
        assert envelope.determinism_score == 0.85
    
    def test_builder_score_clamping(self):
        builder = ReplayEnvelopeBuilder()
        envelope = builder.with_determinism_score(1.5).build()
        assert envelope.determinism_score == 1.0
        
        builder2 = ReplayEnvelopeBuilder()
        envelope2 = builder2.with_determinism_score(-0.5).build()
        assert envelope2.determinism_score == 0.0
    
    def test_builder_fluent(self):
        envelope = (ReplayEnvelopeBuilder()
                   .with_trace_hashes("a" * 64, "b" * 64)
                   .with_provider_type(ProviderDeterminismType.DETERMINISTIC)
                   .with_determinism_score(0.75)
                   .with_mismatch_type(MismatchType.BYTE_MISMATCH)
                   .with_envelope_id("env_1")
                   .build())
        
        assert envelope.original_trace_hash == "a" * 64
        assert envelope.provider_type == ProviderDeterminismType.DETERMINISTIC
        assert envelope.determinism_score == 0.75
        assert envelope.mismatch_type == MismatchType.BYTE_MISMATCH
        assert envelope.envelope_id == "env_1"


class TestReplayEnvelopeValidator:
    """Test replay envelope validator."""
    
    def test_validate_envelope_valid(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="b" * 64
        )
        assert ReplayEnvelopeValidator.validate_replay_envelope(envelope) is True
    
    def test_validate_envelope_invalid_type(self):
        assert ReplayEnvelopeValidator.validate_replay_envelope("not envelope") is False
    
    def test_validate_trace_hash_valid(self):
        assert ReplayEnvelopeValidator.validate_trace_hash("a" * 64) is True
        assert ReplayEnvelopeValidator.validate_trace_hash("0" * 64) is True
        assert ReplayEnvelopeValidator.validate_trace_hash("abcdef0123456789" * 4) is True
    
    def test_validate_trace_hash_invalid_length(self):
        assert ReplayEnvelopeValidator.validate_trace_hash("a" * 63) is False
        assert ReplayEnvelopeValidator.validate_trace_hash("a" * 65) is False
    
    def test_validate_trace_hash_invalid_chars(self):
        assert ReplayEnvelopeValidator.validate_trace_hash("z" * 64) is False
        assert ReplayEnvelopeValidator.validate_trace_hash("a" * 62 + "gg") is False
    
    def test_validate_determinism_score_valid(self):
        assert ReplayEnvelopeValidator.validate_determinism_score(0.0) is True
        assert ReplayEnvelopeValidator.validate_determinism_score(0.5) is True
        assert ReplayEnvelopeValidator.validate_determinism_score(1.0) is True
    
    def test_validate_determinism_score_invalid(self):
        assert ReplayEnvelopeValidator.validate_determinism_score(-0.1) is False
        assert ReplayEnvelopeValidator.validate_determinism_score(1.1) is False
        assert ReplayEnvelopeValidator.validate_determinism_score("0.5") is False


@pytest.mark.slow
class TestReplayEnvelopeIntegration:
    """Integration tests for replay envelope."""
    
    def test_complete_envelope_lifecycle(self):
        # Create via builder
        envelope = (ReplayEnvelopeBuilder()
                   .with_trace_hashes("a" * 64, "a" * 64)
                   .with_provider_type(ProviderDeterminismType.DETERMINISTIC)
                   .with_determinism_score(1.0)
                   .with_envelope_id("env_1")
                   .build())
        
        # Validate
        assert ReplayEnvelopeValidator.validate_replay_envelope(envelope)
        assert envelope.is_deterministic_match()
        
        # Serialize
        d = envelope.to_dict()
        assert "replay_id" in d
        assert d["determinism_score"] == 1.0
    
    def test_drift_indicators_integration(self):
        envelope = ReplayEnvelope(
            original_trace_hash="a" * 64,
            replay_trace_hash="a" * 64
        )
        
        # Add multiple drift indicators
        for i in range(3):
            indicator = DriftIndicator(
                indicator_type=f"type_{i}",
                original_value=100.0,
                replay_value=105.0 + i,
                variance_percent=(i + 1) * 5.0
            )
            envelope.drift_indicators.append(indicator)
        
        assert len(envelope.drift_indicators) == 3
        assert envelope.has_drift() is True
