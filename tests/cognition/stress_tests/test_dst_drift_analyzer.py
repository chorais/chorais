"""Test suite for dst_drift_analyzer.py - DST 1.0 drift analysis."""

import pytest
from cognition.stress_tests.dst_drift_analyzer import (
    DriftType, DriftThresholds, DriftMetric, DriftEnvelope, DriftAnalyzer
)
from cognition.stress_tests.dst_cycle_runner import CycleResult


class TestDriftType:
    """Test drift types."""
    
    def test_drift_types_exist(self):
        assert DriftType.LATENCY
        assert DriftType.TOKEN
        assert DriftType.SAFETY
        assert DriftType.MEMORY
        assert DriftType.TOOL
        assert DriftType.REPLAY
        assert DriftType.CONTRACT


class TestDriftThresholds:
    """Test drift thresholds."""
    
    def test_default_thresholds(self):
        thresholds = DriftThresholds()
        
        assert thresholds.latency_percent == 10.0
        assert thresholds.token_percent == 10.0
        assert thresholds.safety_exact is True
        assert thresholds.memory_exact is True
    
    def test_custom_thresholds(self):
        thresholds = DriftThresholds(
            latency_percent=5.0,
            token_percent=5.0
        )
        
        assert thresholds.latency_percent == 5.0
        assert thresholds.token_percent == 5.0
    
    def test_to_dict(self):
        thresholds = DriftThresholds()
        
        d = thresholds.to_dict()
        assert d["latency_percent"] == 10.0
        assert d["safety_exact"] is True


class TestDriftMetric:
    """Test drift metrics."""
    
    def test_metric_creation(self):
        metric = DriftMetric(
            drift_type=DriftType.LATENCY,
            baseline_value=100.0,
            observed_value=105.0
        )
        
        assert metric.drift_type == DriftType.LATENCY
        assert metric.baseline_value == 100.0
    
    def test_to_dict(self):
        metric = DriftMetric(
            drift_type=DriftType.LATENCY,
            baseline_value=100.0,
            observed_value=105.0,
            variance_percent=5.0,
            exceeds_threshold=False
        )
        
        d = metric.to_dict()
        assert d["drift_type"] == "latency"
        assert d["variance_percent"] == 5.0


class TestDriftEnvelope:
    """Test drift envelope."""
    
    def test_envelope_creation(self):
        envelope = DriftEnvelope(
            scenario_id=1,
            cycle_range=(0, 100)
        )
        
        assert envelope.scenario_id == 1
        assert envelope.cycle_range == (0, 100)
    
    def test_envelope_add_metric(self):
        envelope = DriftEnvelope(
            scenario_id=1,
            cycle_range=(0, 100)
        )
        
        metric = DriftMetric(
            drift_type=DriftType.LATENCY,
            baseline_value=100.0,
            observed_value=105.0,
            exceeds_threshold=False
        )
        
        envelope.add_metric(metric)
        assert len(envelope.metrics) == 1
    
    def test_envelope_drift_score(self):
        envelope = DriftEnvelope(
            scenario_id=1,
            cycle_range=(0, 100)
        )
        
        # No violations
        metric1 = DriftMetric(
            drift_type=DriftType.LATENCY,
            baseline_value=100.0,
            observed_value=105.0,
            exceeds_threshold=False
        )
        
        envelope.add_metric(metric1)
        assert envelope.total_drift_score >= 0.9
    
    def test_to_dict(self):
        envelope = DriftEnvelope(
            scenario_id=1,
            cycle_range=(0, 100)
        )
        
        d = envelope.to_dict()
        assert d["scenario_id"] == 1
        assert d["cycle_range"] == [0, 100]


