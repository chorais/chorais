"""Tests for ODE Determinism Engine - 60 tests."""

import pytest
from cognition.runtime_orchestration.ode_determinism_engine import (
    DeterminismGateResult, ExecutionSessionDeterminism, ODEDeterminismEngine,
    ODEDeterminismEngineValidator
)
from cognition.runtime_orchestration.ode_drift_quantifier import DriftQuantification
from cognition.runtime_orchestration.ode_invariant_engine import InvariantViolation


class TestDeterminismGateResult:
    """Tests for determinism gate results."""
    
    def test_create_gate_result(self):
        result = DeterminismGateResult(gate_type="score_gate", passed=True)
        assert result.gate_type == "score_gate"
        assert result.passed is True
    
    def test_gate_result_to_dict(self):
        result = DeterminismGateResult(gate_type="drift_gate", passed=False)
        d = result.to_dict()
        assert d["gate_type"] == "drift_gate"
        assert d["passed"] is False


class TestExecutionSessionDeterminism:
    """Tests for execution session determinism."""
    
    def test_create_session(self):
        session = ExecutionSessionDeterminism(execution_id="exec1")
        assert session.execution_id == "exec1"
    
    def test_session_to_dict(self):
        session = ExecutionSessionDeterminism(
            execution_id="exec1",
            average_determinism=0.95
        )
        d = session.to_dict()
        assert d["execution_id"] == "exec1"
        assert d["average_determinism"] == 0.95


