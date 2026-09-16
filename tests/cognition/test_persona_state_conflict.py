"""
Test suite for persona_state_conflict.py - CEPS 1.0 conflict resolution.
"""

import pytest
from datetime import datetime, timezone

from cognition.persona.persona_state_snapshot import (
    BehaviourMode, RiskLevel, ConfidenceBias, BehaviourState, PersonaStateSnapshot
)
from cognition.persona.persona_state_mutation import StateProposal, MutationStatus
from cognition.persona.persona_state_conflict import (
    ConflictType, ConflictRecord, EnvelopeOrderingKey,
    ConflictDetector, ConflictResolver, ConflictAuditTrail, ConflictValidator
)


class TestConflictType:
    """Test conflict type enumeration."""
    
    def test_conflict_type_values(self):
        assert ConflictType.SEQUENCE_ORDERING.value == "SEQUENCE_ORDERING"
        assert ConflictType.CONCURRENT_MUTATION.value == "CONCURRENT_MUTATION"
        assert ConflictType.SAFETY_LEVEL_BYPASS.value == "SAFETY_LEVEL_BYPASS"
        assert ConflictType.INVARIANT_VIOLATION.value == "INVARIANT_VIOLATION"


class TestConflictRecord:
    """Test conflict record creation and properties."""
    
    def test_create_conflict_record(self):
        conflict = ConflictRecord(
            conflict_type=ConflictType.SEQUENCE_ORDERING,
            persona_id="persona_1",
            conflicting_envelope_ids=["env_1", "env_2"],
            winning_envelope_id="env_1",
            losing_envelope_ids=["env_2"],
            resolution_strategy="lowest_sequence_number_wins"
        )
        assert conflict.persona_id == "persona_1"
        assert len(conflict.conflicting_envelope_ids) == 2
        assert conflict.winning_envelope_id == "env_1"
    
    def test_conflict_record_to_dict(self):
        conflict = ConflictRecord(
            conflict_type=ConflictType.SEQUENCE_ORDERING,
            persona_id="persona_1",
            conflicting_envelope_ids=["env_1", "env_2"],
            winning_envelope_id="env_1",
            losing_envelope_ids=["env_2"]
        )
        d = conflict.to_dict()
        assert d["persona_id"] == "persona_1"
        assert d["conflict_type"] == "SEQUENCE_ORDERING"


class TestEnvelopeOrderingKey:
    """Test envelope ordering key for conflict resolution."""
    
    def test_ordering_key_comparison(self):
        key1 = EnvelopeOrderingKey(session_id="s1", sequence_number=0, envelope_id="env_1")
        key2 = EnvelopeOrderingKey(session_id="s1", sequence_number=1, envelope_id="env_2")
        
        assert key1 < key2
        assert not key1 > key2
        assert key1 <= key2
    
    def test_ordering_key_same_sequence(self):
        key1 = EnvelopeOrderingKey(session_id="s1", sequence_number=0, envelope_id="env_1")
        key2 = EnvelopeOrderingKey(session_id="s1", sequence_number=0, envelope_id="env_2")
        
        assert key1 == key2
        assert not key1 < key2
        assert key1 <= key2
    
    def test_ordering_key_different_session(self):
        key1 = EnvelopeOrderingKey(session_id="s1", sequence_number=5, envelope_id="env_1")
        key2 = EnvelopeOrderingKey(session_id="s2", sequence_number=0, envelope_id="env_2")
        
        assert key1 < key2  # s1 < s2 lexically
    
    def test_ordering_key_equality(self):
        key1 = EnvelopeOrderingKey(session_id="s1", sequence_number=1, envelope_id="env_1")
        key2 = EnvelopeOrderingKey(session_id="s1", sequence_number=1, envelope_id="env_2")
        
        assert key1 == key2  # Same session and sequence


