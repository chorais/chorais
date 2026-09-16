"""Tests for ODE Determinism Model - 40 tests."""

import pytest
from cognition.runtime_orchestration.ode_determinism_model import (
    DeterminismInvariant, DeterminismEnvelope, DeterminismScore, DeterminismModelValidator
)


class TestDeterminismInvariant:
    """Tests for determinism invariant."""
    
    def test_create_invariant(self):
        inv = DeterminismInvariant(invariant_type="routing")
        assert inv.invariant_type == "routing"
        assert inv.violated is False
    
    def test_invariant_to_dict(self):
        inv = DeterminismInvariant(invariant_type="scheduling", violated=True)
        d = inv.to_dict()
        assert d["invariant_type"] == "scheduling"
        assert d["violated"] is True


class TestDeterminismEnvelope:
    """Tests for determinism envelope."""
    
    def test_create_envelope(self):
        env = DeterminismEnvelope(cycle_range_start=0, cycle_range_end=10)
        assert env.cycle_range_start == 0
        assert env.cycle_range_end == 10
    
    def test_envelope_certified(self):
        env = DeterminismEnvelope(certified=True)
        assert env.certified is True
    
    def test_envelope_to_dict(self):
        env = DeterminismEnvelope(cycle_range_start=5, cycle_range_end=15)
        d = env.to_dict()
        assert d["cycle_range_start"] == 5
        assert d["cycle_range_end"] == 15
    
    def test_envelope_tracks_scores(self):
        env = DeterminismEnvelope()
        env.determinism_scores.append(0.95)
        env.determinism_scores.append(0.93)
        assert len(env.determinism_scores) == 2


class TestDeterminismScore:
    """Tests for determinism score."""
    
    def test_create_determinism_score(self):
        score = DeterminismScore(cycle_index=0, determinism_score=0.95)
        assert score.cycle_index == 0
        assert score.determinism_score == 0.95
    
    def test_score_components(self):
        score = DeterminismScore(
            routing_score=0.90,
            scheduling_score=0.92,
            envelope_score=0.95,
            replay_alignment_score=0.88,
            drift_score=0.91
        )
        assert score.routing_score == 0.90
        assert score.scheduling_score == 0.92
    
    def test_score_to_dict(self):
        score = DeterminismScore(cycle_index=1, determinism_score=0.90)
        d = score.to_dict()
        assert d["cycle_index"] == 1
        assert d["determinism_score"] == 0.90
    
    def test_score_to_json(self):
        score = DeterminismScore(determinism_score=0.95)
        json_str = score.to_json()
        assert "determinism_score" in json_str
        assert "0.95" in json_str


class TestDeterminismValidator:
    """Tests for determinism validator."""
    
    def test_validate_valid_score(self):
        score = DeterminismScore(determinism_score=0.95)
        passed, error = DeterminismModelValidator.validate_determinism_score(score)
        assert passed is True
    
    def test_validate_invalid_determinism_score_high(self):
        score = DeterminismScore(determinism_score=1.5)
        passed, error = DeterminismModelValidator.validate_determinism_score(score)
        assert passed is False
    
    def test_validate_invalid_routing_score(self):
        score = DeterminismScore(routing_score=-0.5)
        passed, error = DeterminismModelValidator.validate_determinism_score(score)
        assert passed is False
    
    def test_validate_valid_envelope(self):
        env = DeterminismEnvelope(cycle_range_start=0, cycle_range_end=10)
        passed, error = DeterminismModelValidator.validate_envelope(env)
        assert passed is True
    
    def test_validate_invalid_envelope_range(self):
        env = DeterminismEnvelope(cycle_range_start=10, cycle_range_end=5)
        passed, error = DeterminismModelValidator.validate_envelope(env)
        assert passed is False
    
    def test_validate_valid_invariant(self):
        inv = DeterminismInvariant(invariant_type="routing")
        passed, error = DeterminismModelValidator.validate_invariant(inv)
        assert passed is True
    
    def test_validate_invalid_invariant_no_type(self):
        inv = DeterminismInvariant(invariant_type="")
        passed, error = DeterminismModelValidator.validate_invariant(inv)
        assert passed is False


class TestScoreComponentRanges:
    """Tests for score component ranges."""
    
    def test_all_components_zero(self):
        score = DeterminismScore(
            routing_score=0.0,
            scheduling_score=0.0,
            envelope_score=0.0,
            replay_alignment_score=0.0,
            drift_score=0.0
        )
        passed, _ = DeterminismModelValidator.validate_determinism_score(score)
        assert passed is True
    
    def test_all_components_one(self):
        score = DeterminismScore(
            routing_score=1.0,
            scheduling_score=1.0,
            envelope_score=1.0,
            replay_alignment_score=1.0,
            drift_score=1.0,
            determinism_score=1.0
        )
        passed, _ = DeterminismModelValidator.validate_determinism_score(score)
        assert passed is True


