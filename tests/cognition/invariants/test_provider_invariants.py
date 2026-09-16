"""Test suite for provider_invariants.py - SIT 1.0 provider checks."""

import pytest
from cognition.invariants.provider_invariants import ProviderInvariantChecker, ProviderInvariant
from cognition.invariants.invariant_base import InvariantType, InvariantSeverity


class TestProviderInvariantChecker:
    """Test provider invariant checker."""
    
    def test_check_provider_error_envelope_compliance_valid(self):
        envelope = {
            "error_code": "E001",
            "error_type": "transient",
            "provider_name": "openai",
            "timestamp": "2026-07-13T00:00:00Z"
        }
        valid, error = ProviderInvariantChecker.check_provider_error_envelope_compliance(envelope)
        assert valid is True
        assert error is None
    
    def test_check_provider_error_envelope_compliance_invalid_type(self):
        envelope = {
            "error_code": "E001",
            "error_type": "unknown",  # Invalid
            "provider_name": "openai",
            "timestamp": "2026-07-13T00:00:00Z"
        }
        valid, error = ProviderInvariantChecker.check_provider_error_envelope_compliance(envelope)
        assert valid is False
        assert error == "SIT_PROVIDER_003"
    
    def test_check_retry_schedule_determinism_valid(self):
        schedule = [100, 200, 400, 800]  # Exponential backoff
        valid, error = ProviderInvariantChecker.check_retry_schedule_determinism(schedule)
        assert valid is True
        assert error is None
    
    def test_check_retry_schedule_determinism_decreasing(self):
        schedule = [100, 200, 100]  # Decreases
        valid, error = ProviderInvariantChecker.check_retry_schedule_determinism(schedule)
        assert valid is False
        assert error == "SIT_PROVIDER_005"
    
    def test_check_drift_detection_stability_valid(self):
        metrics = {
            "rate_increase": 15.5,
            "pattern_shift": 22.3,
            "stability_loss": 8.9
        }
        valid, error = ProviderInvariantChecker.check_drift_detection_stability(metrics)
        assert valid is True
        assert error is None


class TestProviderInvariant:
    """Test provider invariant class."""
    
    def test_provider_invariant_check_passed(self):
        envelope = {
            "error_code": "E001",
            "error_type": "transient",
            "provider_name": "openai",
            "timestamp": "2026-07-13T00:00:00Z"
        }
        
        invariant = ProviderInvariant()
        result = invariant.check(error_envelope=envelope)
        
        assert result.passed is True
        assert result.invariant_type == InvariantType.PROVIDER


@pytest.mark.slow
class TestProviderInvariantIntegration:
    """Integration tests for provider invariants."""
    
    def test_retry_schedule_generation(self):
        # Generate exponential backoff schedule
        schedule = []
        base_delay = 100
        for attempt in range(5):
            delay = base_delay * (2 ** attempt)
            schedule.append(delay)
        
        # Validate schedule
        valid, error = ProviderInvariantChecker.check_retry_schedule_determinism(schedule)
        assert valid is True
        assert schedule == [100, 200, 400, 800, 1600]
