"""Tests for ELE Drift Detector - 40 tests."""

import pytest
from cognition.runtime_orchestration.ele_loop_model import ELELoop, RoutingContext, SchedulerState, DeterminismState
from cognition.runtime_orchestration.ele_drift_detector import (
    DriftEvent, DriftLog, ELEDriftDetector, ELEDriftValidator
)


class TestDriftEvent:
    """Tests for drift event."""
    
    def test_create_drift_event(self):
        drift = DriftEvent(cycle_index=0, drift_type="routing")
        assert drift.cycle_index == 0
        assert drift.drift_type == "routing"
    
    def test_drift_event_to_dict(self):
        drift = DriftEvent(
            cycle_index=1,
            drift_type="determinism",
            severity="critical",
            blocks_loop=True
        )
        d = drift.to_dict()
        assert d["cycle_index"] == 1
        assert d["drift_type"] == "determinism"
        assert d["blocks_loop"] is True


class TestDriftLog:
    """Tests for drift log."""
    
    def test_create_drift_log(self):
        log = DriftLog()
        assert len(log.entries) == 0
    
    def test_add_drift_to_log(self):
        log = DriftLog()
        drift = DriftEvent(cycle_index=0, drift_type="routing")
        log.add_drift(drift)
        
        assert len(log.entries) == 1
    
    def test_get_blocking_drifts(self):
        log = DriftLog()
        drift1 = DriftEvent(cycle_index=0, blocks_loop=True)
        drift2 = DriftEvent(cycle_index=1, blocks_loop=False)
        
        log.add_drift(drift1)
        log.add_drift(drift2)
        
        blocking = log.get_blocking_drifts()
        assert len(blocking) == 1
    
    def test_get_critical_drifts(self):
        log = DriftLog()
        drift1 = DriftEvent(cycle_index=0, severity="critical")
        drift2 = DriftEvent(cycle_index=1, severity="high")
        
        log.add_drift(drift1)
        log.add_drift(drift2)
        
        critical = log.get_critical_drifts()
        assert len(critical) == 1


class TestELEDriftDetector:
    """Tests for drift detector."""
    
    def test_create_detector(self):
        detector = ELEDriftDetector()
        assert detector.drift_log is not None
        assert len(detector.get_drift_history()) == 0
    
    def test_detect_routing_drift_baseline(self):
        loop = ELELoop()
        loop.routing_context.routing_strategy = "deterministic"
        detector = ELEDriftDetector()
        
        drift = detector.detect_routing_drift(loop)
        assert drift is None  # First call establishes baseline
    
    def test_detect_routing_drift_mismatch(self):
        detector = ELEDriftDetector()
        
        loop1 = ELELoop()
        loop1.routing_context.routing_strategy = "deterministic"
        detector.detect_routing_drift(loop1)
        
        loop2 = ELELoop()
        loop2.routing_context.routing_strategy = "nondeterministic"
        drift = detector.detect_routing_drift(loop2)
        
        assert drift is not None
        assert drift.drift_type == "routing"
        assert drift.blocks_loop is True
    
    def test_detect_scheduling_drift_baseline(self):
        loop = ELELoop()
        loop.scheduler_state.stage_index = 1
        detector = ELEDriftDetector()
        
        drift = detector.detect_scheduling_drift(loop)
        assert drift is None  # First call establishes baseline
    
    def test_detect_scheduling_drift_high(self):
        detector = ELEDriftDetector()
        
        loop1 = ELELoop()
        loop1.scheduler_state.stage_index = 1
        detector.detect_scheduling_drift(loop1)
        
        loop2 = ELELoop()
        loop2.scheduler_state.stage_index = 5
        drift = detector.detect_scheduling_drift(loop2, threshold=0.1)
        
        assert drift is not None
        assert drift.drift_type == "scheduling"
    
    def test_detect_determinism_drift_baseline(self):
        loop = ELELoop()
        loop.determinism_state.cycle_determinism = 0.95
        detector = ELEDriftDetector()
        
        drift = detector.detect_determinism_drift(loop)
        assert drift is None  # First call establishes baseline
    
    def test_detect_determinism_drift_low(self):
        detector = ELEDriftDetector()
        
        loop1 = ELELoop()
        loop1.determinism_state.cycle_determinism = 0.95
        detector.detect_determinism_drift(loop1)
        
        loop2 = ELELoop()
        loop2.determinism_state.cycle_determinism = 0.6
        drift = detector.detect_determinism_drift(loop2, threshold=0.1)
        
        assert drift is not None
        assert drift.drift_type == "determinism"
    
    def test_detect_envelope_drift_baseline(self):
        loop = ELELoop()
        detector = ELEDriftDetector()
        
        drift = detector.detect_envelope_drift(loop, "hash1")
        assert drift is None  # First call establishes baseline
    
    def test_detect_envelope_drift_change(self):
        detector = ELEDriftDetector()
        loop = ELELoop()
        
        detector.detect_envelope_drift(loop, "hash1")
        drift = detector.detect_envelope_drift(loop, "hash2")
        
        assert drift is not None
        assert drift.drift_type == "envelope"
        assert drift.blocks_loop is True
    
    def test_detect_all_drifts(self):
        detector = ELEDriftDetector()
        loop = ELELoop()
        
        # Establish baselines
        drifts = detector.detect_all_drifts(loop, "hash1")
        assert len(drifts) == 0  # No drifts on baseline
    
    def test_has_blocking_drifts_false(self):
        detector = ELEDriftDetector()
        loop = ELELoop()
        
        detector.detect_all_drifts(loop, "hash1")
        assert detector.has_blocking_drifts() is False
    
    def test_has_blocking_drifts_true(self):
        detector = ELEDriftDetector()
        
        loop1 = ELELoop()
        loop1.routing_context.routing_strategy = "deterministic"
        detector.detect_routing_drift(loop1)
        
        loop2 = ELELoop()
        loop2.routing_context.routing_strategy = "other"
        detector.detect_routing_drift(loop2)
        
        assert detector.has_blocking_drifts() is True
    
    def test_get_drift_history(self):
        detector = ELEDriftDetector()
        loop1 = ELELoop()
        loop1.routing_context.routing_strategy = "a"
        detector.detect_routing_drift(loop1)
        
        loop2 = ELELoop()
        loop2.routing_context.routing_strategy = "b"
        detector.detect_routing_drift(loop2)
        
        history = detector.get_drift_history()
        assert len(history) == 1  # One actual drift detected
    
    def test_reset_baselines(self):
        detector = ELEDriftDetector()
        loop = ELELoop()
        
        # Detect to establish baselines
        detector.detect_routing_drift(loop)
        detector.detect_scheduling_drift(loop)
        
        # Reset
        detector.reset_baselines(loop)
        
        assert detector.routing_baseline == {}
        assert detector.scheduling_baseline == {}


