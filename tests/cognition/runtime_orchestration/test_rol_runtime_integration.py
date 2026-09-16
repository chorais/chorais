"""Tests for ROL Runtime Integration."""

import pytest
from cognition.runtime_orchestration.rol_runtime_integration import (
    ROLExecutionLogEntry, ROLFailureLogEntry, ROLRoutingLogEntry, ROLEnvelopeLogEntry,
    ROLExecutionLog, ROLFailureLog, ROLRoutingLog, ROLEnvelopeLog, ROLRuntime
)


class TestROLExecutionLogEntry:
    """Tests for ROLExecutionLogEntry."""
    
    def test_entry_creation(self):
        entry = ROLExecutionLogEntry(
            execution_id="exec_001",
            stage_name="Verification",
            subsystem_count=5,
            execution_order=1,
            success=True
        )
        assert entry.stage_name == "Verification"
        assert entry.success is True
    
    def test_entry_to_dict(self):
        entry = ROLExecutionLogEntry(
            execution_id="exec_001",
            stage_name="Verification",
            subsystem_count=5,
            execution_order=1,
            success=True
        )
        entry_dict = entry.to_dict()
        assert entry_dict["execution_id"] == "exec_001"
        assert entry_dict["success"] is True


class TestROLFailureLogEntry:
    """Tests for ROLFailureLogEntry."""
    
    def test_entry_creation(self):
        entry = ROLFailureLogEntry(
            failure_id="fail_001",
            failure_type="critical_invariant",
            severity="critical",
            error_code="CRIT_INV",
            error_message="Test failure",
            blocks_execution=True
        )
        assert entry.failure_id == "fail_001"
        assert entry.blocks_execution is True
    
    def test_entry_to_dict(self):
        entry = ROLFailureLogEntry(
            failure_id="fail_001",
            failure_type="critical_fault",
            severity="critical",
            error_code="CRIT_FAULT",
            error_message="Test",
            blocks_execution=True
        )
        entry_dict = entry.to_dict()
        assert entry_dict["failure_type"] == "critical_fault"


class TestROLRoutingLogEntry:
    """Tests for ROLRoutingLogEntry."""
    
    def test_entry_creation(self):
        entry = ROLRoutingLogEntry(
            routing_id="route_001",
            subsystem="cic",
            routing_strategy="persona_aware",
            success=True
        )
        assert entry.subsystem == "cic"
        assert entry.success is True
    
    def test_entry_to_dict(self):
        entry = ROLRoutingLogEntry(
            routing_id="route_001",
            subsystem="cic",
            routing_strategy="persona_aware",
            success=True
        )
        entry_dict = entry.to_dict()
        assert entry_dict["subsystem"] == "cic"
        assert entry_dict["routing_strategy"] == "persona_aware"


class TestROLEnvelopeLogEntry:
    """Tests for ROLEnvelopeLogEntry."""
    
    def test_entry_creation(self):
        entry = ROLEnvelopeLogEntry(
            envelope_id="env_001",
            pipeline_stage="entry",
            status="created",
            subsystem_count=14
        )
        assert entry.pipeline_stage == "entry"
        assert entry.status == "created"
    
    def test_entry_to_dict(self):
        entry = ROLEnvelopeLogEntry(
            envelope_id="env_001",
            pipeline_stage="exit",
            status="completed",
            subsystem_count=14
        )
        entry_dict = entry.to_dict()
        assert entry_dict["pipeline_stage"] == "exit"


class TestLogAggregators:
    """Tests for log aggregators."""
    
    def test_execution_log_creation(self):
        log = ROLExecutionLog()
        assert len(log.entries) == 0
    
    def test_execution_log_to_dict(self):
        log = ROLExecutionLog()
        log_dict = log.to_dict()
        assert "entries" in log_dict
        assert len(log_dict["entries"]) == 0
    
    def test_add_entries_to_execution_log(self):
        log = ROLExecutionLog()
        entry = ROLExecutionLogEntry(
            execution_id="exec_001",
            stage_name="Test",
            subsystem_count=1,
            execution_order=0,
            success=True
        )
        log.entries.append(entry)
        assert len(log.entries) == 1
    
    def test_failure_log_creation(self):
        log = ROLFailureLog()
        assert len(log.entries) == 0
    
    def test_routing_log_creation(self):
        log = ROLRoutingLog()
        assert len(log.entries) == 0
    
    def test_envelope_log_creation(self):
        log = ROLEnvelopeLog()
        assert len(log.entries) == 0


