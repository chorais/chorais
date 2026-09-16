"""
CEPS 1.0: Cross-Envelope Persona State Contract - Conflict Resolution Module

Detects and resolves concurrent envelope conflicts using sequence number ordering.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Dict, Optional, List, Tuple
import json

from cognition.persona.persona_state_snapshot import PersonaStateSnapshot
from cognition.persona.persona_state_mutation import (
    StateProposal, StateMutation, MutationStatus, MutationRejectReason
)


class ConflictType(Enum):
    """Types of state mutation conflicts."""
    SEQUENCE_ORDERING = "SEQUENCE_ORDERING"
    CONCURRENT_MUTATION = "CONCURRENT_MUTATION"
    SAFETY_LEVEL_BYPASS = "SAFETY_LEVEL_BYPASS"
    INVARIANT_VIOLATION = "INVARIANT_VIOLATION"


@dataclass
class ConflictRecord:
    """Record of a detected conflict between envelopes."""
    conflict_id: str = field(default_factory=lambda: str(__import__('uuid').uuid4()))
    conflict_type: ConflictType = ConflictType.SEQUENCE_ORDERING
    persona_id: str = ""
    conflicting_envelope_ids: List[str] = field(default_factory=list)
    winning_envelope_id: Optional[str] = None
    losing_envelope_ids: List[str] = field(default_factory=list)
    conflict_timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    resolution_strategy: str = "lowest_sequence_number_wins"
    details: Dict = field(default_factory=dict)
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            "conflict_id": self.conflict_id,
            "conflict_type": self.conflict_type.value,
            "persona_id": self.persona_id,
            "conflicting_envelope_ids": self.conflicting_envelope_ids,
            "winning_envelope_id": self.winning_envelope_id,
            "losing_envelope_ids": self.losing_envelope_ids,
            "conflict_timestamp": self.conflict_timestamp,
            "resolution_strategy": self.resolution_strategy,
            "details": self.details
        }


@dataclass
class EnvelopeOrderingKey:
    """Envelope ordering key for conflict resolution."""
    session_id: str
    sequence_number: int
    envelope_id: str
    
    def __lt__(self, other: "EnvelopeOrderingKey") -> bool:
        """Lower sequence number wins in conflicts."""
        if self.session_id != other.session_id:
            return self.session_id < other.session_id
        return self.sequence_number < other.sequence_number
    
    def __le__(self, other: "EnvelopeOrderingKey") -> bool:
        return self < other or self == other
    
    def __eq__(self, other: "EnvelopeOrderingKey") -> bool:
        return (self.session_id == other.session_id and
                self.sequence_number == other.sequence_number)


class ConflictDetector:
    """Detects conflicts between concurrent envelope mutations."""
    
    def __init__(self):
        self.pending_envelopes: Dict[str, EnvelopeOrderingKey] = {}  # envelope_id -> ordering key
        self.conflict_log: List[ConflictRecord] = []
    
    def register_envelope(self, envelope_id: str, session_id: str, sequence_number: int) -> None:
        """Register envelope for conflict tracking."""
        self.pending_envelopes[envelope_id] = EnvelopeOrderingKey(
            session_id=session_id,
            sequence_number=sequence_number,
            envelope_id=envelope_id
        )
    
    def detect_conflicts(self, persona_id: str, new_envelope_id: str,
                        new_session_id: str, new_sequence_number: int,
                        existing_proposals: Dict[str, StateProposal]) -> Optional[ConflictRecord]:
        """
        Detect if new envelope conflicts with existing proposals for same persona.
        Returns conflict record if detected, None otherwise.
        """
        if not existing_proposals:
            return None
        
        conflicting_envelopes = []
        for envelope_id, proposal in existing_proposals.items():
            # Same session + higher sequence = conflict
            if (proposal.session_id == new_session_id and
                proposal.sequence_number > new_sequence_number):
                conflicting_envelopes.append(envelope_id)
        
        if not conflicting_envelopes:
            return None
        
        # Conflict detected: existing higher-sequence proposals
        conflict = ConflictRecord(
            conflict_type=ConflictType.SEQUENCE_ORDERING,
            persona_id=persona_id,
            conflicting_envelope_ids=[new_envelope_id] + conflicting_envelopes,
            winning_envelope_id=new_envelope_id,  # Lower sequence wins
            losing_envelope_ids=conflicting_envelopes,
            resolution_strategy="lowest_sequence_number_wins",
            details={
                "new_envelope_sequence": new_sequence_number,
                "conflicting_sequences": [existing_proposals[eid].sequence_number
                                         for eid in conflicting_envelopes]
            }
        )
        
        self.conflict_log.append(conflict)
        return conflict
    
    def detect_concurrent_mutations(self, persona_id: str,
                                   recent_mutations: List[StateMutation]) -> List[ConflictRecord]:
        """Detect multiple concurrent mutations for same persona."""
        conflicts = []
        
        if len(recent_mutations) < 2:
            return conflicts
        
        # Group by session
        by_session: Dict[str, List[StateMutation]] = {}
        for mut in recent_mutations:
            if mut.session_id not in by_session:
                by_session[mut.session_id] = []
            by_session[mut.session_id].append(mut)
        
        # Detect multiple mutations in same session
        for session_id, mutations in by_session.items():
            if len(mutations) > 1:
                sorted_muts = sorted(mutations, key=lambda m: m.sequence_number)
                winner = sorted_muts[0]
                losers = sorted_muts[1:]
                
                conflict = ConflictRecord(
                    conflict_type=ConflictType.CONCURRENT_MUTATION,
                    persona_id=persona_id,
                    conflicting_envelope_ids=[m.envelope_id for m in mutations],
                    winning_envelope_id=winner.envelope_id,
                    losing_envelope_ids=[m.envelope_id for m in losers],
                    resolution_strategy="lowest_sequence_number_wins",
                    details={
                        "session_id": session_id,
                        "mutation_count": len(mutations)
                    }
                )
                conflicts.append(conflict)
                self.conflict_log.append(conflict)
        
        return conflicts
    
    def unregister_envelope(self, envelope_id: str) -> None:
        """Remove envelope from pending tracking."""
        if envelope_id in self.pending_envelopes:
            del self.pending_envelopes[envelope_id]


class ConflictResolver:
    """Resolves detected conflicts according to CEPS 1.0 ordering rules."""
    
    @staticmethod
    def resolve_sequence_conflict(conflicting_envelopes: Dict[str, Tuple[str, int]]) -> Tuple[str, List[str]]:
        """
        Resolve sequence conflict by selecting lowest sequence number winner.
        Returns (winning_envelope_id, [losing_envelope_ids]).
        conflicting_envelopes: {envelope_id: (session_id, sequence_number)}
        """
        if not conflicting_envelopes:
            raise ValueError("No conflicting envelopes to resolve")
        
        # Sort by sequence number, then by envelope_id for determinism
        sorted_envelopes = sorted(
            conflicting_envelopes.items(),
            key=lambda x: (x[1][1], x[0])  # Sort by sequence number, then envelope_id
        )
        
        winner = sorted_envelopes[0][0]
        losers = [env[0] for env in sorted_envelopes[1:]]
        
        return winner, losers
    
    @staticmethod
    def reject_higher_sequence_mutations(highest_applied_sequence: int,
                                        proposed_sequence: int) -> bool:
        """
        Reject mutations with sequence_number <= highest_applied_sequence.
        Returns True if should reject, False if should allow.
        """
        return proposed_sequence <= highest_applied_sequence
    
    @staticmethod
    def enforce_ordering_constraint(ordering_keys: List[EnvelopeOrderingKey]) -> List[str]:
        """
        Given a list of envelopes with ordering keys, return ordered list of envelope IDs
        from lowest (first) to highest (last) sequence number.
        """
        sorted_keys = sorted(ordering_keys)
        return [key.envelope_id for key in sorted_keys]


class ConflictAuditTrail:
    """Maintains audit trail of all conflicts and resolutions."""
    
    def __init__(self):
        self.conflict_records: List[ConflictRecord] = []
    
    def record_conflict(self, conflict: ConflictRecord) -> None:
        """Record a detected conflict."""
        self.conflict_records.append(conflict)
    
    def record_resolution(self, conflict: ConflictRecord, winning_envelope_id: str,
                         rejected_envelope_ids: List[str]) -> None:
        """Record conflict resolution."""
        conflict.winning_envelope_id = winning_envelope_id
        conflict.losing_envelope_ids = rejected_envelope_ids
    
    def get_conflicts_for_persona(self, persona_id: str) -> List[ConflictRecord]:
        """Get all conflicts for a specific persona."""
        return [c for c in self.conflict_records if c.persona_id == persona_id]
    
    def get_conflict_count(self) -> int:
        """Get total conflict count."""
        return len(self.conflict_records)
    
    def get_audit_trail(self) -> List[Dict]:
        """Get complete audit trail as list of dicts."""
        return [c.to_dict() for c in self.conflict_records]
    
    def clear_records(self) -> None:
        """Clear all records (for testing)."""
        self.conflict_records.clear()


class ConflictValidator:
    """Validates conflict detection and resolution."""
    
    @staticmethod
    def validate_conflict_detection(conflict: ConflictRecord) -> bool:
        """Validate conflict record is well-formed."""
        if not conflict.persona_id or not conflict.conflicting_envelope_ids:
            return False
        if len(conflict.conflicting_envelope_ids) < 2:
            return False
        return True
    
    @staticmethod
    def validate_ordering_resolution(winning_envelope: EnvelopeOrderingKey,
                                    losing_envelopes: List[EnvelopeOrderingKey]) -> bool:
        """Validate resolution follows ordering rules."""
        for loser in losing_envelopes:
            if winning_envelope > loser:
                return False
        return True
    
    @staticmethod
    def validate_sequence_monotonicity(sequences: List[int]) -> bool:
        """Validate sequence numbers are strictly increasing."""
        for i in range(len(sequences) - 1):
            if sequences[i] >= sequences[i + 1]:
                return False
        return True