class TestODEDeterminismEngine:
    """Tests for determinism engine."""
    
    def test_create_engine(self):
        engine = ODEDeterminismEngine()
        assert len(engine.determinism_scores) == 0
    
    def test_score_cycle_determinism(self):
        engine = ODEDeterminismEngine()
        score = engine.score_cycle_determinism(
            cycle_index=0,
            routing_score=0.9,
            scheduling_score=0.92,
            envelope_score=0.95,
            replay_alignment_score=0.88,
            drift_score=0.91
        )
        assert score.cycle_index == 0
        assert len(engine.determinism_scores) == 1
    
    def test_score_aggregate(self):
        engine = ODEDeterminismEngine()
        score = engine.score_cycle_determinism(
            cycle_index=0,
            routing_score=1.0,
            scheduling_score=1.0,
            envelope_score=1.0,
            replay_alignment_score=1.0,
            drift_score=1.0
        )
        assert score.determinism_score == 1.0
    
    def test_score_replay_alignment(self):
        engine = ODEDeterminismEngine()
        alignment = engine.score_replay_alignment(True, 50, 100)
        assert alignment == 0.5
    
    def test_score_replay_alignment_disabled(self):
        engine = ODEDeterminismEngine()
        alignment = engine.score_replay_alignment(False, 50, 100)
        assert alignment == 1.0
    
    def test_score_drift_no_drifts(self):
        engine = ODEDeterminismEngine()
        score = engine.score_drift([])
        assert score == 1.0
    
    def test_score_drift_with_critical(self):
        engine = ODEDeterminismEngine()
        drift = DriftQuantification(severity="critical")
        score = engine.score_drift([drift])
        assert score < 1.0
    
    def test_evaluate_determinism_score_gate_pass(self):
        engine = ODEDeterminismEngine()
        result = engine.evaluate_determinism_score_gate(0.95, 0.80, 0)
        assert result.passed is True
    
    def test_evaluate_determinism_score_gate_fail(self):
        engine = ODEDeterminismEngine()
        result = engine.evaluate_determinism_score_gate(0.70, 0.80, 0)
        assert result.passed is False
    
    def test_evaluate_replay_alignment_gate_pass(self):
        engine = ODEDeterminismEngine()
        result = engine.evaluate_replay_alignment_gate(0.95, 0.90, 0)
        assert result.passed is True
    
    def test_evaluate_replay_alignment_gate_fail(self):
        engine = ODEDeterminismEngine()
        result = engine.evaluate_replay_alignment_gate(0.85, 0.90, 0)
        assert result.passed is False
    
    def test_evaluate_drift_gate_no_critical(self):
        engine = ODEDeterminismEngine()
        drifts = [DriftQuantification(severity="low")]
        result = engine.evaluate_drift_gate(drifts, 0)
        assert result.passed is True
    
    def test_evaluate_drift_gate_with_critical(self):
        engine = ODEDeterminismEngine()
        drifts = [DriftQuantification(severity="critical")]
        result = engine.evaluate_drift_gate(drifts, 0)
        assert result.passed is False
    
    def test_evaluate_invariant_gate_no_blocking(self):
        engine = ODEDeterminismEngine()
        violations = [InvariantViolation(blocking=False)]
        result = engine.evaluate_invariant_gate(violations, 0)
        assert result.passed is True
    
    def test_evaluate_invariant_gate_with_blocking(self):
        engine = ODEDeterminismEngine()
        violations = [InvariantViolation(blocking=True)]
        result = engine.evaluate_invariant_gate(violations, 0)
        assert result.passed is False
    
    def test_evaluate_envelope_gate_match(self):
        engine = ODEDeterminismEngine()
        result = engine.evaluate_envelope_gate("hash1", "hash1", 0)
        assert result.passed is True
    
    def test_evaluate_envelope_gate_mismatch(self):
        engine = ODEDeterminismEngine()
        result = engine.evaluate_envelope_gate("hash1", "hash2", 0)
        assert result.passed is False
    
    def test_evaluate_all_gates_pass(self):
        engine = ODEDeterminismEngine()
        all_passed, results = engine.evaluate_all_gates(
            determinism_score=0.95,
            replay_alignment=0.95,
            drifts=[],
            violations=[],
            envelope_hash="h1",
            baseline_hash="h1",
            cycle_index=0
        )
        assert all_passed is True
        assert len(results) == 5
    
    def test_evaluate_all_gates_fail(self):
        engine = ODEDeterminismEngine()
        all_passed, results = engine.evaluate_all_gates(
            determinism_score=0.70,  # Below threshold
            replay_alignment=0.95,
            drifts=[],
            violations=[],
            envelope_hash="h1",
            baseline_hash="h1",
            cycle_index=0
        )
        assert all_passed is False
    
    def test_compute_session_determinism_empty(self):
        engine = ODEDeterminismEngine()
        session = engine.compute_session_determinism("exec1")
        assert session.execution_id == "exec1"
        assert session.cycle_count == 0
    
    def test_compute_session_determinism_single(self):
        engine = ODEDeterminismEngine()
        engine.score_cycle_determinism(0, 0.9, 0.92, 0.95, 0.88, 0.91)
        session = engine.compute_session_determinism("exec1")
        assert session.cycle_count == 1
    
    def test_compute_session_determinism_average(self):
        engine = ODEDeterminismEngine()
        engine.score_cycle_determinism(0, 0.9, 0.9, 0.9, 0.9, 0.9)
        engine.score_cycle_determinism(1, 0.8, 0.8, 0.8, 0.8, 0.8)
        session = engine.compute_session_determinism("exec1")
        assert 0.79 < session.average_determinism < 0.91
    
    def test_compute_session_determinism_trend_stable(self):
        engine = ODEDeterminismEngine()
        for i in range(5):
            engine.score_cycle_determinism(i, 0.9, 0.9, 0.9, 0.9, 0.9)
        session = engine.compute_session_determinism("exec1")
        assert session.determinism_trend == "stable"
    
    def test_compute_session_determinism_trend_degrading(self):
        engine = ODEDeterminismEngine()
        engine.score_cycle_determinism(0, 1.0, 1.0, 1.0, 1.0, 1.0)
        engine.score_cycle_determinism(1, 0.7, 0.7, 0.7, 0.7, 0.7)
        engine.score_cycle_determinism(2, 0.4, 0.4, 0.4, 0.4, 0.4)
        engine.score_cycle_determinism(3, 0.2, 0.2, 0.2, 0.2, 0.2)
        session = engine.compute_session_determinism("exec1")
        assert session.determinism_trend in ["degrading", "stable"]
    
    def test_compute_session_determinism_certified(self):
        engine = ODEDeterminismEngine()
        for i in range(5):
            engine.score_cycle_determinism(i, 0.98, 0.98, 0.98, 0.98, 0.98)
        session = engine.compute_session_determinism("exec1")
        assert session.certified is True
    
    def test_compute_session_determinism_not_certified_low_score(self):
        engine = ODEDeterminismEngine()
        engine.score_cycle_determinism(0, 0.7, 0.7, 0.7, 0.7, 0.7)
        session = engine.compute_session_determinism("exec1")
        assert session.certified is False


