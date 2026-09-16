"""ELE Runtime Integration - EE-1.0 logging and pipeline integration."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
import uuid
from datetime import datetime
import json

from cognition.runtime_orchestration.ele_loop_model import ELELoop
from cognition.runtime_orchestration.ele_loop_engine import ELELoopEngine
from cognition.runtime_orchestration.ele_failure_handler import ELEFailureHandler


@dataclass
class ELECycleLogEntry:
    """Log entry for ELE cycle events."""
    entry_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    execution_id: str = ""
    cycle_index: int = 0
    event_type: str = ""  # "cycle_start", "cycle_complete", "state_propagation"
    determinism_score: float = 0.0
    status: str = "success"
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_id": self.entry_id,
            "execution_id": self.execution_id,
            "cycle_index": self.cycle_index,
            "event_type": self.event_type,
            "determinism_score": self.determinism_score,
            "status": self.status,
            "timestamp": self.timestamp,
        }


@dataclass
class ELELoopLogEntry:
    """Log entry for ELE loop events."""
    entry_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    execution_id: str = ""
    event_type: str = ""  # "loop_initialize", "loop_complete"
    max_cycles: int = 0
    completed_cycles: int = 0
    final_determinism: float = 0.0
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_id": self.entry_id,
            "execution_id": self.execution_id,
            "event_type": self.event_type,
            "max_cycles": self.max_cycles,
            "completed_cycles": self.completed_cycles,
            "final_determinism": self.final_determinism,
            "timestamp": self.timestamp,
        }


@dataclass
class ELEFailureLogEntry:
    """Log entry for ELE failures."""
    entry_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    execution_id: str = ""
    failure_id: str = ""
    failure_type: str = ""
    severity: str = ""
    error_code: str = ""
    blocks_loop: bool = False
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_id": self.entry_id,
            "execution_id": self.execution_id,
            "failure_id": self.failure_id,
            "failure_type": self.failure_type,
            "severity": self.severity,
            "error_code": self.error_code,
            "blocks_loop": self.blocks_loop,
            "timestamp": self.timestamp,
        }


@dataclass
class ELEDriftLogEntry:
    """Log entry for ELE drift events."""
    entry_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    execution_id: str = ""
    cycle_index: int = 0
    drift_type: str = ""  # routing, scheduling, determinism, envelope
    severity: str = ""
    blocks_loop: bool = False
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_id": self.entry_id,
            "execution_id": self.execution_id,
            "cycle_index": self.cycle_index,
            "drift_type": self.drift_type,
            "severity": self.severity,
            "blocks_loop": self.blocks_loop,
            "timestamp": self.timestamp,
        }


@dataclass
class ELECycleLog:
    """Log for ELE cycle events."""
    entries: List[ELECycleLogEntry] = field(default_factory=list)
    
    def add_entry(self, entry: ELECycleLogEntry) -> None:
        """Add entry to log."""
        self.entries.append(entry)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_count": len(self.entries),
            "entries": [e.to_dict() for e in self.entries],
        }


@dataclass
class ELELoopLog:
    """Log for ELE loop events."""
    entries: List[ELELoopLogEntry] = field(default_factory=list)
    
    def add_entry(self, entry: ELELoopLogEntry) -> None:
        """Add entry to log."""
        self.entries.append(entry)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_count": len(self.entries),
            "entries": [e.to_dict() for e in self.entries],
        }


@dataclass
class ELEFailureLog:
    """Log for ELE failures."""
    entries: List[ELEFailureLogEntry] = field(default_factory=list)
    
    def add_entry(self, entry: ELEFailureLogEntry) -> None:
        """Add entry to log."""
        self.entries.append(entry)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_count": len(self.entries),
            "entries": [e.to_dict() for e in self.entries],
        }


@dataclass
class ELEDriftLog:
    """Log for ELE drift events."""
    entries: List[ELEDriftLogEntry] = field(default_factory=list)
    
    def add_entry(self, entry: ELEDriftLogEntry) -> None:
        """Add entry to log."""
        self.entries.append(entry)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_count": len(self.entries),
            "entries": [e.to_dict() for e in self.entries],
        }


class ELERuntime:
    """ELE runtime with EE-1.0 logging integration."""
    
    def __init__(self):
        """Initialize ELE runtime."""
        self.execution_id = str(uuid.uuid4())
        self.engine = ELELoopEngine()
        self.failure_handler = ELEFailureHandler()
        
        self.cycle_log = ELECycleLog()
        self.loop_log = ELELoopLog()
        self.failure_log = ELEFailureLog()
        self.drift_log = ELEDriftLog()
    
    def execute_loop(self, max_cycles: int = 1000, mode: str = "normal") -> Dict[str, Any]:
        """Execute complete loop with logging."""
        # Log loop initialization
        loop_entry = ELELoopLogEntry(
            execution_id=self.execution_id,
            event_type="loop_initialize",
            max_cycles=max_cycles,
        )
        self.loop_log.add_entry(loop_entry)
        
        # Execute loop
        result = self.engine.execute_loop(max_cycles, mode)
        
        # Log loop completion
        loop_entry = ELELoopLogEntry(
            execution_id=self.execution_id,
            event_type="loop_complete",
            max_cycles=max_cycles,
            completed_cycles=result.completed_cycles,
            final_determinism=result.final_determinism,
        )
        self.loop_log.add_entry(loop_entry)
        
        return result.to_dict()
    
    def _log_cycle_event(self, cycle_index: int, event_type: str, determinism_score: float = 0.0, status: str = "success") -> None:
        """Log cycle event."""
        entry = ELECycleLogEntry(
            execution_id=self.execution_id,
            cycle_index=cycle_index,
            event_type=event_type,
            determinism_score=determinism_score,
            status=status,
        )
        self.cycle_log.add_entry(entry)
    
    def _log_failure(self, failure_id: str, failure_type: str, severity: str, error_code: str, blocks_loop: bool = False) -> None:
        """Log failure event."""
        entry = ELEFailureLogEntry(
            execution_id=self.execution_id,
            failure_id=failure_id,
            failure_type=failure_type,
            severity=severity,
            error_code=error_code,
            blocks_loop=blocks_loop,
        )
        self.failure_log.add_entry(entry)
    
    def _log_drift(self, cycle_index: int, drift_type: str, severity: str, blocks_loop: bool = False) -> None:
        """Log drift event."""
        entry = ELEDriftLogEntry(
            execution_id=self.execution_id,
            cycle_index=cycle_index,
            drift_type=drift_type,
            severity=severity,
            blocks_loop=blocks_loop,
        )
        self.drift_log.add_entry(entry)
    
    def get_audit_trail(self) -> Dict[str, Any]:
        """Get complete audit trail."""
        return {
            "execution_id": self.execution_id,
            "cycle_log": self.cycle_log.to_dict(),
            "loop_log": self.loop_log.to_dict(),
            "failure_log": self.failure_log.to_dict(),
            "drift_log": self.drift_log.to_dict(),
        }
    
    def generate_report(self) -> str:
        """Generate markdown report."""
        return f"""# ELE 1.0 Runtime Report

**Execution ID**: {self.execution_id}

## Loop Log
- Entries: {len(self.loop_log.entries)}

## Cycle Log
- Entries: {len(self.cycle_log.entries)}

## Failure Log
- Entries: {len(self.failure_log.entries)}

## Drift Log
- Entries: {len(self.drift_log.entries)}

## Status
Execution loop operational
"""


class ELERuntimeValidator:
    """Validator for ELE runtime."""
    
    @staticmethod
    def validate_runtime_ready(runtime: ELERuntime) -> tuple:
        """Validate runtime is ready."""
        if not runtime.execution_id:
            return False, "Execution ID required"
        if runtime.engine is None:
            return False, "Engine required"
        if runtime.failure_handler is None:
            return False, "Failure handler required"
        return True, None
    
    @staticmethod
    def validate_audit_trail(runtime: ELERuntime) -> tuple:
        """Validate audit trail."""
        trail = runtime.get_audit_trail()
        if "execution_id" not in trail:
            return False, "Execution ID missing from audit trail"
        return True, None
