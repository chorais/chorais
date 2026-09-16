"""Test suite for mpdc_runtime_integration.py - MPDC 1.0 runtime integration."""

import pytest
from cognition.provider_certification.mpdc_runtime_integration import (
    MPDCProviderLogEntry, MPDCDriftLogEntry, MPDCFailureLogEntry, MPDCMatrixLogEntry,
    MPDCProviderLog, MPDCDriftLog, MPDCFailureLog, MPDCMatrixLog, MPDCExecutor
)


class TestMPDCProviderLogEntry:
    """Test provider log entry."""
    
    def test_entry_creation(self):
        entry = MPDCProviderLogEntry(
            provider_pair="openai_to_claude",
            origin_provider="openai",
            target_provider="claude",
            cycle_count=5000,
            success=True,
            determinism_score=0.95
        )
        
        assert entry.provider_pair == "openai_to_claude"
        assert entry.determinism_score == 0.95
    
    def test_entry_to_dict(self):
        entry = MPDCProviderLogEntry(
            provider_pair="openai_to_claude",
            origin_provider="openai",
            target_provider="claude",
            cycle_count=5000,
            success=True,
            determinism_score=0.95
        )
        
        d = entry.to_dict()
        assert d["provider_pair"] == "openai_to_claude"
        assert d["determinism_score"] == 0.95


class TestMPDCDriftLogEntry:
    """Test drift log entry."""
    
    def test_entry_creation(self):
        entry = MPDCDriftLogEntry(
            provider_pair="openai_to_claude",
            latency_drift=0.08,
            token_drift=0.03,
            matching_cycles=4900,
            total_cycles=5000
        )
        
        assert entry.provider_pair == "openai_to_claude"
        assert entry.latency_drift == 0.08


class TestMPDCFailureLogEntry:
    """Test failure log entry."""
    
    def test_entry_creation(self):
        entry = MPDCFailureLogEntry(
            failure_id="MPDC_CRITICAL_001",
            provider_pair="openai_to_claude",
            failure_gate="critical_provider_failure",
            severity="critical",
            error_code="CRIT_001",
            error_message="Test error"
        )
        
        assert entry.failure_id == "MPDC_CRITICAL_001"
        assert entry.severity == "critical"


class TestMPDCMatrixLogEntry:
    """Test matrix log entry."""
    
    def test_entry_creation(self):
        entry = MPDCMatrixLogEntry(
            matrix_id="MPDC_MATRIX_001",
            total_scenarios=16,
            certified_providers=15,
            failed_providers=1,
            avg_determinism_score=0.94
        )
        
        assert entry.matrix_id == "MPDC_MATRIX_001"
        assert entry.certified_providers == 15


class TestMPDCProviderLog:
    """Test provider log."""
    
    def test_log_creation(self):
        log = MPDCProviderLog()
        
        assert len(log.entries) == 0
    
    def test_log_to_dict(self):
        log = MPDCProviderLog()
        
        entry = MPDCProviderLogEntry(
            provider_pair="openai_to_claude",
            origin_provider="openai",
            target_provider="claude",
            cycle_count=5000,
            success=True,
            determinism_score=0.95
        )
        
        log.entries.append(entry)
        
        d = log.to_dict()
        assert len(d["entries"]) == 1


class TestMPDCDriftLog:
    """Test drift log."""
    
    def test_log_creation(self):
        log = MPDCDriftLog()
        
        assert len(log.entries) == 0


class TestMPDCFailureLog:
    """Test failure log."""
    
    def test_log_creation(self):
        log = MPDCFailureLog()
        
        assert len(log.entries) == 0


class TestMPDCMatrixLog:
    """Test matrix log."""
    
    def test_log_creation(self):
        log = MPDCMatrixLog()
        
        assert len(log.entries) == 0


class TestMPDCExecutor:
    """Test MPDC executor."""
    
    def test_executor_creation(self):
        executor = MPDCExecutor()
        
        assert executor.matrix is not None
        assert executor.profiles is not None
        assert executor.engine is not None
        assert executor.classifier is not None
    
    def test_logs_initialized(self):
        executor = MPDCExecutor()
        
        assert executor.provider_log is not None
        assert executor.drift_log is not None
        assert executor.failure_log is not None
        assert executor.matrix_log is not None
    
    def test_audit_trail(self):
        executor = MPDCExecutor()
        
        trail = executor.get_audit_trail()
        
        assert "provider_log" in trail
        assert "drift_log" in trail
        assert "failure_log" in trail
        assert "matrix_log" in trail
    
    def test_generate_report(self):
        executor = MPDCExecutor()
        
        report = executor.generate_mpdc_report()
        
        assert "MULTI-PROVIDER DETERMINISM CERTIFICATION" in report
        assert "MPDC 1.0" in report
    
    def test_provider_certification(self):
        executor = MPDCExecutor()
        
        certified, metrics = executor.execute_provider_certification(
            "openai_to_claude",
            "openai",
            "claude"
        )
        
        assert isinstance(certified, bool)
        assert "critical_count" in metrics
    
    def test_full_matrix_execution(self):
        executor = MPDCExecutor()
        
        all_certified, summary = executor.execute_full_matrix_certification()
        
        assert isinstance(all_certified, bool)
        assert "total_scenarios" in summary
        assert summary["total_scenarios"] == 16


