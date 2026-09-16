"""
Test suite for persona_state_audit.py - CEPS 1.0 audit trail integration.
"""

import pytest
from datetime import datetime, timezone

from cognition.persona.persona_state_snapshot import (
    BehaviourMode, RiskLevel, ConfidenceBias, BehaviourState, PersonaStateSnapshot
)
from cognition.persona.persona_state_mutation import StateMutation, MutationStatus, MutationBuilder
from cognition.persona.persona_state_conflict import ConflictRecord, ConflictType
from cognition.persona.persona_state_audit import (
    AuditEventType, StateMutationLogEntry, PersonaVersionLogEntry,
    MutationConflictLogEntry, StateAuditTrail, AuditValidator
)


class TestAuditEventType:
    """Test audit event type enumeration."""
    
    def test_audit_event_type_values(self):
        assert AuditEventType.MUTATION_PROPOSED.value == "MUTATION_PROPOSED"
        assert AuditEventType.MUTATION_APPLIED.value == "MUTATION_APPLIED"
        assert AuditEventType.MUTATION_ROLLED_BACK.value == "MUTATION_ROLLED_BACK"
        assert AuditEventType.MUTATION_REJECTED.value == "MUTATION_REJECTED"
        assert AuditEventType.CONFLICT_DETECTED.value == "CONFLICT_DETECTED"
        assert AuditEventType.CONFLICT_RESOLVED.value == "CONFLICT_RESOLVED"


class TestStateMutationLogEntry:
    """Test state mutation log entries."""
    
    def test_create_state_mutation_log_entry(self):
        entry = StateMutationLogEntry(
            memory_id="persona_state_mutation_123",
            persona_id="persona_1",
            mutation_id="mut_123",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            previous_version="1.0.0",
            new_version="1.0.1",
            mutation_status="APPLIED",
            mutation_reason="Test",
            timestamp="2026-07-13T12:00:00Z",
            success=True
        )
        
        assert entry.persona_id == "persona_1"
        assert entry.mutation_status == "APPLIED"
        assert entry.success is True
    
    def test_state_mutation_log_entry_to_dict(self):
        entry = StateMutationLogEntry(
            memory_id="persona_state_mutation_123",
            persona_id="persona_1",
            mutation_id="mut_123",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            previous_version="1.0.0",
            new_version="1.0.1",
            mutation_status="APPLIED",
            mutation_reason="Test",
            timestamp="2026-07-13T12:00:00Z",
            success=True
        )
        
        d = entry.to_dict()
        assert d["persona_id"] == "persona_1"
        assert d["mutation_status"] == "APPLIED"


class TestPersonaVersionLogEntry:
    """Test persona version log entries."""
    
    def test_create_persona_version_log_entry(self):
        entry = PersonaVersionLogEntry(
            memory_id="persona_version_persona_1",
            persona_id="persona_1",
            new_version="1.0.1",
            version_increment_type="PATCH",
            change_reason="Mutation applied",
            timestamp="2026-07-13T12:00:00Z",
            affecting_envelope_id="env_1",
            deterministic=True
        )
        
        assert entry.persona_id == "persona_1"
        assert entry.new_version == "1.0.1"
        assert entry.version_increment_type == "PATCH"
    
    def test_persona_version_log_entry_to_dict(self):
        entry = PersonaVersionLogEntry(
            memory_id="persona_version_persona_1",
            persona_id="persona_1",
            new_version="1.0.1",
            version_increment_type="PATCH",
            change_reason="Mutation applied",
            timestamp="2026-07-13T12:00:00Z",
            affecting_envelope_id="env_1",
            deterministic=True
        )
        
        d = entry.to_dict()
        assert d["new_version"] == "1.0.1"
        assert d["deterministic"] is True


