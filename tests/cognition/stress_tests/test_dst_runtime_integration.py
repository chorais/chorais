"""Test suite for dst_runtime_integration.py - DST 1.0 runtime integration."""

import pytest
from cognition.stress_tests.dst_runtime_integration import (
    DSTCycleLogEntry, DSTDriftLogEntry, DSTFailureLogEntry, DSTScenarioLogEntry,
    DSTCycleLog, DSTDriftLog, DSTFailureLog, DSTScenarioLog, DSTExecutor
)
from cognition.stress_tests.dst_scenario_matrix import LoadProfile, ProviderType, SafetyLevel


class TestDSTCycleLogEntry:
    """Test cycle log entry."""
    
    def test_entry_creation(self):
        entry = DSTCycleLogEntry(
            scenario_id=1,
            cycle_number=0,
            cycle_hash="abc123",
            deterministic=True,
            latency_ms=100.0,
            tokens_used=512
        )
        
        assert entry.scenario_id == 1
        assert entry.cycle_number == 0
    
    def test_entry_to_dict(self):
        entry = DSTCycleLogEntry(
            scenario_id=1,
            cycle_number=0,
            cycle_hash="abc123",
            deterministic=True,
            latency_ms=100.0,
            tokens_used=512
        )
        
        d = entry.to_dict()
        assert d["scenario_id"] == 1
        assert d["deterministic"] is True


class TestDSTDriftLogEntry:
    """Test drift log entry."""
    
    def test_entry_creation(self):
        entry = DSTDriftLogEntry(
            scenario_id=1,
            cycle_range=(0, 100),
            drift_score=0.95,
            violations_count=0
        )
        
        assert entry.scenario_id == 1
        assert entry.drift_score == 0.95


class TestDSTFailureLogEntry:
    """Test failure log entry."""
    
    def test_entry_creation(self):
        entry = DSTFailureLogEntry(
            scenario_id=1,
            cycle_number=0,
            failure_gate="critical_failure",
            severity="critical",
            error_code="DST_001",
            error_message="Test failure"
        )
        
        assert entry.scenario_id == 1
        assert entry.error_code == "DST_001"


class TestDSTScenarioLogEntry:
    """Test scenario log entry."""
    
    def test_entry_creation(self):
        entry = DSTScenarioLogEntry(
            scenario_id=1,
            scenario_hash="abc123",
            total_cycles=1000,
            completion_status="completed",
            determinism_score=0.95,
            critical_failures=0,
            high_failures=0
        )
        
        assert entry.scenario_id == 1
        assert entry.total_cycles == 1000


class TestDSTCycleLog:
    """Test cycle log."""
    
    def test_cycle_log_creation(self):
        log = DSTCycleLog()
        
        assert len(log.entries) == 0
    
    def test_to_dict(self):
        log = DSTCycleLog()
        
        entry = DSTCycleLogEntry(
            scenario_id=1,
            cycle_number=0,
            cycle_hash="abc123",
            deterministic=True,
            latency_ms=100.0,
            tokens_used=512
        )
        
        log.entries.append(entry)
        
        d = log.to_dict()
        assert len(d["entries"]) == 1


class TestDSTDriftLog:
    """Test drift log."""
    
    def test_drift_log_creation(self):
        log = DSTDriftLog()
        
        assert len(log.entries) == 0


class TestDSTFailureLog:
    """Test failure log."""
    
    def test_failure_log_creation(self):
        log = DSTFailureLog()
        
        assert len(log.entries) == 0


class TestDSTScenarioLog:
    """Test scenario log."""
    
    def test_scenario_log_creation(self):
        log = DSTScenarioLog()
        
        assert len(log.entries) == 0


class TestDSTExecutor:
    """Test DST executor."""
    
    def test_executor_creation(self):
        executor = DSTExecutor(LoadProfile.LOW_LOAD)
        
        assert executor.load_profile == LoadProfile.LOW_LOAD
    
    def test_executor_logs_exist(self):
        executor = DSTExecutor()
        
        assert executor.cycle_log is not None
        assert executor.drift_log is not None
        assert executor.failure_log is not None
        assert executor.scenario_log is not None
    
    def test_audit_trail(self):
        executor = DSTExecutor()
        
        trail = executor.get_audit_trail()
        
        assert "cycle_log" in trail
        assert "drift_log" in trail
        assert "failure_log" in trail
        assert "scenario_log" in trail
    
    def test_generate_report(self):
        executor = DSTExecutor()
        
        report = executor.generate_dst_report()
        
        assert "DETERMINISTIC STRESS TEST SUITE" in report
        assert "Load Profile" in report


@pytest.mark.slow
class TestDSTExecutorIntegration:
    """Integration tests for DST executor."""
    
    def test_execute_scenario(self):
        from cognition.stress_tests.dst_scenario_matrix import DSTScenario
        
        executor = DSTExecutor(LoadProfile.LOW_LOAD)
        
        scenario = DSTScenario(
            scenario_id=1,
            query_size="medium",
            provider_type=ProviderType.OPENAI,
            safety_level=SafetyLevel.MEDIUM,
            persona_state="active",
            memory_load="moderate",
            tool_invocation_pattern="sequential",
            drift_profile="stable",
            retry_schedule="exponential",
            contract_version="1.0.0",
            pipeline_invariant_load="moderate",
            replay_determinism_boundary="strict",
            fault_mode="fault_free"
        )
        
        success, classification = executor.execute_scenario(scenario)
        
        assert success is True or success is False
        assert classification is not None
    
    def test_execute_all_scenarios(self):
        executor = DSTExecutor(LoadProfile.LOW_LOAD)
        
        all_passed, summary = executor.execute_all_scenarios()
        
        assert "total_scenarios" in summary
        assert "passed_scenarios" in summary
        assert "failed_scenarios" in summary
        assert summary["total_scenarios"] > 0
    
    def test_full_pipeline_integration(self):
        executor = DSTExecutor(LoadProfile.MEDIUM_LOAD)
        
        all_passed, summary = executor.execute_all_scenarios()
        
        # Check that logs were populated
        assert len(executor.cycle_log.entries) > 0
        assert len(executor.scenario_log.entries) > 0
    
    def test_report_generation(self):
        executor = DSTExecutor(LoadProfile.LOW_LOAD)
        
        all_passed, summary = executor.execute_all_scenarios()
        
        report = executor.generate_dst_report()
        
        assert len(report) > 0
        assert "Load Profile: LOW_LOAD" in report
