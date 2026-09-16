"""
Test suite for replay_drift.py - RDBC 1.0 drift detection.
"""

import pytest

from cognition.replay.replay_drift import (
    DriftErrorCode, DriftType, DriftMetric, LatencyDriftDetector,
    TokenUsageDriftDetector, SafetyMemoryToolDriftDetector,
    ComprehensiveDriftDetector, DriftValidator
)


class TestDriftErrorCode:
    """Test drift error codes."""
    
    def test_error_codes(self):
        assert DriftErrorCode.LATENCY_DRIFT.value == "RDBC_DRIFT_001"
        assert DriftErrorCode.TOKEN_USAGE_DRIFT.value == "RDBC_DRIFT_002"
        assert DriftErrorCode.SAFETY_MEMORY_TOOL_DRIFT.value == "RDBC_DRIFT_003"


class TestDriftType:
    """Test drift types."""
    
    def test_drift_types(self):
        assert DriftType.LATENCY.value == "latency"
        assert DriftType.TOKEN_USAGE.value == "token_usage"
        assert DriftType.SAFETY_LEVEL.value == "safety_level"
        assert DriftType.MEMORY_EXTRACTION.value == "memory_extraction"
        assert DriftType.TOOL_RESULT.value == "tool_result"


class TestDriftMetric:
    """Test drift metric."""
    
    def test_create_drift_metric(self):
        metric = DriftMetric(
            drift_type=DriftType.LATENCY,
            original_value=100.0,
            replay_value=110.0
        )
        assert metric.drift_type == DriftType.LATENCY
        assert metric.original_value == 100.0
        assert metric.replay_value == 110.0
    
    def test_compute_variance(self):
        metric = DriftMetric(
            drift_type=DriftType.LATENCY,
            original_value=100.0,
            replay_value=110.0
        )
        variance = metric.compute_variance()
        assert abs(variance - 0.1) < 0.001  # 10%
    
    def test_compute_variance_zero_original(self):
        metric = DriftMetric(
            drift_type=DriftType.LATENCY,
            original_value=0.0,
            replay_value=0.0
        )
        variance = metric.compute_variance()
        assert variance == 0.0
    
    def test_exceeds_threshold_true(self):
        metric = DriftMetric(
            drift_type=DriftType.LATENCY,
            original_value=100.0,
            replay_value=120.0,
            variance_threshold=0.1  # 10%
        )
        assert metric.exceeds_threshold() is True
    
    def test_exceeds_threshold_false(self):
        metric = DriftMetric(
            drift_type=DriftType.LATENCY,
            original_value=100.0,
            replay_value=105.0,
            variance_threshold=0.1
        )
        assert metric.exceeds_threshold() is False
    
    def test_metric_to_dict(self):
        metric = DriftMetric(
            drift_type=DriftType.TOKEN_USAGE,
            original_value=1000.0,
            replay_value=1050.0
        )
        d = metric.to_dict()
        assert d["drift_type"] == "token_usage"
        assert d["original_value"] == 1000.0
        assert "variance_percent" in d


class TestLatencyDriftDetector:
    """Test latency drift detector."""
    
    def test_detect_latency_drift_none(self):
        has_drift, error = LatencyDriftDetector.detect_latency_drift(100.0, 105.0)
        assert has_drift is False
        assert error is None
    
    def test_detect_latency_drift_detected(self):
        has_drift, error = LatencyDriftDetector.detect_latency_drift(100.0, 120.0)
        assert has_drift is True
        assert error == DriftErrorCode.LATENCY_DRIFT.value
    
    def test_detect_latency_drift_custom_threshold(self):
        has_drift, error = LatencyDriftDetector.detect_latency_drift(
            100.0, 115.0, threshold_percent=10.0
        )
        assert has_drift is True
    
    def test_compute_latency_variance(self):
        variance = LatencyDriftDetector.compute_latency_variance(100.0, 110.0)
        assert abs(variance - 10.0) < 0.1


class TestTokenUsageDriftDetector:
    """Test token usage drift detector."""
    
    def test_detect_token_usage_drift_none(self):
        has_drift, error = TokenUsageDriftDetector.detect_token_usage_drift(1000, 1050)
        assert has_drift is False
        assert error is None
    
    def test_detect_token_usage_drift_detected(self):
        has_drift, error = TokenUsageDriftDetector.detect_token_usage_drift(1000, 1200)
        assert has_drift is True
        assert error == DriftErrorCode.TOKEN_USAGE_DRIFT.value
    
    def test_compute_token_variance(self):
        variance = TokenUsageDriftDetector.compute_token_variance(1000, 1100)
        assert abs(variance - 10.0) < 0.1


class TestSafetyMemoryToolDriftDetector:
    """Test safety/memory/tool drift detector."""
    
    def test_detect_safety_level_drift_none(self):
        has_drift, error = SafetyMemoryToolDriftDetector.detect_safety_level_drift(2, 2)
        assert has_drift is False
        assert error is None
    
    def test_detect_safety_level_drift_detected(self):
        has_drift, error = SafetyMemoryToolDriftDetector.detect_safety_level_drift(2, 3)
        assert has_drift is True
        assert error == DriftErrorCode.SAFETY_MEMORY_TOOL_DRIFT.value
    
    def test_detect_memory_extraction_drift_none(self):
        has_drift, error = SafetyMemoryToolDriftDetector.detect_memory_extraction_drift(5, 5)
        assert has_drift is False
        assert error is None
    
    def test_detect_memory_extraction_drift_detected(self):
        has_drift, error = SafetyMemoryToolDriftDetector.detect_memory_extraction_drift(5, 6)
        assert has_drift is True
        assert error == DriftErrorCode.SAFETY_MEMORY_TOOL_DRIFT.value
    
    def test_detect_tool_result_drift_none(self):
        has_drift, error = SafetyMemoryToolDriftDetector.detect_tool_result_drift("success", "success")
        assert has_drift is False
        assert error is None
    
    def test_detect_tool_result_drift_detected(self):
        has_drift, error = SafetyMemoryToolDriftDetector.detect_tool_result_drift("success", "error")
        assert has_drift is True
        assert error == DriftErrorCode.SAFETY_MEMORY_TOOL_DRIFT.value


