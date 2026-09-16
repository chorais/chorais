"""
CEPS 1.0: Cross-Envelope Persona State Contract - Audit Module

Integrates persona state mutations with EE-1.0 execution envelope audit logging
and compliance requirements.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Dict, Optional, List, Any
import json

from cognition.persona.persona_state_snapshot import PersonaStateSnapshot
from cognition.persona.persona_state_mutation import StateMutation, MutationStatus
from cognition.persona.persona_state_conflict import ConflictRecord


class AuditEventType(Enum):
    """Types of audit events in state mutation lifecycle."""
    MUTATION_PROPOSED = "MUTATION_PROPOSED"
    MUTATION_APPLIED = "MUTATION_APPLIED"
    MUTATION_ROLLED_BACK = "MUTATION_ROLLED_BACK"
    MUTATION_REJECTED = "MUTATION_REJECTED"
    CONFLICT_DETECTED = "CONFLICT_DETECTED"
    CONFLICT_RESOLVED = "CONFLICT_RESOLVED"
    VERSION_INCREMENTED = "VERSION_INCREMENTED"
    STATE_RESTORED = "STATE_RESTORED"


@dataclass
class StateMutationLogEntry:
    """EE-1.0 state_mutation_log entry."""
    memory_id: str  # persona_state_mutation_{mutation_id}
    persona_id: str
    mutation_id: str
    envelope_id: str
    session_id: str
    sequence_number: int
    previous_version: str
    new_version: str
    mutation_status: str  # APPLIED, ROLLED_BACK, REJECTED
    mutation_reason: str
    timestamp: str  # ISO-8601
    success: bool
    error_reason: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "memory_id": self.memory_id,
            "persona_id": self.persona_id,
            "mutation_id": self.mutation_id,
            "envelope_id": self.envelope_id,
            "session_id": self.session_id,
            "sequence_number": self.sequence_number,
            "previous_version": self.previous_version,
            "new_version": self.new_version,
            "mutation_status": self.mutation_status,
            "mutation_reason": self.mutation_reason,
            "timestamp": self.timestamp,
            "success": self.success,
            "error_reason": self.error_reason
        }


@dataclass
class PersonaVersionLogEntry:
    """EE-1.0 persona_version_log entry."""
    memory_id: str  # persona_version_{persona_id}
    persona_id: str
    new_version: str
    version_increment_type: str  # MAJOR, MINOR, PATCH, HASH
    change_reason: str
    timestamp: str  # ISO-8601
    affecting_envelope_id: str
    deterministic: bool  # True if version computed deterministically
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "memory_id": self.memory_id,
            "persona_id": self.persona_id,
            "new_version": self.new_version,
            "version_increment_type": self.version_increment_type,
            "change_reason": self.change_reason,
            "timestamp": self.timestamp,
            "affecting_envelope_id": self.affecting_envelope_id,
            "deterministic": self.deterministic
        }


@dataclass
class MutationConflictLogEntry:
    """EE-1.0 mutation_conflict_log entry."""
    memory_id: str  # mutation_conflict_{conflict_id}
    conflict_id: str
    persona_id: str
    conflict_type: str  # SEQUENCE_ORDERING, CONCURRENT_MUTATION, etc.
    conflicting_envelope_ids: List[str]
    winning_envelope_id: str
    losing_envelope_ids: List[str]
    resolution_strategy: str
    timestamp: str  # ISO-8601
    resolved: bool
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "memory_id": self.memory_id,
            "conflict_id": self.conflict_id,
            "persona_id": self.persona_id,
            "conflict_type": self.conflict_type,
            "conflicting_envelope_ids": self.conflicting_envelope_ids,
            "winning_envelope_id": self.winning_envelope_id,
            "losing_envelope_ids": self.losing_envelope_ids,
            "resolution_strategy": self.resolution_strategy,
            "timestamp": self.timestamp,
            "resolved": self.resolved
        }


class StateAuditTrail:
    """Manages audit trail for persona state mutations integrated with EE-1.0."""
    
    def __init__(self):
        self.state_mutation_log: List[StateMutationLogEntry] = []
        self.persona_version_log: List[PersonaVersionLogEntry] = []
        self.mutation_conflict_log: List[MutationConflictLogEntry] = []
        self.event_history: List[Dict[str, Any]] = []
    
    def record_mutation_applied(self, mutation: StateMutation, reason: str) -> StateMutationLogEntry:
        """Record applied mutation in state_mutation_log."""
        entry = StateMutationLogEntry(
            memory_id=f"persona_state_mutation_{mutation.mutation_id}",
            persona_id=mutation.persona_id,
            mutation_id=mutation.mutation_id,
            envelope_id=mutation.envelope_id,
            session_id=mutation.session_id,
            sequence_number=mutation.sequence_number,
            previous_version=mutation.previous_snapshot.persona_version,
            new_version=mutation.new_snapshot.persona_version,
            mutation_status="APPLIED",
            mutation_reason=reason,
            timestamp=datetime.now(timezone.utc).isoformat(),
            success=True
        )
        self.state_mutation_log.append(entry)
        self._record_event(AuditEventType.MUTATION_APPLIED, mutation.persona_id, entry.to_dict())
        return entry
    
    def record_mutation_rolled_back(self, mutation: StateMutation) -> StateMutationLogEntry:
        """Record rolled-back mutation in state_mutation_log."""
        entry = StateMutationLogEntry(
            memory_id=f"persona_state_mutation_{mutation.mutation_id}",
            persona_id=mutation.persona_id,
            mutation_id=mutation.mutation_id,
            envelope_id=mutation.envelope_id,
            session_id=mutation.session_id,
            sequence_number=mutation.sequence_number,
            previous_version=mutation.previous_snapshot.persona_version,
            new_version=mutation.new_snapshot.persona_version,
            mutation_status="ROLLED_BACK",
            mutation_reason="Envelope execution failed",
            timestamp=datetime.now(timezone.utc).isoformat(),
            success=False,
            error_reason="envelope_failed"
        )
        self.state_mutation_log.append(entry)
        self._record_event(AuditEventType.MUTATION_ROLLED_BACK, mutation.persona_id, entry.to_dict())
        return entry
    
    def record_mutation_rejected(self, persona_id: str, envelope_id: str,
                                session_id: str, sequence_number: int,
                                error_reason: str) -> StateMutationLogEntry:
        """Record rejected mutation in state_mutation_log."""
        entry = StateMutationLogEntry(
            memory_id=f"persona_state_mutation_rejected_{envelope_id}",
            persona_id=persona_id,
            mutation_id=envelope_id,
            envelope_id=envelope_id,
            session_id=session_id,
            sequence_number=sequence_number,
            previous_version="unknown",
            new_version="unknown",
            mutation_status="REJECTED",
            mutation_reason="Conflict or validation failure",
            timestamp=datetime.now(timezone.utc).isoformat(),
            success=False,
            error_reason=error_reason
        )
        self.state_mutation_log.append(entry)
        self._record_event(AuditEventType.MUTATION_REJECTED, persona_id, entry.to_dict())
        return entry
    
    def record_version_increment(self, persona_id: str, new_version: str,
                                 version_type: str, reason: str,
                                 envelope_id: str, deterministic: bool = True) -> PersonaVersionLogEntry:
        """Record version increment in persona_version_log."""
        entry = PersonaVersionLogEntry(
            memory_id=f"persona_version_{persona_id}",
            persona_id=persona_id,
            new_version=new_version,
            version_increment_type=version_type,
            change_reason=reason,
            timestamp=datetime.now(timezone.utc).isoformat(),
            affecting_envelope_id=envelope_id,
            deterministic=deterministic
        )
        self.persona_version_log.append(entry)
        self._record_event(AuditEventType.VERSION_INCREMENTED, persona_id, entry.to_dict())
        return entry
    
    def record_conflict(self, conflict: ConflictRecord) -> MutationConflictLogEntry:
        """Record conflict in mutation_conflict_log."""
        entry = MutationConflictLogEntry(
            memory_id=f"mutation_conflict_{conflict.conflict_id}",
            conflict_id=conflict.conflict_id,
            persona_id=conflict.persona_id,
            conflict_type=conflict.conflict_type.value,
            conflicting_envelope_ids=conflict.conflicting_envelope_ids,
            winning_envelope_id=conflict.winning_envelope_id or "unknown",
            losing_envelope_ids=conflict.losing_envelope_ids,
            resolution_strategy=conflict.resolution_strategy,
            timestamp=conflict.conflict_timestamp,
            resolved=conflict.winning_envelope_id is not None
        )
        self.mutation_conflict_log.append(entry)
        self._record_event(AuditEventType.CONFLICT_DETECTED, conflict.persona_id, entry.to_dict())
        return entry
    
    def _record_event(self, event_type: AuditEventType, persona_id: str, details: Dict[str, Any]) -> None:
        """Record internal event to event history."""
        self.event_history.append({
            "event_type": event_type.value,
            "persona_id": persona_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "details": details
        })
    
    def get_state_mutation_log(self) -> List[Dict[str, Any]]:
        """Get state mutation log entries."""
        return [entry.to_dict() for entry in self.state_mutation_log]
    
    def get_persona_version_log(self) -> List[Dict[str, Any]]:
        """Get persona version log entries."""
        return [entry.to_dict() for entry in self.persona_version_log]
    
    def get_mutation_conflict_log(self) -> List[Dict[str, Any]]:
        """Get mutation conflict log entries."""
        return [entry.to_dict() for entry in self.mutation_conflict_log]
    
    def get_persona_audit_trail(self, persona_id: str) -> Dict[str, Any]:
        """Get complete audit trail for a persona."""
        return {
            "persona_id": persona_id,
            "state_mutations": [e.to_dict() for e in self.state_mutation_log if e.persona_id == persona_id],
            "version_log": [e.to_dict() for e in self.persona_version_log if e.persona_id == persona_id],
            "conflicts": [e.to_dict() for e in self.mutation_conflict_log if e.persona_id == persona_id]
        }
    
    def get_event_history(self) -> List[Dict[str, Any]]:
        """Get complete event history."""
        return self.event_history.copy()


class AuditValidator:
    """Validates audit trail entries and consistency."""
    
    @staticmethod
    def validate_mutation_log_entry(entry: StateMutationLogEntry) -> bool:
        """Validate state mutation log entry."""
        if not entry.memory_id or not entry.persona_id or not entry.mutation_id:
            return False
        if not entry.envelope_id or not entry.session_id:
            return False
        if entry.sequence_number < 0:
            return False
        if entry.mutation_status not in ["APPLIED", "ROLLED_BACK", "REJECTED"]:
            return False
        return True
    
    @staticmethod
    def validate_version_log_entry(entry: PersonaVersionLogEntry) -> bool:
        """Validate persona version log entry."""
        if not entry.memory_id or not entry.persona_id or not entry.new_version:
            return False
        if entry.version_increment_type not in ["MAJOR", "MINOR", "PATCH", "HASH"]:
            return False
        return True
    
    @staticmethod
    def validate_conflict_log_entry(entry: MutationConflictLogEntry) -> bool:
        """Validate mutation conflict log entry."""
        if not entry.memory_id or not entry.conflict_id or not entry.persona_id:
            return False
        if len(entry.conflicting_envelope_ids) < 2:
            return False
        if not entry.winning_envelope_id and entry.resolved:
            return False
        return True
    
    @staticmethod
    def validate_audit_consistency(state_log: List[StateMutationLogEntry],
                                   version_log: List[PersonaVersionLogEntry]) -> bool:
        """Validate consistency between state and version logs."""
        # Each applied mutation should have corresponding version entry
        applied_mutations = [e for e in state_log if e.mutation_status == "APPLIED"]
        
        for mutation in applied_mutations:
            # Should have version log for new version
            version_entries = [v for v in version_log if v.new_version == mutation.new_version]
            if not version_entries:
                return False
        
        return True
