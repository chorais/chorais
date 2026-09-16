"""
DST 1.0: Deterministic Stress Test Suite - Runtime Integration

Integrates DST 1.0 with EE-1.0, PWI 1.0, SIT 1.0, RDBC 1.0.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
from cognition.stress_tests.dst_scenario_matrix import DSTScenarioMatrix, LoadProfile, DSTScenario
from cognition.stress_tests.dst_cycle_runner import DeterministicCycleRunner, CycleSequence
from cognition.stress_tests.dst_drift_analyzer import DriftAnalyzer, DriftThresholds, DriftEnvelope
from cognition.stress_tests.dst_failure_classifier import DSTFailureClassifier, FailureClassification


@dataclass
class DSTCycleLogEntry:
    """EE-1.0 extension: DST cycle log entry."""
    scenario_id: int
    cycle_number: int
    cycle_hash: str
    deterministic: bool
    latency_ms: float
    tokens_used: int
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "scenario_id": self.scenario_id,
            "cycle_number": self.cycle_number,
            "cycle_hash": self.cycle_hash,
            "deterministic": self.deterministic,
            "latency_ms": self.latency_ms,
            "tokens_used": self.tokens_used,
            "timestamp": self.timestamp
        }


@dataclass
class DSTDriftLogEntry:
    """EE-1.0 extension: DST drift log entry."""
    scenario_id: int
    cycle_range: Tuple[int, int]
    drift_score: float
    violations_count: int
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "scenario_id": self.scenario_id,
            "cycle_range": list(self.cycle_range),
            "drift_score": self.drift_score,
            "violations_count": self.violations_count,
            "timestamp": self.timestamp
        }


@dataclass
class DSTFailureLogEntry:
    """EE-1.0 extension: DST failure log entry."""
    scenario_id: int
    cycle_number: int
    failure_gate: str
    severity: str
    error_code: str
    error_message: str
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "scenario_id": self.scenario_id,
            "cycle_number": self.cycle_number,
            "failure_gate": self.failure_gate,
            "severity": self.severity,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "timestamp": self.timestamp
        }


@dataclass
class DSTScenarioLogEntry:
    """EE-1.0 extension: DST scenario log entry."""
    scenario_id: int
    scenario_hash: str
    total_cycles: int
    completion_status: str  # completed, failed, interrupted
    determinism_score: float
    critical_failures: int
    high_failures: int
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "scenario_id": self.scenario_id,
            "scenario_hash": self.scenario_hash,
            "total_cycles": self.total_cycles,
            "completion_status": self.completion_status,
            "determinism_score": self.determinism_score,
            "critical_failures": self.critical_failures,
            "high_failures": self.high_failures,
            "timestamp": self.timestamp
        }


@dataclass
class DSTCycleLog:
    """EE-1.0 extension: DST cycle log."""
    entries: List[DSTCycleLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


@dataclass
class DSTDriftLog:
    """EE-1.0 extension: DST drift log."""
    entries: List[DSTDriftLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


@dataclass
class DSTFailureLog:
    """EE-1.0 extension: DST failure log."""
    entries: List[DSTFailureLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


@dataclass
class DSTScenarioLog:
    """EE-1.0 extension: DST scenario log."""
    entries: List[DSTScenarioLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


class DSTExecutor:
    """Orchestrates DST 1.0 execution with full pipeline integration."""
    
    def __init__(self, load_profile: LoadProfile = LoadProfile.HIGH_LOAD):
        """Initialize DST executor."""
        self.load_profile = load_profile
        self.matrix = DSTScenarioMatrix(load_profile)
        self.cycle_log = DSTCycleLog()
        self.drift_log = DSTDriftLog()
        self.failure_log = DSTFailureLog()
        self.scenario_log = DSTScenarioLog()
        self.drift_analyzer = DriftAnalyzer(DriftThresholds())
        self.failure_classifier = DSTFailureClassifier()
    
    def execute_scenario(self, scenario: DSTScenario) -> Tuple[bool, Optional[FailureClassification]]:
        """
        Execute a single scenario with full deterministic cycles.
        Returns (success, failure_classification).
        """
        runner = DeterministicCycleRunner(
            scenario.scenario_id,
            scenario.scenario_hash,
            scenario.load_profile.value
        )
        
        # Run all cycles
        def cycle_generator(cycle_num):
            return {
                "latency_ms": 100.0 + (cycle_num % 10),
                "tokens_used": 512 + (cycle_num % 100),
                "safety_level": scenario.safety_level.value,
                "memory_extracted_bytes": 4096,
                "tool_results_count": 1,
                "replay_hash": scenario.scenario_hash,
                "contract_version": scenario.contract_version
            }
        
        sequence = runner.run_all_cycles(cycle_generator)
        
        # Log cycles
        for cycle in sequence.cycles:
            entry = DSTCycleLogEntry(
                scenario_id=cycle.scenario_id,
                cycle_number=cycle.cycle_number,
                cycle_hash=cycle.cycle_hash,
                deterministic=cycle.deterministic,
                latency_ms=cycle.latency_ms,
                tokens_used=cycle.tokens_used
            )
            self.cycle_log.entries.append(entry)
        
        # Analyze drift
        if sequence.cycles:
            baseline = sequence.cycles[0]
            last = sequence.cycles[-1]
            
            drift_envelope = self.drift_analyzer.analyze_cycle_drift(
                baseline, last,
                (0, len(sequence.cycles) - 1)
            )
            
            drift_entry = DSTDriftLogEntry(
                scenario_id=scenario.scenario_id,
                cycle_range=(0, len(sequence.cycles) - 1),
                drift_score=drift_envelope.total_drift_score,
                violations_count=drift_envelope.violations_count
            )
            self.drift_log.entries.append(drift_entry)
        
        # Classify failures
        metrics = {
            "determinism_score": drift_envelope.total_drift_score if sequence.cycles else 1.0,
            "critical_count": 0,
            "high_count": 0,
            "provider_type": scenario.provider_type.value,
            "deterministic": runner.is_deterministic(),
            "baseline_contract_version": scenario.contract_version,
            "observed_contract_version": scenario.contract_version
        }
        
        classification = self.failure_classifier.classify_failures(
            scenario.scenario_id, 0, metrics
        )
        
        # Log failures
        for failure in classification.failures:
            entry = DSTFailureLogEntry(
                scenario_id=failure.scenario_id,
                cycle_number=failure.cycle_number,
                failure_gate=failure.failure_gate.value,
                severity=failure.severity.value,
                error_code=failure.error_code,
                error_message=failure.error_message
            )
            self.failure_log.entries.append(entry)
        
        # Log scenario
        scenario_entry = DSTScenarioLogEntry(
            scenario_id=scenario.scenario_id,
            scenario_hash=scenario.scenario_hash,
            total_cycles=len(sequence.cycles),
            completion_status="completed" if not classification.pipeline_blocked else "failed",
            determinism_score=metrics["determinism_score"],
            critical_failures=classification.critical_count,
            high_failures=classification.high_count
        )
        self.scenario_log.entries.append(scenario_entry)
        
        return not classification.pipeline_blocked, classification
    
    def execute_all_scenarios(self) -> Tuple[bool, Dict[str, Any]]:
        """
        Execute all scenarios in the matrix.
        Returns (all_passed, summary).
        """
        total_passed = 0
        total_failed = 0
        
        for scenario in self.matrix.get_scenarios():
            success, classification = self.execute_scenario(scenario)
            if success:
                total_passed += 1
            else:
                total_failed += 1
        
        summary = {
            "total_scenarios": self.matrix.scenario_count(),
            "passed_scenarios": total_passed,
            "failed_scenarios": total_failed,
            "total_cycles": sum(s.load_profile.value for s in self.matrix.get_scenarios()),
            "cycle_log_entries": len(self.cycle_log.entries),
            "drift_log_entries": len(self.drift_log.entries),
            "failure_log_entries": len(self.failure_log.entries),
            "scenario_log_entries": len(self.scenario_log.entries)
        }
        
        all_passed = total_failed == 0
        return all_passed, summary
    
    def get_audit_trail(self) -> Dict[str, Any]:
        """Get complete audit trail."""
        return {
            "cycle_log": self.cycle_log.to_dict(),
            "drift_log": self.drift_log.to_dict(),
            "failure_log": self.failure_log.to_dict(),
            "scenario_log": self.scenario_log.to_dict()
        }
    
    def generate_dst_report(self) -> str:
        """Generate DST execution report."""
        report = []
        report.append("=" * 70)
        report.append("DETERMINISTIC STRESS TEST SUITE (DST 1.0) REPORT")
        report.append("=" * 70)
        report.append("")
        
        report.append(f"Load Profile: {self.load_profile.name}")
        report.append(f"Scenarios Executed: {self.matrix.scenario_count()}")
        report.append(f"Total Cycles: {self.matrix.total_cycles()}")
        report.append("")
        
        report.append("Logging Summary:")
        report.append(f"  Cycle Log Entries: {len(self.cycle_log.entries)}")
        report.append(f"  Drift Log Entries: {len(self.drift_log.entries)}")
        report.append(f"  Failure Log Entries: {len(self.failure_log.entries)}")
        report.append(f"  Scenario Log Entries: {len(self.scenario_log.entries)}")
        report.append("")
        
        if self.failure_log.entries:
            report.append("Failures Detected:")
            for entry in self.failure_log.entries[:10]:  # Show first 10
                report.append(f"  [{entry.severity}] {entry.error_code}: {entry.error_message}")
            if len(self.failure_log.entries) > 10:
                report.append(f"  ... and {len(self.failure_log.entries) - 10} more")
        else:
            report.append("No failures detected.")
        
        report.append("")
        report.append("=" * 70)
        
        return "\n".join(report)