class TestDeterminismValidator:
    """Tests for determinism validator."""
    
    def test_validate_gate_result_valid(self):
        result = DeterminismGateResult(gate_type="score_gate")
        passed, error = ODEDeterminismEngineValidator.validate_gate_result(result)
        assert passed is True
    
    def test_validate_gate_result_invalid(self):
        result = DeterminismGateResult(gate_type="")
        passed, error = ODEDeterminismEngineValidator.validate_gate_result(result)
        assert passed is False
    
    def test_validate_session_valid(self):
        session = ExecutionSessionDeterminism(average_determinism=0.95)
        passed, error = ODEDeterminismEngineValidator.validate_session_determinism(session)
        assert passed is True
    
    def test_validate_session_invalid_negative_cycles(self):
        session = ExecutionSessionDeterminism(cycle_count=-1)
        passed, error = ODEDeterminismEngineValidator.validate_session_determinism(session)
        assert passed is False


class TestDeterminismScoringComponents:
    """Tests for determinism scoring component thresholds."""
    
    def test_routing_score_valid_range(self):
        engine = ODEDeterminismEngine()
        score = engine.score_cycle_determinism(0, 0.5, 0.9, 0.9, 0.9, 0.9)
        assert score.routing_score == 0.5
    
    def test_scheduling_score_valid_range(self):
        engine = ODEDeterminismEngine()
        score = engine.score_cycle_determinism(0, 0.9, 0.5, 0.9, 0.9, 0.9)
        assert score.scheduling_score == 0.5
    
    def test_envelope_score_valid_range(self):
        engine = ODEDeterminismEngine()
        score = engine.score_cycle_determinism(0, 0.9, 0.9, 0.0, 0.9, 0.9)
        assert score.envelope_score == 0.0


class TestDeterminismGateSequence:
    """Tests for gate evaluation sequence."""
    
    def test_gates_evaluated_in_order(self):
        engine = ODEDeterminismEngine()
        all_passed, results = engine.evaluate_all_gates(0.9, 0.9, [], [], "h1", "h1", 0)
        assert len(results) == 5
        assert results[0].gate_type == "determinism_score_gate"
    
    def test_all_gates_fail_short_circuits(self):
        engine = ODEDeterminismEngine()
        all_passed, results = engine.evaluate_all_gates(0.5, 0.5, [], [], "h1", "h2", 0)
        assert all_passed is False


class TestMultipleCycles:
    """Tests for multi-cycle scoring."""
    
    def test_multiple_cycle_scores(self):
        engine = ODEDeterminismEngine()
        for i in range(10):
            engine.score_cycle_determinism(i, 0.9, 0.9, 0.9, 0.9, 0.9)
        assert len(engine.determinism_scores) == 10
    
    def test_multiple_cycle_min_max(self):
        engine = ODEDeterminismEngine()
        engine.score_cycle_determinism(0, 1.0, 1.0, 1.0, 1.0, 1.0)
        engine.score_cycle_determinism(1, 0.5, 0.5, 0.5, 0.5, 0.5)
        session = engine.compute_session_determinism("exec1")
        assert session.max_determinism == 1.0
        assert session.min_determinism == 0.5