class TestConflictDetector:
    """Test conflict detection."""
    
    def test_register_envelope(self):
        detector = ConflictDetector()
        detector.register_envelope("env_1", "session_1", 0)
        
        assert "env_1" in detector.pending_envelopes
    
    def test_detect_conflicts_no_conflict(self):
        detector = ConflictDetector()
        
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        proposal = StateProposal(
            persona_id="persona_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            proposed_behaviour_state=state,
            proposed_version="1.0.1",
            proposal_timestamp="2026-07-13T12:00:00Z",
            mutation_reason="Test"
        )
        
        conflict = detector.detect_conflicts(
            persona_id="persona_1",
            new_envelope_id="env_1",
            new_session_id="session_1",
            new_sequence_number=0,
            existing_proposals={}
        )
        
        assert conflict is None
    
    def test_detect_conflicts_sequence_ordering(self):
        detector = ConflictDetector()
        
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        
        # Existing proposal with higher sequence
        existing = StateProposal(
            persona_id="persona_1",
            envelope_id="env_existing",
            session_id="session_1",
            sequence_number=1,  # Higher sequence
            proposed_behaviour_state=state,
            proposed_version="1.0.1",
            proposal_timestamp="2026-07-13T12:00:00Z",
            mutation_reason="Test"
        )
        
        conflict = detector.detect_conflicts(
            persona_id="persona_1",
            new_envelope_id="env_new",
            new_session_id="session_1",
            new_sequence_number=0,  # Lower sequence
            existing_proposals={"env_existing": existing}
        )
        
        assert conflict is not None
        assert conflict.conflict_type == ConflictType.SEQUENCE_ORDERING
        assert conflict.winning_envelope_id == "env_new"  # Lower sequence wins
    
    def test_detect_concurrent_mutations_multiple_sessions(self):
        detector = ConflictDetector()
        
        from cognition.persona.persona_state_mutation import StateMutation, MutationBuilder
        
        state1 = BehaviourState(
            intent="old", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.LOW, confidence_bias=ConfidenceBias.CONSERVATIVE
        )
        state2 = BehaviourState(
            intent="new", mode=BehaviourMode.PROACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        
        prev_snap = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state1,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        new_snap = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.1",
            behaviour_state=state2,
            state_timestamp="2026-07-13T13:00:00Z"
        )
        
        mut1 = (MutationBuilder()
               .with_persona_id("persona_1")
               .with_previous_snapshot(prev_snap)
               .with_new_snapshot(new_snap)
               .with_mutation_status(MutationStatus.APPLIED)
               .with_mutation_timestamp("2026-07-13T12:30:00Z")
               .with_mutation_reason("Env 1")
               .with_proposal_id("prop_1")
               .with_envelope_id("env_1")
               .with_session_id("session_1")
               .with_sequence_number(0)
               .build())
        
        mut2 = (MutationBuilder()
               .with_persona_id("persona_1")
               .with_previous_snapshot(prev_snap)
               .with_new_snapshot(new_snap)
               .with_mutation_status(MutationStatus.APPLIED)
               .with_mutation_timestamp("2026-07-13T12:35:00Z")
               .with_mutation_reason("Env 2")
               .with_proposal_id("prop_2")
               .with_envelope_id("env_2")
               .with_session_id("session_1")
               .with_sequence_number(1)
               .build())
        
        conflicts = detector.detect_concurrent_mutations("persona_1", [mut1, mut2])
        assert len(conflicts) == 1
        assert conflicts[0].conflict_type == ConflictType.CONCURRENT_MUTATION
    
    def test_unregister_envelope(self):
        detector = ConflictDetector()
        detector.register_envelope("env_1", "session_1", 0)
        detector.unregister_envelope("env_1")
        
        assert "env_1" not in detector.pending_envelopes


class TestConflictResolver:
    """Test conflict resolution."""
    
    def test_resolve_sequence_conflict(self):
        conflicting = {
            "env_1": ("session_1", 0),  # Lower sequence
            "env_2": ("session_1", 1),
            "env_3": ("session_1", 2)   # Higher sequence
        }
        
        winner, losers = ConflictResolver.resolve_sequence_conflict(conflicting)
        assert winner == "env_1"
        assert len(losers) == 2
        assert "env_2" in losers
        assert "env_3" in losers
    
    def test_reject_higher_sequence_mutations(self):
        assert ConflictResolver.reject_higher_sequence_mutations(5, 3) is True  # 3 <= 5, reject
        assert ConflictResolver.reject_higher_sequence_mutations(5, 5) is True  # 5 <= 5, reject
        assert ConflictResolver.reject_higher_sequence_mutations(5, 6) is False  # 6 > 5, allow
    
    def test_enforce_ordering_constraint(self):
        keys = [
            EnvelopeOrderingKey(session_id="s1", sequence_number=2, envelope_id="env_3"),
            EnvelopeOrderingKey(session_id="s1", sequence_number=0, envelope_id="env_1"),
            EnvelopeOrderingKey(session_id="s1", sequence_number=1, envelope_id="env_2")
        ]
        
        ordered = ConflictResolver.enforce_ordering_constraint(keys)
        assert ordered == ["env_1", "env_2", "env_3"]


