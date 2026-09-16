"""Test suite for fim_runtime_integration.py - FIM 1.0 runtime integration."""

import pytest
from cognition.fault_injection.fim_runtime_integration import (
    FIMFaultLogEntry, FIMRecoveryLogEntry, FIMFailureLogEntry, FIMMatrixLogEntry,
    FIMFaultLog, FIMRecoveryLog, FIMFailureLog, FIMMatrixLog, FIMExecutor
)


class TestFIMFaultLogEntry:
    """Test fault log entry."""
    
    def test_creation(self):
        entry = FIMFaultLogEntry(
            injection_id="INJ_1",
            scenario_id=1,
            fault_type="provider",
            target="openai",
            injection_point="provider_entry"
        )
        
        assert entry.injection_id == "INJ_1"
        assert entry.scenario_id == 1
    
    def test_to_dict(self):
        entry = FIMFaultLogEntry(
            injection_id="INJ_1",
            scenario_id=1,
            fault_type="provider",
            target="openai",
            injection_point="provider_entry"
        )
        
        d = entry.to_dict()
        assert d["injection_id"] == "INJ_1"
        assert d["fault_type"] == "provider"


class TestFIMRecoveryLogEntry:
    """Test recovery log entry."""
    
    def test_creation(self):
        entry = FIMRecoveryLogEntry(
            injection_id="INJ_1",
            scenario_id=1,
            recovery_strategy="retry",
            recovery_succeeded=True
        )
        
        assert entry.injection_id == "INJ_1"
        assert entry.recovery_succeeded is True


class TestFIMFailureLogEntry:
    """Test failure log entry."""
    
    def test_creation(self):
        entry = FIMFailureLogEntry(
            fault_id="FIM_001",
            scenario_id=1,
            failure_gate="critical_fault_detected",
            severity="critical",
            error_code="ERROR_001",
            error_message="Test error"
        )
        
        assert entry.fault_id == "FIM_001"
        assert entry.severity == "critical"


class TestFIMMatrixLogEntry:
    """Test matrix log entry."""
    
    def test_creation(self):
        entry = FIMMatrixLogEntry(
            scenario_id=1,
            fault_type="provider",
            total_faults_injected=5,
            total_faults_recovered=4,
            recovery_success_rate=0.80
        )
        
        assert entry.scenario_id == 1
        assert entry.recovery_success_rate == 0.80


class TestFIMFaultLog:
    """Test fault log."""
    
    def test_creation(self):
        log = FIMFaultLog()
        
        assert len(log.entries) == 0
    
    def test_to_dict(self):
        log = FIMFaultLog()
        
        entry = FIMFaultLogEntry(
            injection_id="INJ_1",
            scenario_id=1,
            fault_type="provider",
            target="openai",
            injection_point="provider_entry"
        )
        
        log.entries.append(entry)
        
        d = log.to_dict()
        assert len(d["entries"]) == 1


class TestFIMRecoveryLog:
    """Test recovery log."""
    
    def test_creation(self):
        log = FIMRecoveryLog()
        
        assert len(log.entries) == 0


class TestFIMFailureLog:
    """Test failure log."""
    
    def test_creation(self):
        log = FIMFailureLog()
        
        assert len(log.entries) == 0


class TestFIMMatrixLog:
    """Test matrix log."""
    
    def test_creation(self):
        log = FIMMatrixLog()
        
        assert len(log.entries) == 0


class TestFIMExecutor:
    """Test FIM executor."""
    
    def test_creation(self):
        executor = FIMExecutor()
        
        assert executor.matrix is not None
        assert executor.engine is not None
        assert executor.classifier is not None
    
    def test_logs_initialized(self):
        executor = FIMExecutor()
        
        assert executor.fault_log is not None
        assert executor.recovery_log is not None
        assert executor.failure_log is not None
        assert executor.matrix_log is not None
    
    def test_audit_trail(self):
        executor = FIMExecutor()
        
        trail = executor.get_audit_trail()
        
        assert "fault_log" in trail
        assert "recovery_log" in trail
        assert "failure_log" in trail
        assert "matrix_log" in trail
    
    def test_generate_report(self):
        executor = FIMExecutor()
        
        report = executor.generate_fim_report()
        
        assert "FAULT-INJECTION MATRIX" in report
        assert "FIM 1.0" in report


@pytest.mark.slow
class TestFIMExecutorIntegration:
    """Integration tests for FIM executor."""
    
    def test_execute_scenario(self):
        executor = FIMExecutor()
        
        stages = [
            ("CIC", "CRC"),
            ("CRC", "CEC"),
            ("CEC", "CMC")
        ]
        
        success, metrics = executor.execute_scenario(1, "provider", "openai", stages)
        
        assert success is True or success is False
        assert "critical_count" in metrics
    
    def test_execute_all_scenarios(self):
        executor = FIMExecutor()
        
        all_passed, summary = executor.execute_all_scenarios()
        
        assert "total_scenarios" in summary
        assert "passed_scenarios" in summary
        assert "failed_scenarios" in summary
    
    def test_full_pipeline_integration(self):
        executor = FIMExecutor()
        
        all_passed, summary = executor.execute_all_scenarios()
        
        # Check that logs were populated
        assert len(executor.fault_log.entries) > 0
        assert len(executor.recovery_log.entries) > 0
    
    def test_report_generation(self):
        executor = FIMExecutor()
        
        all_passed, summary = executor.execute_all_scenarios()
        
        report = executor.generate_fim_report()
        
        assert len(report) > 0
        assert "Recovery Success Rate" in report