class TestMutationConflictLogEntry:
    """Test mutation conflict log entries."""
    
    def test_create_mutation_conflict_log_entry(self):
        entry = MutationConflictLogEntry(
            memory_id="mutation_conflict_conf_123",
            conflict_id="conf_123",
            persona_id="persona_1",
            conflict_type="SEQUENCE_ORDERING",
            conflicting_envelope_ids=["env_1", "env_2"],
            winning_envelope_id="env_1",
            losing_envelope_ids=["env_2"],
            resolution_strategy="lowest_sequence_number_wins",
            timestamp="2026-07-13T12:00:00Z",
            resolved=True
        )
        
        assert entry.conflict_id == "conf_123"
        assert entry.winning_envelope_id == "env_1"
        assert entry.resolved is True
    
    def test_mutation_conflict_log_entry_to_dict(self):
        entry = MutationConflictLogEntry(
            memory_id="mutation_conflict_conf_123",
            conflict_id="conf_123",
            persona_id="persona_1",
            conflict_type="SEQUENCE_ORDERING",
            conflicting_envelope_ids=["env_1", "env_2"],
            winning_envelope_id="env_1",
            losing_envelope_ids=["env_2"],
            resolution_strategy="lowest_sequence_number_wins",
            timestamp="2026-07-13T12:00:00Z",
            resolved=True
        )
        
        d = entry.to_dict()
        assert d["conflict_id"] == "conf_123"
        assert len(d["conflicting_envelope_ids"]) == 2


class TestStateAuditTrail:
    """Test state audit trail management."""
    
    def test_record_mutation_applied(self):
        trail = StateAuditTrail()
        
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
            state_timestamp="2026-07-13T12:30:00Z"
        )
        
        mutation = (MutationBuilder()
                   .with_persona_id("persona_1")
                   .with_previous_snapshot(prev_snap)
                   .with_new_snapshot(new_snap)
                   .with_mutation_status(MutationStatus.APPLIED)
                   .with_mutation_timestamp("2026-07-13T12:35:00Z")
                   .with_mutation_reason("Test")
                   .with_proposal_id("prop_1")
                   .with_envelope_id("env_1")
                   .with_session_id("session_1")
                   .with_sequence_number(0)
                   .build())
        
        entry = trail.record_mutation_applied(mutation, "Test reason")
        assert entry.mutation_status == "APPLIED"
        assert entry.success is True
        assert len(trail.state_mutation_log) == 1
    
    def test_record_mutation_rolled_back(self):
        trail = StateAuditTrail()
        
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        
        prev_snap = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        new_snap = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.1",
            behaviour_state=state,
            state_timestamp="2026-07-13T12:30:00Z"
        )
        
        mutation = (MutationBuilder()
                   .with_persona_id("persona_1")
                   .with_previous_snapshot(prev_snap)
                   .with_new_snapshot(new_snap)
                   .with_mutation_status(MutationStatus.ROLLED_BACK)
                   .with_mutation_timestamp("2026-07-13T12:35:00Z")
                   .with_mutation_reason("Rolled back")
                   .with_proposal_id("prop_1")
                   .with_envelope_id("env_1")
                   .with_session_id("session_1")
                   .with_sequence_number(0)
                   .build())
        
        entry = trail.record_mutation_rolled_back(mutation)
        assert entry.mutation_status == "ROLLED_BACK"
        assert entry.success is False
    
    def test_record_mutation_rejected(self):
        trail = StateAuditTrail()
        
        entry = trail.record_mutation_rejected(
            persona_id="persona_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            error_reason="state_mutation_conflict"
        )
        
        assert entry.mutation_status == "REJECTED"
        assert entry.success is False
        assert entry.error_reason == "state_mutation_conflict"
    
    def test_record_version_increment(self):
        trail = StateAuditTrail()
        
        entry = trail.record_version_increment(
            persona_id="persona_1",
            new_version="1.0.1",
            version_type="PATCH",
            reason="Mutation applied",
            envelope_id="env_1"
        )
        
        assert entry.new_version == "1.0.1"
        assert entry.version_increment_type == "PATCH"
        assert len(trail.persona_version_log) == 1
    
    def test_record_conflict(self):
        trail = StateAuditTrail()
        
        conflict = ConflictRecord(
            conflict_type=ConflictType.SEQUENCE_ORDERING,
            persona_id="persona_1",
            conflicting_envelope_ids=["env_1", "env_2"],
            winning_envelope_id="env_1",
            losing_envelope_ids=["env_2"]
        )
        
        entry = trail.record_conflict(conflict)
        assert entry.conflict_id == conflict.conflict_id
        assert len(trail.mutation_conflict_log) == 1
    
    def test_get_state_mutation_log(self):
        trail = StateAuditTrail()
        
        entry = trail.record_mutation_rejected(
            persona_id="persona_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            error_reason="test"
        )
        
        log = trail.get_state_mutation_log()
        assert len(log) == 1
        assert log[0]["mutation_status"] == "REJECTED"
    
    def test_get_persona_version_log(self):
        trail = StateAuditTrail()
        
        trail.record_version_increment(
            persona_id="persona_1",
            new_version="1.0.1",
            version_type="PATCH",
            reason="Test",
            envelope_id="env_1"
        )
        
        log = trail.get_persona_version_log()
        assert len(log) == 1
        assert log[0]["new_version"] == "1.0.1"
    
    def test_get_mutation_conflict_log(self):
        trail = StateAuditTrail()
        
        conflict = ConflictRecord(
            conflict_type=ConflictType.SEQUENCE_ORDERING,
            persona_id="persona_1",
            conflicting_envelope_ids=["env_1", "env_2"]
        )
        
        trail.record_conflict(conflict)
        log = trail.get_mutation_conflict_log()
        assert len(log) == 1
    
    def test_get_persona_audit_trail(self):
        trail = StateAuditTrail()
        
        trail.record_mutation_rejected(
            persona_id="persona_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            error_reason="test"
        )
        
        trail.record_version_increment(
            persona_id="persona_1",
            new_version="1.0.1",
            version_type="PATCH",
            reason="Test",
            envelope_id="env_1"
        )
        
        audit = trail.get_persona_audit_trail("persona_1")
        assert audit["persona_id"] == "persona_1"
        assert len(audit["state_mutations"]) == 1
        assert len(audit["version_log"]) == 1
    
    def test_get_event_history(self):
        trail = StateAuditTrail()
        
        trail.record_mutation_rejected(
            persona_id="persona_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            error_reason="test"
        )
        
        history = trail.get_event_history()
        assert len(history) == 1
        assert history[0]["event_type"] == "MUTATION_REJECTED"


