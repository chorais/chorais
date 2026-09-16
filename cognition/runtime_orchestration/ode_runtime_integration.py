"""ODE Runtime Integration - EE-1.0 logging and pipeline integration."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
import uuid
from datetime import datetime
import json
from cognition.runtime_orchestration.ode_determinism_engine import (
    ODEDeterminismEngine, ExecutionSessionDeterminism
)
from cognition.runtime_orchestration.ode_failure_handler import ODEFailureHandler


@dataclass
class ODEDeterminismLogEntry:
    """Log entry for determinism scoring."""
    execution_id: str = ""
    cycle_index: int = 0
    event_type: str = ""
    determinism_score: float = 0.0
    status: str = "success"
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "execution_id": self.execution_id,
            "cycle_index": self.cycle_index,
            "event_type": self.event_type,
            "determinism_score": self.determinism_score,
            "status": self.status,
            "timestamp": self.timestamp,
        }


@dataclass
class ODEDriftLogEntry:
    """Log entry for drift events."""
    execution_id: str = ""
    cycle_index: int = 0
    drift_type: str = ""
    drift_magnitude: float = 0.0
    severity: str = "low"
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "execution_id": self.execution_id,
            "cycle_index": self.cycle_index,
            "drift_type": self.drift_type,
            "drift_magnitude": self.drift_magnitude,
            "severity": self.severity,
            "timestamp": self.timestamp,
        }


@dataclass
class ODEInvariantLogEntry:
    """Log entry for invariant violations."""
    execution_id: str = ""
    cycle_index: int = 0
    invariant_type: str = ""
    violation_message: str = ""
    blocking: bool = False
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "execution_id": self.execution_id,
            "cycle_index": self.cycle_index,
            "invariant_type": self.invariant_type,
            "violation_message": self.violation_message,
            "blocking": self.blocking,
            "timestamp": self.timestamp,
        }


@dataclass
class ODECertificationLogEntry:
    """Log entry for certification events."""
    execution_id: str = ""
    cycle_index: int = 0
    certification_type: str = ""
    passed: bool = False
    details: str = ""
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "execution_id": self.execution_id,
            "cycle_index": self.cycle_index,
            "certification_type": self.certification_type,
            "passed": self.passed,
            "details": self.details,
            "timestamp": self.timestamp,
        }


@dataclass
class ODEDeterminismLog:
    """Log collection for determinism scoring."""
    entries: List[ODEDeterminismLogEntry] = field(default_factory=list)
    entry_count: int = 0
    
    def add_entry(self, entry: ODEDeterminismLogEntry) -> None:
        """Add log entry."""
        self.entries.append(entry)
        self.entry_count += 1
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entries": [e.to_dict() for e in self.entries],
            "entry_count": self.entry_count,
        }


@dataclass
class ODEDriftLog:
    """Log collection for drift."""
    entries: List[ODEDriftLogEntry] = field(default_factory=list)
    entry_count: int = 0
    
    def add_entry(self, entry: ODEDriftLogEntry) -> None:
        """Add log entry."""
        self.entries.append(entry)
        self.entry_count += 1
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entries": [e.to_dict() for e in self.entries],
            "entry_count": self.entry_count,
        }


@dataclass
class ODEInvariantLog:
    """Log collection for invariants."""
    entries: List[ODEInvariantLogEntry] = field(default_factory=list)
    entry_count: int = 0
    
    def add_entry(self, entry: ODEInvariantLogEntry) -> None:
        """Add log entry."""
        self.entries.append(entry)
        self.entry_count += 1
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entries": [e.to_dict() for e in self.entries],
            "entry_count": self.entry_count,
        }


@dataclass
class ODECertificationLog:
    """Log collection for certification."""
    entries: List[ODECertificationLogEntry] = field(default_factory=list)
    entry_count: int = 0
    
    def add_entry(self, entry: ODECertificationLogEntry) -> None:
        """Add log entry."""
        self.entries.append(entry)
        self.entry_count += 1
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entries": [e.to_dict() for e in self.entries],
            "entry_count": self.entry_count,
        }


class ODERuntime:
    """ODE runtime with EE-1.0 logging integration."""
    
    def __init__(self):
        """Initialize ODE runtime."""
        self.execution_id = str(uuid.uuid4())
        self.engine = ODEDeterminismEngine()
        self.failure_handler = ODEFailureHandler()
        self.determinism_log = ODEDeterminismLog()
        self.drift_log = ODEDriftLog()
        self.invariant_log = ODEInvariantLog()
        self.certification_log = ODECertificationLog()
    
    def score_determinism_cycle(self, cycle_index: int, routing_score: float,
                               scheduling_score: float, envelope_score: float,
                               replay_alignment_score: float, drift_score: float) -> bool:
        """Score determinism for a cycle."""
        score = self.engine.score_cycle_determinism(
            cycle_index, routing_score, scheduling_score,
            envelope_score, replay_alignment_score, drift_score
        )
        
        # Log determinism event
        log_entry = ODEDeterminismLogEntry(
            execution_id=self.execution_id,
            cycle_index=cycle_index,
            event_type="cycle_score",
            determinism_score=score.determinism_score,
            status="success",
        )
        self.determinism_log.add_entry(log_entry)
        
        return True
    
    def record_drift(self, cycle_index: int, drift_type: str,
                    drift_magnitude: float, severity: str) -> None:
        """Record drift event."""
        log_entry = ODEDriftLogEntry(
            execution_id=self.execution_id,
            cycle_index=cycle_index,
            drift_type=drift_type,
            drift_magnitude=drift_magnitude,
            severity=severity,
        )
        self.drift_log.add_entry(log_entry)
    
    def record_invariant_violation(self, cycle_index: int, invariant_type: str,
                                  violation_message: str, blocking: bool) -> None:
        """Record invariant violation."""
        log_entry = ODEInvariantLogEntry(
            execution_id=self.execution_id,
            cycle_index=cycle_index,
            invariant_type=invariant_type,
            violation_message=violation_message,
            blocking=blocking,
        )
        self.invariant_log.add_entry(log_entry)
    
    def record_certification(self, cycle_index: int, certification_type: str,
                            passed: bool, details: str) -> None:
        """Record certification event."""
        log_entry = ODECertificationLogEntry(
            execution_id=self.execution_id,
            cycle_index=cycle_index,
            certification_type=certification_type,
            passed=passed,
            details=details,
        )
        self.certification_log.add_entry(log_entry)
    
    def get_audit_trail(self) -> Dict[str, Any]:
        """Get complete audit trail."""
        return {
            "execution_id": self.execution_id,
            "determinism_log": self.determinism_log.to_dict(),
            "drift_log": self.drift_log.to_dict(),
            "invariant_log": self.invariant_log.to_dict(),
            "certification_log": self.certification_log.to_dict(),
            "timestamp": datetime.utcnow().isoformat() + "Z",
        }
    
    def generate_report(self) -> str:
        """Generate runtime report."""
        session = self.engine.current_session
        if not session:
            session = self.engine.compute_session_determinism(self.execution_id)
        
        report = f"ODE 1.0 Runtime Report\n"
        report += f"Execution ID: {self.execution_id}\n"
        report += f"Cycle Count: {session.cycle_count}\n"
        report += f"Average Determinism: {session.average_determinism:.4f}\n"
        report += f"Min Determinism: {session.min_determinism:.4f}\n"
        report += f"Max Determinism: {session.max_determinism:.4f}\n"
        report += f"Determinism Trend: {session.determinism_trend}\n"
        report += f"Gate Failures: {session.gate_failures}\n"
        report += f"Invariant Violations: {session.invariant_violations}\n"
        report += f"Certified: {session.certified}\n"
        
        return report


class ODERuntimeValidator:
    """Validator for ODE runtime."""
    
    @staticmethod
    def validate_runtime_ready(runtime: ODERuntime) -> tuple:
        """Validate runtime is ready."""
        if not runtime.execution_id:
            return False, "Execution ID required"
        if not runtime.engine:
            return False, "Engine required"
        if not runtime.failure_handler:
            return False, "Failure handler required"
        return True, None
    
    @staticmethod
    def validate_audit_trail(runtime: ODERuntime) -> tuple:
        """Validate audit trail."""
        trail = runtime.get_audit_trail()
        if "execution_id" not in trail:
            return False, "Execution ID missing from trail"
        if "determinism_log" not in trail:
            return False, "Determinism log missing from trail"
        return True, None
