"""ECE 1.0 Validator - Cross-contract validation and failure gates."""

from dataclasses import dataclass
from typing import Dict, Any, Optional, Tuple, List
from enum import Enum
from cognition.e2e_envelope.ece_schema import ECESchema, ECEFailureGate


class ECEFailureType(Enum):
    """ECE failure types."""
    CRITICAL_INVARIANT = "critical_invariant"
    CRITICAL_FAULT = "critical_fault"
    DETERMINISTIC_MISMATCH = "deterministic_mismatch"
    CONTRACT_EVOLUTION_VIOLATION = "contract_evolution_violation"
    DETERMINISM_SCORE_BELOW_THRESHOLD = "determinism_score_below_threshold"
    PROVIDER_CERTIFICATION_FAILURE = "provider_certification_failure"


@dataclass
class ValidationResult:
    """Validation result."""
    passed: bool
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    violations: List[str] = None
    
    def __post_init__(self):
        if self.violations is None:
            self.violations = []


@dataclass
class ECEValidationFailure:
    """ECE validation failure."""
    failure_id: str
    failure_type: ECEFailureType
    severity: str
    error_code: str
    error_message: str
    blocks_execution: bool
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "failure_id": self.failure_id,
            "failure_type": self.failure_type.value,
            "severity": self.severity,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "blocks_execution": self.blocks_execution
        }