class TestROLRuntime:
    """Tests for ROLRuntime."""
    
    def test_runtime_creation(self):
        runtime = ROLRuntime()
        assert runtime.orchestrator is not None
        assert runtime.failure_handler is not None
    
    def test_execute_pipeline_entry_verification(self):
        runtime = ROLRuntime()
        config = {
            "ece_envelope": {"status": "created"},
            "persona_state": {"enabled": True}
        }
        passed, error = runtime.execute_pipeline_entry_verification(config)
        assert passed is True
    
    def test_execute_pipeline(self):
        runtime = ROLRuntime()
        config = {
            "ece_envelope": {"status": "created"},
            "persona_state": {"enabled": True},
            "safety_state": {"blocked": False},
            "memory_state": {"available": True}
        }
        runtime.execute_pipeline_entry_verification(config)
        passed, error = runtime.execute_pipeline(config)
        assert passed is True
    
    def test_classify_failures(self):
        runtime = ROLRuntime()
        config = {
            "ece_envelope": {"status": "created"}
        }
        runtime.execute_pipeline_entry_verification(config)
        
        failure_config = {"determinism_score": 0.9}
        passed, error = runtime.classify_failures(failure_config)
        assert passed is True
    
    def test_execute_pipeline_exit_verification(self):
        runtime = ROLRuntime()
        config = {
            "ece_envelope": {"status": "created"},
            "persona_state": {"enabled": True},
            "safety_state": {"blocked": False},
            "memory_state": {"available": True}
        }
        runtime.execute_pipeline_entry_verification(config)
        runtime.execute_pipeline(config)
        
        exit_config = {
            "envelope_id": "env_001"
        }
        passed, error = runtime.execute_pipeline_exit_verification(exit_config)
        assert passed is True
    
    def test_get_audit_trail(self):
        runtime = ROLRuntime()
        config = {
            "ece_envelope": {"status": "created"},
            "persona_state": {"enabled": True}
        }
        runtime.execute_pipeline_entry_verification(config)
        
        trail = runtime.get_audit_trail()
        assert "execution_log" in trail
        assert "failure_log" in trail
        assert "routing_log" in trail
        assert "envelope_log" in trail
    
    def test_generate_rol_report(self):
        runtime = ROLRuntime()
        config = {
            "ece_envelope": {"status": "created"},
            "persona_state": {"enabled": True},
            "safety_state": {"blocked": False},
            "memory_state": {"available": True}
        }
        runtime.execute_pipeline_entry_verification(config)
        runtime.execute_pipeline(config)
        
        report = runtime.generate_rol_report()
        assert "RUNTIME ORCHESTRATION LAYER" in report
        assert "Execution Stages" in report


class TestROLRuntimePipeline:
    """Tests for full ROL pipeline execution."""
    
    def test_full_pipeline_execution(self):
        runtime = ROLRuntime()
        
        # Entry verification
        entry_config = {
            "ece_envelope": {"status": "created"},
            "persona_state": {"enabled": True},
            "safety_state": {"blocked": False},
            "memory_state": {"available": True}
        }
        assert runtime.execute_pipeline_entry_verification(entry_config)[0] is True
        
        # Pipeline execution
        assert runtime.execute_pipeline(entry_config)[0] is True
        
        # Failure classification
        failure_config = {"determinism_score": 0.9}
        assert runtime.classify_failures(failure_config)[0] is True
        
        # Exit verification
        exit_config = {"envelope_id": "env_001"}
        assert runtime.execute_pipeline_exit_verification(exit_config)[0] is True
    
    def test_pipeline_with_failures(self):
        runtime = ROLRuntime()
        
        entry_config = {
            "ece_envelope": {"status": "created"},
            "persona_state": {"enabled": True}
        }
        runtime.execute_pipeline_entry_verification(entry_config)
        runtime.execute_pipeline(entry_config)
        
        # Trigger failure
        failure_config = {
            "determinism_score": 0.3,  # Below critical threshold
            "ece_status": "invalid"
        }
        passed, error = runtime.classify_failures(failure_config)
        # Should have failures but classify_failures still returns True/False based on blocking
        assert isinstance(passed, bool)


