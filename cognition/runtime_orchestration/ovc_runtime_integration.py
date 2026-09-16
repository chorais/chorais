"""OVC Runtime Integration - EE-1.0 logging and pipeline integration."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from datetime import datetime
import uuid

from cognition.runtime_orchestration.ovc_verification_engine import OVCVerificationEngine
from cognition.runtime_orchestration.ovc_failure_classifier import OVCFailureClassifier
from cognition.runtime_orchestration.ovc_certification_bundle import OVCCertificationBundle


@dataclass
class OVCVerificationLogEntry:
    """Log entry for OVC verification event."""
    entry_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    execution_id: str = ""
    verification_stage: str = ""
    layer_name: str = ""
    subsystem_name: str = ""
    status: str = ""
    details: Optional[Dict[str, Any]] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_id": self.entry_id,
            "execution_id": self.execution_id,
            "verification_stage": self.verification_stage,
            "layer_name": self.layer_name,
            "subsystem_name": self.subsystem_name,
            "status": self.status,
            "details": self.details,
            "timestamp": self.timestamp,
        }


@dataclass
class OVCFailureLogEntry:
    """Log entry for OVC failure event."""
    failure_log_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    execution_id: str = ""
    failure_id: str = ""
    failure_type: str = ""
    severity: str = ""
    error_code: str = ""
    error_message: str = ""
    blocks_orchestration: bool = False
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "failure_log_id": self.failure_log_id,
            "execution_id": self.execution_id,
            "failure_id": self.failure_id,
            "failure_type": self.failure_type,
            "severity": self.severity,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "blocks_orchestration": self.blocks_orchestration,
            "timestamp": self.timestamp,
        }


@dataclass
class OVCOrchestrationLogEntry:
    """Log entry for orchestration cycle event."""
    orchestration_log_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    execution_id: str = ""
    cycle_number: int = 0
    rol_aligned: bool = False
    mes_aligned: bool = False
    dre_aligned: bool = False
    determinism_score: float = 0.0
    cycle_status: str = ""
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "orchestration_log_id": self.orchestration_log_id,
            "execution_id": self.execution_id,
            "cycle_number": self.cycle_number,
            "rol_aligned": self.rol_aligned,
            "mes_aligned": self.mes_aligned,
            "dre_aligned": self.dre_aligned,
            "determinism_score": self.determinism_score,
            "cycle_status": self.cycle_status,
            "timestamp": self.timestamp,
        }


@dataclass
class OVCVerificationLog:
    """Log for OVC verification events."""
    entries: List[OVCVerificationLogEntry] = field(default_factory=list)
    
    def add_entry(self, entry: OVCVerificationLogEntry) -> None:
        """Add entry to log."""
        self.entries.append(entry)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_count": len(self.entries),
            "entries": [e.to_dict() for e in self.entries],
        }


@dataclass
class OVCFailureLog:
    """Log for OVC failure events."""
    entries: List[OVCFailureLogEntry] = field(default_factory=list)
    
    def add_entry(self, entry: OVCFailureLogEntry) -> None:
        """Add entry to log."""
        self.entries.append(entry)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_count": len(self.entries),
            "entries": [e.to_dict() for e in self.entries],
        }


@dataclass
class OVCOrchestrationLog:
    """Log for orchestration cycle events."""
    entries: List[OVCOrchestrationLogEntry] = field(default_factory=list)
    
    def add_entry(self, entry: OVCOrchestrationLogEntry) -> None:
        """Add entry to log."""
        self.entries.append(entry)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_count": len(self.entries),
            "entries": [e.to_dict() for e in self.entries],
        }


class OVCRuntime:
    """Runtime for OVC verification with EE-1.0 integration."""
    
    def __init__(self):
        """Initialize OVC runtime."""
        self.execution_id = str(uuid.uuid4())
        self.engine: Optional[OVCVerificationEngine] = None
        self.verification_log = OVCVerificationLog()
        self.failure_log = OVCFailureLog()
        self.orchestration_log = OVCOrchestrationLog()
        self.bundle: Optional[OVCCertificationBundle] = None
    
    def initialize_verification_engine(self) -> bool:
        """Initialize verification engine."""
        self.engine = OVCVerificationEngine()
        success = self.engine.initialize()
        
        if success:
            entry = OVCVerificationLogEntry(
                execution_id=self.execution_id,
                verification_stage="initialization",
                status="engine_initialized"
            )
            self.verification_log.add_entry(entry)
        
        return success
    
    def execute_verification_entry(self) -> bool:
        """Execute verification entry point."""
        if not self.engine:
            return False
        
        entry = OVCVerificationLogEntry(
            execution_id=self.execution_id,
            verification_stage="entry_verification",
            status="entry_point_executed"
        )
        self.verification_log.add_entry(entry)
        return True
    
    def execute_orchestration_verification(self, cycle_count: int = 1000) -> bool:
        """Execute orchestration verification with ROL + MES + DRE."""
        if not self.engine:
            return False
        
        # Run replay loop
        result = self.engine.run_verification_replay_loop(cycle_count)
        
        # Log cycles
        for cycle in self.engine.cycles:
            log_entry = OVCOrchestrationLogEntry(
                execution_id=self.execution_id,
                cycle_number=cycle.cycle_number,
                rol_aligned=cycle.rol_aligned,
                mes_aligned=cycle.mes_aligned,
                dre_aligned=cycle.dre_aligned,
                determinism_score=cycle.determinism_score,
                cycle_status="success" if (cycle.rol_aligned and cycle.mes_aligned and cycle.dre_aligned) else "failed"
            )
            self.orchestration_log.add_entry(log_entry)
        
        # Log verification entry
        entry = OVCVerificationLogEntry(
            execution_id=self.execution_id,
            verification_stage="orchestration_verification",
            status="completed",
            details={
                "cycles_run": cycle_count,
                "successful_cycles": result.successful_cycles,
                "determinism_score": result.determinism_score,
                "failures": result.failures_found,
            }
        )
        self.verification_log.add_entry(entry)
        
        return result.verification_passed
    
    def classify_failures(self) -> bool:
        """Classify all verification failures."""
        if not self.engine or not self.engine.failure_classifier:
            return False
        
        # Log failures
        for failure in self.engine.failure_classifier.failures:
            log_entry = OVCFailureLogEntry(
                execution_id=self.execution_id,
                failure_id=failure.failure_id,
                failure_type=failure.failure_type.value,
                severity=failure.severity.value,
                error_code=failure.error_code,
                error_message=failure.error_message,
                blocks_orchestration=failure.blocks_orchestration,
            )
            self.failure_log.add_entry(log_entry)
        
        entry = OVCVerificationLogEntry(
            execution_id=self.execution_id,
            verification_stage="failure_classification",
            status="completed",
            details={
                "total_failures": len(self.engine.failure_classifier.failures),
                "critical_failures": len(self.engine.failure_classifier.get_critical_failures()),
                "blocking_failures": sum(1 for f in self.engine.failure_classifier.failures if f.blocks_orchestration),
            }
        )
        self.verification_log.add_entry(entry)
        
        return not self.engine.failure_classifier.has_blocking_failures()
    
    def verify_matrix_cells(self) -> bool:
        """Verify matrix cells."""
        if not self.engine:
            return False
        
        matrix = self.engine.verify_matrix_cells()
        
        entry = OVCVerificationLogEntry(
            execution_id=self.execution_id,
            verification_stage="matrix_verification",
            status="completed",
            details={
                "total_cells": len(matrix.cells),
                "verified_cells": len(matrix.get_verified_cells()),
                "matrix_hash": matrix.get_matrix_hash(),
            }
        )
        self.verification_log.add_entry(entry)
        
        return len(matrix.get_verified_cells()) == len(matrix.cells)
    
    def execute_verification_exit(self) -> bool:
        """Execute verification exit point."""
        entry = OVCVerificationLogEntry(
            execution_id=self.execution_id,
            verification_stage="exit_verification",
            status="exit_point_executed"
        )
        self.verification_log.add_entry(entry)
        return True
    
    def generate_certification_bundle(self) -> Optional[OVCCertificationBundle]:
        """Generate certification bundle."""
        if not self.engine:
            return None
        
        self.bundle = OVCCertificationBundle(self.engine)
        
        entry = OVCVerificationLogEntry(
            execution_id=self.execution_id,
            verification_stage="certification_generation",
            status="bundle_generated",
            details={
                "report_id": self.bundle.metadata.report_id,
                "verification_passed": self.engine.result.verification_passed if self.engine.result else False,
            }
        )
        self.verification_log.add_entry(entry)
        
        return self.bundle
    
    def get_audit_trail(self) -> Dict[str, Any]:
        """Get complete audit trail."""
        return {
            "execution_id": self.execution_id,
            "verification_log": self.verification_log.to_dict(),
            "failure_log": self.failure_log.to_dict(),
            "orchestration_log": self.orchestration_log.to_dict(),
            "engine_summary": self.engine.get_verification_summary() if self.engine else {},
        }
    
    def generate_report(self) -> str:
        """Generate complete verification report."""
        if not self.bundle:
            return ""
        
        return self.bundle.generate_ovc_summary_markdown()
    
    def get_verification_status(self) -> Dict[str, Any]:
        """Get current verification status."""
        if not self.engine or not self.engine.result:
            return {
                "status": "not_started",
                "execution_id": self.execution_id,
            }
        
        return {
            "status": "success" if self.engine.result.verification_passed else "failed",
            "execution_id": self.execution_id,
            "verification_result": self.engine.result.to_dict(),
            "verification_summary": self.engine.get_verification_summary(),
        }


class OVCRuntimeValidator:
    """Validator for OVC runtime."""
    
    @staticmethod
    def validate_runtime_ready(runtime: OVCRuntime) -> tuple[bool, Optional[str]]:
        """Validate runtime is ready for verification."""
        if not runtime.engine:
            return False, "Engine not initialized"
        return True, None
    
    @staticmethod
    def validate_audit_trail(runtime: OVCRuntime) -> tuple[bool, Optional[str]]:
        """Validate audit trail is complete."""
        trail = runtime.get_audit_trail()
        required_keys = ["execution_id", "verification_log", "failure_log", "orchestration_log"]
        for key in required_keys:
            if key not in trail:
                return False, f"Audit trail missing {key}"
        return True, None
    
    @staticmethod
    def validate_certification_bundle(runtime: OVCRuntime) -> tuple[bool, Optional[str]]:
        """Validate certification bundle."""
        if not runtime.bundle:
            return False, "No certification bundle generated"
        
        try:
            report = runtime.bundle.generate_ovc_report()
            if not report or "report_id" not in report:
                return False, "Bundle report is invalid"
            return True, None
        except Exception as e:
            return False, f"Bundle validation failed: {str(e)}"
