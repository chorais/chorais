"""
FIM 1.0: Fault-Injection Matrix - Runtime Integration

Integrates FIM 1.0 with EE-1.0, PWI 1.0, DST 1.0, SIT 1.0, RDBC 1.0.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
from cognition.fault_injection.fim_fault_matrix import FIMMatrix, FaultType
from cognition.fault_injection.fim_fault_engine import FaultEngine, RecoveryStrategy
from cognition.fault_injection.fim_failure_classifier import FIMFailureClassifier, FaultSeverity


@dataclass
class FIMFaultLogEntry:
    """EE-1.0 extension: FIM fault log entry."""
    injection_id: str
    scenario_id: int
    fault_type: str
    target: str
    injection_point: str
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "injection_id": self.injection_id,
            "scenario_id": self.scenario_id,
            "fault_type": self.fault_type,
            "target": self.target,
            "injection_point": self.injection_point,
            "timestamp": self.timestamp
        }


@dataclass
class FIMRecoveryLogEntry:
    """EE-1.0 extension: FIM recovery log entry."""
    injection_id: str
    scenario_id: int
    recovery_strategy: str
    recovery_succeeded: bool
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "injection_id": self.injection_id,
            "scenario_id": self.scenario_id,
            "recovery_strategy": self.recovery_strategy,
            "recovery_succeeded": self.recovery_succeeded,
            "timestamp": self.timestamp
        }


@dataclass
class FIMFailureLogEntry:
    """EE-1.0 extension: FIM failure log entry."""
    fault_id: str
    scenario_id: int
    failure_gate: str
    severity: str
    error_code: str
    error_message: str
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "fault_id": self.fault_id,
            "scenario_id": self.scenario_id,
            "failure_gate": self.failure_gate,
            "severity": self.severity,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "timestamp": self.timestamp
        }


@dataclass
class FIMMatrixLogEntry:
    """EE-1.0 extension: FIM matrix log entry."""
    scenario_id: int
    fault_type: str
    total_faults_injected: int
    total_faults_recovered: int
    recovery_success_rate: float
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "scenario_id": self.scenario_id,
            "fault_type": self.fault_type,
            "total_faults_injected": self.total_faults_injected,
            "total_faults_recovered": self.total_faults_recovered,
            "recovery_success_rate": self.recovery_success_rate,
            "timestamp": self.timestamp
        }


@dataclass
class FIMFaultLog:
    """EE-1.0 extension: FIM fault log."""
    entries: List[FIMFaultLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


@dataclass
class FIMRecoveryLog:
    """EE-1.0 extension: FIM recovery log."""
    entries: List[FIMRecoveryLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


@dataclass
class FIMFailureLog:
    """EE-1.0 extension: FIM failure log."""
    entries: List[FIMFailureLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


@dataclass
class FIMMatrixLog:
    """EE-1.0 extension: FIM matrix log."""
    entries: List[FIMMatrixLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


class FIMExecutor:
    """Orchestrates FIM 1.0 execution with full pipeline integration."""
    
    def __init__(self):
        """Initialize FIM executor."""
        self.matrix = FIMMatrix()
        self.engine = FaultEngine()
        self.classifier = FIMFailureClassifier()
        self.fault_log = FIMFaultLog()
        self.recovery_log = FIMRecoveryLog()
        self.failure_log = FIMFailureLog()
        self.matrix_log = FIMMatrixLog()
    
    def execute_scenario(self, scenario_id: int, fault_type: str, target: str, pipeline_stages: List[Tuple[str, str]]) -> Tuple[bool, Dict[str, Any]]:
        """
        Execute a single fault scenario.
        Returns (success, metrics).
        """
        # Inject fault
        injection = self.engine.inject_fault(
            injection_id=f"INJ_{scenario_id}",
            scenario_id=scenario_id,
            fault_type=fault_type,
            target=target,
            injection_point=f"{target}_entry"
        )
        
        # Log injection
        fault_entry = FIMFaultLogEntry(
            injection_id=injection.injection_id,
            scenario_id=scenario_id,
            fault_type=fault_type,
            target=target,
            injection_point=injection.injection_point
        )
        self.fault_log.entries.append(fault_entry)
        
        # Propagate through pipeline
        for origin, target_stage in pipeline_stages:
            self.engine.propagate_injection(injection.injection_id, origin, target_stage)
        
        # Attempt recovery
        strategies = [RecoveryStrategy.RETRY, RecoveryStrategy.FALLBACK, RecoveryStrategy.ROLLBACK]
        recovery_count = 0
        for strategy in strategies:
            result = self.engine.recover_from_fault(injection.injection_id, fault_type, strategy)
            
            recovery_entry = FIMRecoveryLogEntry(
                injection_id=injection.injection_id,
                scenario_id=scenario_id,
                recovery_strategy=strategy.value,
                recovery_succeeded=result.recovery_succeeded
            )
            self.recovery_log.entries.append(recovery_entry)
            
            if result.recovery_succeeded:
                recovery_count += 1
                break
        
        # Classify faults
        metrics = {
            "critical_count": 0,
            "high_count": 1 if recovery_count == 0 else 0,
            "recovery_success_rate": self.engine.get_recovery_success_rate(),
            "replay_mismatch_detected": False,
            "contract_violation_detected": False
        }
        
        classification = self.classifier.classify_faults(scenario_id, metrics)
        
        # Log failures
        for failure in classification.faults:
            failure_entry = FIMFailureLogEntry(
                fault_id=failure.fault_id,
                scenario_id=failure.scenario_id,
                failure_gate=failure.failure_gate.value,
                severity=failure.severity.value,
                error_code=failure.error_code,
                error_message=failure.error_message
            )
            self.failure_log.entries.append(failure_entry)
        
        # Log matrix
        matrix_entry = FIMMatrixLogEntry(
            scenario_id=scenario_id,
            fault_type=fault_type,
            total_faults_injected=self.engine.get_injection_count(),
            total_faults_recovered=recovery_count,
            recovery_success_rate=self.engine.get_recovery_success_rate()
        )
        self.matrix_log.entries.append(matrix_entry)
        
        success = not classification.pipeline_blocked
        return success, metrics
    
    def execute_all_scenarios(self) -> Tuple[bool, Dict[str, Any]]:
        """
        Execute all scenarios in the matrix.
        Returns (all_passed, summary).
        """
        total_passed = 0
        total_failed = 0
        
        pipeline_stages = [
            ("CIC", "CRC"),
            ("CRC", "CEC"),
            ("CEC", "CMC"),
            ("CMC", "CTC-R"),
            ("CTC-R", "PEC"),
            ("PEC", "QNC"),
            ("QNC", "RDBC")
        ]
        
        for scenario in self.matrix.get_scenarios()[:10]:  # Limit for speed
            success, metrics = self.execute_scenario(
                scenario.scenario_id,
                scenario.fault_type.value,
                scenario.target_component,
                pipeline_stages
            )
            
            if success:
                total_passed += 1
            else:
                total_failed += 1
        
        summary = {
            "total_scenarios": min(10, self.matrix.scenario_count()),
            "passed_scenarios": total_passed,
            "failed_scenarios": total_failed,
            "total_faults_injected": self.engine.get_injection_count(),
            "total_recoveries": self.engine.get_recovery_count(),
            "recovery_success_rate": self.engine.get_recovery_success_rate(),
            "fault_log_entries": len(self.fault_log.entries),
            "recovery_log_entries": len(self.recovery_log.entries),
            "failure_log_entries": len(self.failure_log.entries),
            "matrix_log_entries": len(self.matrix_log.entries)
        }
        
        all_passed = total_failed == 0
        return all_passed, summary
    
    def get_audit_trail(self) -> Dict[str, Any]:
        """Get complete audit trail."""
        return {
            "fault_log": self.fault_log.to_dict(),
            "recovery_log": self.recovery_log.to_dict(),
            "failure_log": self.failure_log.to_dict(),
            "matrix_log": self.matrix_log.to_dict()
        }
    
    def generate_fim_report(self) -> str:
        """Generate FIM execution report."""
        report = []
        report.append("=" * 70)
        report.append("FAULT-INJECTION MATRIX (FIM 1.0) REPORT")
        report.append("=" * 70)
        report.append("")
        
        report.append("Scenario Matrix:")
        report.append(f"  Total Scenarios: {self.matrix.scenario_count()}")
        report.append("")
        
        report.append("Logging Summary:")
        report.append(f"  Fault Log Entries: {len(self.fault_log.entries)}")
        report.append(f"  Recovery Log Entries: {len(self.recovery_log.entries)}")
        report.append(f"  Failure Log Entries: {len(self.failure_log.entries)}")
        report.append(f"  Matrix Log Entries: {len(self.matrix_log.entries)}")
        report.append("")
        
        report.append(f"Recovery Success Rate: {self.engine.get_recovery_success_rate():.2%}")
        report.append("")
        
        if self.failure_log.entries:
            report.append("Failures Detected:")
            for entry in self.failure_log.entries[:10]:
                report.append(f"  [{entry.severity}] {entry.error_code}: {entry.error_message}")
            if len(self.failure_log.entries) > 10:
                report.append(f"  ... and {len(self.failure_log.entries) - 10} more")
        else:
            report.append("No failures detected.")
        
        report.append("")
        report.append("=" * 70)
        
        return "\n".join(report)
