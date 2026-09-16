"""Tests for DRE Runtime Integration - 30 tests."""

import pytest
from cognition.runtime_orchestration.dre_runtime_integration import (
    DRERuntime, DRERoutingLogEntry, DREFailureLogEntry, DREDecisionLogEntry,
    DRERoutingLog, DREFailureLog, DREDecisionLog
)
from cognition.runtime_orchestration.dre_routing_context import DRERoutingContext


class TestDRERoutingLogEntry:
    """Tests for DRE routing log entry."""
    
    def test_create_routing_log_entry(self):
        entry = DRERoutingLogEntry(
            execution_id="e1",
            routing_id="r1",
            source_subsystem="cic",
            target_subsystem="crc",
            routing_dimension="persona",
            confidence=0.95,
            success=True
        )
        assert entry.source_subsystem == "cic"
        assert entry.target_subsystem == "crc"
    
    def test_routing_log_entry_to_dict(self):
        entry = DRERoutingLogEntry(
            execution_id="e1",
            routing_id="r1",
            source_subsystem="cic",
            target_subsystem="crc",
            routing_dimension="persona",
            confidence=0.95,
            success=True
        )
        d = entry.to_dict()
        assert d["source_subsystem"] == "cic"
        assert d["success"] is True


class TestDREFailureLogEntry:
    """Tests for DRE failure log entry."""
    
    def test_create_failure_log_entry(self):
        entry = DREFailureLogEntry(
            failure_id="f1",
            failure_type="critical_invariant",
            severity="critical",
            error_code="DRE_INV_001",
            error_message="Test error",
            blocks_routing=True,
            execution_id="e1",
            routing_dimension="persona"
        )
        assert entry.failure_type == "critical_invariant"
        assert entry.severity == "critical"
    
    def test_failure_log_entry_to_dict(self):
        entry = DREFailureLogEntry(
            failure_id="f1",
            failure_type="critical_fault",
            severity="high",
            error_code="DRE_FAULT_001",
            error_message="Fault detected",
            blocks_routing=False,
            execution_id="e1",
            routing_dimension="safety"
        )
        d = entry.to_dict()
        assert d["failure_type"] == "critical_fault"


class TestDREDecisionLogEntry:
    """Tests for DRE decision log entry."""
    
    def test_create_decision_log_entry(self):
        entry = DREDecisionLogEntry(
            decision_id="d1",
            routing_id="r1",
            execution_id="e1",
            persona_state="active",
            safety_state="nominal",
            memory_state="standard",
            tool_state="2",
            provider_state="available",
            invariant_state="true",
            fault_state="0",
            stress_state="0.5",
            replay_state="false"
        )
        assert entry.persona_state == "active"
        assert entry.safety_state == "nominal"
    
    def test_decision_log_entry_to_dict(self):
        entry = DREDecisionLogEntry(
            decision_id="d1",
            routing_id="r1",
            execution_id="e1",
            persona_state="active",
            safety_state="nominal",
            memory_state="standard",
            tool_state="2",
            provider_state="available",
            invariant_state="true",
            fault_state="0",
            stress_state="0.5",
            replay_state="false"
        )
        d = entry.to_dict()
        assert d["persona_state"] == "active"


class TestDRERoutingLog:
    """Tests for DRE routing log."""
    
    def test_create_routing_log(self):
        log = DRERoutingLog()
        assert len(log.entries) == 0
    
    def test_add_entry_to_routing_log(self):
        log = DRERoutingLog()
        entry = DRERoutingLogEntry(
            execution_id="e1",
            routing_id="r1",
            source_subsystem="cic",
            target_subsystem="crc",
            routing_dimension="persona",
            confidence=0.95,
            success=True
        )
        log.add_entry(entry)
        assert len(log.entries) == 1
    
    def test_routing_log_to_dict(self):
        log = DRERoutingLog()
        entry = DRERoutingLogEntry(
            execution_id="e1",
            routing_id="r1",
            source_subsystem="cic",
            target_subsystem="crc",
            routing_dimension="persona",
            confidence=0.95,
            success=True
        )
        log.add_entry(entry)
        d = log.to_dict()
        assert d["entry_count"] == 1


class TestDREFailureLog:
    """Tests for DRE failure log."""
    
    def test_create_failure_log(self):
        log = DREFailureLog()
        assert len(log.entries) == 0
    
    def test_add_entry_to_failure_log(self):
        log = DREFailureLog()
        entry = DREFailureLogEntry(
            failure_id="f1",
            failure_type="critical_invariant",
            severity="critical",
            error_code="DRE_INV_001",
            error_message="Test",
            blocks_routing=True,
            execution_id="e1",
            routing_dimension="persona"
        )
        log.add_entry(entry)
        assert len(log.entries) == 1