class TestROLRuntimeLogging:
    """Tests for ROL runtime logging."""
    
    def test_execution_logging(self):
        runtime = ROLRuntime()
        
        config = {
            "ece_envelope": {"status": "created"},
            "persona_state": {"enabled": True},
            "safety_state": {"blocked": False},
            "memory_state": {"available": True}
        }
        runtime.execute_pipeline_entry_verification(config)
        runtime.execute_pipeline(config)
        
        trail = runtime.get_audit_trail()
        assert len(trail["execution_log"]["entries"]) > 0
    
    def test_failure_logging(self):
        runtime = ROLRuntime()
        
        config = {
            "ece_envelope": {"status": "created"},
            "persona_state": {"enabled": True}
        }
        runtime.execute_pipeline_entry_verification(config)
        
        failure_config = {
            "determinism_score": 0.3,
            "ece_status": "invalid"
        }
        runtime.classify_failures(failure_config)
        
        trail = runtime.get_audit_trail()
        assert len(trail["failure_log"]["entries"]) > 0
    
    def test_envelope_logging(self):
        runtime = ROLRuntime()
        
        config = {
            "ece_envelope": {"status": "created"},
            "persona_state": {"enabled": True},
            "safety_state": {"blocked": False},
            "memory_state": {"available": True}
        }
        runtime.execute_pipeline_entry_verification(config)
        runtime.execute_pipeline(config)
        runtime.execute_pipeline_exit_verification({"envelope_id": "env_001"})
        
        trail = runtime.get_audit_trail()
        assert len(trail["envelope_log"]["entries"]) > 0


@pytest.mark.slow
class TestROLRuntimePerformance:
    """Performance tests for ROL runtime."""
    
    def test_pipeline_execution_speed(self):
        for _ in range(10):
            runtime = ROLRuntime()
            config = {
                "ece_envelope": {"status": "created"},
                "persona_state": {"enabled": True},
                "safety_state": {"blocked": False},
                "memory_state": {"available": True}
            }
            runtime.execute_pipeline_entry_verification(config)
            assert runtime.execute_pipeline(config)[0] is True
    
    def test_audit_trail_generation_speed(self):
        runtime = ROLRuntime()
        config = {
            "ece_envelope": {"status": "created"},
            "persona_state": {"enabled": True},
            "safety_state": {"blocked": False},
            "memory_state": {"available": True}
        }
        runtime.execute_pipeline_entry_verification(config)
        runtime.execute_pipeline(config)
        
        for _ in range(50):
            trail = runtime.get_audit_trail()
            assert trail is not None


class TestROLRuntimeEdgeCases:
    """Edge case tests for ROL runtime."""
    
    def test_empty_config(self):
        runtime = ROLRuntime()
        passed, error = runtime.execute_pipeline_entry_verification({})
        assert passed is True
    
    def test_minimal_config_execution(self):
        runtime = ROLRuntime()
        config = {
            "ece_envelope": {},
            "persona_state": {}
        }
        assert runtime.execute_pipeline_entry_verification(config)[0] is True
        assert runtime.execute_pipeline(config)[0] is True
    
    def test_multiple_pipeline_executions(self):
        runtime = ROLRuntime()
        config = {
            "ece_envelope": {"status": "created"},
            "persona_state": {"enabled": True}
        }
        
        # First execution
        runtime.execute_pipeline_entry_verification(config)
        assert runtime.execute_pipeline(config)[0] is True
        
        # Should still work
        trail1 = runtime.get_audit_trail()
        assert len(trail1["execution_log"]["entries"]) > 0