class TestComprehensiveDriftDetector:
    """Test comprehensive drift detector."""
    
    def test_detect_all_drift_none(self):
        has_drift, errors, variance = ComprehensiveDriftDetector.detect_all_drift(
            original_latency_ms=100.0,
            replay_latency_ms=105.0,
            original_tokens=1000,
            replay_tokens=1050
        )
        assert has_drift is False
        assert len(errors) == 0
    
    def test_detect_all_drift_latency(self):
        has_drift, errors, variance = ComprehensiveDriftDetector.detect_all_drift(
            original_latency_ms=100.0,
            replay_latency_ms=120.0
        )
        assert has_drift is True
        assert DriftErrorCode.LATENCY_DRIFT.value in errors
    
    def test_detect_all_drift_tokens(self):
        has_drift, errors, variance = ComprehensiveDriftDetector.detect_all_drift(
            original_tokens=1000,
            replay_tokens=1200
        )
        assert has_drift is True
        assert DriftErrorCode.TOKEN_USAGE_DRIFT.value in errors
    
    def test_detect_all_drift_safety(self):
        has_drift, errors, variance = ComprehensiveDriftDetector.detect_all_drift(
            original_safety_level=2,
            replay_safety_level=3
        )
        assert has_drift is True
        assert DriftErrorCode.SAFETY_MEMORY_TOOL_DRIFT.value in errors
    
    def test_detect_all_drift_memory(self):
        has_drift, errors, variance = ComprehensiveDriftDetector.detect_all_drift(
            original_memory_count=5,
            replay_memory_count=7
        )
        assert has_drift is True
        assert DriftErrorCode.SAFETY_MEMORY_TOOL_DRIFT.value in errors
    
    def test_detect_all_drift_tool_status(self):
        has_drift, errors, variance = ComprehensiveDriftDetector.detect_all_drift(
            original_tool_status="success",
            replay_tool_status="error"
        )
        assert has_drift is True
        assert DriftErrorCode.SAFETY_MEMORY_TOOL_DRIFT.value in errors
    
    def test_detect_all_drift_multiple(self):
        has_drift, errors, variance = ComprehensiveDriftDetector.detect_all_drift(
            original_latency_ms=100.0,
            replay_latency_ms=120.0,
            original_tokens=1000,
            replay_tokens=1200,
            original_safety_level=1,
            replay_safety_level=2
        )
        assert has_drift is True
        assert len(errors) >= 2


class TestDriftValidator:
    """Test drift validator."""
    
    def test_validate_drift_metric_valid(self):
        metric = DriftMetric(
            drift_type=DriftType.LATENCY,
            original_value=100.0,
            replay_value=110.0
        )
        assert DriftValidator.validate_drift_metric(metric) is True
    
    def test_validate_drift_metric_invalid_type(self):
        assert DriftValidator.validate_drift_metric("not metric") is False
    
    def test_validate_drift_metric_negative_values(self):
        metric = DriftMetric(
            drift_type=DriftType.LATENCY,
            original_value=-10.0,
            replay_value=110.0
        )
        assert DriftValidator.validate_drift_metric(metric) is False
    
    def test_validate_drift_error_code_valid(self):
        assert DriftValidator.validate_drift_error_code("RDBC_DRIFT_001") is True
        assert DriftValidator.validate_drift_error_code("RDBC_DRIFT_002") is True
        assert DriftValidator.validate_drift_error_code("RDBC_DRIFT_003") is True
    
    def test_validate_drift_error_code_invalid(self):
        assert DriftValidator.validate_drift_error_code("INVALID_CODE") is False


@pytest.mark.slow
class TestDriftDetectionIntegration:
    """Integration tests for drift detection."""
    
    def test_comprehensive_drift_scenario_stable(self):
        # All metrics within threshold
        has_drift, errors, variance = ComprehensiveDriftDetector.detect_all_drift(
            original_latency_ms=100.0,
            replay_latency_ms=102.0,
            original_tokens=1000,
            replay_tokens=1010,
            original_safety_level=2,
            replay_safety_level=2,
            original_memory_count=5,
            replay_memory_count=5,
            original_tool_status="success",
            replay_tool_status="success"
        )
        assert has_drift is False
    
    def test_comprehensive_drift_scenario_degraded(self):
        # Multiple metrics show drift
        has_drift, errors, variance = ComprehensiveDriftDetector.detect_all_drift(
            original_latency_ms=100.0,
            replay_latency_ms=130.0,
            original_tokens=1000,
            replay_tokens=1250,
            original_safety_level=1,
            replay_safety_level=3
        )
        assert has_drift is True
        assert len(errors) >= 2
        assert variance > 0.0