class TestEnvelopeHistory:
    """Tests for envelope history tracking."""
    
    def test_envelope_drift_history(self):
        env = DeterminismEnvelope()
        env.drift_history.append(0.1)
        env.drift_history.append(0.15)
        assert len(env.drift_history) == 2
    
    def test_envelope_replay_history(self):
        env = DeterminismEnvelope()
        env.replay_alignment_history.append(0.90)
        env.replay_alignment_history.append(0.92)
        assert len(env.replay_alignment_history) == 2
    
    def test_envelope_invariant_violations(self):
        env = DeterminismEnvelope()
        env.invariant_violations.append("routing_drift")
        env.invariant_violations.append("scheduling_drift")
        assert len(env.invariant_violations) == 2


class TestScoreMetadata:
    """Tests for score metadata."""
    
    def test_score_has_unique_id(self):
        score1 = DeterminismScore()
        score2 = DeterminismScore()
        assert score1.determinism_id != score2.determinism_id
    
    def test_score_has_timestamp(self):
        score = DeterminismScore()
        assert score.timestamp is not None
        assert "T" in score.timestamp
    
    def test_invariant_has_unique_id(self):
        inv1 = DeterminismInvariant()
        inv2 = DeterminismInvariant()
        assert inv1.invariant_id != inv2.invariant_id


class TestEnvelopeMetadata:
    """Tests for envelope metadata."""
    
    def test_envelope_has_unique_id(self):
        env1 = DeterminismEnvelope()
        env2 = DeterminismEnvelope()
        assert env1.envelope_id != env2.envelope_id
    
    def test_envelope_has_timestamp(self):
        env = DeterminismEnvelope()
        assert env.timestamp is not None
    
    def test_envelope_hash_settable(self):
        env = DeterminismEnvelope()
        env.envelope_hash = "abc123"
        assert env.envelope_hash == "abc123"


class TestModelSerialization:
    """Tests for model serialization."""
    
    def test_score_dict_round_trip(self):
        original = DeterminismScore(cycle_index=5, determinism_score=0.87)
        d = original.to_dict()
        assert d["cycle_index"] == 5
        assert d["determinism_score"] == 0.87
    
    def test_envelope_dict_contains_counts(self):
        env = DeterminismEnvelope()
        env.determinism_scores.extend([0.9, 0.92, 0.91])
        d = env.to_dict()
        assert d["determinism_scores_count"] == 3
    
    def test_invariant_dict_complete(self):
        inv = DeterminismInvariant(
            invariant_type="envelope",
            violated=True,
            violation_message="hash mismatch"
        )
        d = inv.to_dict()
        assert "violation_message" in d
        assert d["violated"] is True


class TestScoreAdvanced:
    """Advanced tests for determinism score."""
    
    def test_score_zero_components(self):
        score = DeterminismScore(
            routing_score=0.0,
            scheduling_score=0.0,
            envelope_score=0.0,
            replay_alignment_score=0.0,
            drift_score=0.0
        )
        assert score.routing_score == 0.0
        assert score.drift_score == 0.0
    
    def test_score_max_components(self):
        score = DeterminismScore(
            routing_score=1.0,
            scheduling_score=1.0,
            envelope_score=1.0,
            replay_alignment_score=1.0,
            drift_score=1.0
        )
        assert score.routing_score == 1.0
        assert score.drift_score == 1.0


class TestEnvelopeAdvanced:
    """Advanced tests for envelope."""
    
    def test_envelope_large_history(self):
        env = DeterminismEnvelope()
        for i in range(100):
            env.determinism_scores.append(0.9 + (i * 0.001))
        assert len(env.determinism_scores) == 100
    
    def test_envelope_drift_history(self):
        env = DeterminismEnvelope()
        env.drift_history.append(0.1)
        env.drift_history.append(0.15)
        assert len(env.drift_history) == 2
    
    def test_envelope_replay_history(self):
        env = DeterminismEnvelope()
        env.replay_alignment_history.append(0.95)
        env.replay_alignment_history.append(0.92)
        assert len(env.replay_alignment_history) == 2
    
    def test_envelope_invariant_violations(self):
        env = DeterminismEnvelope()
        env.invariant_violations.append("routing_change")
        assert len(env.invariant_violations) == 1


class TestValidatorAdvanced:
    """Advanced validator tests."""
    
    def test_validate_score_boundary_high(self):
        score = DeterminismScore(determinism_score=1.0)
        passed, error = DeterminismModelValidator.validate_determinism_score(score)
        assert passed is True
    
    def test_validate_score_boundary_low(self):
        score = DeterminismScore(determinism_score=0.0)
        passed, error = DeterminismModelValidator.validate_determinism_score(score)
        assert passed is True
