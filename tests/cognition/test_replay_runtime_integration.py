"""
Test suite for replay_runtime_integration.py - RDBC 1.0 runtime integration.
"""

import pytest

from cognition.replay.replay_runtime_integration import (
    ReplayLogEventType, ReplayDeterminismLogEntry, ReplayMismatchLogEntry,
    ReplayDriftLogEntry, ReplayDeterminismExecutor, RuntimeIntegrationValidator
)
from cognition.replay.replay_envelope import ProviderDeterminismType


class TestReplayLogEventType:
    """Test replay log event types."""
    
    def test_event_types(self):
        assert ReplayLogEventType.REPLAY_STARTED.value == "REPLAY_STARTED"
        assert ReplayLogEventType.REPLAY_CLASSIFIED.value == "REPLAY_CLASSIFIED"
        assert ReplayLogEventType.REPLAY_VALIDATED.value == "REPLAY_VALIDATED"
        assert ReplayLogEventType.MISMATCH_DETECTED.value == "MISMATCH_DETECTED"
        assert ReplayLogEventType.DRIFT_DETECTED.value == "DRIFT_DETECTED"
        assert ReplayLogEventType.REPLAY_SUCCESS.value == "REPLAY_SUCCESS"


class TestReplayDeterminismLogEntry:
    """Test determinism log entry."""
    
    def test_create_log_entry(self):
        entry = ReplayDeterminismLogEntry(
            memory_id="replay_det_1",
            envelope_id="env_1",
            event_type=ReplayLogEventType.REPLAY_VALIDATED,
            replay_id="replay_123",
            provider_type="deterministic",
            determinism_score=1.0,
            success=True
        )
        assert entry.envelope_id == "env_1"
        assert entry.determinism_score == 1.0
        assert entry.success is True
    
    def test_log_entry_to_dict(self):
        entry = ReplayDeterminismLogEntry(
            memory_id="replay_det_1",
            envelope_id="env_1",
            event_type=ReplayLogEventType.REPLAY_VALIDATED,
            replay_id="replay_123",
            provider_type="deterministic",
            determinism_score=0.85,
            success=False,
            error_code="RDBC_MISMATCH_001"
        )
        d = entry.to_dict()
        assert d["envelope_id"] == "env_1"
        assert d["determinism_score"] == 0.85
        assert d["success"] is False
        assert d["error_code"] == "RDBC_MISMATCH_001"


class TestReplayMismatchLogEntry:
    """Test mismatch log entry."""
    
    def test_create_mismatch_entry(self):
        entry = ReplayMismatchLogEntry(
            memory_id="replay_mismatch_1",
            envelope_id="env_1",
            replay_id="replay_123",
            mismatch_type="byte_mismatch",
            original_trace_hash="a" * 64,
            replay_trace_hash="b" * 64
        )
        assert entry.mismatch_type == "byte_mismatch"
        assert entry.original_trace_hash == "a" * 64
    
    def test_mismatch_entry_to_dict(self):
        entry = ReplayMismatchLogEntry(
            memory_id="replay_mismatch_1",
            envelope_id="env_1",
            replay_id="replay_123",
            mismatch_type="byte_mismatch",
            original_trace_hash="a" * 64,
            replay_trace_hash="b" * 64,
            error_code="RDBC_MISMATCH_001"
        )
        d = entry.to_dict()
        assert d["mismatch_type"] == "byte_mismatch"
        assert "timestamp" in d


class TestReplayDriftLogEntry:
    """Test drift log entry."""
    
    def test_create_drift_entry(self):
        entry = ReplayDriftLogEntry(
            memory_id="replay_drift_1",
            envelope_id="env_1",
            replay_id="replay_123",
            combined_variance_percent=15.5,
            error_codes=["RDBC_DRIFT_001"]
        )
        assert entry.combined_variance_percent == 15.5
        assert len(entry.error_codes) == 1
    
    def test_drift_entry_to_dict(self):
        entry = ReplayDriftLogEntry(
            memory_id="replay_drift_1",
            envelope_id="env_1",
            replay_id="replay_123",
            combined_variance_percent=22.3,
            error_codes=["RDBC_DRIFT_001", "RDBC_DRIFT_002"]
        )
        d = entry.to_dict()
        assert d["combined_variance_percent"] == 22.3
        assert len(d["error_codes"]) == 2


