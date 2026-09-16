"""
CEPS 1.0: Cross-Envelope Persona State Contract - State Manager Module

Manages persona state across envelopes with atomic mutation semantics and
rollback support.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, Optional, List, Tuple
import json

from cognition.persona.persona_state_snapshot import PersonaStateSnapshot, BehaviourState
from cognition.persona.persona_state_mutation import (
    StateProposal, StateMutation, MutationStatus, MutationRejectReason,
    MutationBuilder, MutationValidator
)


@dataclass
class PersonaStateRecord:
    """Record of a persona's state history."""
    persona_id: str
    current_snapshot: PersonaStateSnapshot
    mutation_history: List[StateMutation] = field(default_factory=list)
    pending_proposals: Dict[str, StateProposal] = field(default_factory=dict)


class PersonaStateManager:
    """Manages persona state across envelope boundaries with atomic semantics."""
    
    def __init__(self):
        self.state_records: Dict[str, PersonaStateRecord] = {}
        self.envelope_sequence_tracker: Dict[str, int] = {}  # persona_id -> highest applied sequence
        self.mutation_log: List[StateMutation] = []
    
    def register_persona(self, persona_id: str, initial_snapshot: PersonaStateSnapshot) -> None:
        """Register a persona with initial state snapshot."""
        if persona_id in self.state_records:
            raise ValueError(f"Persona {persona_id} already registered")
        self.state_records[persona_id] = PersonaStateRecord(
            persona_id=persona_id,
            current_snapshot=initial_snapshot
        )
        self.envelope_sequence_tracker[persona_id] = -1
    
    def propose_mutation(self, proposal: StateProposal) -> Tuple[bool, Optional[str]]:
        """
        Propose a state mutation from envelope execution.
        Returns (success, error_message).
        """
        persona_id = proposal.persona_id
        if persona_id not in self.state_records:
            return False, f"Persona {persona_id} not registered"
        
        record = self.state_records[persona_id]
        
        # Check sequence number against highest applied
        if proposal.sequence_number <= self.envelope_sequence_tracker.get(persona_id, -1):
            return False, "state_mutation_conflict"
        
        # Store as pending
        record.pending_proposals[proposal.envelope_id] = proposal
        return True, None
    
    def apply_mutation_atomic(self, envelope_id: str, persona_id: str,
                             proposed_behaviour_state: BehaviourState,
                             proposed_version: str,
                             sequence_number: int,
                             mutation_reason: str,
                             session_id: str) -> Tuple[bool, Optional[str]]:
        """
        Apply mutation atomically. Either fully applied or fully rejected.
        Returns (success, error_message).
        """
        if persona_id not in self.state_records:
            return False, f"Persona {persona_id} not registered"
        
        record = self.state_records[persona_id]
        current = record.current_snapshot
        
        # Validate no higher sequence already applied
        if sequence_number <= self.envelope_sequence_tracker.get(persona_id, -1):
            return False, "state_mutation_conflict"
        
        # Build new snapshot
        new_snapshot = PersonaStateSnapshot(
            persona_id=persona_id,
            persona_version=proposed_version,
            behaviour_state=proposed_behaviour_state,
            state_timestamp=datetime.now(timezone.utc).isoformat(),
            mutation_source_envelope_id=envelope_id
        )
        
        # Build mutation record
        builder = MutationBuilder()
        mutation = (builder
                   .with_persona_id(persona_id)
                   .with_previous_snapshot(current)
                   .with_new_snapshot(new_snapshot)
                   .with_mutation_status(MutationStatus.APPLIED)
                   .with_mutation_timestamp(datetime.now(timezone.utc).isoformat())
                   .with_mutation_reason(mutation_reason)
                   .with_proposal_id(record.pending_proposals.get(envelope_id, StateProposal(
                       persona_id=persona_id, envelope_id=envelope_id, session_id=session_id,
                       sequence_number=sequence_number, proposed_behaviour_state=proposed_behaviour_state,
                       proposed_version=proposed_version,
                       proposal_timestamp=datetime.now(timezone.utc).isoformat(),
                       mutation_reason=mutation_reason
                   )).proposal_id)
                   .with_envelope_id(envelope_id)
                   .with_session_id(session_id)
                   .with_sequence_number(sequence_number)
                   .build())
        
        # Atomic application: update all state
        record.current_snapshot = new_snapshot
        record.mutation_history.append(mutation)
        self.mutation_log.append(mutation)
        self.envelope_sequence_tracker[persona_id] = sequence_number
        
        # Remove from pending
        if envelope_id in record.pending_proposals:
            del record.pending_proposals[envelope_id]
        
        return True, None
    
    def rollback_mutation(self, envelope_id: str, persona_id: str,
                         sequence_number: int, session_id: str) -> Tuple[bool, Optional[str]]:
        """
        Rollback a mutation if envelope failed after proposing it.
        Mutation not applied, state unchanged, logged as rolled_back.
        """
        if persona_id not in self.state_records:
            return False, f"Persona {persona_id} not registered"
        
        record = self.state_records[persona_id]
        
        # Get pending proposal if exists
        if envelope_id not in record.pending_proposals:
            # Envelope not in pending - check if already applied
            if self.envelope_sequence_tracker.get(persona_id, -1) >= sequence_number:
                return False, "mutation_already_applied"
            return True, None  # Already rolled back or never proposed
        
        proposal = record.pending_proposals[envelope_id]
        
        # Create rolled-back mutation record (state unchanged)
        builder = MutationBuilder()
        mutation = (builder
                   .with_persona_id(persona_id)
                   .with_previous_snapshot(record.current_snapshot)
                   .with_new_snapshot(record.current_snapshot)  # No change
                   .with_mutation_status(MutationStatus.ROLLED_BACK)
                   .with_mutation_timestamp(datetime.now(timezone.utc).isoformat())
                   .with_mutation_reason(f"Envelope {envelope_id} failed")
                   .with_proposal_id(proposal.proposal_id)
                   .with_envelope_id(envelope_id)
                   .with_session_id(session_id)
                   .with_sequence_number(sequence_number)
                   .build())
        
        # Log rollback
        record.mutation_history.append(mutation)
        self.mutation_log.append(mutation)
        
        # Remove from pending
        del record.pending_proposals[envelope_id]
        
        return True, None
    
    def get_current_snapshot(self, persona_id: str) -> Optional[PersonaStateSnapshot]:
        """Get current state snapshot for persona."""
        if persona_id not in self.state_records:
            return None
        return self.state_records[persona_id].current_snapshot
    
    def get_mutation_history(self, persona_id: str) -> List[StateMutation]:
        """Get mutation history for persona."""
        if persona_id not in self.state_records:
            return []
        return self.state_records[persona_id].mutation_history.copy()
    
    def get_pending_proposals(self, persona_id: str) -> Dict[str, StateProposal]:
        """Get pending proposals for persona."""
        if persona_id not in self.state_records:
            return {}
        return self.state_records[persona_id].pending_proposals.copy()
    
    def get_highest_applied_sequence(self, persona_id: str) -> int:
        """Get highest applied sequence number for persona."""
        return self.envelope_sequence_tracker.get(persona_id, -1)
    
    def validate_mutation_sequence(self, persona_id: str, sequence_number: int) -> bool:
        """Validate sequence number is higher than highest applied."""
        return sequence_number > self.envelope_sequence_tracker.get(persona_id, -1)
    
    def get_full_mutation_log(self) -> List[StateMutation]:
        """Get complete mutation log across all personas."""
        return self.mutation_log.copy()


