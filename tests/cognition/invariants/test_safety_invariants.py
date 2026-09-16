"""Test suite for safety_invariants.py - SIT 1.0 safety checks."""

import pytest
from cognition.invariants.safety_invariants import SafetyInvariantChecker, SafetyInvariant
from cognition.invariants.invariant_base import InvariantType, InvariantSeverity


class TestSafetyInvariantChecker:
    """Test safety invariant checker."""
    
    def test_check_safety_level_monotonicity_increase(self):
        valid, error = SafetyInvariantChecker.check_safety_level_monotonicity(1, 2)
        assert valid is True
        assert error is None
    
    def test_check_safety_level_monotonicity_same(self):
        valid, error = SafetyInvariantChecker.check_safety_level_monotonicity(2, 2)
        assert valid is True
        assert error is None
    
    def test_check_safety_level_monotonicity_decrease(self):
        valid, error = SafetyInvariantChecker.check_safety_level_monotonicity(3, 1)
        assert valid is False
        assert error == "SIT_SAFETY_001"
    
    def test_check_safety_escalation_rules_valid(self):
        escalations = [
            {"from_level": 1, "to_level": 2, "reason": "threat_detected"},
            {"from_level": 2, "to_level": 3, "reason": "critical_incident"}
        ]
        valid, error = SafetyInvariantChecker.check_safety_escalation_rules(escalations)
        assert valid is True
        assert error is None
    
    def test_check_safety_escalation_rules_decrease(self):
        escalations = [
            {"from_level": 2, "to_level": 1, "reason": "invalid"}
        ]
        valid, error = SafetyInvariantChecker.check_safety_escalation_rules(escalations)
        assert valid is False
        assert error == "SIT_SAFETY_005"
    
    def test_check_safety_violation_logging_valid(self):
        violations = [
            {"violation_code": "V001", "timestamp": "2026-07-13T00:00:00Z"},
            {"violation_code": "V002", "timestamp": "2026-07-13T00:01:00Z"}
        ]
        valid, error = SafetyInvariantChecker.check_safety_violation_logging(violations)
        assert valid is True
        assert error is None


class TestSafetyInvariant:
    """Test safety invariant class."""
    
    def test_safety_invariant_check_passed(self):
        invariant = SafetyInvariant()
        result = invariant.check(original_safety_level=1, current_safety_level=2)
        
        assert result.passed is True
        assert result.invariant_type == InvariantType.SAFETY
    
    def test_safety_invariant_check_failed(self):
        invariant = SafetyInvariant()
        result = invariant.check(original_safety_level=3, current_safety_level=1)
        
        assert result.passed is False
        assert result.error_code == "SIT_SAFETY_001"
        assert result.severity == InvariantSeverity.CRITICAL


@pytest.mark.slow
class TestSafetyInvariantIntegration:
    """Integration tests for safety invariants."""
    
    def test_safety_escalation_sequence(self):
        # Normal escalation sequence
        levels = [1, 1, 2, 2, 3, 3, 4]
        
        # Check monotonicity at each step
        for i in range(1, len(levels)):
            valid, error = SafetyInvariantChecker.check_safety_level_monotonicity(
                levels[i-1], levels[i]
            )
            assert valid is True
    
    def test_safety_violation_tracking(self):
        violations = []
        
        # Simulate violations
        violations.append({"violation_code": "V1", "timestamp": "2026-07-13T00:00:00Z"})
        violations.append({"violation_code": "V2", "timestamp": "2026-07-13T00:01:00Z"})
        
        valid, error = SafetyInvariantChecker.check_safety_violation_logging(violations)
        assert valid is True
        assert len(violations) == 2
