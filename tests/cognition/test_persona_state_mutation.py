"""
Test suite for persona_state_mutation.py - CEPS 1.0 state mutations.
"""

import pytest
from datetime import datetime, timezone

from cognition.persona.persona_state_snapshot import (
    BehaviourMode, RiskLevel, ConfidenceBias, BehaviourState, PersonaStateSnapshot
)
from cognition.persona.persona_state_mutation import (
    StateProposal, StateMutation, MutationStatus, MutationRejectReason,
    MutationBuilder, MutationValidator
)


class TestMutationStatus:
    """Test mutation status enumeration."""
    
    def test_mutation_status_values(self):
        assert MutationStatus.PROPOSED.value == "PROPOSED"
        assert MutationStatus.APPLIED.value == "APPLIED"
        assert MutationStatus.ROLLED_BACK.value == "ROLLED_BACK"
        assert MutationStatus.REJECTED.value == "REJECTED"


class TestMutationRejectReason:
    """Test mutation reject reason enumeration."""
    
    def test_reject_reason_values(self):
        assert MutationRejectReason.SEQUENCE_CONFLICT.value == "SEQUENCE_CONFLICT"
        assert MutationRejectReason.INVARIANT_VIOLATION.value == "INVARIANT_VIOLATION"
        assert MutationRejectReason.SAFETY_VIOLATION.value == "SAFETY_VIOLATION"
        assert MutationRejectReason.ENVELOPE_FAILED.value == "ENVELOPE_FAILED"
        assert MutationRejectReason.CONCURRENT_CONFLICT.value == "CONCURRENT_CONFLICT"
        assert MutationRejectReason.VALIDATION_ERROR.value == "VALIDATION_ERROR"


