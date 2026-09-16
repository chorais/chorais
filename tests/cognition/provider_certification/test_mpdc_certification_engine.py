"""Test suite for mpdc_certification_engine.py - MPDC 1.0 certification engine."""

import pytest
from cognition.provider_certification.mpdc_certification_engine import (
    DeterminismScore, ReplayResult, DriftAnalysis, MismatchDetection,
    CertificationEngine, ReplayValidator
)


class TestDeterminismScore:
    """Test determinism scoring."""
    
    def test_score_levels(self):
        assert DeterminismScore.PERFECT.value == 1.00
        assert DeterminismScore.WARNING.value == 0.95
        assert DeterminismScore.MINOR_FAILURE.value == 0.80
        assert DeterminismScore.MAJOR_FAILURE.value == 0.50


class TestReplayResult:
    """Test replay result."""
    
    def test_result_creation(self):
        result = ReplayResult(
            cycle_id=0,
            provider_pair="openai_to_claude",
            output_hash="abc123",
            latency_ms=100.0,
            tokens_used=256,
            success=True
        )
        
        assert result.cycle_id == 0
        assert result.provider_pair == "openai_to_claude"
        assert result.success is True
    
    def test_result_error_code(self):
        result = ReplayResult(
            cycle_id=1,
            provider_pair="openai_to_claude",
            output_hash="abc123",
            latency_ms=100.0,
            tokens_used=256,
            success=False,
            error_code="TIMEOUT"
        )
        
        assert result.error_code == "TIMEOUT"


class TestDriftAnalysis:
    """Test drift analysis."""
    
    def test_drift_creation(self):
        drift = DriftAnalysis(provider_pair="openai_to_claude")
        
        assert drift.provider_pair == "openai_to_claude"
        assert drift.total_cycles == 5000
    
    def test_determinism_score_calculation(self):
        drift = DriftAnalysis(
            provider_pair="openai_to_claude",
            matching_cycles=4900,
            latency_variance=0.10,
            token_variance=0.05
        )
        
        score = drift.calculate_score()
        assert score > 0
        assert score <= 1.0
    
    def test_perfect_drift_score(self):
        drift = DriftAnalysis(
            provider_pair="openai_to_claude",
            matching_cycles=5000,
            latency_variance=0.00,
            token_variance=0.00
        )
        
        score = drift.calculate_score()
        assert score == 1.0
    
    def test_poor_drift_score(self):
        drift = DriftAnalysis(
            provider_pair="openai_to_claude",
            matching_cycles=2500,
            latency_variance=0.20,
            token_variance=0.20
        )
        
        score = drift.calculate_score()
        assert score < 0.6


class TestMismatchDetection:
    """Test mismatch detection."""
    
    def test_mismatch_creation(self):
        mismatch = MismatchDetection(provider_pair="openai_to_claude")
        
        assert mismatch.provider_pair == "openai_to_claude"
        assert mismatch.total_mismatches == 0
    
    def test_mismatch_to_dict(self):
        mismatch = MismatchDetection(
            provider_pair="openai_to_claude",
            deterministic_mismatch=True,
            output_mismatch=True
        )
        
        d = mismatch.to_dict()
        assert d["provider_pair"] == "openai_to_claude"
        assert d["deterministic_mismatch"] is True
        assert d["output_mismatch"] is True


