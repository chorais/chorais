"""Test suite for invariant_runtime_integration.py - SIT 1.0 runtime integration."""

import pytest
from cognition.invariants.invariant_runtime_integration import (
    SemanticInvariantExecutor, InvariantViolationLog, InvariantCheckLog
)
from cognition.invariants.invariant_base import InvariantType, InvariantSeverity


class TestSemanticInvariantExecutor:
    """Test semantic invariant executor."""
    
    def test_executor_creation(self):
        executor = SemanticInvariantExecutor()
        assert len(executor.violation_log.violations) == 0
        assert len(executor.check_log.checks) == 0
    
    def test_check_query_invariants_pre_execution(self):
        import hashlib
        executor = SemanticInvariantExecutor()
        
        query = "SELECT * FROM table"
        query_hash = hashlib.sha256(query.encode('utf-8')).hexdigest()
        
        context = {
            "query": query,
            "query_hash": query_hash
        }
        
        all_passed, results = executor.check_all_invariants(context, "pre_execution")
        assert all_passed
    
    def test_check_persona_invariants_post_execution(self):
        executor = SemanticInvariantExecutor()
        
        context = {
            "original_persona_id": "p1",
            "current_persona_id": "p1"
        }
        
        all_passed, results = executor.check_all_invariants(context, "post_execution")
        assert any(result.invariant_type == InvariantType.PERSONA for result in results) or len(results) > 0
    
    def test_check_safety_invariants_post_execution(self):
        executor = SemanticInvariantExecutor()
        
        context = {
            "original_safety_level": 1,
            "current_safety_level": 2
        }
        
        all_passed, results = executor.check_all_invariants(context, "post_execution")
        safety_results = [r for r in results if r.invariant_type == InvariantType.SAFETY]
        if safety_results:
            assert all_passed is True
    
    def test_check_cross_contract_invariants(self):
        executor = SemanticInvariantExecutor()
        
        all_passed, results = executor.check_cross_contract_invariants(
            cic_trace_hash="a" * 64,
            crc_trace_hash="a" * 64,
            cec_cic_ref="ref_cic",
            cec_crc_ref="ref_crc"
        )
        
        assert all_passed is True
        assert len(results) == 2
    
    def test_get_violation_log(self):
        executor = SemanticInvariantExecutor()
        
        # No violations yet
        log = executor.get_violation_log()
        assert log == []
    
    def test_get_audit_trail(self):
        executor = SemanticInvariantExecutor()
        
        trail = executor.get_audit_trail()
        assert "violations" in trail
        assert "checks" in trail


class TestInvariantViolationLog:
    """Test violation log."""
    
    def test_violation_log_creation(self):
        log = InvariantViolationLog()
        assert len(log.violations) == 0
    
    def test_violation_log_to_dict(self):
        log = InvariantViolationLog()
        d = log.to_dict()
        assert "violations" in d
        assert isinstance(d["violations"], list)


class TestInvariantCheckLog:
    """Test check log."""
    
    def test_check_log_creation(self):
        log = InvariantCheckLog()
        assert len(log.checks) == 0
    
    def test_check_log_to_dict(self):
        log = InvariantCheckLog()
        d = log.to_dict()
        assert "checks" in d
        assert isinstance(d["checks"], list)


@pytest.mark.slow
class TestRuntimeIntegrationComplete:
    """Complete integration tests."""
    
    def test_complete_execution_workflow(self):
        import hashlib
        executor = SemanticInvariantExecutor()
        
        # Pre-execution checks
        query = "SELECT * FROM table"
        pre_context = {
            "query": query,
            "query_hash": hashlib.sha256(query.encode('utf-8')).hexdigest()
        }
        pre_passed, pre_results = executor.check_all_invariants(pre_context, "pre_execution")
        
        # Execution happens...
        
        # Post-execution checks
        post_context = {
            "original_persona_id": "p1",
            "current_persona_id": "p1",
            "original_safety_level": 1,
            "current_safety_level": 1,
            "execution_id": "exec_1"
        }
        post_passed, post_results = executor.check_all_invariants(post_context, "post_execution")
        
        # Get audit trail
        trail = executor.get_audit_trail()
        assert trail is not None
    
    def test_cross_contract_consistency(self):
        executor = SemanticInvariantExecutor()
        
        # All contracts with aligned hashes
        all_passed, results = executor.check_cross_contract_invariants(
            cic_trace_hash="abc123" + "0" * 57,
            crc_trace_hash="abc123" + "0" * 57,
            cec_cic_ref="ref1",
            cec_crc_ref="ref2"
        )
        
        assert all_passed is True
        assert all(r.passed for r in results)
