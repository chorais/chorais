"""Test suite for MES runtime integration."""

import pytest
from cognition.runtime_orchestration.mes_runtime_integration import (
    MESStageLogEntry, MESScheduleLogEntry, MESFailureLogEntry,
    MESStageLog, MESScheduleLog, MESFailureLog, MESRuntime
)
from cognition.runtime_orchestration.rol_execution_context import ExecutionContext


class TestMESStageLogEntry:
    """Test MES stage log entry."""
    
    def test_entry_creation(self):
        entry = MESStageLogEntry(
            execution_id="exec1",
            stage_name="entry",
            stage_order=0,
            subsystem_count=14,
            success=True,
            execution_time_ms=1000
        )
        assert entry.stage_name == "entry"
        assert entry.success is True
    
    def test_entry_to_dict(self):
        entry = MESStageLogEntry(
            execution_id="exec1",
            stage_name="entry",
            stage_order=0,
            subsystem_count=14,
            success=True,
            execution_time_ms=1000
        )
        d = entry.to_dict()
        assert d["stage_name"] == "entry"
        assert d["success"] is True


class TestMESScheduleLogEntry:
    """Test MES schedule log entry."""
    
    def test_entry_creation(self):
        entry = MESScheduleLogEntry(
            schedule_id="sched1",
            stage_count=5,
            node_count=70,
            deterministic=True,
            replay_stable=True,
            execution_id="exec1",
            success=True
        )
        assert entry.stage_count == 5
        assert entry.node_count == 70
        assert entry.schedule_id == "sched1"
        assert entry.deterministic is True
        assert entry.success is True
    
    def test_entry_to_dict(self):
        entry = MESScheduleLogEntry(
            schedule_id="sched1",
            stage_count=5,
            node_count=70,
            deterministic=True,
            replay_stable=True,
            execution_id="exec1",
            success=True
        )
        d = entry.to_dict()
        assert d["stage_count"] == 5
        assert d["node_count"] == 70
        assert d["schedule_id"] == "sched1"
        assert d["deterministic"] is True
        assert isinstance(d, dict)


class TestMESFailureLogEntry:
    """Test MES failure log entry."""
    
    def test_entry_creation(self):
        entry = MESFailureLogEntry(
            failure_id="fail1",
            failure_type="critical_invariant",
            severity="critical",
            error_code="INV_001",
            error_message="Test failure",
            blocks_execution=True,
            execution_id="exec1",
            stage_name="entry"
        )
        assert entry.failure_type == "critical_invariant"
        assert entry.blocks_execution is True
    
    def test_entry_to_dict(self):
        entry = MESFailureLogEntry(
            failure_id="fail1",
            failure_type="critical_invariant",
            severity="critical",
            error_code="INV_001",
            error_message="Test failure",
            blocks_execution=True,
            execution_id="exec1",
            stage_name="entry"
        )
        d = entry.to_dict()
        assert d["failure_type"] == "critical_invariant"
        assert d["failure_id"] == "fail1"
        assert d["error_code"] == "INV_001"
        assert d["blocks_execution"] is True


class TestMESStageLog:
    """Test MES stage log."""
    
    def test_log_creation(self):
        log = MESStageLog()
        assert len(log.entries) == 0
        assert hasattr(log, 'entries')
        assert isinstance(log.entries, list)
    
    def test_log_add_entry(self):
        log = MESStageLog()
        entry = MESStageLogEntry(
            execution_id="exec1",
            stage_name="entry",
            stage_order=0,
            subsystem_count=14,
            success=True,
            execution_time_ms=1000
        )
        log.add_entry(entry)
        assert len(log.entries) == 1
        assert log.entries[0].stage_name == "entry"
        assert isinstance(log.entries[0], MESStageLogEntry)
    
    def test_log_to_dict(self):
        log = MESStageLog()
        entry = MESStageLogEntry(
            execution_id="exec1",
            stage_name="entry",
            stage_order=0,
            subsystem_count=14,
            success=True,
            execution_time_ms=1000
        )
        log.add_entry(entry)
        d = log.to_dict()
        assert d["entry_count"] == 1
        assert isinstance(d, dict)
        assert "entries" in d


class TestMESScheduleLog:
    """Test MES schedule log."""
    
    def test_log_creation(self):
        log = MESScheduleLog()
        assert len(log.entries) == 0
        assert hasattr(log, 'entries')
        assert isinstance(log.entries, list)
    
    def test_log_add_entry(self):
        log = MESScheduleLog()
        entry = MESScheduleLogEntry(
            schedule_id="sched1",
            stage_count=5,
            node_count=70,
            deterministic=True,
            replay_stable=True,
            execution_id="exec1",
            success=True
        )
        log.add_entry(entry)
        assert len(log.entries) == 1


class TestMESFailureLog:
    """Test MES failure log."""
    
    def test_log_creation(self):
        log = MESFailureLog()
        assert len(log.entries) == 0
    
    def test_log_add_entry(self):
        log = MESFailureLog()
        entry = MESFailureLogEntry(
            failure_id="fail1",
            failure_type="critical_invariant",
            severity="critical",
            error_code="INV_001",
            error_message="Test failure",
            blocks_execution=True,
            execution_id="exec1",
            stage_name="entry"
        )
        log.add_entry(entry)
        assert len(log.entries) == 1


