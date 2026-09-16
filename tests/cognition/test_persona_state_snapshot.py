"""
Test suite for persona_state_snapshot.py - CEPS 1.0 state snapshot.
"""

import pytest
from datetime import datetime, timezone, timedelta
import json

from cognition.persona.persona_state_snapshot import (
    BehaviourMode, RiskLevel, ConfidenceBias, BehaviourState,
    PersonaStateSnapshot, PersonaStateSnapshotValidator
)


class TestBehaviourModeEnum:
    """Test behaviour mode enumeration."""
    
    def test_behaviour_mode_values(self):
        assert BehaviourMode.REACTIVE.value == "REACTIVE"
        assert BehaviourMode.PROACTIVE.value == "PROACTIVE"
        assert BehaviourMode.DEFENSIVE.value == "DEFENSIVE"
        assert BehaviourMode.EXPLORATORY.value == "EXPLORATORY"
    
    def test_behaviour_mode_from_string(self):
        assert BehaviourMode("REACTIVE") == BehaviourMode.REACTIVE
        assert BehaviourMode("PROACTIVE") == BehaviourMode.PROACTIVE


class TestRiskLevelEnum:
    """Test risk level enumeration."""
    
    def test_risk_level_values(self):
        assert RiskLevel.LOW.value == "LOW"
        assert RiskLevel.MEDIUM.value == "MEDIUM"
        assert RiskLevel.HIGH.value == "HIGH"
        assert RiskLevel.CRITICAL.value == "CRITICAL"
    
    def test_risk_level_ordering(self):
        risk_levels = [RiskLevel.LOW, RiskLevel.MEDIUM, RiskLevel.HIGH, RiskLevel.CRITICAL]
        assert len(risk_levels) == 4


class TestConfidenceBiasEnum:
    """Test confidence bias enumeration."""
    
    def test_confidence_bias_values(self):
        assert ConfidenceBias.CONSERVATIVE.value == "CONSERVATIVE"
        assert ConfidenceBias.MODERATE.value == "MODERATE"
        assert ConfidenceBias.AGGRESSIVE.value == "AGGRESSIVE"


class TestBehaviourState:
    """Test behaviour state dataclass."""
    
    def test_create_behaviour_state(self):
        state = BehaviourState(
            intent="handle_user_request",
            mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM,
            confidence_bias=ConfidenceBias.MODERATE
        )
        assert state.intent == "handle_user_request"
        assert state.mode == BehaviourMode.REACTIVE
        assert state.risk_level == RiskLevel.MEDIUM
    
    def test_behaviour_state_empty_intent(self):
        with pytest.raises(ValueError, match="intent must be non-empty"):
            BehaviourState(
                intent="",
                mode=BehaviourMode.REACTIVE,
                risk_level=RiskLevel.MEDIUM,
                confidence_bias=ConfidenceBias.MODERATE
            )
    
    def test_behaviour_state_intent_length_limit(self):
        long_intent = "x" * 501
        with pytest.raises(ValueError, match="intent must be <= 500"):
            BehaviourState(
                intent=long_intent,
                mode=BehaviourMode.REACTIVE,
                risk_level=RiskLevel.MEDIUM,
                confidence_bias=ConfidenceBias.MODERATE
            )
    
    def test_behaviour_state_invalid_mode(self):
        with pytest.raises(ValueError, match="mode must be BehaviourMode"):
            BehaviourState(
                intent="test",
                mode="REACTIVE",  # Should be enum
                risk_level=RiskLevel.MEDIUM,
                confidence_bias=ConfidenceBias.MODERATE
            )
    
    def test_behaviour_state_to_dict(self):
        state = BehaviourState(
            intent="test_intent",
            mode=BehaviourMode.PROACTIVE,
            risk_level=RiskLevel.HIGH,
            confidence_bias=ConfidenceBias.AGGRESSIVE
        )
        d = state.to_dict()
        assert d["intent"] == "test_intent"
        assert d["mode"] == "PROACTIVE"
        assert d["risk_level"] == "HIGH"
        assert d["confidence_bias"] == "AGGRESSIVE"
    
    def test_behaviour_state_from_dict(self):
        d = {
            "intent": "test_intent",
            "mode": "REACTIVE",
            "risk_level": "LOW",
            "confidence_bias": "CONSERVATIVE"
        }
        state = BehaviourState.from_dict(d)
        assert state.intent == "test_intent"
        assert state.mode == BehaviourMode.REACTIVE
        assert state.risk_level == RiskLevel.LOW