class TestAuditValidator:
    """Test audit validation."""
    
    def test_validate_mutation_log_entry_valid(self):
        entry = StateMutationLogEntry(
            memory_id="persona_state_mutation_123",
            persona_id="persona_1",
            mutation_id="mut_123",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            previous_version="1.0.0",
            new_version="1.0.1",
            mutation_status="APPLIED",
            mutation_reason="Test",
            timestamp="2026-07-13T12:00:00Z",
            success=True
        )
        
        assert AuditValidator.validate_mutation_log_entry(entry) is True
    
    def test_validate_mutation_log_entry_invalid_status(self):
        entry = StateMutationLogEntry(
            memory_id="persona_state_mutation_123",
            persona_id="persona_1",
            mutation_id="mut_123",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            previous_version="1.0.0",
            new_version="1.0.1",
            mutation_status="INVALID",  # Bad status
            mutation_reason="Test",
            timestamp="2026-07-13T12:00:00Z",
            success=True
        )
        
        assert AuditValidator.validate_mutation_log_entry(entry) is False
    
    def test_validate_version_log_entry_valid(self):
        entry = PersonaVersionLogEntry(
            memory_id="persona_version_persona_1",
            persona_id="persona_1",
            new_version="1.0.1",
            version_increment_type="PATCH",
            change_reason="Test",
            timestamp="2026-07-13T12:00:00Z",
            affecting_envelope_id="env_1",
            deterministic=True
        )
        
        assert AuditValidator.validate_version_log_entry(entry) is True
    
    def test_validate_version_log_entry_invalid_type(self):
        entry = PersonaVersionLogEntry(
            memory_id="persona_version_persona_1",
            persona_id="persona_1",
            new_version="1.0.1",
            version_increment_type="INVALID",  # Bad type
            change_reason="Test",
            timestamp="2026-07-13T12:00:00Z",
            affecting_envelope_id="env_1",
            deterministic=True
        )
        
        assert AuditValidator.validate_version_log_entry(entry) is False
    
    def test_validate_conflict_log_entry_valid(self):
        entry = MutationConflictLogEntry(
            memory_id="mutation_conflict_conf_123",
            conflict_id="conf_123",
            persona_id="persona_1",
            conflict_type="SEQUENCE_ORDERING",
            conflicting_envelope_ids=["env_1", "env_2"],
            winning_envelope_id="env_1",
            losing_envelope_ids=["env_2"],
            resolution_strategy="lowest_sequence_number_wins",
            timestamp="2026-07-13T12:00:00Z",
            resolved=True
        )
        
        assert AuditValidator.validate_conflict_log_entry(entry) is True
    
    def test_validate_conflict_log_entry_insufficient_envelopes(self):
        entry = MutationConflictLogEntry(
            memory_id="mutation_conflict_conf_123",
            conflict_id="conf_123",
            persona_id="persona_1",
            conflict_type="SEQUENCE_ORDERING",
            conflicting_envelope_ids=["env_1"],  # Only 1, need >= 2
            winning_envelope_id="env_1",
            losing_envelope_ids=[],
            resolution_strategy="lowest_sequence_number_wins",
            timestamp="2026-07-13T12:00:00Z",
            resolved=True
        )
        
        assert AuditValidator.validate_conflict_log_entry(entry) is False
    
    def test_validate_audit_consistency(self):
        state_log = [
            StateMutationLogEntry(
                memory_id="persona_state_mutation_123",
                persona_id="persona_1",
                mutation_id="mut_123",
                envelope_id="env_1",
                session_id="session_1",
                sequence_number=0,
                previous_version="1.0.0",
                new_version="1.0.1",
                mutation_status="APPLIED",
                mutation_reason="Test",
                timestamp="2026-07-13T12:00:00Z",
                success=True
            )
        ]
        
        version_log = [
            PersonaVersionLogEntry(
                memory_id="persona_version_persona_1",
                persona_id="persona_1",
                new_version="1.0.1",
                version_increment_type="PATCH",
                change_reason="Test",
                timestamp="2026-07-13T12:00:00Z",
                affecting_envelope_id="env_1",
                deterministic=True
            )
        ]
        
        assert AuditValidator.validate_audit_consistency(state_log, version_log) is True


