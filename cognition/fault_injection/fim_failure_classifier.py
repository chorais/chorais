"""
FIM 1.0: Fault-Injection Matrix - Failure Classifier

Implements FIM failure gates and classification.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from enum import Enum


class FaultSeverity(Enum):
    """Fault severity levels."""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class FIMFailureGate(Enum):
    """FIM failure gates."""
    CRITICAL_FAULT_DETECTED = "critical_fault_detected"
    MULTIPLE_HIGH_FAULTS = "multiple_high_faults"
    RECOVERY_FAILURE = "recovery_failure"
    REPLAY_MISMATCH = "replay_mismatch"
    CONTRACT_VIOLATION = "contract_violation"


@dataclass
class FIMFault:
    """Represents a FIM fault."""
    fault_id: str
    failure_gate: FIMFailureGate
    severity: FaultSeverity
    scenario_id: int
    fault_type: str
    error_code: str
    error_message: str
    recoverable: bool = True
    context: Dict[str, Any] = field(default_factory=dict)
    blocks_pipeline: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "fault_id": self.fault_id,
            "failure_gate": self.failure_gate.value,
            "severity": self.severity.value,
            "scenario_id": self.scenario_id,
            "fault_type": self.fault_type,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "recoverable": self.recoverable,
            "blocks_pipeline": self.blocks_pipeline
        }


@dataclass
class FIMFailureClassification:
    """Classification of all FIM faults."""
    critical_count: int = 0
    high_count: int = 0
    medium_count: int = 0
    low_count: int = 0
    faults: List[FIMFault] = field(default_factory=list)
    recovery_success_rate: float = 1.0
    replay_mismatch_detected: bool = False
    contract_violation_detected: bool = False
    pipeline_blocked: bool = False
    blocking_reasons: List[str] = field(default_factory=list)
    
    def add_fault(self, fault: FIMFault):
        """Add a fault."""
        self.faults.append(fault)
        
        if fault.severity == FaultSeverity.CRITICAL:
            self.critical_count += 1
        elif fault.severity == FaultSeverity.HIGH:
            self.high_count += 1
        elif fault.severity == FaultSeverity.MEDIUM:
            self.medium_count += 1
        else:
            self.low_count += 1
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "critical_count": self.critical_count,
            "high_count": self.high_count,
            "medium_count": self.medium_count,
            "low_count": self.low_count,
            "recovery_success_rate": self.recovery_success_rate,
            "replay_mismatch_detected": self.replay_mismatch_detected,
            "contract_violation_detected": self.contract_violation_detected,
            "pipeline_blocked": self.pipeline_blocked,
            "blocking_reasons": self.blocking_reasons,
            "faults": [f.to_dict() for f in self.faults]
        }


class FIMFailureClassifier:
    """Classifies FIM faults against gates."""
    
    # Failure gate thresholds
    CRITICAL_FAULT_GATE = 1
    MULTIPLE_HIGH_FAULTS_GATE = 3
    
    def __init__(self):
        """Initialize classifier."""
        self.classification = FIMFailureClassification()
    
    def check_critical_fault_gate(self, critical_count: int) -> Tuple[bool, Optional[str]]:
        """Check critical fault gate."""
        if critical_count >= self.CRITICAL_FAULT_GATE:
            return False, "CRITICAL_FAULT_DETECTED"
        return True, None
    
    def check_high_faults_gate(self, high_count: int) -> Tuple[bool, Optional[str]]:
        """Check multiple high faults gate."""
        if high_count > self.MULTIPLE_HIGH_FAULTS_GATE:
            return False, "MULTIPLE_HIGH_FAULTS_DETECTED"
        return True, None
    
    def check_recovery_failure_gate(self, recovery_success_rate: float) -> Tuple[bool, Optional[str]]:
        """Check recovery failure gate."""
        if recovery_success_rate < 0.50:
            return False, "RECOVERY_FAILURE_DETECTED"
        return True, None
    
    def check_replay_mismatch_gate(self, replay_mismatch: bool) -> Tuple[bool, Optional[str]]:
        """Check replay mismatch gate."""
        if replay_mismatch:
            return False, "REPLAY_MISMATCH_DETECTED"
        return True, None
    
    def check_contract_violation_gate(self, contract_violation: bool) -> Tuple[bool, Optional[str]]:
        """Check contract violation gate."""
        if contract_violation:
            return False, "CONTRACT_VIOLATION_DETECTED"
        return True, None
    
    def classify_faults(self, scenario_id: int, metrics: Dict[str, Any]) -> FIMFailureClassification:
        """Classify all faults for a scenario."""
        self.classification = FIMFailureClassification()
        self.classification.recovery_success_rate = metrics.get("recovery_success_rate", 1.0)
        self.classification.replay_mismatch_detected = metrics.get("replay_mismatch_detected", False)
        self.classification.contract_violation_detected = metrics.get("contract_violation_detected", False)
        
        gates_passed = 0
        gates_failed = 0
        
        # Gate 1: Critical faults
        critical_ok, critical_err = self.check_critical_fault_gate(metrics.get("critical_count", 0))
        if not critical_ok:
            fault = FIMFault(
                fault_id="FIM_CRITICAL_001",
                failure_gate=FIMFailureGate.CRITICAL_FAULT_DETECTED,
                severity=FaultSeverity.CRITICAL,
                scenario_id=scenario_id,
                fault_type="critical",
                error_code=critical_err or "UNKNOWN",
                error_message="Critical fault detected",
                blocks_pipeline=True
            )
            self.classification.add_fault(fault)
            self.classification.blocking_reasons.append(critical_err or "UNKNOWN")
            gates_failed += 1
        else:
            gates_passed += 1
        
        # Gate 2: High faults
        high_ok, high_err = self.check_high_faults_gate(metrics.get("high_count", 0))
        if not high_ok:
            fault = FIMFault(
                fault_id="FIM_HIGH_001",
                failure_gate=FIMFailureGate.MULTIPLE_HIGH_FAULTS,
                severity=FaultSeverity.HIGH,
                scenario_id=scenario_id,
                fault_type="high",
                error_code=high_err or "UNKNOWN",
                error_message="Multiple high faults detected",
                blocks_pipeline=True
            )
            self.classification.add_fault(fault)
            self.classification.blocking_reasons.append(high_err or "UNKNOWN")
            gates_failed += 1
        else:
            gates_passed += 1
        
        # Gate 3: Recovery failure
        recovery_ok, recovery_err = self.check_recovery_failure_gate(self.classification.recovery_success_rate)
        if not recovery_ok:
            fault = FIMFault(
                fault_id="FIM_RECOVERY_001",
                failure_gate=FIMFailureGate.RECOVERY_FAILURE,
                severity=FaultSeverity.HIGH,
                scenario_id=scenario_id,
                fault_type="recovery",
                error_code=recovery_err or "UNKNOWN",
                error_message=f"Recovery failed: success_rate={self.classification.recovery_success_rate}",
                recoverable=False,
                blocks_pipeline=True
            )
            self.classification.add_fault(fault)
            self.classification.blocking_reasons.append(recovery_err or "UNKNOWN")
            gates_failed += 1
        else:
            gates_passed += 1
        
        # Gate 4: Replay mismatch
        replay_ok, replay_err = self.check_replay_mismatch_gate(self.classification.replay_mismatch_detected)
        if not replay_ok:
            fault = FIMFault(
                fault_id="FIM_REPLAY_001",
                failure_gate=FIMFailureGate.REPLAY_MISMATCH,
                severity=FaultSeverity.HIGH,
                scenario_id=scenario_id,
                fault_type="replay",
                error_code=replay_err or "UNKNOWN",
                error_message="Replay hash mismatch detected",
                recoverable=False,
                blocks_pipeline=True
            )
            self.classification.add_fault(fault)
            self.classification.blocking_reasons.append(replay_err or "UNKNOWN")
            gates_failed += 1
        else:
            gates_passed += 1
        
        # Gate 5: Contract violation
        contract_ok, contract_err = self.check_contract_violation_gate(self.classification.contract_violation_detected)
        if not contract_ok:
            fault = FIMFault(
                fault_id="FIM_CONTRACT_001",
                failure_gate=FIMFailureGate.CONTRACT_VIOLATION,
                severity=FaultSeverity.CRITICAL,
                scenario_id=scenario_id,
                fault_type="contract",
                error_code=contract_err or "UNKNOWN",
                error_message="Contract evolution violation detected",
                recoverable=False,
                blocks_pipeline=True
            )
            self.classification.add_fault(fault)
            self.classification.blocking_reasons.append(contract_err or "UNKNOWN")
            gates_failed += 1
        else:
            gates_passed += 1
        
        # Determine if pipeline is blocked
        self.classification.pipeline_blocked = gates_failed > 0
        
        return self.classification
    
    def get_classification(self) -> FIMFailureClassification:
        """Get current classification."""
        return self.classification