class ECEValidator:
    """Validates ECE 1.0 envelopes."""
    
    DETERMINISM_SCORE_THRESHOLD = 0.80
    CRITICAL_FAULT_GATE_THRESHOLD = 1
    
    def __init__(self):
        """Initialize validator."""
        self.failures: List[ECEValidationFailure] = []
    
    def validate_envelope(self, schema: ECESchema) -> Tuple[bool, Optional[str]]:
        """Validate full ECE envelope."""
        self.failures = []
        
        # Run all validation gates
        self._check_critical_invariant_gate(schema)
        self._check_critical_fault_gate(schema)
        self._check_deterministic_mismatch_gate(schema)
        self._check_contract_evolution_gate(schema)
        self._check_determinism_score_gate(schema)
        self._check_provider_certification_gate(schema)
        
        if self.failures:
            blocking = [f for f in self.failures if f.blocks_execution]
            if blocking:
                return False, f"Envelope validation failed: {len(blocking)} blocking failures"
        
        return True, None
    
    def _check_critical_invariant_gate(self, schema: ECESchema) -> None:
        """Check for critical invariants."""
        invariants = schema.invariants
        
        if not invariants:
            return
        
        for inv_id, inv_data in invariants.items():
            if isinstance(inv_data, dict) and not inv_data.get("verified", False):
                # Check if critical
                if inv_data.get("type", "").startswith("critical"):
                    self.failures.append(ECEValidationFailure(
                        failure_id=f"ECE_CRIT_INV_{inv_id}",
                        failure_type=ECEFailureType.CRITICAL_INVARIANT,
                        severity="critical",
                        error_code="CRIT_INVARIANT",
                        error_message=f"Critical invariant {inv_id} not verified",
                        blocks_execution=True
                    ))
    
    def _check_critical_fault_gate(self, schema: ECESchema) -> None:
        """Check for critical faults."""
        faults = schema.faults
        
        if not faults:
            return
        
        critical_count = 0
        for fault_id, fault_data in faults.items():
            if isinstance(fault_data, dict) and fault_data.get("severity") == "critical":
                critical_count += 1
        
        if critical_count >= self.CRITICAL_FAULT_GATE_THRESHOLD:
            self.failures.append(ECEValidationFailure(
                failure_id="ECE_CRIT_FAULT_001",
                failure_type=ECEFailureType.CRITICAL_FAULT,
                severity="critical",
                error_code="CRIT_FAULT",
                error_message=f"Critical fault count ({critical_count}) exceeds threshold",
                blocks_execution=True
            ))
    
    def _check_deterministic_mismatch_gate(self, schema: ECESchema) -> None:
        """Check for deterministic mismatches."""
        if not schema.replay:
            return
        
        for pair_id, pair_data in schema.replay.items():
            if isinstance(pair_data, dict) and pair_data.get("deterministic_mismatch", False):
                self.failures.append(ECEValidationFailure(
                    failure_id=f"ECE_DET_MISMATCH_{pair_id}",
                    failure_type=ECEFailureType.DETERMINISTIC_MISMATCH,
                    severity="critical",
                    error_code="DET_MISMATCH",
                    error_message=f"Deterministic mismatch detected in {pair_id}",
                    blocks_execution=True
                ))
    
    def _check_contract_evolution_gate(self, schema: ECESchema) -> None:
        """Check contract evolution violations."""
        if not schema.contract_evolution:
            return
        
        ceg = schema.contract_evolution
        
        if isinstance(ceg, dict) and ceg.get("violation_detected", False):
            self.failures.append(ECEValidationFailure(
                failure_id="ECE_CEG_VIOLATION_001",
                failure_type=ECEFailureType.CONTRACT_EVOLUTION_VIOLATION,
                severity="critical",
                error_code="CEG_VIOLATION",
                error_message="Contract evolution violation detected",
                blocks_execution=True
            ))
    
    def _check_determinism_score_gate(self, schema: ECESchema) -> None:
        """Check determinism score."""
        if not schema.stress:
            return
        
        for stress_id, stress_data in schema.stress.items():
            if isinstance(stress_data, dict):
                score = stress_data.get("determinism_score", 1.0)
                
                if score < self.DETERMINISM_SCORE_THRESHOLD:
                    severity = "critical" if score < 0.50 else "high"
                    self.failures.append(ECEValidationFailure(
                        failure_id=f"ECE_SCORE_{stress_id}",
                        failure_type=ECEFailureType.DETERMINISM_SCORE_BELOW_THRESHOLD,
                        severity=severity,
                        error_code="SCORE_BELOW_THRESHOLD",
                        error_message=f"Determinism score {score} below {self.DETERMINISM_SCORE_THRESHOLD}",
                        blocks_execution=(score < 0.50)
                    ))
    
    def _check_provider_certification_gate(self, schema: ECESchema) -> None:
        """Check provider certification status."""
        if not schema.providers:
            return
        
        for provider_id, provider_data in schema.providers.items():
            if isinstance(provider_data, dict) and not provider_data.get("certified", True):
                self.failures.append(ECEValidationFailure(
                    failure_id=f"ECE_PROV_CERT_{provider_id}",
                    failure_type=ECEFailureType.PROVIDER_CERTIFICATION_FAILURE,
                    severity="high",
                    error_code="PROV_NOT_CERTIFIED",
                    error_message=f"Provider {provider_id} not certified",
                    blocks_execution=True
                ))
    
    def validate_cross_contract_consistency(self, schema: ECESchema) -> Tuple[bool, Optional[str]]:
        """Validate cross-contract consistency."""
        contracts = schema.contracts
        
        # Check that all required subsystems are present
        required_subsystems = ["cic", "crc", "cec"]
        
        for subsys in required_subsystems:
            if subsys not in contracts:
                return False, f"Missing required subsystem: {subsys}"
        
        return True, None
    
    def validate_semantic_invariants(self, schema: ECESchema) -> Tuple[bool, Optional[str]]:
        """Validate semantic invariants."""
        invariants = schema.invariants
        
        if not invariants:
            return True, None
        
        critical_count = 0
        for inv_data in invariants.values():
            if isinstance(inv_data, dict) and not inv_data.get("verified", False):
                if inv_data.get("type", "").startswith("critical"):
                    critical_count += 1
        
        if critical_count > 0:
            return False, f"{critical_count} critical invariants unverified"
        
        return True, None
    
    def validate_pipeline_invariants(self, schema: ECESchema) -> Tuple[bool, Optional[str]]:
        """Validate pipeline invariants."""
        pipeline = schema.pipeline
        
        if not pipeline:
            return True, None  # Optional
        
        # Check pipeline stage consistency
        if isinstance(pipeline, dict):
            stages = pipeline.get("stages", [])
            if isinstance(stages, list) and len(stages) == 0 and "stages" in pipeline:
                return False, "No pipeline stages defined"
        
        return True, None
    
    def get_failure_summary(self) -> Dict[str, Any]:
        """Get failure summary."""
        return {
            "total_failures": len(self.failures),
            "critical_failures": len([f for f in self.failures if f.severity == "critical"]),
            "blocking_failures": len([f for f in self.failures if f.blocks_execution]),
            "failures": [f.to_dict() for f in self.failures]
        }