@pytest.mark.slow
class TestMPDCExecutorIntegration:
    """Integration tests for MPDC executor."""
    
    def test_single_provider_pair_certification(self):
        executor = MPDCExecutor()
        
        certified, metrics = executor.execute_provider_certification(
            "openai_to_claude",
            "openai",
            "claude"
        )
        
        # Check that logs were populated
        assert len(executor.provider_log.entries) > 0
        assert len(executor.drift_log.entries) > 0
    
    def test_full_matrix_certification(self):
        executor = MPDCExecutor()
        
        all_certified, summary = executor.execute_full_matrix_certification()
        
        # Check summary
        assert summary["total_scenarios"] == 16
        assert summary["certified_providers"] + summary["failed_providers"] <= 16
        
        # Check that logs were populated
        assert len(executor.provider_log.entries) > 0
        assert len(executor.matrix_log.entries) > 0
    
    def test_report_generation(self):
        executor = MPDCExecutor()
        
        all_certified, summary = executor.execute_full_matrix_certification()
        
        report = executor.generate_mpdc_report()
        
        assert len(report) > 0
        assert "Provider Matrix Summary" in report
        assert "Drift Analysis" in report
    
    def test_provider_profile_integration(self):
        from cognition.provider_certification.mpdc_provider_profiles import ProviderName
        executor = MPDCExecutor()
        
        # Check that profiles are loaded
        scenario = executor.matrix.scenarios[0]
        provider_name = ProviderName(scenario.origin_provider.value)
        assert executor.profiles.get_profile(provider_name) is not None
    
    def test_provider_determinism_handling(self):
        executor = MPDCExecutor()
        
        # Get scenarios with different determinism combinations
        scenarios = executor.matrix.get_scenarios()
        
        det_to_det = [s for s in scenarios 
                     if s.origin_determinism.value == "deterministic"
                     and s.target_determinism.value == "deterministic"]
        
        det_to_non_det = [s for s in scenarios 
                         if s.origin_determinism.value == "deterministic"
                         and s.target_determinism.value == "non_deterministic"]
        
        assert len(det_to_det) > 0
        assert len(det_to_non_det) > 0
    
    def test_audit_trail_completeness(self):
        executor = MPDCExecutor()
        
        # Execute some certifications
        for i in range(5):
            provider_pair = executor.matrix.scenarios[i]
            executor.execute_provider_certification(
                f"{provider_pair.origin_provider.value}_to_{provider_pair.target_provider.value}",
                provider_pair.origin_provider.value,
                provider_pair.target_provider.value
            )
        
        trail = executor.get_audit_trail()
        
        # Check that all logs have entries
        assert len(trail["provider_log"]["entries"]) > 0
        assert len(trail["drift_log"]["entries"]) > 0
    
    def test_determinism_score_calculation(self):
        executor = MPDCExecutor()
        
        # Get first scenario
        scenario = executor.matrix.scenarios[0]
        provider_pair = f"{scenario.origin_provider.value}_to_{scenario.target_provider.value}"
        
        executor.execute_provider_certification(
            provider_pair,
            scenario.origin_provider.value,
            scenario.target_provider.value
        )
        
        score = executor.engine.calculate_provider_score(provider_pair)
        
        assert 0.0 <= score <= 1.0
    
    def test_matrix_has_provider_distribution(self):
        executor = MPDCExecutor()
        
        openai_count = len([s for s in executor.matrix.scenarios 
                           if s.origin_provider.value == "openai" 
                           or s.target_provider.value == "openai"])
        
        claude_count = len([s for s in executor.matrix.scenarios 
                           if s.origin_provider.value == "claude" 
                           or s.target_provider.value == "claude"])
        
        ollama_count = len([s for s in executor.matrix.scenarios 
                           if s.origin_provider.value == "ollama" 
                           or s.target_provider.value == "ollama"])
        
        default_count = len([s for s in executor.matrix.scenarios 
                            if s.origin_provider.value == "default" 
                            or s.target_provider.value == "default"])
        
        assert openai_count > 0
        assert claude_count > 0
        assert ollama_count > 0
        assert default_count > 0
