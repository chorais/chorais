"""
DST 1.0: Deterministic Stress Test Suite - Failure Classifier

Implements DST failure gates and severity classification.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from enum import Enum


class FailureSeverity(Enum):
    """Failure severity levels."""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    WARNING = "warning"


class FailureGate(Enum):
    """DST failure gates."""
    CRITICAL_FAILURE = "critical_failure"
    MULTIPLE_HIGH_FAILURES = "multiple_high_failures"
    LOW_DETERMINISM_SCORE = "low_determinism_score"
    DETERMINISTIC_PROVIDER_MISMATCH = "deterministic_provider_mismatch"
    CONTRACT_EVOLUTION_MISMATCH = "contract_evolution_mismatch"


@dataclass
class DSTFailure:
    """Represents a DST failure."""
    failure_gate: FailureGate
    severity: FailureSeverity
    scenario_id: int
    cycle_number: int
    error_code: str
    error_message: str
    context: Dict[str, Any] = field(default_factory=dict)
    blocks_pipeline: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "failure_gate": self.failure_gate.value,
            "severity": self.severity.value,
            "scenario_id": self.scenario_id,
            "cycle_number": self.cycle_number,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "context": self.context,
            "blocks_pipeline": self.blocks_pipeline
        }


@dataclass
class FailureClassification:
    """Classification of all failures."""
    critical_count: int = 0
    high_count: int = 0
    medium_count: int = 0
    low_count: int = 0
    warning_count: int = 0
    failures: List[DSTFailure] = field(default_factory=list)
    determinism_score: float = 1.0
    pipeline_blocked: bool = False
    blocking_reasons: List[str] = field(default_factory=list)
    
    def add_failure(self, failure: DSTFailure):
        """Add a failure."""
        self.failures.append(failure)
        
        if failure.severity == FailureSeverity.CRITICAL:
            self.critical_count += 1
        elif failure.severity == FailureSeverity.HIGH:
            self.high_count += 1
        elif failure.severity == FailureSeverity.MEDIUM:
            self.medium_count += 1
        elif failure.severity == FailureSeverity.LOW:
            self.low_count += 1
        else:
            self.warning_count += 1
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "critical_count": self.critical_count,
            "high_count": self.high_count,
            "medium_count": self.medium_count,
            "low_count": self.low_count,
            "warning_count": self.warning_count,
            "determinism_score": self.determinism_score,
            "pipeline_blocked": self.pipeline_blocked,
            "blocking_reasons": self.blocking_reasons,
            "failures": [f.to_dict() for f in self.failures]
        }


class DSTFailureClassifier:
    """Classifies DST failures against gates."""
    
    # Failure gates
    CRITICAL_FAILURE_GATE = 1
    MULTIPLE_HIGH_FAILURES_GATE = 5
    DETERMINISM_SCORE_GATE = 0.80
    
    def __init__(self):
        """Initialize classifier."""
        self.classification = FailureClassification()
    
    def check_critical_failure_gate(self, critical_count: int) -> Tuple[bool, Optional[str]]:
        """Check critical failure gate."""
        if critical_count >= self.CRITICAL_FAILURE_GATE:
            return False, "CRITICAL_FAILURE_GATE_TRIGGERED"
        return True, None
    
    def check_high_failures_gate(self, high_count: int) -> Tuple[bool, Optional[str]]:
        """Check multiple high failures gate."""
        if high_count > self.MULTIPLE_HIGH_FAILURES_GATE:
            return False, "MULTIPLE_HIGH_FAILURES_GATE_TRIGGERED"
        return True, None
    
    def check_determinism_score_gate(self, score: float) -> Tuple[bool, Optional[str]]:
        """Check determinism score gate."""
        if score < self.DETERMINISM_SCORE_GATE:
            return False, "DETERMINISM_SCORE_GATE_TRIGGERED"
        return True, None
    
    def check_deterministic_provider_mismatch(self, provider: str, is_deterministic: bool) -> Tuple[bool, Optional[str]]:
        """Check deterministic provider mismatch gate."""
        deterministic_providers = ["openai", "claude"]
        if provider in deterministic_providers and not is_deterministic:
            return False, "DETERMINISTIC_PROVIDER_MISMATCH"
        return True, None
    
    def check_contract_evolution_mismatch(self, baseline_version: str, observed_version: str) -> Tuple[bool, Optional[str]]:
        """Check contract evolution mismatch gate."""
        if baseline_version != observed_version:
            return False, "CONTRACT_EVOLUTION_MISMATCH"
        return True, None
    
    def classify_failures(self, scenario_id: int, cycle_number: int, metrics: Dict[str, Any]) -> FailureClassification:
        """Classify all failures for a scenario."""
        self.classification = FailureClassification()
        self.classification.determinism_score = metrics.get("determinism_score", 1.0)
        
        # Check all gates
        gates_passed = 0
        gates_failed = 0
        
        # Gate 1: Critical failures
        critical_ok, critical_err = self.check_critical_failure_gate(metrics.get("critical_count", 0))
        if not critical_ok:
            failure = DSTFailure(
                failure_gate=FailureGate.CRITICAL_FAILURE,
                severity=FailureSeverity.CRITICAL,
                scenario_id=scenario_id,
                cycle_number=cycle_number,
                error_code=critical_err or "UNKNOWN",
                error_message="Critical failure detected",
                blocks_pipeline=True
            )
            self.classification.add_failure(failure)
            self.classification.blocking_reasons.append(critical_err or "UNKNOWN")
            gates_failed += 1
        else:
            gates_passed += 1
        
        # Gate 2: High failures
        high_ok, high_err = self.check_high_failures_gate(metrics.get("high_count", 0))
        if not high_ok:
            failure = DSTFailure(
                failure_gate=FailureGate.MULTIPLE_HIGH_FAILURES,
                severity=FailureSeverity.HIGH,
                scenario_id=scenario_id,
                cycle_number=cycle_number,
                error_code=high_err or "UNKNOWN",
                error_message="Multiple high failures detected",
                blocks_pipeline=True
            )
            self.classification.add_failure(failure)
            self.classification.blocking_reasons.append(high_err or "UNKNOWN")
            gates_failed += 1
        else:
            gates_passed += 1
        
        # Gate 3: Determinism score
        score_ok, score_err = self.check_determinism_score_gate(self.classification.determinism_score)
        if not score_ok:
            failure = DSTFailure(
                failure_gate=FailureGate.LOW_DETERMINISM_SCORE,
                severity=FailureSeverity.HIGH,
                scenario_id=scenario_id,
                cycle_number=cycle_number,
                error_code=score_err or "UNKNOWN",
                error_message=f"Determinism score too low: {self.classification.determinism_score}",
                blocks_pipeline=True
            )
            self.classification.add_failure(failure)
            self.classification.blocking_reasons.append(score_err or "UNKNOWN")
            gates_failed += 1
        else:
            gates_passed += 1
        
        # Gate 4: Deterministic provider mismatch
        provider = metrics.get("provider_type", "default")
        is_deterministic = metrics.get("deterministic", True)
        prov_ok, prov_err = self.check_deterministic_provider_mismatch(provider, is_deterministic)
        if not prov_ok:
            failure = DSTFailure(
                failure_gate=FailureGate.DETERMINISTIC_PROVIDER_MISMATCH,
                severity=FailureSeverity.CRITICAL,
                scenario_id=scenario_id,
                cycle_number=cycle_number,
                error_code=prov_err or "UNKNOWN",
                error_message="Deterministic provider produced non-deterministic output",
                blocks_pipeline=True
            )
            self.classification.add_failure(failure)
            self.classification.blocking_reasons.append(prov_err or "UNKNOWN")
            gates_failed += 1
        else:
            gates_passed += 1
        
        # Gate 5: Contract evolution mismatch
        baseline_version = metrics.get("baseline_contract_version", "1.0.0")
        observed_version = metrics.get("observed_contract_version", "1.0.0")
        contract_ok, contract_err = self.check_contract_evolution_mismatch(baseline_version, observed_version)
        if not contract_ok:
            failure = DSTFailure(
                failure_gate=FailureGate.CONTRACT_EVOLUTION_MISMATCH,
                severity=FailureSeverity.HIGH,
                scenario_id=scenario_id,
                cycle_number=cycle_number,
                error_code=contract_err or "UNKNOWN",
                error_message=f"Contract version mismatch: {baseline_version} != {observed_version}",
                blocks_pipeline=True
            )
            self.classification.add_failure(failure)
            self.classification.blocking_reasons.append(contract_err or "UNKNOWN")
            gates_failed += 1
        else:
            gates_passed += 1
        
        # Determine if pipeline is blocked
        self.classification.pipeline_blocked = gates_failed > 0
        
        return self.classification
    
    def get_classification(self) -> FailureClassification:
        """Get current classification."""
        return self.classification