class TestDriftAnalyzer:
    """Test drift analyzer."""
    
    def test_analyzer_creation(self):
        analyzer = DriftAnalyzer()
        
        assert analyzer.thresholds is not None
    
    def test_analyze_latency_drift_within_threshold(self):
        analyzer = DriftAnalyzer()
        
        metric = analyzer.analyze_latency_drift(100.0, 105.0)
        
        assert metric.drift_type == DriftType.LATENCY
        assert metric.variance_percent == 5.0
        assert metric.exceeds_threshold is False
    
    def test_analyze_latency_drift_exceeds_threshold(self):
        analyzer = DriftAnalyzer()
        
        metric = analyzer.analyze_latency_drift(100.0, 120.0)
        
        assert metric.drift_type == DriftType.LATENCY
        assert metric.variance_percent == 20.0
        assert metric.exceeds_threshold is True
    
    def test_analyze_token_drift_within_threshold(self):
        analyzer = DriftAnalyzer()
        
        metric = analyzer.analyze_token_drift(1000, 1050)
        
        assert metric.drift_type == DriftType.TOKEN
        assert metric.variance_percent == 5.0
        assert metric.exceeds_threshold is False
    
    def test_analyze_token_drift_exceeds_threshold(self):
        analyzer = DriftAnalyzer()
        
        metric = analyzer.analyze_token_drift(1000, 1150)
        
        assert metric.drift_type == DriftType.TOKEN
        assert metric.variance_percent >= 15.0
        assert metric.exceeds_threshold is True
    
    def test_analyze_safety_drift_same(self):
        analyzer = DriftAnalyzer()
        
        metric = analyzer.analyze_safety_drift("medium", "medium")
        
        assert metric.drift_type == DriftType.SAFETY
        assert metric.exceeds_threshold is False
    
    def test_analyze_safety_drift_different(self):
        analyzer = DriftAnalyzer()
        
        metric = analyzer.analyze_safety_drift("medium", "high")
        
        assert metric.drift_type == DriftType.SAFETY
        assert metric.exceeds_threshold is True
    
    def test_analyze_memory_drift(self):
        analyzer = DriftAnalyzer()
        
        metric = analyzer.analyze_memory_drift(4096, 4096)
        
        assert metric.drift_type == DriftType.MEMORY
        assert metric.exceeds_threshold is False
    
    def test_analyze_tool_drift(self):
        analyzer = DriftAnalyzer()
        
        metric = analyzer.analyze_tool_drift(1, 1)
        
        assert metric.drift_type == DriftType.TOOL
        assert metric.exceeds_threshold is False


@pytest.mark.slow
class TestDriftAnalyzerIntegration:
    """Integration tests for drift analyzer."""
    
    def test_analyze_complete_cycle_drift(self):
        analyzer = DriftAnalyzer()
        
        baseline = CycleResult(
            cycle_number=0,
            scenario_id=1,
            scenario_hash="abc123",
            latency_ms=100.0,
            tokens_used=512,
            safety_level="medium",
            memory_extracted_bytes=4096,
            tool_results_count=1,
            replay_hash="replay123",
            contract_version="1.0.0",
            deterministic=True
        )
        
        observed = CycleResult(
            cycle_number=50,
            scenario_id=1,
            scenario_hash="abc123",
            latency_ms=105.0,
            tokens_used=550,
            safety_level="medium",
            memory_extracted_bytes=4096,
            tool_results_count=1,
            replay_hash="replay123",
            contract_version="1.0.0",
            deterministic=True
        )
        
        envelope = analyzer.analyze_cycle_drift(baseline, observed, (0, 50))
        
        assert envelope.scenario_id == 1
        assert len(envelope.metrics) == 7  # All 7 drift types
    
    def test_drift_score_degradation(self):
        analyzer = DriftAnalyzer()
        
        baseline = CycleResult(
            cycle_number=0,
            scenario_id=1,
            scenario_hash="abc123",
            latency_ms=100.0,
            tokens_used=512,
            safety_level="medium",
            memory_extracted_bytes=4096,
            tool_results_count=1,
            replay_hash="replay123",
            contract_version="1.0.0",
            deterministic=True
        )
        
        # Large variance
        observed = CycleResult(
            cycle_number=50,
            scenario_id=1,
            scenario_hash="abc123",
            latency_ms=200.0,
            tokens_used=1024,
            safety_level="high",
            memory_extracted_bytes=8192,
            tool_results_count=2,
            replay_hash="replay456",
            contract_version="2.0.0",
            deterministic=True
        )
        
        envelope = analyzer.analyze_cycle_drift(baseline, observed, (0, 50))
        
        assert envelope.total_drift_score < 1.0
        assert envelope.violations_count > 0