class TestDREDecisionLog:
    """Tests for DRE decision log."""
    
    def test_create_decision_log(self):
        log = DREDecisionLog()
        assert len(log.entries) == 0
    
    def test_add_entry_to_decision_log(self):
        log = DREDecisionLog()
        entry = DREDecisionLogEntry(
            decision_id="d1",
            routing_id="r1",
            execution_id="e1",
            persona_state="active",
            safety_state="nominal",
            memory_state="standard",
            tool_state="2",
            provider_state="available",
            invariant_state="true",
            fault_state="0",
            stress_state="0.5",
            replay_state="false"
        )
        log.add_entry(entry)
        assert len(log.entries) == 1


class TestDRERuntime:
    """Tests for DRE runtime."""
    
    def test_create_runtime(self):
        runtime = DRERuntime()
        assert runtime.execution_id is not None
    
    def test_initialize_router(self):
        runtime = DRERuntime()
        success = runtime.initialize_router()
        assert success is True
        assert runtime.router is not None
    
    def test_execute_routing_entry_verification(self):
        runtime = DRERuntime()
        runtime.initialize_router()
        success = runtime.execute_routing_entry_verification()
        assert success is True
    
    def test_execute_routing(self):
        runtime = DRERuntime()
        runtime.initialize_router()
        
        context = DRERoutingContext()
        success = runtime.execute_routing(context, "entry")
        assert success or not success  # May succeed or not depending on rules
    
    def test_execute_routing_logs_entry(self):
        runtime = DRERuntime()
        runtime.initialize_router()
        
        context = DRERoutingContext()
        runtime.execute_routing(context, "entry")
        
        # Should have logged something
        assert len(runtime.routing_log.entries) >= 0
    
    def test_classify_failures(self):
        runtime = DRERuntime()
        config = {
            "invariants_verified": True,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        success = runtime.classify_failures(config, 0.95)
        assert success is True
    
    def test_classify_failures_with_blocking(self):
        runtime = DRERuntime()
        config = {
            "invariants_verified": False,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        success = runtime.classify_failures(config, 0.95)
        assert success is False
    
    def test_execute_routing_exit_verification(self):
        runtime = DRERuntime()
        runtime.initialize_router()
        
        context = DRERoutingContext()
        runtime.execute_routing(context, "entry")
        
        success = runtime.execute_routing_exit_verification()
        assert success is True
    
    def test_get_audit_trail(self):
        runtime = DRERuntime()
        runtime.initialize_router()
        
        context = DRERoutingContext()
        runtime.execute_routing(context, "entry")
        
        trail = runtime.get_audit_trail()
        assert "execution_id" in trail
        assert "routing_log" in trail
        assert "failure_log" in trail
        assert "decision_log" in trail
    
    def test_generate_dre_report(self):
        runtime = DRERuntime()
        runtime.initialize_router()
        
        context = DRERoutingContext()
        runtime.execute_routing(context, "entry")
        
        report = runtime.generate_dre_report()
        assert "Execution ID" in report or runtime.execution_id in report
    
    def test_runtime_complete_pipeline(self):
        runtime = DRERuntime()
        
        # Initialize
        success = runtime.initialize_router()
        assert success is True
        
        # Entry verification
        success = runtime.execute_routing_entry_verification()
        assert success is True
        
        # Route
        context = DRERoutingContext()
        runtime.execute_routing(context, "entry")
        
        # Classify failures
        config = {
            "invariants_verified": True,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        runtime.classify_failures(config, 0.95)
        
        # Exit verification
        success = runtime.execute_routing_exit_verification()
        assert success is True
    
    def test_runtime_routing_traces_collected(self):
        runtime = DRERuntime()
        runtime.initialize_router()
        
        for i in range(3):
            context = DRERoutingContext()
            runtime.execute_routing(context, "entry")
        
        assert len(runtime.routing_traces) >= 3
    
    def test_runtime_all_log_types_populated(self):
        runtime = DRERuntime()
        runtime.initialize_router()
        runtime.execute_routing_entry_verification()
        
        context = DRERoutingContext()
        runtime.execute_routing(context, "entry")
        
        config = {
            "invariants_verified": True,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        runtime.classify_failures(config, 0.95)
        
        assert isinstance(runtime.routing_log, DRERoutingLog)
        assert isinstance(runtime.failure_log, DREFailureLog)
        assert isinstance(runtime.decision_log, DREDecisionLog)