class TestReplayDeterminismExecutor:
    """Test replay determinism executor."""
    
    def test_executor_creation(self):
        executor = ReplayDeterminismExecutor()
        assert len(executor.replay_determinism_log) == 0
        assert len(executor.replay_mismatch_log) == 0
        assert len(executor.replay_drift_log) == 0
    
    def test_classify_provider(self):
        executor = ReplayDeterminismExecutor()
        success, deter_type, error = executor.classify_provider("openai", 0.0, 42)
        assert success is True
        assert deter_type == ProviderDeterminismType.DETERMINISTIC
    
    def test_compute_trace_hash(self):
        executor = ReplayDeterminismExecutor()
        hash1 = executor.compute_trace_hash("test content")
        hash2 = executor.compute_trace_hash("test content")
        
        assert hash1 == hash2
        assert len(hash1) == 64
    
    def test_validate_replay_complete_deterministic_match(self):
        executor = ReplayDeterminismExecutor()
        success, envelope, error = executor.validate_replay_complete(
            "test trace",
            "test trace",
            "openai",
            "env_1",
            temperature=0.0,
            seed=42
        )
        
        assert success is True
        assert error is None
        assert len(executor.replay_determinism_log) == 1
    
    def test_validate_replay_complete_mismatch(self):
        executor = ReplayDeterminismExecutor()
        success, envelope, error = executor.validate_replay_complete(
            "original trace",
            "different trace",
            "openai",
            "env_1",
            temperature=0.0,
            seed=42
        )
        
        assert success is False
        assert error is not None
        assert len(executor.replay_mismatch_log) == 1
    
    def test_detect_drift_complete_none(self):
        executor = ReplayDeterminismExecutor()
        has_drift, errors, variance = executor.detect_drift_complete(
            "env_1",
            "replay_123",
            original_latency_ms=100.0,
            replay_latency_ms=105.0
        )
        
        assert has_drift is False
        assert len(errors) == 0
    
    def test_detect_drift_complete_detected(self):
        executor = ReplayDeterminismExecutor()
        has_drift, errors, variance = executor.detect_drift_complete(
            "env_1",
            "replay_123",
            original_latency_ms=100.0,
            replay_latency_ms=120.0
        )
        
        assert has_drift is True
        assert len(errors) > 0
        assert len(executor.replay_drift_log) == 1
    
    def test_get_determinism_log(self):
        executor = ReplayDeterminismExecutor()
        executor.validate_replay_complete(
            "trace", "trace", "openai", "env_1", temperature=0.0, seed=42
        )
        
        log = executor.get_replay_determinism_log()
        assert len(log) == 1
        assert log[0]["envelope_id"] == "env_1"
    
    def test_get_mismatch_log(self):
        executor = ReplayDeterminismExecutor()
        executor.validate_replay_complete(
            "trace1", "trace2", "openai", "env_1", temperature=0.0, seed=42
        )
        
        log = executor.get_replay_mismatch_log()
        assert len(log) == 1
    
    def test_get_drift_log(self):
        executor = ReplayDeterminismExecutor()
        executor.detect_drift_complete(
            "env_1", "replay_123",
            original_latency_ms=100.0,
            replay_latency_ms=120.0
        )
        
        log = executor.get_replay_drift_log()
        assert len(log) == 1
    
    def test_get_envelope_audit_trail(self):
        executor = ReplayDeterminismExecutor()
        executor.validate_replay_complete(
            "trace", "trace", "openai", "env_1", temperature=0.0, seed=42
        )
        executor.detect_drift_complete(
            "env_1", "replay_123",
            original_latency_ms=100.0,
            replay_latency_ms=105.0
        )
        
        trail = executor.get_envelope_audit_trail("env_1")
        assert trail["envelope_id"] == "env_1"
        assert len(trail["determinism_events"]) == 1


