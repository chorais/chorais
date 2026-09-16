"""
Test suite for persona_state_manager.py - CEPS 1.0 state manager.
"""

import pytest
from datetime import datetime, timezone

from cognition.persona.persona_state_snapshot import (
    BehaviourMode, RiskLevel, ConfidenceBias, BehaviourState, PersonaStateSnapshot
)
from cognition.persona.persona_state_mutation import StateProposal, MutationStatus
from cognition.persona.persona_state_manager import (
    PersonaStateManager, PersonaStateRecord, DeterministicStateEvolution
)


class TestPersonaStateManager:
    """Test persona state manager core functionality."""
    
    def test_register_persona(self):
        manager = PersonaStateManager()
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
        
        manager.register_persona("persona_1", snapshot)
        assert "persona_1" in manager.state_records
        assert manager.get_highest_applied_sequence("persona_1") == -1
    
    def test_register_duplicate_persona(self):
        manager = PersonaStateManager()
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
        
        manager.register_persona("persona_1", snapshot)
        with pytest.raises(ValueError, match="already registered"):
            manager.register_persona("persona_1", snapshot)
    
    def test_propose_mutation_valid(self):
        manager = PersonaStateManager()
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
        manager.register_persona("persona_1", snapshot)
        
        proposal = StateProposal(
            persona_id="persona_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            proposed_behaviour_state=state,
            proposed_version="1.0.1",
            proposal_timestamp="2026-07-13T12:30:00Z",
            mutation_reason="Test"
        )
        
        success, error = manager.propose_mutation(proposal)
        assert success is True
        assert error is None
    
    def test_propose_mutation_unregistered_persona(self):
        manager = PersonaStateManager()
        state = BehaviourState(
            intent="test", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        proposal = StateProposal(
            persona_id="unknown_persona",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            proposed_behaviour_state=state,
            proposed_version="1.0.1",
            proposal_timestamp="2026-07-13T12:30:00Z",
            mutation_reason="Test"
        )
        
        success, error = manager.propose_mutation(proposal)
        assert success is False
        assert "not registered" in error
    
    def test_propose_mutation_sequence_conflict(self):
        manager = PersonaStateManager()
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
        manager.register_persona("persona_1", snapshot)
        
        # Apply mutation at sequence 0
        manager.envelope_sequence_tracker["persona_1"] = 0
        
        # Try to propose at same sequence
        proposal = StateProposal(
            persona_id="persona_1",
            envelope_id="env_2",
            session_id="session_1",
            sequence_number=0,
            proposed_behaviour_state=state,
            proposed_version="1.0.1",
            proposal_timestamp="2026-07-13T12:30:00Z",
            mutation_reason="Test"
        )
        
        success, error = manager.propose_mutation(proposal)
        assert success is False
        assert "conflict" in error
    
    def test_apply_mutation_atomic(self):
        manager = PersonaStateManager()
        state1 = BehaviourState(
            intent="old", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.LOW, confidence_bias=ConfidenceBias.CONSERVATIVE
        )
        state2 = BehaviourState(
            intent="new", mode=BehaviourMode.PROACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        snapshot = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state1,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        manager.register_persona("persona_1", snapshot)
        
        success, error = manager.apply_mutation_atomic(
            envelope_id="env_1",
            persona_id="persona_1",
            proposed_behaviour_state=state2,
            proposed_version="1.0.1",
            sequence_number=0,
            mutation_reason="Test apply",
            session_id="session_1"
        )
        
        assert success is True
        assert error is None
        assert manager.get_highest_applied_sequence("persona_1") == 0
        
        current = manager.get_current_snapshot("persona_1")
        assert current.persona_version == "1.0.1"
    
    def test_rollback_mutation_pending(self):
        manager = PersonaStateManager()
        state1 = BehaviourState(
            intent="old", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.LOW, confidence_bias=ConfidenceBias.CONSERVATIVE
        )
        state2 = BehaviourState(
            intent="new", mode=BehaviourMode.PROACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        snapshot = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state1,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        manager.register_persona("persona_1", snapshot)
        
        # Propose mutation
        proposal = StateProposal(
            persona_id="persona_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            proposed_behaviour_state=state2,
            proposed_version="1.0.1",
            proposal_timestamp="2026-07-13T12:30:00Z",
            mutation_reason="Test"
        )
        manager.propose_mutation(proposal)
        
        # Rollback
        success, error = manager.rollback_mutation(
            envelope_id="env_1",
            persona_id="persona_1",
            sequence_number=0,
            session_id="session_1"
        )
        
        assert success is True
        # State should remain unchanged
        current = manager.get_current_snapshot("persona_1")
        assert current.persona_version == "1.0.0"
    
    def test_get_current_snapshot(self):
        manager = PersonaStateManager()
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
        manager.register_persona("persona_1", snapshot)
        
        current = manager.get_current_snapshot("persona_1")
        assert current is not None
        assert current.persona_version == "1.0.0"
    
    def test_get_mutation_history(self):
        manager = PersonaStateManager()
        state1 = BehaviourState(
            intent="old", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.LOW, confidence_bias=ConfidenceBias.CONSERVATIVE
        )
        state2 = BehaviourState(
            intent="new", mode=BehaviourMode.PROACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        snapshot = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state1,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        manager.register_persona("persona_1", snapshot)
        
        manager.apply_mutation_atomic(
            envelope_id="env_1",
            persona_id="persona_1",
            proposed_behaviour_state=state2,
            proposed_version="1.0.1",
            sequence_number=0,
            mutation_reason="Test",
            session_id="session_1"
        )
        
        history = manager.get_mutation_history("persona_1")
        assert len(history) == 1
        assert history[0].mutation_status == MutationStatus.APPLIED
    
    def test_get_pending_proposals(self):
        manager = PersonaStateManager()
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
        manager.register_persona("persona_1", snapshot)
        
        proposal = StateProposal(
            persona_id="persona_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            proposed_behaviour_state=state,
            proposed_version="1.0.1",
            proposal_timestamp="2026-07-13T12:30:00Z",
            mutation_reason="Test"
        )
        manager.propose_mutation(proposal)
        
        pending = manager.get_pending_proposals("persona_1")
        assert "env_1" in pending
    
    def test_validate_mutation_sequence(self):
        manager = PersonaStateManager()
        manager.envelope_sequence_tracker["persona_1"] = 0
        
        assert manager.validate_mutation_sequence("persona_1", 1) is True
        assert manager.validate_mutation_sequence("persona_1", 0) is False
        assert manager.validate_mutation_sequence("persona_1", -1) is False


class TestDeterministicStateEvolution:
    """Test deterministic state evolution."""
    
    def test_compute_semantic_version_patch(self):
        new_version = DeterministicStateEvolution.compute_semantic_version_increment("1.0.0", major=False, minor=False)
        assert new_version == "1.0.1"
    
    def test_compute_semantic_version_minor(self):
        new_version = DeterministicStateEvolution.compute_semantic_version_increment("1.0.5", major=False, minor=True)
        assert new_version == "1.1.0"
    
    def test_compute_semantic_version_major(self):
        new_version = DeterministicStateEvolution.compute_semantic_version_increment("1.5.3", major=True, minor=False)
        assert new_version == "2.0.0"
    
    def test_compute_semantic_version_invalid_format(self):
        with pytest.raises(ValueError):
            DeterministicStateEvolution.compute_semantic_version_increment("1.0", major=False, minor=False)
    
    def test_validate_state_evolution_consistency_valid(self):
        state1 = BehaviourState(
            intent="intent_1", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.LOW, confidence_bias=ConfidenceBias.CONSERVATIVE
        )
        state2 = BehaviourState(
            intent="intent_2", mode=BehaviourMode.PROACTIVE,
            risk_level=RiskLevel.HIGH, confidence_bias=ConfidenceBias.AGGRESSIVE
        )
        
        assert DeterministicStateEvolution.validate_state_evolution_consistency(state1, state2) is True
    
    def test_validate_state_evolution_consistency_invalid(self):
        # Test that empty intent in state2 raises error during construction
        state1 = BehaviourState(
            intent="intent_1", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.LOW, confidence_bias=ConfidenceBias.CONSERVATIVE
        )
        
        # Should raise ValueError because of empty intent
        with pytest.raises(ValueError, match="intent must be non-empty"):
            state2 = BehaviourState(
                intent="", mode=BehaviourMode.PROACTIVE,
                risk_level=RiskLevel.HIGH, confidence_bias=ConfidenceBias.AGGRESSIVE
            )
    
    def test_compute_replay_consistency_key(self):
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
        
        key = DeterministicStateEvolution.compute_replay_consistency_key(snapshot)
        assert "persona_1" in key
        assert "1.0.0" in key


@pytest.mark.slow
class TestPersonaStateManagerIntegration:
    """Integration tests for complete state manager lifecycle."""
    
    def test_multi_envelope_sequence_ordering(self):
        manager = PersonaStateManager()
        state1 = BehaviourState(
            intent="s1", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.LOW, confidence_bias=ConfidenceBias.CONSERVATIVE
        )
        state2 = BehaviourState(
            intent="s2", mode=BehaviourMode.PROACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        state3 = BehaviourState(
            intent="s3", mode=BehaviourMode.DEFENSIVE,
            risk_level=RiskLevel.HIGH, confidence_bias=ConfidenceBias.AGGRESSIVE
        )
        
        initial = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state1,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        manager.register_persona("persona_1", initial)
        
        # Apply sequence 0
        manager.apply_mutation_atomic(
            envelope_id="env_1",
            persona_id="persona_1",
            proposed_behaviour_state=state2,
            proposed_version="1.0.1",
            sequence_number=0,
            mutation_reason="Env 1",
            session_id="session_1"
        )
        
        # Apply sequence 1
        manager.apply_mutation_atomic(
            envelope_id="env_2",
            persona_id="persona_1",
            proposed_behaviour_state=state3,
            proposed_version="1.0.2",
            sequence_number=1,
            mutation_reason="Env 2",
            session_id="session_1"
        )
        
        assert manager.get_highest_applied_sequence("persona_1") == 1
        history = manager.get_mutation_history("persona_1")
        assert len(history) == 2
    
    def test_rollback_with_history_preservation(self):
        manager = PersonaStateManager()
        state1 = BehaviourState(
            intent="s1", mode=BehaviourMode.REACTIVE,
            risk_level=RiskLevel.LOW, confidence_bias=ConfidenceBias.CONSERVATIVE
        )
        state2 = BehaviourState(
            intent="s2", mode=BehaviourMode.PROACTIVE,
            risk_level=RiskLevel.MEDIUM, confidence_bias=ConfidenceBias.MODERATE
        )
        
        initial = PersonaStateSnapshot(
            persona_id="persona_1",
            persona_version="1.0.0",
            behaviour_state=state1,
            state_timestamp="2026-07-13T12:00:00Z"
        )
        manager.register_persona("persona_1", initial)
        
        # Propose mutation
        proposal = StateProposal(
            persona_id="persona_1",
            envelope_id="env_1",
            session_id="session_1",
            sequence_number=0,
            proposed_behaviour_state=state2,
            proposed_version="1.0.1",
            proposal_timestamp="2026-07-13T12:30:00Z",
            mutation_reason="Test"
        )
        manager.propose_mutation(proposal)
        
        # Rollback
        manager.rollback_mutation("env_1", "persona_1", 0, "session_1")
        
        # State unchanged, but rollback logged
        history = manager.get_mutation_history("persona_1")
        assert len(history) == 1
        assert history[0].mutation_status == MutationStatus.ROLLED_BACK
        assert history[0].previous_snapshot.persona_version == "1.0.0"
        assert history[0].new_snapshot.persona_version == "1.0.0"
