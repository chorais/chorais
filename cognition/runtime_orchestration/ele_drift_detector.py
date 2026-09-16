"""ELE Drift Detector - Detect drift across routing, scheduling, determinism, envelope."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
import uuid
from datetime import datetime
import json

from cognition.runtime_orchestration.ele_loop_model import ELELoop


@dataclass
class DriftEvent:
    """Single drift event."""
    drift_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    cycle_index: int = 0
    drift_type: str = ""  # routing, scheduling, determinism, envelope
    severity: str = "low"  # low, medium, high, critical
    previous_value: Any = None
    current_value: Any = None
    threshold: float = 0.0
    blocks_loop: bool = False
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "drift_id": self.drift_id,
            "cycle_index": self.cycle_index,
            "drift_type": self.drift_type,
            "severity": self.severity,
            "previous_value": str(self.previous_value),
            "current_value": str(self.current_value),
            "threshold": self.threshold,
            "blocks_loop": self.blocks_loop,
            "timestamp": self.timestamp,
        }


@dataclass
class DriftLog:
    """Log of drift events."""
    entries: List[DriftEvent] = field(default_factory=list)
    
    def add_drift(self, drift: DriftEvent) -> None:
        """Add drift event."""
        self.entries.append(drift)
    
    def get_blocking_drifts(self) -> List[DriftEvent]:
        """Get drifts that block loop."""
        return [d for d in self.entries if d.blocks_loop]
    
    def get_critical_drifts(self) -> List[DriftEvent]:
        """Get critical drifts."""
        return [d for d in self.entries if d.severity == "critical"]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "drift_count": len(self.entries),
            "blocking_count": len(self.get_blocking_drifts()),
            "critical_count": len(self.get_critical_drifts()),
        }


class ELEDriftDetector:
    """Detects drift across 4 dimensions."""
    
    def __init__(self):
        """Initialize drift detector."""
        self.drift_log = DriftLog()
        self.routing_baseline: Dict[str, Any] = {}
        self.scheduling_baseline: Dict[str, Any] = {}
        self.determinism_baseline: float = 1.0
        self.envelope_baseline: str = ""
    
    def detect_routing_drift(self, loop: ELELoop, threshold: float = 0.1) -> Optional[DriftEvent]:
        """Detect routing drift."""
        current_routing_hash = loop.routing_context.routing_strategy
        
        if not self.routing_baseline:
            # Establish baseline
            self.routing_baseline["strategy"] = current_routing_hash
            return None
        
        baseline_strategy = self.routing_baseline.get("strategy", "")
        if current_routing_hash != baseline_strategy:
            drift = DriftEvent(
                cycle_index=loop.cycle_index,
                drift_type="routing",
                severity="high",
                previous_value=baseline_strategy,
                current_value=current_routing_hash,
                threshold=threshold,
                blocks_loop=True,
            )
            self.drift_log.add_drift(drift)
            return drift
        
        return None
    
    def detect_scheduling_drift(self, loop: ELELoop, threshold: float = 0.1) -> Optional[DriftEvent]:
        """Detect scheduling drift."""
        current_stage = loop.scheduler_state.stage_index
        
        if not self.scheduling_baseline:
            # Establish baseline
            self.scheduling_baseline["stage"] = current_stage
            return None
        
        baseline_stage = self.scheduling_baseline.get("stage", 0)
        
        # Calculate stage drift
        stage_drift = abs(current_stage - baseline_stage) / max(1, baseline_stage) if baseline_stage != 0 else 0
        
        if stage_drift > threshold:
            drift = DriftEvent(
                cycle_index=loop.cycle_index,
                drift_type="scheduling",
                severity="medium" if stage_drift < 0.5 else "high",
                previous_value=baseline_stage,
                current_value=current_stage,
                threshold=threshold,
                blocks_loop=(stage_drift > 0.5),
            )
            self.drift_log.add_drift(drift)
            return drift
        
        return None
    
    def detect_determinism_drift(self, loop: ELELoop, threshold: float = 0.1) -> Optional[DriftEvent]:
        """Detect determinism drift."""
        current_determinism = loop.determinism_state.cycle_determinism
        
        if self.determinism_baseline == 1.0:
            # Establish baseline
            self.determinism_baseline = current_determinism
            return None
        
        # Calculate determinism drift
        determinism_drift = abs(current_determinism - self.determinism_baseline)
        
        if determinism_drift > threshold:
            drift = DriftEvent(
                cycle_index=loop.cycle_index,
                drift_type="determinism",
                severity="critical" if determinism_drift > 0.3 else "high",
                previous_value=self.determinism_baseline,
                current_value=current_determinism,
                threshold=threshold,
                blocks_loop=(determinism_drift > 0.3),
            )
            self.drift_log.add_drift(drift)
            return drift
        
        return None
    
    def detect_envelope_drift(self, loop: ELELoop, envelope_hash: str) -> Optional[DriftEvent]:
        """Detect envelope drift."""
        if not self.envelope_baseline:
            # Establish baseline
            self.envelope_baseline = envelope_hash
            return None
        
        if envelope_hash != self.envelope_baseline:
            drift = DriftEvent(
                cycle_index=loop.cycle_index,
                drift_type="envelope",
                severity="critical",
                previous_value=self.envelope_baseline,
                current_value=envelope_hash,
                threshold=0.0,
                blocks_loop=True,
            )
            self.drift_log.add_drift(drift)
            return drift
        
        return None
    
    def detect_all_drifts(self, loop: ELELoop, envelope_hash: str = "") -> List[DriftEvent]:
        """Detect all drifts."""
        drifts = []
        
        # Check each dimension
        routing_drift = self.detect_routing_drift(loop)
        if routing_drift:
            drifts.append(routing_drift)
        
        scheduling_drift = self.detect_scheduling_drift(loop)
        if scheduling_drift:
            drifts.append(scheduling_drift)
        
        determinism_drift = self.detect_determinism_drift(loop)
        if determinism_drift:
            drifts.append(determinism_drift)
        
        if envelope_hash:
            envelope_drift = self.detect_envelope_drift(loop, envelope_hash)
            if envelope_drift:
                drifts.append(envelope_drift)
        
        return drifts
    
    def has_blocking_drifts(self) -> bool:
        """Check if there are blocking drifts."""
        return len(self.drift_log.get_blocking_drifts()) > 0
    
    def get_drift_history(self) -> List[DriftEvent]:
        """Get drift history."""
        return self.drift_log.entries
    
    def reset_baselines(self, loop: ELELoop) -> None:
        """Reset drift baselines."""
        self.routing_baseline = {}
        self.scheduling_baseline = {}
        self.determinism_baseline = 1.0
        self.envelope_baseline = ""


class ELEDriftValidator:
    """Validator for drift detection."""
    
    @staticmethod
    def validate_drift_event(drift: DriftEvent) -> Tuple[bool, Optional[str]]:
        """Validate drift event."""
        if not drift.drift_type:
            return False, "Drift type required"
        if drift.cycle_index < 0:
            return False, "Cycle index cannot be negative"
        if drift.severity not in ["low", "medium", "high", "critical"]:
            return False, f"Invalid severity: {drift.severity}"
        return True, None
    
    @staticmethod
    def validate_drift_log(log: DriftLog) -> Tuple[bool, Optional[str]]:
        """Validate drift log."""
        for drift in log.entries:
            passed, error = ELEDriftValidator.validate_drift_event(drift)
            if not passed:
                return False, error
        return True, None
