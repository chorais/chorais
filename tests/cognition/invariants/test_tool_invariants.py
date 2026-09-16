"""Test suite for tool_invariants.py - SIT 1.0 tool checks."""

import pytest
from cognition.invariants.tool_invariants import ToolInvariantChecker, ToolInvariant
from cognition.invariants.invariant_base import InvariantType, InvariantSeverity


class TestToolInvariantChecker:
    """Test tool invariant checker."""
    
    def test_check_tool_intent_matching_match(self):
        valid, error = ToolInvariantChecker.check_tool_intent_matching("read_file", "read_file")
        assert valid is True
        assert error is None
    
    def test_check_tool_intent_matching_mismatch(self):
        valid, error = ToolInvariantChecker.check_tool_intent_matching("read_file", "write_file")
        assert valid is False
        assert error == "SIT_TOOL_001"
    
    def test_check_tool_result_envelope_compliance_valid(self):
        envelope = {
            "tool_id": "t1",
            "result_status": "success",
            "result_data": {"output": "data"},
            "timestamp": "2026-07-13T00:00:00Z"
        }
        valid, error = ToolInvariantChecker.check_tool_result_envelope_compliance(envelope)
        assert valid is True
        assert error is None
    
    def test_check_tool_result_envelope_compliance_invalid_status(self):
        envelope = {
            "tool_id": "t1",
            "result_status": "unknown",  # Invalid
            "result_data": {},
            "timestamp": "2026-07-13T00:00:00Z"
        }
        valid, error = ToolInvariantChecker.check_tool_result_envelope_compliance(envelope)
        assert valid is False
        assert error == "SIT_TOOL_004"
    
    def test_check_tool_error_compliance_valid(self):
        error_obj = {
            "error_code": "E001",
            "error_type": "transient",
            "retriable": True
        }
        valid, error = ToolInvariantChecker.check_tool_error_compliance(error_obj)
        assert valid is True
        assert error is None
    
    def test_check_tool_error_compliance_invalid_type(self):
        error_obj = {
            "error_code": "E001",
            "error_type": "unknown",  # Invalid
            "retriable": True
        }
        valid, error = ToolInvariantChecker.check_tool_error_compliance(error_obj)
        assert valid is False
        assert error == "SIT_TOOL_007"


class TestToolInvariant:
    """Test tool invariant class."""
    
    def test_tool_invariant_check_passed(self):
        invariant = ToolInvariant()
        result = invariant.check(declared_intent="read", registry_intent="read")
        
        assert result.passed is True
        assert result.invariant_type == InvariantType.TOOL
    
    def test_tool_invariant_check_failed(self):
        invariant = ToolInvariant()
        result = invariant.check(declared_intent="read", registry_intent="write")
        
        assert result.passed is False
        assert result.error_code == "SIT_TOOL_001"


@pytest.mark.slow
class TestToolInvariantIntegration:
    """Integration tests for tool invariants."""
    
    def test_tool_execution_workflow(self):
        # Declare tool intent
        intent = "read_database"
        
        # Check registry
        registry_intent = "read_database"
        valid, error = ToolInvariantChecker.check_tool_intent_matching(intent, registry_intent)
        assert valid is True
        
        # Execute and get result
        result_envelope = {
            "tool_id": "t1",
            "result_status": "success",
            "result_data": {"rows": 10},
            "timestamp": "2026-07-13T00:00:00Z"
        }
        
        # Validate result envelope
        valid, error = ToolInvariantChecker.check_tool_result_envelope_compliance(result_envelope)
        assert valid is True
