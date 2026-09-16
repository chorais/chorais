"""Test suite for memory_invariants.py - SIT 1.0 memory checks."""

import pytest
from cognition.invariants.memory_invariants import MemoryInvariantChecker, MemoryInvariant
from cognition.invariants.invariant_base import InvariantType, InvariantSeverity


class TestMemoryInvariantChecker:
    """Test memory invariant checker."""
    
    def test_check_extraction_safety_stability_same(self):
        valid, error = MemoryInvariantChecker.check_extraction_safety_stability(2, 2)
        assert valid is True
        assert error is None
    
    def test_check_extraction_safety_stability_changed(self):
        valid, error = MemoryInvariantChecker.check_extraction_safety_stability(2, 3)
        assert valid is False
        assert error == "SIT_MEMORY_001"
    
    def test_check_visibility_rules_valid(self):
        memory_item = {
            "visibility_level": 1,
            "safety_level": 2,
            "content": "data"
        }
        valid, error = MemoryInvariantChecker.check_visibility_rules(memory_item)
        assert valid is True
        assert error is None
    
    def test_check_visibility_rules_invalid_level(self):
        memory_item = {
            "visibility_level": 5,  # Invalid
            "safety_level": 2
        }
        valid, error = MemoryInvariantChecker.check_visibility_rules(memory_item)
        assert valid is False
        assert error == "SIT_MEMORY_004"
    
    def test_check_persona_private_isolation_no_leak(self):
        private = [
            {"item_id": "p1", "visibility": 0},
            {"item_id": "p2", "visibility": 0}
        ]
        public = [
            {"item_id": "pub1", "visibility": 3},
            {"item_id": "pub2", "visibility": 3}
        ]
        valid, error = MemoryInvariantChecker.check_persona_private_isolation(private, public)
        assert valid is True
        assert error is None
    
    def test_check_persona_private_isolation_leak_detected(self):
        private = [
            {"item_id": "p1", "visibility": 0}
        ]
        public = [
            {"item_id": "p1", "visibility": 3}  # Same ID leaked
        ]
        valid, error = MemoryInvariantChecker.check_persona_private_isolation(private, public)
        assert valid is False
        assert error == "SIT_MEMORY_006"
    
    def test_check_compliance_flag_stability_valid(self):
        flags = {
            "gdpr_compliant": True,
            "ccpa_compliant": False,
            "hipaa_compliant": True
        }
        valid, error = MemoryInvariantChecker.check_compliance_flag_stability(flags)
        assert valid is True
        assert error is None


class TestMemoryInvariant:
    """Test memory invariant class."""
    
    def test_memory_invariant_check_passed(self):
        invariant = MemoryInvariant()
        result = invariant.check(original_safety_level=2, current_safety_level=2)
        
        assert result.passed is True
        assert result.invariant_type == InvariantType.MEMORY
    
    def test_memory_invariant_check_failed(self):
        invariant = MemoryInvariant()
        result = invariant.check(original_safety_level=2, current_safety_level=3)
        
        assert result.passed is False
        assert result.error_code == "SIT_MEMORY_001"


@pytest.mark.slow
class TestMemoryInvariantIntegration:
    """Integration tests for memory invariants."""
    
    def test_memory_extraction_lifecycle(self):
        # Extract memory with safety level
        extraction_safety = 2
        
        # Checkpoint 1
        assert extraction_safety == 2
        
        # Try to mutate (should fail)
        new_safety = 3
        valid, error = MemoryInvariantChecker.check_extraction_safety_stability(
            extraction_safety, new_safety
        )
        assert valid is False
    
    def test_visibility_hierarchy(self):
        private = [{"item_id": f"priv_{i}", "visibility": 0} for i in range(5)]
        public = [{"item_id": f"pub_{i}", "visibility": 3} for i in range(5)]
        
        valid, error = MemoryInvariantChecker.check_persona_private_isolation(private, public)
        assert valid is True