class TestMESRuntime:
    """Test MES runtime."""
    
    def test_runtime_creation(self):
        runtime = MESRuntime()
        assert runtime.execution_id is not None
        assert runtime.scheduler is None
    
    def test_execute_pipeline_entry_verification(self):
        runtime = MESRuntime()
        config = {}
        success = runtime.execute_pipeline_entry_verification(config)
        assert success is True
        assert runtime.scheduler is not None
    
    def test_execute_pipeline(self):
        runtime = MESRuntime()
        config = {}
        runtime.execute_pipeline_entry_verification(config)
        success = runtime.execute_pipeline(config)
        assert success is True
        assert len(runtime.stage_log.entries) == 5
    
    def test_classify_failures(self):
        runtime = MESRuntime()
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
        assert runtime.failure_handler is not None
    
    def test_execute_pipeline_exit_verification(self):
        runtime = MESRuntime()
        config = {}
        runtime.execute_pipeline_entry_verification(config)
        runtime.execute_pipeline(config)
        success = runtime.execute_pipeline_exit_verification(config)
        assert success is True
    
    def test_get_audit_trail(self):
        runtime = MESRuntime()
        config = {}
        runtime.execute_pipeline_entry_verification(config)
        runtime.execute_pipeline(config)
        
        trail = runtime.get_audit_trail()
        assert "execution_id" in trail
        assert "stage_log" in trail
        assert "schedule_log" in trail
        assert "failure_log" in trail
    
    def test_generate_mes_report(self):
        runtime = MESRuntime()
        config = {}
        runtime.execute_pipeline_entry_verification(config)
        runtime.execute_pipeline(config)
        
        report = runtime.generate_mes_report()
        assert runtime.execution_id in report
        assert "Stages" in report
    
    def test_full_pipeline_flow(self):
        runtime = MESRuntime()
        config = {
            "invariants_verified": True,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        
        # Entry verification
        assert runtime.execute_pipeline_entry_verification(config) is True
        
        # Main pipeline
        assert runtime.execute_pipeline(config) is True
        
        # Classify failures
        assert runtime.classify_failures(config, 0.95) is True
        
        # Exit verification
        assert runtime.execute_pipeline_exit_verification(config) is True
        
        # Check logs
        assert len(runtime.stage_log.entries) == 5
        assert len(runtime.schedule_log.entries) >= 1
    
    def test_pipeline_with_failure_gate_blocking(self):
        runtime = MESRuntime()
        config = {
            "invariants_verified": False,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        
        runtime.execute_pipeline_entry_verification(config)
        runtime.execute_pipeline(config)
        success = runtime.classify_failures(config, 0.95)
        
        assert success is False  # Should block on invariant failure
        assert len(runtime.failure_log.entries) >= 1
    
    def test_pipeline_logs_all_stages(self):
        runtime = MESRuntime()
        config = {}
        runtime.execute_pipeline_entry_verification(config)
        runtime.execute_pipeline(config)
        
        stage_names = {entry.stage_name for entry in runtime.stage_log.entries}
        expected = {"entry", "pre_verification", "execution", "post_verification", "exit"}
        assert stage_names == expected
    
    def test_runtime_scheduler_initialized_after_entry(self):
        runtime = MESRuntime()
        config = {}
        assert runtime.scheduler is None
        
        runtime.execute_pipeline_entry_verification(config)
        assert runtime.scheduler is not None
    
    def test_runtime_failure_handler_initialized_after_classify(self):
        runtime = MESRuntime()
        config = {
            "invariants_verified": True,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        assert runtime.failure_handler is None
        
        runtime.classify_failures(config)
        assert runtime.failure_handler is not None
    
    def test_runtime_stage_log_entry_count(self):
        runtime = MESRuntime()
        config = {}
        runtime.execute_pipeline_entry_verification(config)
        runtime.execute_pipeline(config)
        
        assert len(runtime.stage_log.entries) == 5
    
    def test_runtime_audit_trail_structure(self):
        runtime = MESRuntime()
        config = {}
        runtime.execute_pipeline_entry_verification(config)
        runtime.execute_pipeline(config)
        
        trail = runtime.get_audit_trail()
        assert "execution_id" in trail
        assert "stage_log" in trail
        assert "schedule_log" in trail
        assert "failure_log" in trail
        assert "timestamp" in trail
    
    def test_runtime_report_generation(self):
        runtime = MESRuntime()
        config = {}
        runtime.execute_pipeline_entry_verification(config)
        runtime.execute_pipeline(config)
        
        report = runtime.generate_mes_report()
        assert len(report) > 0
        assert "Execution ID" in report or runtime.execution_id in report
    
    def test_runtime_with_all_failure_gates(self):
        runtime = MESRuntime()
        config = {
            "invariants_verified": True,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        
        runtime.execute_pipeline_entry_verification(config)
        runtime.execute_pipeline(config)
        success = runtime.classify_failures(config, 0.95)
        
        assert success is True
        assert runtime.failure_handler is not None
    
    def test_runtime_pipeline_complete_flow_success(self):
        runtime = MESRuntime()
        config = {
            "invariants_verified": True,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        
        entry_ok = runtime.execute_pipeline_entry_verification(config)
        pipeline_ok = runtime.execute_pipeline(config)
        failures_ok = runtime.classify_failures(config, 0.95)
        exit_ok = runtime.execute_pipeline_exit_verification(config)
        
        assert entry_ok is True
        assert pipeline_ok is True
        assert failures_ok is True
        assert exit_ok is True
    
    def test_runtime_each_log_type_populated(self):
        runtime = MESRuntime()
        config = {
            "invariants_verified": True,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        
        runtime.execute_pipeline_entry_verification(config)
        runtime.execute_pipeline(config)
        runtime.classify_failures(config, 0.95)
        
        assert len(runtime.stage_log.entries) > 0
        assert len(runtime.schedule_log.entries) >= 1
        # Failure log may be empty if no failures
        assert isinstance(runtime.failure_log, MESFailureLog)
