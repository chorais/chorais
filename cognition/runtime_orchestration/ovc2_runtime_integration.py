"""OVC 2.0 Runtime Integration - EE-1.0 logging and orchestration integration."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
import uuid
from datetime import datetime
from cognition.runtime_orchestration.ovc2_verification_engine import OVC2VerificationEngine
from cognition.runtime_orchestration.ovc2_regression_detector import OVC2RegressionDetector
from cognition.runtime_orchestration.ovc2_failure_classifier import OVC2FailureClassifier


@dataclass
class OVC2VerificationLogEntry:
    """OVC2 verification log entry."""
    entry_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    cycle_index: int = 0
    matrix_cells_verified: int = 0
    regressions_detected: int = 0
    failures_detected: int = 0
    verification_status: str = "in_progress"
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_id": self.entry_id,
            "cycle_index": self.cycle_index,
            "matrix_cells_verified": self.matrix_cells_verified,
            "regressions_detected": self.regressions_detected,
            "failures_detected": self.failures_detected,
            "verification_status": self.verification_status,
            "timestamp": self.timestamp,
        }


@dataclass
class OVC2VerificationLog:
    """OVC2 verification log."""
    entries: List[OVC2VerificationLogEntry] = field(default_factory=list)
    entry_count: int = 0
    
    def add_entry(self, entry: OVC2VerificationLogEntry) -> None:
        """Add log entry."""
        self.entries.append(entry)
        self.entry_count = len(self.entries)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_count": self.entry_count,
            "entries_sample": [e.to_dict() for e in self.entries[:5]]
        }


class OVC2Runtime:
    """OVC2 runtime orchestration."""
    
    def __init__(self):
        """Initialize runtime."""
        self.execution_id = str(uuid.uuid4())
        self.engine = OVC2VerificationEngine()
        self.regression_detector = OVC2RegressionDetector()
        self.failure_classifier = OVC2FailureClassifier()
        self.verification_log = OVC2VerificationLog()
    
    def verify_cycle(self, cycle_index: int, mode: str, determinism_score: float,
                    drift_score: float, invariant_violations: int,
                    envelope_match: bool, replay_aligned: bool) -> bool:
        """Verify single cycle."""
        # Execute cycle in engine
        cycle = self.engine.execute_cycle(
            cycle_index, determinism_score, drift_score,
            invariant_violations, envelope_match, replay_aligned
        )
        
        # Check for regressions
        rol_ok, _ = self.regression_detector.check_rol_determinism(determinism_score, cycle_index)
        dre_ok, _ = self.regression_detector.check_dre_routing({"consistency": envelope_match}, cycle_index)
        envelope_ok, _ = self.regression_detector.check_envelope_consistency("current", "current", cycle_index)
        
        # Check for failures
        if not envelope_match:
            self.failure_classifier.classify_envelope_failure("Hash mismatch", cycle_index)
        if determinism_score < 0.75:
            self.failure_classifier.classify_determinism_failure(determinism_score, cycle_index)
        
        # Log verification event
        entry = OVC2VerificationLogEntry(
            cycle_index=cycle_index,
            matrix_cells_verified=1,
            regressions_detected=0 if (rol_ok and dre_ok and envelope_ok) else 1,
            failures_detected=len(self.failure_classifier.failures),
            verification_status="success" if cycle.all_gates_pass else "failure"
        )
        self.verification_log.add_entry(entry)
        
        return cycle.all_gates_pass
    
    def execute_verification_suite(self, modes: List[str]) -> bool:
        """Execute full verification suite."""
        # Build matrix
        matrix = self.engine.build_verification_matrix()
        
        # Run 2,000 cycles
        session = self.engine.replay_2000_cycles(modes)
        
        # Check for regressions
        has_regressions = self.regression_detector.has_critical_regressions()
        
        # Check for blocking failures
        has_blocking = self.failure_classifier.has_blocking_failures()
        
        return not has_regressions and not has_blocking
    
    def get_audit_trail(self) -> Dict[str, Any]:
        """Get audit trail."""
        return {
            "execution_id": self.execution_id,
            "verification_log": self.verification_log.to_dict(),
            "regression_count": len(self.regression_detector.regression_log.entries),
            "failure_count": len(self.failure_classifier.failures),
            "engine_cycles": len(self.engine.cycles),
        }
    
    def generate_report(self) -> str:
        """Generate runtime report."""
        session = self.engine.session or {}
        matrix = self.engine.matrix or {}
        
        report = f"""# OVC 2.0 Runtime Report

**Execution ID**: {self.execution_id}

## Verification Status

- **Cycles Executed**: {getattr(session, 'cycle_count', 0)}
- **Average Determinism**: {getattr(session, 'average_determinism', 0.0):.4f}
- **Envelope Mismatches**: {getattr(session, 'envelope_mismatches', 0)}
- **Replay Failures**: {getattr(session, 'replay_failures', 0)}
- **Gate Failures**: {getattr(session, 'gate_failures', 0)}

## Regression Detection

- **Regressions Detected**: {len(self.regression_detector.regression_log.entries)}
- **Critical Regressions**: {len(self.regression_detector.regression_log.get_critical_regressions())}

## Failure Classification

- **Total Failures**: {len(self.failure_classifier.failures)}
- **Blocking Failures**: {len([f for f in self.failure_classifier.failures if f.blocks_verification])}
- **Critical Failures**: {len([f for f in self.failure_classifier.failures if f.severity == 'critical'])}

## Verification Summary

- **Verification Passed**: {getattr(session, 'verification_passed', False)}
"""
        return report


class OVC2RuntimeValidator:
    """Validator for OVC2 runtime."""
    
    @staticmethod
    def validate_runtime_ready(runtime: OVC2Runtime) -> tuple:
        """Validate runtime is ready."""
        if not runtime.execution_id:
            return False, "Execution ID required"
        if runtime.engine is None:
            return False, "Engine required"
        return True, None
    
    @staticmethod
    def validate_audit_trail(runtime: OVC2Runtime) -> tuple:
        """Validate audit trail."""
        trail = runtime.get_audit_trail()
        if "execution_id" not in trail:
            return False, "Missing execution ID"
        if "verification_log" not in trail:
            return False, "Missing verification log"
        return True, None