class TestPersonaStateSnapshot:
    """Test persona state snapshot creation and validation."""
    
    def test_create_minimal_snapshot(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        snapshot = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state,
            state_timestamp=datetime.now(timezone.utc).isoformat()
        )
        assert snapshot.persona_id == "persona_1"
        assert snapshot.persona_version == "1.0.0"
        assert isinstance(snapshot.snapshot_id, str)
    
    def test_snapshot_with_source_envelope(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        snapshot = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state,
            state_timestamp=datetime.now(timezone.utc).isoformat(),
            mutation_source_envelope_id="env_123"
        )
        assert snapshot.mutation_source_envelope_id == "env_123"
    
    def test_snapshot_empty_persona_id(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        with pytest.raises(ValueError, match="persona_id must be non-empty"):
            PersonaStateSnapshot(
                persona_id="",
                persona_version="1.0.0",
                behaviour_state=state,
                state_timestamp=datetime.now(timezone.utc).isoformat()
            )
    
    def test_snapshot_invalid_timestamp(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        with pytest.raises(ValueError, match="state_timestamp must be valid ISO-8601"):
            PersonaStateSnapshot(
                persona_id="persona_1",
                persona_version="1.0.0",
                behaviour_state=state,
                state_timestamp="invalid-timestamp"
            )
    
    def test_snapshot_valid_iso8601_formats(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        # With timezone
        snapshot1 = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state,
            state_timestamp="2026-07-13T12:00:00+00:00"
        )
        assert snapshot1 is not None
        
        # With Z suffix
        snapshot2 = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        assert snapshot2 is not None
    
    def test_snapshot_is_version_semantic(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        snapshot = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.2.3",
            behaviour_state=state,
            state_timestamp=datetime.now(timezone.utc).isoformat()
        )
        assert snapshot.is_version_semantic() is True
    
    def test_snapshot_is_version_hash(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        hash_version = "a" * 64
        snapshot = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version=hash_version,
            behaviour_state=state,
            state_timestamp=datetime.now(timezone.utc).isoformat()
        )
        assert snapshot.is_version_hash() is True
    
    def test_snapshot_version_not_semantic_or_hash(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        snapshot = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="custom_version",
            behaviour_state=state,
            state_timestamp=datetime.now(timezone.utc).isoformat()
        )
        assert snapshot.is_version_semantic() is False
        assert snapshot.is_version_hash() is False
    
    def test_snapshot_compute_snapshot_hash(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        snapshot = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        hash_val = snapshot.compute_snapshot_hash()
        assert len(hash_val) == 64
        assert all(c in '0123456789abcdef' for c in hash_val)
    
    def test_snapshot_deterministic_hash(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        snapshot1 = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        snapshot2 = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        assert snapshot1.compute_snapshot_hash() == snapshot2.compute_snapshot_hash()
    
    def test_snapshot_to_dict(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        snapshot = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        d = snapshot.to_dict()
        assert d["persona_id"] == "persona_1"
        assert d["persona_version"] == "1.0.0"
        assert "snapshot_id" in d
    
    def test_snapshot_to_json(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        snapshot = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        json_str = snapshot.to_json()
        d = json.loads(json_str)
        assert d["persona_id"] == "persona_1"
    
    def test_snapshot_from_dict(self):
        d = {
            "persona_id": "persona_1",
            "persona_version": "1.0.0",
            "behaviour_state": {
                "intent": "test",
                "mode": "REACTIVE",
                "risk_level": "MEDIUM",
                "confidence_bias": "MODERATE"
            },
            "state_timestamp": "2026-07-13T12:00:00Z",
            "mutation_source_envelope_id": "env_123",
            "snapshot_id": "snap_123"
        }
        snapshot = PersonaStateSnapshot.from_dict(d)
        assert snapshot.persona_id == "persona_1"
        assert snapshot.mutation_source_envelope_id == "env_123"
        assert snapshot.snapshot_id == "snap_123"


class TestPersonaStateSnapshotValidator:
    """Test snapshot validation."""
    
    def test_validate_snapshot_consistency_valid(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        snapshot = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        assert PersonaStateSnapshotValidator.validate_snapshot_consistency(snapshot) is True
    
    def test_validate_snapshot_consistency_invalid_type(self):
        assert PersonaStateSnapshotValidator.validate_snapshot_consistency("not a snapshot") is False
    
    def test_validate_timestamp_ordering(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        earlier = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        later = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.1",
            behaviour_state=state,
            state_timestamp="2026-07-13T13:00:00Z"
        )
        assert PersonaStateSnapshotValidator.validate_timestamp_ordering(earlier, later) is True
    
    def test_validate_timestamp_ordering_reverse(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        earlier = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state,
            state_timestamp="2026-07-13T13:00:00Z"
        )
        later = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.1",
            behaviour_state=state,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        assert PersonaStateSnapshotValidator.validate_timestamp_ordering(earlier, later) is False
    
    def test_validate_version_progression_semantic(self):
        assert PersonaStateSnapshotValidator.validate_version_progression("1.0.0", "1.0.1") is True
        assert PersonaStateSnapshotValidator.validate_version_progression("1.0.0", "1.1.0") is True
        assert PersonaStateSnapshotValidator.validate_version_progression("1.0.0", "2.0.0") is True
    
    def test_validate_version_progression_semantic_reverse(self):
        assert PersonaStateSnapshotValidator.validate_version_progression("1.0.1", "1.0.0") is False
    
    def test_validate_version_progression_hash(self):
        hash1 = "a" * 64
        hash2 = "b" * 64
        assert PersonaStateSnapshotValidator.validate_version_progression(hash1, hash2) is True
    
    def test_validate_version_progression_hash_same(self):
        hash1 = "a" * 64
        assert PersonaStateSnapshotValidator.validate_version_progression(hash1, hash1) is False


@pytest.mark.slow
class TestPersonaStateSnapshotIntegration:
    """Integration tests for complete snapshot lifecycle."""
    
    def test_complete_snapshot_lifecycle(self):
        state1 = BehaviourState(
            intent="initial_intent",
            mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.LOW,
            confidence_bias=ConfidenceBias.CONSERVATIVE
        )
        snapshot1 = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state1,
            state_timestamp="2026-07-13T12:00:00Z",
            mutation_source_envelope_id="env_initial"
        )
        
        hash1 = snapshot1.compute_snapshot_hash()
        
        state2 = BehaviourState(
            intent="evolved_intent",
            mode=BehaviourMode.PROACTIVE,
            risk_level=RiskLevel.MEDIUM,
            confidence_bias=ConfidenceBias.MODERATE
        )
        snapshot2 = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.1",
            behaviour_state=state2,
            state_timestamp="2026-07-13T13:00:00Z",
            mutation_source_envelope_id="env_update"
        )
        
        hash2 = snapshot2.compute_snapshot_hash()
        
        assert snapshot1.persona_id == snapshot2.persona_id
        assert snapshot1.persona_version != snapshot2.persona_version
        assert hash1 != hash2
        assert PersonaStateSnapshotValidator.validate_timestamp_ordering(snapshot1, snapshot2)
        assert PersonaStateSnapshotValidator.validate_version_progression("1.0.0", "1.0.1")
