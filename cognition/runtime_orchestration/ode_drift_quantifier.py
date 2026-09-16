"""ODE Drift Quantifier - Quantify drift across execution dimensions."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from enum import Enum
import uuid
from datetime import datetime
import json


class DriftType(str, Enum):
    """Types of drift in determinism engine."""
    ROUTING_DRIFT = "routing_drift"
    SCHEDULING_DRIFT = "scheduling_drift"
    ENVELOPE_DRIFT = "envelope_drift"
    REPLAY_DRIFT = "replay_drift"
    DETERMINISM_DRIFT = "determinism_drift"


@dataclass
class DriftQuantification:
    """Quantification of drift for a single cycle."""
    drift_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    cycle_index: int = 0
    drift_type: str = ""
    drift_magnitude: float = 0.0
    severity: str = "low"
    baseline_value: float = 0.0
    current_value: float = 0.0
    threshold: float = 0.0
    exceeds_threshold: bool = False
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "drift_id": self.drift_id,
            "cycle_index": self.cycle_index,
            "drift_type": self.drift_type,
            "drift_magnitude": self.drift_magnitude,
            "severity": self.severity,
            "exceeds_threshold": self.exceeds_threshold,
            "timestamp": self.timestamp,
        }


@dataclass
class DriftLog:
    """Log of all drift measurements."""
    entries: List[DriftQuantification] = field(default_factory=list)
    entry_count: int = 0
    
    def add_drift(self, drift: DriftQuantification) -> None:
        """Add drift entry."""
        self.entries.append(drift)
        self.entry_count += 1
    
    def get_critical_drifts(self) -> List[DriftQuantification]:
        """Get critical severity drifts."""
        return [d for d in self.entries if d.severity == "critical"]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entries": [d.to_dict() for d in self.entries],
            "entry_count": self.entry_count,
        }


class ODEDriftQuantifier:
    """Quantify drift across execution dimensions."""
    
    def __init__(self):
        """Initialize drift quantifier."""
        self.drift_log = DriftLog()
        self.routing_baseline = {}
        self.scheduling_baseline = {}
        self.envelope_baseline = {}
        self.replay_baseline = {}
        self.determinism_baseline = 0.0
    
    def quantify_routing_drift(self, routing_strategy: str, routing_nodes: int, cycle_index: int) -> Tuple[bool, Optional[DriftQuantification]]:
        """Quantify routing drift."""
        if not self.routing_baseline:
            self.routing_baseline = {"strategy": routing_strategy, "nodes": routing_nodes}
            return True, None
        
        if self.routing_baseline["strategy"] != routing_strategy:
            drift = DriftQuantification(
                cycle_index=cycle_index,
                drift_type=DriftType.ROUTING_DRIFT.value,
                drift_magnitude=1.0,
                severity="high",
                current_value=routing_nodes,
                baseline_value=self.routing_baseline["nodes"],
                threshold=0.1,
                exceeds_threshold=True,
            )
            self.drift_log.add_drift(drift)
            return False, drift
        
        return True, None
    
    def quantify_scheduling_drift(self, stage_index: int, completed_tasks: int, cycle_index: int) -> Tuple[bool, Optional[DriftQuantification]]:
        """Quantify scheduling drift."""
        if not self.scheduling_baseline:
            self.scheduling_baseline = {"stage": stage_index, "tasks": completed_tasks}
            return True, None
        
        stage_drift = abs(stage_index - self.scheduling_baseline["stage"]) / max(1, self.scheduling_baseline["stage"])
        
        if stage_drift > 0.15:
            drift = DriftQuantification(
                cycle_index=cycle_index,
                drift_type=DriftType.SCHEDULING_DRIFT.value,
                drift_magnitude=stage_drift,
                severity="medium" if stage_drift < 0.3 else "high",
                threshold=0.15,
                exceeds_threshold=True,
            )
            self.drift_log.add_drift(drift)
            return False, drift
        
        return True, None
    
    def quantify_envelope_drift(self, envelope_hash: str, cycle_index: int) -> Tuple[bool, Optional[DriftQuantification]]:
        """Quantify envelope drift."""
        if not self.envelope_baseline:
            self.envelope_baseline = envelope_hash
            return True, None
        
        if self.envelope_baseline != envelope_hash:
            drift = DriftQuantification(
                cycle_index=cycle_index,
                drift_type=DriftType.ENVELOPE_DRIFT.value,
                drift_magnitude=1.0,
                severity="critical",
                threshold=0.0,
                exceeds_threshold=True,
            )
            self.drift_log.add_drift(drift)
            return False, drift
        
        return True, None
    
    def quantify_replay_drift(self, replay_aligned: bool, cycle_index: int) -> Tuple[bool, Optional[DriftQuantification]]:
        """Quantify replay drift."""
        if not self.replay_baseline:
            self.replay_baseline = replay_aligned
            return True, None
        
        if self.replay_baseline != replay_aligned:
            drift = DriftQuantification(
                cycle_index=cycle_index,
                drift_type=DriftType.REPLAY_DRIFT.value,
                drift_magnitude=1.0,
                severity="high",
                threshold=0.0,
                exceeds_threshold=True,
            )
            self.drift_log.add_drift(drift)
            return False, drift
        
        return True, None
    
    def quantify_determinism_drift(self, current_determinism: float, cycle_index: int) -> Tuple[bool, Optional[DriftQuantification]]:
        """Quantify determinism drift."""
        if self.determinism_baseline == 0.0:
            self.determinism_baseline = current_determinism
            return True, None
        
        drift_magnitude = abs(current_determinism - self.determinism_baseline)
        
        if drift_magnitude > 0.1:
            drift = DriftQuantification(
                cycle_index=cycle_index,
                drift_type=DriftType.DETERMINISM_DRIFT.value,
                drift_magnitude=drift_magnitude,
                severity="high" if drift_magnitude > 0.2 else "medium",
                current_value=current_determinism,
                baseline_value=self.determinism_baseline,
                threshold=0.1,
                exceeds_threshold=True,
            )
            self.drift_log.add_drift(drift)
            return False, drift
        
        return True, None
    
    def quantify_all_drifts(self, routing_strategy: str, routing_nodes: int, stage_index: int, 
                           completed_tasks: int, envelope_hash: str, replay_aligned: bool,
                           determinism_score: float, cycle_index: int) -> List[DriftQuantification]:
        """Quantify all drift types."""
        all_drifts = []
        
        _, d1 = self.quantify_routing_drift(routing_strategy, routing_nodes, cycle_index)
        if d1:
            all_drifts.append(d1)
        
        _, d2 = self.quantify_scheduling_drift(stage_index, completed_tasks, cycle_index)
        if d2:
            all_drifts.append(d2)
        
        _, d3 = self.quantify_envelope_drift(envelope_hash, cycle_index)
        if d3:
            all_drifts.append(d3)
        
        _, d4 = self.quantify_replay_drift(replay_aligned, cycle_index)
        if d4:
            all_drifts.append(d4)
        
        _, d5 = self.quantify_determinism_drift(determinism_score, cycle_index)
        if d5:
            all_drifts.append(d5)
        
        return all_drifts


class ODEDriftQuantifierValidator:
    """Validator for drift quantification."""
    
    @staticmethod
    def validate_drift(drift: DriftQuantification) -> tuple:
        """Validate drift quantification."""
        if not 0.0 <= drift.drift_magnitude <= 1.0:
            return False, f"Invalid drift magnitude: {drift.drift_magnitude}"
        if drift.severity not in ["low", "medium", "high", "critical"]:
            return False, f"Invalid severity: {drift.severity}"
        return True, None
    
    @staticmethod
    def validate_drift_log(log: DriftLog) -> tuple:
        """Validate drift log."""
        for entry in log.entries:
            passed, error = ODEDriftQuantifierValidator.validate_drift(entry)
            if not passed:
                return False, error
        return True, None