class TestStateProposal:
    """Test state proposal creation and validation."""
    
    def test_create_state_proposal(self):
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
            proposed_version="1.0.0",
            proposal_timestamp=datetime.now(timezone.utc).isoformat(),
            mutation_reason="Initial setup"
        )
        assert proposal.persona_id == "persona_1"
        assert proposal.sequence_number == 0
        assert isinstance(proposal.proposal_id, str)
    
    def test_state_proposal_negative_sequence(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        with pytest.raises(ValueError, match="sequence_number must be non-negative"):
            StateProposal(
                persona_id="persona_1",
                envelope_id="env_1",
                session_id="session_1",
                sequence_number=-1,
                proposed_behaviour_state=state,
                proposed_version="1.0.0",
                proposal_timestamp=datetime.now(timezone.utc).isoformat(),
                mutation_reason="Initial setup"
            )
    
    def test_state_proposal_empty_persona_id(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        with pytest.raises(ValueError, match="persona_id must be non-empty"):
            StateProposal(
                persona_id="",
                envelope_id="env_1",
                session_id="session_1",
                sequence_number=0,
                proposed_behaviour_state=state,
                proposed_version="1.0.0",
                proposal_timestamp=datetime.now(timezone.utc).isoformat(),
                mutation_reason="Initial setup"
            )
    
    def test_state_proposal_to_dict(self):
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        proposal = StateProposal(
            persona_id="persona_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=1,
            proposed_behaviour_state=state,
            proposed_version="1.0.0",
            proposal_timestamp="2026-07-13T12:00:00Z",
            mutation_reason="Test mutation"
        )
        d = proposal.to_dict()
        assert d["persona_id"] == "persona_1"
        assert d["sequence_number"] == 1
        assert d["proposed_version"] == "1.0.0"


class TestStateMutation:
    """Test state mutation creation and properties."""
    
    def test_create_state_mutation(self):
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
        mutation = StateMutation(
            persona_id="persona_1",
            previous_snapshot=prev_snap,
            new_snapshot=new_snap,
            mutation_status=MutationStatus.APPLIED,
            mutation_timestamp=datetime.now(timezone.utc).isoformat(),
            mutation_reason="Envelope execution",
            proposal_id="prop_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0
        )
        assert mutation.persona_id == "persona_1"
        assert mutation.mutation_status == MutationStatus.APPLIED
        assert isinstance(mutation.mutation_id, str)
    
    def test_state_mutation_persona_mismatch(self):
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
            persona_id="persona_2",  # Different persona
            persona_version="1.0.1",
            behaviour_state=state2,
            state_timestamp="2026-07-13T13:00:00Z"
        )
        with pytest.raises(ValueError, match="persona_id must match"):
            StateMutation(
                persona_id="persona_1",
                previous_snapshot=prev_snap,
                new_snapshot=new_snap,
                mutation_status=MutationStatus.APPLIED,
                mutation_timestamp=datetime.now(timezone.utc).isoformat(),
                mutation_reason="Envelope execution",
                proposal_id="prop_1",
                envelope_id="env_1",
                session_id="session_1",
                sequence_number=0
            )
    
    def test_state_mutation_is_atomic(self):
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
        
        applied = StateMutation(
            persona_id="persona_1",
            previous_snapshot=prev_snap,
            new_snapshot=new_snap,
            mutation_status=MutationStatus.APPLIED,
            mutation_timestamp=datetime.now(timezone.utc).isoformat(),
            mutation_reason="Applied",
            proposal_id="prop_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0
        )
        assert applied.is_atomic_state_change() is True
        
        rolled_back = StateMutation(
            persona_id="persona_1",
            previous_snapshot=prev_snap,
            new_snapshot=new_snap,
            mutation_status=MutationStatus.ROLLED_BACK,
            mutation_timestamp=datetime.now(timezone.utc).isoformat(),
            mutation_reason="Rolled back",
            proposal_id="prop_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0
        )
        assert rolled_back.is_atomic_state_change() is True
        
        proposed = StateMutation(
            persona_id="persona_1",
            previous_snapshot=prev_snap,
            new_snapshot=new_snap,
            mutation_status=MutationStatus.PROPOSED,
            mutation_timestamp=datetime.now(timezone.utc).isoformat(),
            mutation_reason="Proposed",
            proposal_id="prop_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0
        )
        assert proposed.is_atomic_state_change() is False
    
    def test_state_mutation_to_dict(self):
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
        mutation = StateMutation(
            persona_id="persona_1",
            previous_snapshot=prev_snap,
            new_snapshot=new_snap,
            mutation_status=MutationStatus.APPLIED,
            mutation_timestamp="2026-07-13T13:30:00Z",
            mutation_reason="Test",
            proposal_id="prop_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0
        )
        d = mutation.to_dict()
        assert d["persona_id"] == "persona_1"
        assert d["mutation_status"] == "APPLIED"
        assert d["sequence_number"] == 0


class TestMutationBuilder:
    """Test mutation builder pattern."""
    
    def test_builder_fluent_chaining(self):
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
        
        mutation = (MutationBuilder()
                   .with_persona_id("persona_1")
                   .with_previous_snapshot(prev_snap)
                   .with_new_snapshot(new_snap)
                   .with_mutation_status(MutationStatus.APPLIED)
                   .with_mutation_timestamp("2026-07-13T13:30:00Z")
                   .with_mutation_reason("Test")
                   .with_proposal_id("prop_1")
                   .with_envelope_id("env_1")
                   .with_session_id("session_1")
                   .with_sequence_number(0)
                   .build())
        
        assert mutation.persona_id == "persona_1"
        assert mutation.mutation_status == MutationStatus.APPLIED
    
    def test_builder_missing_field(self):
        builder = MutationBuilder()
        builder.with_persona_id("persona_1")
        # Missing all other required fields
        with pytest.raises(ValueError, match="Missing required fields"):
            builder.build()
    
    def test_builder_with_reject_reason(self):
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
        
        mutation = (MutationBuilder()
                   .with_persona_id("persona_1")
                   .with_previous_snapshot(prev_snap)
                   .with_new_snapshot(new_snap)
                   .with_mutation_status(MutationStatus.REJECTED)
                   .with_mutation_timestamp("2026-07-13T13:30:00Z")
                   .with_mutation_reason("Rejected")
                   .with_proposal_id("prop_1")
                   .with_envelope_id("env_1")
                   .with_session_id("session_1")
                   .with_sequence_number(0)
                   .with_reject_reason(MutationRejectReason.SEQUENCE_CONFLICT)
                   .build())
        
        assert mutation.reject_reason == MutationRejectReason.SEQUENCE_CONFLICT


class TestMutationValidator:
    """Test mutation validation."""
    
    def test_validate_mutation_atomicity_applied(self):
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
        mutation = StateMutation(
            persona_id="persona_1",
            previous_snapshot=prev_snap,
            new_snapshot=new_snap,
            mutation_status=MutationStatus.APPLIED,
            mutation_timestamp="2026-07-13T13:30:00Z",
            mutation_reason="Test",
            proposal_id="prop_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0
        )
        assert MutationValidator.validate_mutation_atomicity(mutation) is True
    
    def test_validate_persona_consistency(self):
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
        mutation = StateMutation(
            persona_id="persona_1",
            previous_snapshot=prev_snap,
            new_snapshot=new_snap,
            mutation_status=MutationStatus.APPLIED,
            mutation_timestamp="2026-07-13T13:30:00Z",
            mutation_reason="Test",
            proposal_id="prop_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0
        )
        assert MutationValidator.validate_persona_consistency(mutation) is True
    
    def test_validate_version_progression(self):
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
        mutation = StateMutation(
            persona_id="persona_1",
            previous_snapshot=prev_snap,
            new_snapshot=new_snap,
            mutation_status=MutationStatus.APPLIED,
            mutation_timestamp="2026-07-13T13:30:00Z",
            mutation_reason="Test",
            proposal_id="prop_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0
        )
        assert MutationValidator.validate_version_progression(mutation) is True
    
    def test_validate_rejection_consistency(self):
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
        
        # Rejected mutation must have reject_reason
        mutation = StateMutation(
            persona_id="persona_1",
            previous_snapshot=prev_snap,
            new_snapshot=new_snap,
            mutation_status=MutationStatus.REJECTED,
            mutation_timestamp="2026-07-13T13:30:00Z",
            mutation_reason="Conflict",
            proposal_id="prop_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            reject_reason=MutationRejectReason.SEQUENCE_CONFLICT
        )
        assert MutationValidator.validate_rejection_consistency(mutation) is True


@pytest.mark.slow
class TestStateProposalMutationIntegration:
    """Integration tests for proposal and mutation lifecycle."""
    
    def test_proposal_to_mutation_lifecycle(self):
        state1 = BehaviourState(
            intent="old", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.LOW, confidence_bias=ConfidenceBias.CONSERVATIVE
        )
        state2 = BehaviourState(
            intent="new", mode=BehaviourMode.PROACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        
        # Create proposal
        proposal = StateProposal(
            persona_id="persona_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            proposed_behaviour_state=state2,
            proposed_version="1.0.1",
            proposal_timestamp="2026-07-13T12:30:00Z",
            mutation_reason="Execute envelope"
        )
        
        assert proposal.proposal_id is not None
        
        # Create snapshots
        prev_snap = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state1,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        new_snap = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version=proposal.proposed_version,
            behaviour_state=proposal.proposed_behaviour_state,
            state_timestamp="2026-07-13T12:30:00Z",
            mutation_source_envelope_id=proposal.envelope_id
        )
        
        # Apply mutation
        mutation = (MutationBuilder()
                   .with_persona_id(proposal.persona_id)
                   .with_previous_snapshot(prev_snap)
                   .with_new_snapshot(new_snap)
                   .with_mutation_status(MutationStatus.APPLIED)
                   .with_mutation_timestamp("2026-07-13T12:35:00Z")
                   .with_mutation_reason("Envelope executed successfully")
                   .with_proposal_id(proposal.proposal_id)
                   .with_envelope_id(proposal.envelope_id)
                   .with_session_id(proposal.session_id)
                   .with_sequence_number(proposal.sequence_number)
                   .build())
        
        assert mutation.is_atomic_state_change()
        assert MutationValidator.validate_persona_consistency(mutation)
        assert MutationValidator.validate_version_progression(mutation)