class DeterministicStateEvolution:
    """Ensures deterministic state evolution following CEPS 1.0 rules."""
    
    @staticmethod
    def compute_semantic_version_increment(current_version: str, major: bool = False,
                                          minor: bool = False) -> str:
        """
        Compute next semantic version deterministically.
        Format: x.y.z where x is major, y is minor, z is patch.
        """
        if not '.' in current_version:
            raise ValueError("Version must be semantic format (x.y.z)")
        
        parts = current_version.split('.')
        if len(parts) != 3:
            raise ValueError("Version must have exactly 3 parts")
        
        x, y, z = int(parts[0]), int(parts[1]), int(parts[2])
        
        if major:
            x += 1
            y = 0
            z = 0
        elif minor:
            y += 1
            z = 0
        else:
            z += 1
        
        return f"{x}.{y}.{z}"
    
    @staticmethod
    def validate_state_evolution_consistency(current_state: BehaviourState,
                                            proposed_state: BehaviourState) -> bool:
        """Validate proposed state follows CEIT-2.2 invariants."""
        # Behaviour state can change freely (mode, risk_level, confidence_bias)
        # But intent must be non-empty
        if not proposed_state.intent or len(proposed_state.intent) == 0:
            return False
        return True
    
    @staticmethod
    def compute_replay_consistency_key(snapshot: PersonaStateSnapshot) -> str:
        """
        Compute deterministic key for replay verification.
        Requires persona_version equality for replay.
        """
        return f"{snapshot.persona_id}:{snapshot.persona_version}:{snapshot.state_timestamp}"
