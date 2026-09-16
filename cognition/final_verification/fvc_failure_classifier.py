"""FVC Failure Classifier - Failure gate enforcement and classification."""

from dataclasses import dataclass
from typing import Dict, Any, Optional, Tuple, List
from enum import Enum


class FVCFailureType(Enum):
    """FVC failure types."""
    CRITICAL_INVARIANT = "critical_invariant"
    CRITICAL_FAULT = "critical_fault"
    DETERMINISTIC_MISMATCH = "deterministic_mismatch"
    CONTRACT_EVOLUTION_VIOLATION = "contract_evolution_violation"
    PROVIDER_CERTIFICATION_FAILURE = "provider_certification_failure"
    DETERMINISM_SCORE_LOW = "determinism_score_low"
    ECE_ENVELOPE_INVALID = "ece_envelope_invalid"


class FailureSeverity(Enum):
    """Failure severity levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class FVCFailure:
    """FVC validation failure."""
    failure_id: str
    failure_type: FVCFailureType
    severity: FailureSeverity
    error_code: str
    error_message: str
    blocks_execution: bool
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "failure_id": self.failure_id,
            "failure_type": self.failure_type.value,
            "severity": self.severity.value,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "blocks_execution": self.blocks_execution
        }


class FVCFailureClassifier:
    """Classifies and gates FVC failures."""
    
    DETERMINISM_SCORE_THRESHOLD = 0.80
    CRITICAL_FAULT_THRESHOLD = 1
    
    def __init__(self):
        """Initialize classifier."""
        self.failures: List[FVCFailure] = []
    
    def check_critical_invariant_gate(self, invariants: Dict[str, Any]) -> None:
        """Check for critical unverified invariants."""
        if not invariants:
            return
        
        for inv_id, inv_data in invariants.items():
            if isinstance(inv_data, dict) and not inv_data.get("verified", False):
                if inv_data.get("type", "").startswith("critical"):
                    self.failures.append(FVCFailure(
                        failure_id=f"FVC_CRIT_INV_{inv_id}",
                        failure_type=FVCFailureType.CRITICAL_INVARIANT,
                        severity=FailureSeverity.CRITICAL,
                        error_code="CRIT_INVARIANT_FAIL",
                        error_message=f"Critical invariant {inv_id} not verified",
                        blocks_execution=True
                    ))
    
    def check_critical_fault_gate(self, faults: Dict[str, Any]) -> None:
        """Check for critical faults."""
        if not faults:
            return
        
        critical_count = 0
        for fault_id, fault_data in faults.items():
            if isinstance(fault_data, dict) and fault_data.get("severity") == "critical":
                critical_count += 1
        
        if critical_count >= self.CRITICAL_FAULT_THRESHOLD:
            self.failures.append(FVCFailure(
                failure_id="FVC_CRIT_FAULT_001",
                failure_type=FVCFailureType.CRITICAL_FAULT,
                severity=FailureSeverity.CRITICAL,
                error_code="CRIT_FAULT",
                error_message=f"Critical fault count ({critical_count}) exceeds threshold",
                blocks_execution=True
            ))
    
    def check_deterministic_mismatch_gate(self, replay_data: Dict[str, Any]) -> None:
        """Check for deterministic mismatches."""
        if not replay_data:
            return
        
        for pair_id, pair_data in replay_data.items():
            if isinstance(pair_data, dict) and pair_data.get("deterministic_mismatch", False):
                self.failures.append(FVCFailure(
                    failure_id=f"FVC_DET_MISMATCH_{pair_id}",
                    failure_type=FVCFailureType.DETERMINISTIC_MISMATCH,
                    severity=FailureSeverity.CRITICAL,
                    error_code="DET_MISMATCH",
                    error_message=f"Deterministic mismatch in {pair_id}",
                    blocks_execution=True
                ))
    
    def check_contract_evolution_gate(self, ceg_data: Dict[str, Any]) -> None:
        """Check for contract evolution violations."""
        if not ceg_data:
            return
        
        if isinstance(ceg_data, dict) and ceg_data.get("violation_detected", False):
            self.failures.append(FVCFailure(
                failure_id="FVC_CEG_VIOLATION_001",
                failure_type=FVCFailureType.CONTRACT_EVOLUTION_VIOLATION,
                severity=FailureSeverity.CRITICAL,
                error_code="CEG_VIOLATION",
                error_message="Contract evolution violation detected",
                blocks_execution=True
            ))
    
    def check_provider_certification_gate(self, providers: Dict[str, Any]) -> None:
        """Check for provider certification failures."""
        if not providers:
            return
        
        for prov_id, prov_data in providers.items():
            if isinstance(prov_data, dict) and not prov_data.get("certified", True):
                self.failures.append(FVCFailure(
                    failure_id=f"FVC_PROV_CERT_{prov_id}",
                    failure_type=FVCFailureType.PROVIDER_CERTIFICATION_FAILURE,
                    severity=FailureSeverity.HIGH,
                    error_code="PROV_NOT_CERT",
                    error_message=f"Provider {prov_id} not certified",
                    blocks_execution=True
                ))
    
    def check_determinism_score_gate(self, stress_data: Dict[str, Any], score: float) -> None:
        """Check determinism score."""
        if score < self.DETERMINISM_SCORE_THRESHOLD:
            severity = FailureSeverity.CRITICAL if score < 0.50 else FailureSeverity.HIGH
            self.failures.append(FVCFailure(
                failure_id="FVC_SCORE_001",
                failure_type=FVCFailureType.DETERMINISM_SCORE_LOW,
                severity=severity,
                error_code="SCORE_BELOW_THRESHOLD",
                error_message=f"Determinism score {score} below {self.DETERMINISM_SCORE_THRESHOLD}",
                blocks_execution=(score < 0.50)
            ))
    
    def check_ece_envelope_gate(self, ece_status: str) -> None:
        """Check ECE envelope validity."""
        if ece_status not in ["created", "validated", "executed"]:
            self.failures.append(FVCFailure(
                failure_id="FVC_ECE_001",
                failure_type=FVCFailureType.ECE_ENVELOPE_INVALID,
                severity=FailureSeverity.CRITICAL,
                error_code="ECE_INVALID",
                error_message=f"ECE envelope invalid status: {ece_status}",
                blocks_execution=True
            ))
    
    def classify_all_failures(self, config: Dict[str, Any], determinism_score: float) -> None:
        """Classify all failure gates."""
        self.failures = []
        
        self.check_critical_invariant_gate(config.get("invariants", {}))
        self.check_critical_fault_gate(config.get("faults", {}))
        self.check_deterministic_mismatch_gate(config.get("replay", {}))
        self.check_contract_evolution_gate(config.get("contract_evolution", {}))
        self.check_provider_certification_gate(config.get("providers", {}))
        self.check_determinism_score_gate(config.get("stress", {}), determinism_score)
        self.check_ece_envelope_gate(config.get("ece_status", "validated"))
    
    def has_blocking_failures(self) -> bool:
        """Check if any blocking failures exist."""
        return any(f.blocks_execution for f in self.failures)
    
    def get_failure_summary(self) -> Dict[str, Any]:
        """Get failure summary."""
        blocking = [f for f in self.failures if f.blocks_execution]
        critical = [f for f in self.failures if f.severity == FailureSeverity.CRITICAL]
        
        return {
            "total_failures": len(self.failures),
            "blocking_failures": len(blocking),
            "critical_failures": len(critical),
            "failures": [f.to_dict() for f in self.failures]
        }