class TestRuntimeIntegrationValidator:
    """Test runtime integration validator."""
    
    def test_validate_determinism_log_entry_valid(self):
        entry = ReplayDeterminismLogEntry(
            memory_id="replay_det_1",
            envelope_id="env_1",
            event_type=ReplayLogEventType.REPLAY_VALIDATED,
            replay_id="replay_123",
            provider_type="deterministic",
            determinism_score=0.85,
            success=True
        )
        assert RuntimeIntegrationValidator.validate_determinism_log_entry(entry) is True
    
    def test_validate_determinism_log_entry_invalid_type(self):
        assert RuntimeIntegrationValidator.validate_determinism_log_entry("not entry") is False
    
    def test_validate_determinism_log_entry_missing_fields(self):
        entry = ReplayDeterminismLogEntry(
            memory_id="",
            envelope_id="",
            event_type=ReplayLogEventType.REPLAY_VALIDATED,
            replay_id="",
            provider_type="deterministic",
            determinism_score=0.85,
            success=True
        )
        assert RuntimeIntegrationValidator.validate_determinism_log_entry(entry) is False
    
    def test_validate_determinism_log_entry_invalid_score(self):
        entry = ReplayDeterminismLogEntry(
            memory_id="replay_det_1",
            envelope_id="env_1",
            event_type=ReplayLogEventType.REPLAY_VALIDATED,
            replay_id="replay_123",
            provider_type="deterministic",
            determinism_score=1.5,  # Invalid
            success=True
        )
        assert RuntimeIntegrationValidator.validate_determinism_log_entry(entry) is False
    
    def test_validate_mismatch_log_entry_valid(self):
        entry = ReplayMismatchLogEntry(
            memory_id="replay_mismatch_1",
            envelope_id="env_1",
            replay_id="replay_123",
            mismatch_type="byte_mismatch",
            original_trace_hash="a" * 64,
            replay_trace_hash="b" * 64
        )
        assert RuntimeIntegrationValidator.validate_mismatch_log_entry(entry) is True
    
    def test_validate_mismatch_log_entry_invalid(self):
        entry = ReplayMismatchLogEntry(
            memory_id="",
            envelope_id="",
            replay_id="",
            mismatch_type="byte_mismatch",
            original_trace_hash="invalid",
            replay_trace_hash="b" * 64
        )
        assert RuntimeIntegrationValidator.validate_mismatch_log_entry(entry) is False
    
    def test_validate_drift_log_entry_valid(self):
        entry = ReplayDriftLogEntry(
            memory_id="replay_drift_1",
            envelope_id="env_1",
            replay_id="replay_123",
            combined_variance_percent=15.0,
            error_codes=["RDBC_DRIFT_001"]
        )
        assert RuntimeIntegrationValidator.validate_drift_log_entry(entry) is True
    
    def test_validate_drift_log_entry_invalid_variance(self):
        entry = ReplayDriftLogEntry(
            memory_id="replay_drift_1",
            envelope_id="env_1",
            replay_id="replay_123",
            combined_variance_percent=150.0,  # Invalid (>100)
            error_codes=[]
        )
        assert RuntimeIntegrationValidator.validate_drift_log_entry(entry) is False


@pytest.mark.slow
class TestRuntimeIntegrationComplete:
    """Complete runtime integration tests."""
    
    def test_complete_replay_workflow_deterministic(self):
        executor = ReplayDeterminismExecutor()
        
        # Step 1: Classify provider
        success, deter_type, _ = executor.classify_provider("openai", 0.0, 42)
        assert success is True
        
        # Step 2: Validate replay
        success, envelope, error = executor.validate_replay_complete(
            "trace", "trace", "openai", "env_1", 0.0, 42
        )
        assert success is True
        
        # Step 3: Detect drift
        has_drift, errors, variance = executor.detect_drift_complete(
            "env_1", envelope.replay_id,
            original_latency_ms=100.0,
            replay_latency_ms=102.0
        )
        assert has_drift is False
        
        # Check audit trail
        trail = executor.get_envelope_audit_trail("env_1")
        assert len(trail["determinism_events"]) > 0
    
    def test_complete_replay_workflow_non_deterministic(self):
        executor = ReplayDeterminismExecutor()
        
        # Claude is non-deterministic
        success, envelope, error = executor.validate_replay_complete(
            "trace1", "trace2", "claude", "env_2", 0.7
        )
        assert success is True  # Non-deterministic allows different hashes
    
    def test_multiple_envelopes_isolation(self):
        executor = ReplayDeterminismExecutor()
        
        # Process two envelopes
        executor.validate_replay_complete("t1", "t1", "openai", "env_1", 0.0, 42)
        executor.validate_replay_complete("t2", "t3", "openai", "env_2", 0.0, 42)
        
        # Ensure logs are properly separated
        trail1 = executor.get_envelope_audit_trail("env_1")
        trail2 = executor.get_envelope_audit_trail("env_2")
        
        assert trail1["envelope_id"] == "env_1"
        assert trail2["envelope_id"] == "env_2"
        assert len(trail1["determinism_events"]) == 1
        assert len(trail2["determinism_events"]) == 1
