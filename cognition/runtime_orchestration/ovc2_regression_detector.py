"""OVC 2.0 Regression Detector - Detects violations of CEIT-2.6.3.V1 guarantees."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from enum import Enum
import uuid
from datetime import datetime


class OVC1RegressionType(str, Enum):
    """Types of OVC1 regressions."""
    ROL_DETERMINISM_VIOLATION = "rol_determinism_violation"
    MES_SCHEDULING_VIOLATION = "mes_scheduling_violation"
    DRE_ROUTING_VIOLATION = "dre_routing_violation"
    ENVELOPE_CONSISTENCY_VIOLATION = "envelope_consistency_violation"
    FAILURE_GATE_VIOLATION = "failure_gate_violation"
    REPLAY_DETERMINISM_VIOLATION = "replay_determinism_violation"


@dataclass
class OVC1Regression:
    """Record of OVC1 regression."""
    regression_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    regression_type: str = ""
    affected_subsystem: str = ""
    violation_message: str = ""
    severity: str = "critical"
    cycle_detected: int = 0
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "regression_id": self.regression_id,
            "regression_type": self.regression_type,
            "affected_subsystem": self.affected_subsystem,
            "violation_message": self.violation_message,
            "severity": self.severity,
            "cycle_detected": self.cycle_detected,
            "timestamp": self.timestamp,
        }


@dataclass
class OVC1RegressionLog:
    """Log of OVC1 regressions."""
    entries: List[OVC1Regression] = field(default_factory=list)
    entry_count: int = 0
    
    def add_regression(self, regression: OVC1Regression) -> None:
        """Add regression entry."""
        self.entries.append(regression)
        self.entry_count = len(self.entries)
    
    def get_critical_regressions(self) -> List[OVC1Regression]:
        """Get critical regressions."""
        return [r for r in self.entries if r.severity == "critical"]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_count": self.entry_count,
            "critical_count": len(self.get_critical_regressions()),
        }


class OVC2RegressionDetector:
    """Detector for OVC1 regressions."""
    
    def __init__(self):
        """Initialize detector."""
        self.regression_log = OVC1RegressionLog()
    
    def check_rol_determinism(self, routing_score: float, cycle_index: int) -> Tuple[bool, Optional[OVC1Regression]]:
        """Check ROL 1.0 determinism."""
        if routing_score < 0.80:
            regression = OVC1Regression(
                regression_type=OVC1RegressionType.ROL_DETERMINISM_VIOLATION.value,
                affected_subsystem="rol",
                violation_message=f"ROL routing determinism score {routing_score} below 0.80",
                severity="critical",
                cycle_detected=cycle_index
            )
            self.regression_log.add_regression(regression)
            return False, regression
        return True, None
    
    def check_mes_scheduling(self, scheduling_score: float, cycle_index: int) -> Tuple[bool, Optional[OVC1Regression]]:
        """Check MES 1.0 scheduling determinism."""
        if scheduling_score < 0.80:
            regression = OVC1Regression(
                regression_type=OVC1RegressionType.MES_SCHEDULING_VIOLATION.value,
                affected_subsystem="mes",
                violation_message=f"MES scheduling determinism score {scheduling_score} below 0.80",
                severity="critical",
                cycle_detected=cycle_index
            )
            self.regression_log.add_regression(regression)
            return False, regression
        return True, None
    
    def check_dre_routing(self, routing_metadata: Dict[str, Any], cycle_index: int) -> Tuple[bool, Optional[OVC1Regression]]:
        """Check DRE 1.0 routing determinism."""
        if not routing_metadata.get("consistency", False):
            regression = OVC1Regression(
                regression_type=OVC1RegressionType.DRE_ROUTING_VIOLATION.value,
                affected_subsystem="dre",
                violation_message="DRE routing metadata consistency violated",
                severity="critical",
                cycle_detected=cycle_index
            )
            self.regression_log.add_regression(regression)
            return False, regression
        return True, None
    
    def check_envelope_consistency(self, current_hash: str, baseline_hash: str, cycle_index: int) -> Tuple[bool, Optional[OVC1Regression]]:
        """Check envelope consistency."""
        if current_hash != baseline_hash:
            regression = OVC1Regression(
                regression_type=OVC1RegressionType.ENVELOPE_CONSISTENCY_VIOLATION.value,
                affected_subsystem="envelope",
                violation_message=f"Envelope hash mismatch: {current_hash} != {baseline_hash}",
                severity="critical",
                cycle_detected=cycle_index
            )
            self.regression_log.add_regression(regression)
            return False, regression
        return True, None
    
    def check_failure_gates(self, gates_passing: bool, cycle_index: int) -> Tuple[bool, Optional[OVC1Regression]]:
        """Check failure gates."""
        if not gates_passing:
            regression = OVC1Regression(
                regression_type=OVC1RegressionType.FAILURE_GATE_VIOLATION.value,
                affected_subsystem="failure_gates",
                violation_message="Critical failure gate(s) failed",
                severity="critical",
                cycle_detected=cycle_index
            )
            self.regression_log.add_regression(regression)
            return False, regression
        return True, None
    
    def check_replay_determinism(self, replay_aligned: bool, cycle_index: int) -> Tuple[bool, Optional[OVC1Regression]]:
        """Check replay determinism."""
        if not replay_aligned:
            regression = OVC1Regression(
                regression_type=OVC1RegressionType.REPLAY_DETERMINISM_VIOLATION.value,
                affected_subsystem="replay",
                violation_message="Replay alignment failed",
                severity="critical",
                cycle_detected=cycle_index
            )
            self.regression_log.add_regression(regression)
            return False, regression
        return True, None
    
    def has_critical_regressions(self) -> bool:
        """Check if any critical regressions."""
        return len(self.regression_log.get_critical_regressions()) > 0


class OVC2RegressionDetectorValidator:
    """Validator for regression detector."""
    
    @staticmethod
    def validate_regression(regression: OVC1Regression) -> Tuple[bool, Optional[str]]:
        """Validate regression record."""
        if not regression.regression_type:
            return False, "Regression type required"
        if not regression.affected_subsystem:
            return False, "Affected subsystem required"
        return True, None
    
    @staticmethod
    def validate_log(log: OVC1RegressionLog) -> Tuple[bool, Optional[str]]:
        """Validate regression log."""
        if len(log.entries) != log.entry_count:
            return False, "Entry count mismatch"
        return True, None