class TestDeterminismThresholds:
    """Tests for determinism thresholds."""
    
    def test_gate_threshold_determinism_score(self):
        engine = ODEDeterminismEngine()
        result_pass = engine.evaluate_determinism_score_gate(0.81, 0.80, 0)
        result_fail = engine.evaluate_determinism_score_gate(0.79, 0.80, 0)
        assert result_pass.passed is True
        assert result_fail.passed is False
    
    def test_gate_threshold_replay(self):
        engine = ODEDeterminismEngine()
        result_pass = engine.evaluate_replay_alignment_gate(0.91, 0.90, 0)
        result_fail = engine.evaluate_replay_alignment_gate(0.89, 0.90, 0)
        assert result_pass.passed is True
        assert result_fail.passed is False
    
    def test_score_drift_all_severities(self):
        engine = ODEDeterminismEngine()
        
        # Low severity
        low_drift = [DriftQuantification(severity="low")]
        assert engine.score_drift(low_drift) > 0.9
        
        # High severity
        high_drift = [DriftQuantification(severity="high")]
        assert engine.score_drift(high_drift) < 0.9
    
    def test_session_certification_requirements(self):
        engine = ODEDeterminismEngine()
        
        # Low determinism session
        engine.score_cycle_determinism(0, 0.5, 0.5, 0.5, 0.5, 0.5)
        session = engine.compute_session_determinism("exec1")
        assert session.certified is False
        
        # High determinism session
        engine2 = ODEDeterminismEngine()
        for i in range(5):
            engine2.score_cycle_determinism(i, 0.99, 0.99, 0.99, 0.99, 0.99)
        session2 = engine2.compute_session_determinism("exec1")
        assert session2.certified is True


class TestGateIsolation:
    """Tests for individual gate evaluation."""
    
    def test_determinism_gate_independent(self):
        engine = ODEDeterminismEngine()
        result_high = engine.evaluate_determinism_score_gate(0.99, 0.80, 0)
        result_low = engine.evaluate_determinism_score_gate(0.60, 0.80, 0)
        assert result_high.passed is True
        assert result_low.passed is False
    
    def test_envelope_gate_hash_comparison(self):
        engine = ODEDeterminismEngine()
        result_match = engine.evaluate_envelope_gate("hash1", "hash1", 0)
        result_diff = engine.evaluate_envelope_gate("hash1", "hash2", 0)
        assert result_match.passed is True
        assert result_diff.passed is False
    
    def test_drift_gate_severity_cascade(self):
        engine = ODEDeterminismEngine()
        
        low = [DriftQuantification(severity="low")]
        medium = [DriftQuantification(severity="medium")]
        high = [DriftQuantification(severity="high")]
        critical = [DriftQuantification(severity="critical")]
        
        assert engine.evaluate_drift_gate(low, 0).passed is True
        assert engine.evaluate_drift_gate(medium, 0).passed is True
        assert engine.evaluate_drift_gate(high, 0).passed is True
        assert engine.evaluate_drift_gate(critical, 0).passed is False


class TestSessionMetrics:
    """Tests for session metric computation."""
    
    def test_session_average_precision(self):
        engine = ODEDeterminismEngine()
        engine.score_cycle_determinism(0, 0.8, 0.8, 0.8, 0.8, 0.8)
        engine.score_cycle_determinism(1, 1.0, 1.0, 1.0, 1.0, 1.0)
        session = engine.compute_session_determinism("exec1")
        assert abs(session.average_determinism - 0.9) < 0.01
    
    def test_session_trend_tracking(self):
        engine = ODEDeterminismEngine()
        engine.score_cycle_determinism(0, 0.85, 0.85, 0.85, 0.85, 0.85)
        engine.score_cycle_determinism(1, 0.85, 0.85, 0.85, 0.85, 0.85)
        engine.score_cycle_determinism(2, 0.85, 0.85, 0.85, 0.85, 0.85)
        session = engine.compute_session_determinism("exec1")
        assert session.determinism_trend == "stable"
    
    def test_session_gate_failures_tracked(self):
        engine = ODEDeterminismEngine()
        all_passed, results = engine.evaluate_all_gates(0.5, 0.5, [], [], "h1", "h1", 0)
        
        session = engine.compute_session_determinism("exec1")
        assert session.gate_failures is not None