@pytest.mark.slow
class TestStateAuditTrailIntegration:
    """Integration tests for audit trail."""
    
    def test_complete_audit_trail_lifecycle(self):
        trail = StateAuditTrail()
        
        state1 = BehaviourState(
            intent="old", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.LOW, confidence_bias=ConfidenceBias.CONSERVATIVE
        )
        state2 = BehaviourState(
            intent="new", mode=BehaviourMode.PROACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        
        # Record mutation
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
            state_timestamp="2026-07-13T12:30:00Z"
        )
        
        mutation = (MutationBuilder()
                   .with_persona_id("persona_1")
                   .with_previous_snapshot(prev_snap)
                   .with_new_snapshot(new_snap)
                   .with_mutation_status(MutationStatus.APPLIED)
                   .with_mutation_timestamp("2026-07-13T12:35:00Z")
                   .with_mutation_reason("Envelope executed")
                   .with_proposal_id("prop_1")
                   .with_envelope_id("env_1")
                   .with_session_id("session_1")
                   .with_sequence_number(0)
                   .build())
        
        trail.record_mutation_applied(mutation, "Test")
        trail.record_version_increment("persona_1", "1.0.1", "PATCH", "Test", "env_1")
        
        # Record conflict
        conflict = ConflictRecord(
            conflict_type=ConflictType.SEQUENCE_ORDERING,
            persona_id="persona_1",
            conflicting_envelope_ids=["env_1", "env_2"],
            winning_envelope_id="env_1",
            losing_envelope_ids=["env_2"]
        )
        trail.record_conflict(conflict)
        
        # Get complete audit
        audit = trail.get_persona_audit_trail("persona_1")
        assert len(audit["state_mutations"]) == 1
        assert len(audit["version_log"]) == 1
        assert len(audit["conflicts"]) == 1
