"""
CEPS 1.0: Cross-Envelope Persona State Contract - State Mutation Module

Defines mutation proposal and application semantics with atomic all-or-nothing
semantics and comprehensive audit trail.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Dict, Optional, Any, List
import json
import uuid

from cognition.persona.persona_state_snapshot import PersonaStateSnapshot, BehaviourState


class MutationStatus(Enum):
    """Status of a state mutation."""
    PROPOSED = "PROPOSED"
    APPLIED = "APPLIED"
    ROLLED_BACK = "ROLLED_BACK"
    REJECTED = "REJECTED"


class MutationRejectReason(Enum):
    """Reasons for mutation rejection."""
    SEQUENCE_CONFLICT = "SEQUENCE_CONFLICT"
    INVARIANT_VIOLATION = "INVARIANT_VIOLATION"
    SAFETY_VIOLATION = "SAFETY_VIOLATION"
    ENVELOPE_FAILED = "ENVELOPE_FAILED"
    CONCURRENT_CONFLICT = "CONCURRENT_CONFLICT"
    VALIDATION_ERROR = "VALIDATION_ERROR"


@dataclass
class StateProposal:
    """Proposed state mutation from envelope execution."""
    persona_id: str
    envelope_id: str
    session_id: str
    sequence_number: int
    proposed_behaviour_state: BehaviourState
    proposed_version: str
    proposal_timestamp: str  # ISO-8601
    mutation_reason: str
    proposal_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    
    def __post_init__(self):
        if not isinstance(self.persona_id, str) or len(self.persona_id) == 0:
            raise ValueError("persona_id must be non-empty string")
        if not isinstance(self.envelope_id, str) or len(self.envelope_id) == 0:
            raise ValueError("envelope_id must be non-empty string")
        if not isinstance(self.session_id, str) or len(self.session_id) == 0:
            raise ValueError("session_id must be non-empty string")
        if not isinstance(self.sequence_number, int) or self.sequence_number < 0:
            raise ValueError("sequence_number must be non-negative integer")
        if not isinstance(self.proposed_behaviour_state, BehaviourState):
            raise ValueError("proposed_behaviour_state must be BehaviourState instance")
        if not isinstance(self.proposed_version, str) or len(self.proposed_version) == 0:
            raise ValueError("proposed_version must be non-empty string")
        if not isinstance(self.proposal_timestamp, str) or len(self.proposal_timestamp) == 0:
            raise ValueError("proposal_timestamp must be non-empty ISO-8601 string")
        if not isinstance(self.mutation_reason, str) or len(self.mutation_reason) == 0:
            raise ValueError("mutation_reason must be non-empty string")
        self.proposal_id = str(self.proposal_id)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "persona_id": self.persona_id,
            "envelope_id": self.envelope_id,
            "session_id": self.session_id,
            "sequence_number": self.sequence_number,
            "proposed_behaviour_state": self.proposed_behaviour_state.to_dict(),
            "proposed_version": self.proposed_version,
            "proposal_timestamp": self.proposal_timestamp,
            "mutation_reason": self.mutation_reason,
            "proposal_id": self.proposal_id
        }


@dataclass
class StateMutation:
    """Applied state mutation with full audit trail."""
    persona_id: str
    previous_snapshot: PersonaStateSnapshot
    new_snapshot: PersonaStateSnapshot
    mutation_status: MutationStatus
    mutation_timestamp: str  # ISO-8601
    mutation_reason: str
    proposal_id: str
    envelope_id: str
    session_id: str
    sequence_number: int
    reject_reason: Optional[MutationRejectReason] = None
    mutation_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    
    def __post_init__(self):
        if not isinstance(self.persona_id, str) or len(self.persona_id) == 0:
            raise ValueError("persona_id must be non-empty string")
        if not isinstance(self.previous_snapshot, PersonaStateSnapshot):
            raise ValueError("previous_snapshot must be PersonaStateSnapshot instance")
        if not isinstance(self.new_snapshot, PersonaStateSnapshot):
            raise ValueError("new_snapshot must be PersonaStateSnapshot instance")
        if not isinstance(self.mutation_status, MutationStatus):
            raise ValueError("mutation_status must be MutationStatus enum")
        if self.previous_snapshot.persona_id != self.new_snapshot.persona_id:
            raise ValueError("persona_id must match across snapshots")
        self.mutation_id = str(self.mutation_id)
    
    def is_atomic_state_change(self) -> bool:
        """Verify mutation represents atomic all-or-nothing state change."""
        return self.mutation_status in [MutationStatus.APPLIED, MutationStatus.ROLLED_BACK]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "persona_id": self.persona_id,
            "previous_snapshot": self.previous_snapshot.to_dict(),
            "new_snapshot": self.new_snapshot.to_dict(),
            "mutation_status": self.mutation_status.value,
            "mutation_timestamp": self.mutation_timestamp,
            "mutation_reason": self.mutation_reason,
            "proposal_id": self.proposal_id,
            "envelope_id": self.envelope_id,
            "session_id": self.session_id,
            "sequence_number": self.sequence_number,
            "reject_reason": self.reject_reason.value if self.reject_reason else None,
            "mutation_id": self.mutation_id
        }


class MutationBuilder:
    """Fluent builder for constructing state mutations."""
    
    def __init__(self):
        self.persona_id: Optional[str] = None
        self.previous_snapshot: Optional[PersonaStateSnapshot] = None
        self.new_snapshot: Optional[PersonaStateSnapshot] = None
        self.mutation_status: Optional[MutationStatus] = None
        self.mutation_timestamp: Optional[str] = None
        self.mutation_reason: Optional[str] = None
        self.proposal_id: Optional[str] = None
        self.envelope_id: Optional[str] = None
        self.session_id: Optional[str] = None
        self.sequence_number: Optional[int] = None
        self.reject_reason: Optional[MutationRejectReason] = None
    
    def with_persona_id(self, persona_id: str) -> "MutationBuilder":
        self.persona_id = persona_id
        return self
    
    def with_previous_snapshot(self, snapshot: PersonaStateSnapshot) -> "MutationBuilder":
        self.previous_snapshot = snapshot
        return self
    
    def with_new_snapshot(self, snapshot: PersonaStateSnapshot) -> "MutationBuilder":
        self.new_snapshot = snapshot
        return self
    
    def with_mutation_status(self, status: MutationStatus) -> "MutationBuilder":
        self.mutation_status = status
        return self
    
    def with_mutation_timestamp(self, timestamp: str) -> "MutationBuilder":
        self.mutation_timestamp = timestamp
        return self
    
    def with_mutation_reason(self, reason: str) -> "MutationBuilder":
        self.mutation_reason = reason
        return self
    
    def with_proposal_id(self, proposal_id: str) -> "MutationBuilder":
        self.proposal_id = proposal_id
        return self
    
    def with_envelope_id(self, envelope_id: str) -> "MutationBuilder":
        self.envelope_id = envelope_id
        return self
    
    def with_session_id(self, session_id: str) -> "MutationBuilder":
        self.session_id = session_id
        return self
    
    def with_sequence_number(self, seq: int) -> "MutationBuilder":
        self.sequence_number = seq
        return self
    
    def with_reject_reason(self, reason: MutationRejectReason) -> "MutationBuilder":
        self.reject_reason = reason
        return self
    
    def build(self) -> StateMutation:
        if not all([self.persona_id, self.previous_snapshot, self.new_snapshot,
                   self.mutation_status, self.mutation_timestamp, self.mutation_reason,
                   self.proposal_id, self.envelope_id, self.session_id,
                   self.sequence_number is not None]):
            raise ValueError("Missing required fields for mutation build")
        return StateMutation(
            persona_id=self.persona_id,
            previous_snapshot=self.previous_snapshot,
            new_snapshot=self.new_snapshot,
            mutation_status=self.mutation_status,
            mutation_timestamp=self.mutation_timestamp,
            mutation_reason=self.mutation_reason,
            proposal_id=self.proposal_id,
            envelope_id=self.envelope_id,
            session_id=self.session_id,
            sequence_number=self.sequence_number,
            reject_reason=self.reject_reason
        )


class MutationValidator:
    """Validates state mutations against CEPS 1.0 requirements."""
    
    @staticmethod
    def validate_mutation_atomicity(mutation: StateMutation) -> bool:
        """Validate mutation represents atomic state change."""
        return mutation.is_atomic_state_change()
    
    @staticmethod
    def validate_persona_consistency(mutation: StateMutation) -> bool:
        """Validate persona_id consistent across mutation."""
        return (mutation.persona_id == mutation.previous_snapshot.persona_id and
                mutation.persona_id == mutation.new_snapshot.persona_id)
    
    @staticmethod
    def validate_version_progression(mutation: StateMutation) -> bool:
        """Validate version progresses from previous to new snapshot."""
        prev_version = mutation.previous_snapshot.persona_version
        new_version = mutation.new_snapshot.persona_version
        # New version must be different from previous (represents change)
        return new_version != prev_version
    
    @staticmethod
    def validate_timestamp_progression(mutation: StateMutation) -> bool:
        """Validate timestamps progress correctly."""
        prev_ts = datetime.fromisoformat(mutation.previous_snapshot.state_timestamp.replace('Z', '+00:00'))
        new_ts = datetime.fromisoformat(mutation.new_snapshot.state_timestamp.replace('Z', '+00:00'))
        mut_ts = datetime.fromisoformat(mutation.mutation_timestamp.replace('Z', '+00:00'))
        return prev_ts <= new_ts <= mut_ts
    
    @staticmethod
    def validate_rejection_consistency(mutation: StateMutation) -> bool:
        """Validate rejection state is consistent."""
        if mutation.mutation_status == MutationStatus.REJECTED:
            return mutation.reject_reason is not None
        if mutation.mutation_status != MutationStatus.REJECTED:
            return mutation.reject_reason is None
        return True