class TestCertificationEngine:
    """Test certification engine."""
    
    def test_engine_creation(self):
        engine = CertificationEngine()
        
        assert len(engine.replay_results) == 0
        assert len(engine.drift_analyses) == 0
        assert len(engine.mismatches) == 0
    
    def test_execute_replay_cycle(self):
        engine = CertificationEngine()
        
        result = engine.execute_replay_cycle(0, "openai_to_claude", "openai", "claude")
        
        assert result.cycle_id == 0
        assert result.success is True
        assert len(engine.replay_results) == 1
    
    def test_execute_provider_replay(self):
        engine = CertificationEngine()
        
        drift = engine.execute_provider_replay("openai_to_claude", 5000)
        
        assert drift.provider_pair == "openai_to_claude"
        assert drift.total_cycles == 5000
        assert drift.determinism_score > 0
        assert "openai_to_claude" in engine.drift_analyses
    
    def test_detect_mismatches(self):
        engine = CertificationEngine()
        
        mismatch = engine.detect_mismatches(
            "openai_to_claude",
            "deterministic",
            "non_deterministic"
        )
        
        assert mismatch.provider_pair == "openai_to_claude"
        assert mismatch.deterministic_mismatch is True
    
    def test_calculate_provider_score(self):
        engine = CertificationEngine()
        
        # First execute replay to populate drift_analyses
        engine.execute_provider_replay("openai_to_claude", 5000)
        
        score = engine.calculate_provider_score("openai_to_claude")
        assert score > 0
        assert score <= 1.0
    
    def test_get_replay_summary(self):
        engine = CertificationEngine()
        
        # Execute some cycles
        for i in range(10):
            engine.execute_replay_cycle(i, "openai_to_claude", "openai", "claude")
        
        summary = engine.get_replay_summary()
        assert summary["total_cycles"] == 10
        assert summary["successful_cycles"] == 10
        assert summary["success_rate"] == 1.0
    
    def test_get_drift_summary(self):
        engine = CertificationEngine()
        
        # Execute provider replays
        engine.execute_provider_replay("openai_to_claude", 5000)
        engine.execute_provider_replay("openai_to_ollama", 5000)
        
        summary = engine.get_drift_summary()
        assert summary["providers_analyzed"] == 2
        assert "avg_determinism_score" in summary
    
    def test_multiple_provider_pairs(self):
        engine = CertificationEngine()
        
        pairs = ["openai_to_claude", "claude_to_ollama", "ollama_to_default"]
        
        for pair in pairs:
            engine.execute_provider_replay(pair, 5000)
        
        assert len(engine.drift_analyses) == 3
        summary = engine.get_drift_summary()
        assert summary["providers_analyzed"] == 3


class TestReplayValidator:
    """Test replay validator."""
    
    def test_validate_valid_result(self):
        result = ReplayResult(
            cycle_id=0,
            provider_pair="openai_to_claude",
            output_hash="abc123",
            latency_ms=100.0,
            tokens_used=256,
            success=True
        )
        
        valid, error = ReplayValidator.validate_result(result)
        assert valid is True
    
    def test_validate_invalid_cycle_id(self):
        result = ReplayResult(
            cycle_id=-1,
            provider_pair="openai_to_claude",
            output_hash="abc123",
            latency_ms=100.0,
            tokens_used=256,
            success=True
        )
        
        valid, error = ReplayValidator.validate_result(result)
        assert valid is False
    
    def test_validate_invalid_latency(self):
        result = ReplayResult(
            cycle_id=0,
            provider_pair="openai_to_claude",
            output_hash="abc123",
            latency_ms=-100.0,
            tokens_used=256,
            success=True
        )
        
        valid, error = ReplayValidator.validate_result(result)
        assert valid is False
    
    def test_validate_valid_drift(self):
        drift = DriftAnalysis(
            provider_pair="openai_to_claude",
            matching_cycles=4900
        )
        
        valid, error = ReplayValidator.validate_drift(drift)
        assert valid is True
    
    def test_validate_invalid_drift(self):
        drift = DriftAnalysis(
            provider_pair="openai_to_claude",
            matching_cycles=6000,  # More than total
            total_cycles=5000
        )
        
        valid, error = ReplayValidator.validate_drift(drift)
        assert valid is False


@pytest.mark.slow
class TestCertificationEngineIntegration:
    """Integration tests for certification engine."""
    
    def test_full_provider_certification(self):
        engine = CertificationEngine()
        
        providers = ["openai", "claude", "ollama", "default"]
        
        for origin in providers:
            for target in providers:
                pair = f"{origin}_to_{target}"
                drift = engine.execute_provider_replay(pair, 5000)
                mismatch = engine.detect_mismatches(pair, "deterministic", "deterministic")
                
                assert drift.determinism_score > 0
                assert mismatch.provider_pair == pair
        
        summary = engine.get_drift_summary()
        assert summary["providers_analyzed"] == 16  # 4×4 matrix
    
    def test_determinism_score_consistency(self):
        engine = CertificationEngine()
        
        # Run same provider pair twice
        drift1 = engine.execute_provider_replay("openai_to_claude", 5000)
        engine.replay_results.clear()
        drift2 = engine.execute_provider_replay("openai_to_claude", 5000)
        
        # Scores should be similar
        assert abs(drift1.determinism_score - drift2.determinism_score) < 0.1
    
    def test_edge_case_zero_matching_cycles(self):
        drift = DriftAnalysis(
            provider_pair="test",
            total_cycles=5000,
            matching_cycles=0
        )
        
        score = drift.calculate_score()
        assert score == 0.0