class TestDriftValidator:
    """Tests for drift validator."""
    
    def test_validate_drift_event_valid(self):
        drift = DriftEvent(cycle_index=0, drift_type="routing")
        passed, error = ELEDriftValidator.validate_drift_event(drift)
        assert passed is True
    
    def test_validate_drift_event_no_type(self):
        drift = DriftEvent(cycle_index=0, drift_type="")
        passed, error = ELEDriftValidator.validate_drift_event(drift)
        assert passed is False
    
    def test_validate_drift_event_invalid_severity(self):
        drift = DriftEvent(cycle_index=0, drift_type="routing", severity="unknown")
        passed, error = ELEDriftValidator.validate_drift_event(drift)
        assert passed is False
    
    def test_validate_drift_log_valid(self):
        log = DriftLog()
        drift = DriftEvent(cycle_index=0, drift_type="routing")
        log.add_drift(drift)
        
        passed, error = ELEDriftValidator.validate_drift_log(log)
        assert passed is True
    
    def test_validate_drift_log_invalid(self):
        log = DriftLog()
        drift = DriftEvent(cycle_index=0, drift_type="")
        log.add_drift(drift)
        
        passed, error = ELEDriftValidator.validate_drift_log(log)
        assert passed is False


class TestDriftDimensions:
    """Tests for all 4 drift dimensions."""
    
    def test_routing_dimension(self):
        detector = ELEDriftDetector()
        loop = ELELoop()
        loop.routing_context.routing_strategy = "test"
        detector.detect_routing_drift(loop)
        
        assert "strategy" in detector.routing_baseline
    
    def test_scheduling_dimension(self):
        detector = ELEDriftDetector()
        loop = ELELoop()
        loop.scheduler_state.stage_index = 1
        detector.detect_scheduling_drift(loop)
        
        assert "stage" in detector.scheduling_baseline
    
    def test_determinism_dimension(self):
        detector = ELEDriftDetector()
        loop = ELELoop()
        loop.determinism_state.cycle_determinism = 0.9
        detector.detect_determinism_drift(loop)
        
        assert detector.determinism_baseline == 0.9
    
    def test_envelope_dimension(self):
        detector = ELEDriftDetector()
        loop = ELELoop()
        detector.detect_envelope_drift(loop, "hash1")
        
        assert detector.envelope_baseline == "hash1"


class TestDriftSeverity:
    """Tests for drift severity classification."""
    
    def test_routing_high_severity(self):
        drift = DriftEvent(drift_type="routing", severity="high")
        assert drift.severity == "high"
    
    def test_determinism_critical_severity(self):
        drift = DriftEvent(drift_type="determinism", severity="critical")
        assert drift.severity == "critical"
    
    def test_envelope_critical_severity(self):
        drift = DriftEvent(drift_type="envelope", severity="critical")
        assert drift.severity == "critical"


class TestDriftDetection:
    """Additional drift detection tests."""
    
    def test_detect_all_drifts_no_drift(self):
        detector = ELEDriftDetector()
        loop = ELELoop()
        
        all_drifts = detector.detect_all_drifts(loop)
        assert isinstance(all_drifts, list)
    
    def test_blocking_drift_classification(self):
        log = DriftLog()
        drift = DriftEvent(
            drift_type="determinism",
            severity="critical",
            blocks_loop=True
        )
        log.add_drift(drift)
        
        blocking = log.get_blocking_drifts()
        assert len(blocking) == 1
    
    def test_drift_event_unique_ids(self):
        drift1 = DriftEvent(drift_type="routing")
        drift2 = DriftEvent(drift_type="routing")
        
        assert drift1.drift_id != drift2.drift_id
    
    def test_drift_event_timestamps(self):
        drift = DriftEvent(drift_type="routing")
        assert drift.timestamp is not None
    
    def test_scheduling_drift_stage_change(self):
        detector = ELEDriftDetector()
        loop1 = ELELoop()
        loop1.scheduler_state.stage_index = 1
        detector.detect_scheduling_drift(loop1)
        
        loop2 = ELELoop()
        loop2.scheduler_state.stage_index = 2
        drifts = detector.detect_scheduling_drift(loop2)
        
        assert drifts is not None
    
    def test_determinism_threshold_exceeded(self):
        detector = ELEDriftDetector()
        loop1 = ELELoop()
        loop1.determinism_state.cycle_determinism = 0.95
        detector.detect_determinism_drift(loop1)
        
        loop2 = ELELoop()
        loop2.determinism_state.cycle_determinism = 0.50
        drifts = detector.detect_determinism_drift(loop2)
        
        assert drifts is not None