class TestConflictAuditTrail:
    """Test conflict audit trail."""
    
    def test_record_conflict(self):
        trail = ConflictAuditTrail()
        conflict = ConflictRecord(
            conflict_type=ConflictType.SEQUENCE_ORDERING,
            persona_id="persona_1",
            conflicting_envelope_ids=["env_1", "env_2"],
            winning_envelope_id="env_1",
            losing_envelope_ids=["env_2"]
        )
        
        trail.record_conflict(conflict)
        assert trail.get_conflict_count() == 1
    
    def test_record_resolution(self):
        trail = ConflictAuditTrail()
        conflict = ConflictRecord(
            conflict_type=ConflictType.SEQUENCE_ORDERING,
            persona_id="persona_1",
            conflicting_envelope_ids=["env_1", "env_2"]
        )
        
        trail.record_conflict(conflict)
        trail.record_resolution(conflict, "env_1", ["env_2"])
        
        assert trail.conflict_records[0].winning_envelope_id == "env_1"
    
    def test_get_conflicts_for_persona(self):
        trail = ConflictAuditTrail()
        
        conflict1 = ConflictRecord(
            conflict_type=ConflictType.SEQUENCE_ORDERING,
            persona_id="persona_1",
            conflicting_envelope_ids=["env_1", "env_2"]
        )
        conflict2 = ConflictRecord(
            conflict_type=ConflictType.SEQUENCE_ORDERING,
            persona_id="persona_2",
            conflicting_envelope_ids=["env_3", "env_4"]
        )
        
        trail.record_conflict(conflict1)
        trail.record_conflict(conflict2)
        
        persona1_conflicts = trail.get_conflicts_for_persona("persona_1")
        assert len(persona1_conflicts) == 1
        assert persona1_conflicts[0].persona_id == "persona_1"
    
    def test_get_audit_trail(self):
        trail = ConflictAuditTrail()
        conflict = ConflictRecord(
            conflict_type=ConflictType.SEQUENCE_ORDERING,
            persona_id="persona_1",
            conflicting_envelope_ids=["env_1", "env_2"]
        )
        trail.record_conflict(conflict)
        
        audit = trail.get_audit_trail()
        assert len(audit) == 1
        assert audit[0]["persona_id"] == "persona_1"


class TestConflictValidator:
    """Test conflict validation."""
    
    def test_validate_conflict_detection_valid(self):
        conflict = ConflictRecord(
            conflict_type=ConflictType.SEQUENCE_ORDERING,
            persona_id="persona_1",
            conflicting_envelope_ids=["env_1", "env_2"]
        )
        assert ConflictValidator.validate_conflict_detection(conflict) is True
    
    def test_validate_conflict_detection_single_envelope(self):
        conflict = ConflictRecord(
            conflict_type=ConflictType.SEQUENCE_ORDERING,
            persona_id="persona_1",
            conflicting_envelope_ids=["env_1"]  # Only 1, need at least 2
        )
        assert ConflictValidator.validate_conflict_detection(conflict) is False
    
    def test_validate_ordering_resolution_valid(self):
        winner = EnvelopeOrderingKey(session_id="s1", sequence_number=0, envelope_id="env_1")
        losers = [
            EnvelopeOrderingKey(session_id="s1", sequence_number=1, envelope_id="env_2"),
            EnvelopeOrderingKey(session_id="s1", sequence_number=2, envelope_id="env_3")
        ]
        
        assert ConflictValidator.validate_ordering_resolution(winner, losers) is True
    
    def test_validate_ordering_resolution_invalid(self):
        winner = EnvelopeOrderingKey(session_id="s1", sequence_number=2, envelope_id="env_3")
        losers = [
            EnvelopeOrderingKey(session_id="s1", sequence_number=0, envelope_id="env_1")
        ]
        
        assert ConflictValidator.validate_ordering_resolution(winner, losers) is False
    
    def test_validate_sequence_monotonicity(self):
        assert ConflictValidator.validate_sequence_monotonicity([0, 1, 2, 3]) is True
        assert ConflictValidator.validate_sequence_monotonicity([0, 2, 1, 3]) is False
        assert ConflictValidator.validate_sequence_monotonicity([0, 0, 1, 2]) is False


@pytest.mark.slow
class TestConflictResolutionIntegration:
    """Integration tests for conflict detection and resolution."""
    
    def test_complete_conflict_lifecycle(self):
        detector = ConflictDetector()
        trail = ConflictAuditTrail()
        
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        
        # Register envelopes
        detector.register_envelope("env_1", "session_1", 0)
        detector.register_envelope("env_2", "session_1", 1)
        
        # Create proposals with conflict
        existing = StateProposal(
            persona_id="persona_1",
            envelope_id="env_2",
            session_id="session_1",
            sequence_number=1,
            proposed_behaviour_state=state,
            proposed_version="1.0.1",
            proposal_timestamp="2026-07-13T12:00:00Z",
            mutation_reason="Test"
        )
        
        # Detect conflict
        conflict = detector.detect_conflicts(
            persona_id="persona_1",
            new_envelope_id="env_1",
            new_session_id="session_1",
            new_sequence_number=0,
            existing_proposals={"env_2": existing}
        )
        
        # Record conflict
        trail.record_conflict(conflict)
        
        # Resolve conflict
        winner, losers = ConflictResolver.resolve_sequence_conflict({
            "env_1": ("session_1", 0),
            "env_2": ("session_1", 1)
        })
        
        trail.record_resolution(conflict, winner, losers)
        
        assert winner == "env_1"
        assert trail.get_conflict_count() == 1
        
        # Cleanup
        detector.unregister_envelope("env_1")
        detector.unregister_envelope("env_2")
