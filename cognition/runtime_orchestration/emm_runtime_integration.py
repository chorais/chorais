"""EMM Runtime Integration - EE-1.0 logging and pipeline integration."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
import uuid
from datetime import datetime
import json

from cognition.runtime_orchestration.emm_mode_model import EMMMode
from cognition.runtime_orchestration.emm_mode_selector import EMMSelector, EMMContext
from cognition.runtime_orchestration.emm_mode_enforcer import EMMEnforcer
from cognition.runtime_orchestration.emm_failure_handler import EMMFailureHandler


@dataclass
class EMMLogEntry:
    """Log entry for EMM mode events."""
    entry_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    execution_id: str = ""
    event_type: str = ""  # "mode_selection", "mode_enforcement", "mode_transition"
    mode_name: str = ""
    status: str = ""
    details: Optional[Dict[str, Any]] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_id": self.entry_id,
            "execution_id": self.execution_id,
            "event_type": self.event_type,
            "mode_name": self.mode_name,
            "status": self.status,
            "details": self.details,
            "timestamp": self.timestamp,
        }


@dataclass
class EMMTransitionLogEntry:
    """Log entry for mode transitions."""
    transition_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    execution_id: str = ""
    from_mode: str = ""
    to_mode: str = ""
    reason: str = ""
    success: bool = False
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "transition_id": self.transition_id,
            "execution_id": self.execution_id,
            "from_mode": self.from_mode,
            "to_mode": self.to_mode,
            "reason": self.reason,
            "success": self.success,
            "timestamp": self.timestamp,
        }


@dataclass
class EMMFailureLogEntry:
    """Log entry for EMM failure events."""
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
class EMMLog:
    """Log for EMM mode events."""
    entries: List[EMMLogEntry] = field(default_factory=list)
    
    def add_entry(self, entry: EMMLogEntry) -> None:
        """Add entry to log."""
        self.entries.append(entry)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entry_count": len(self.entries),
            "entries": [e.to_dict() for e in self.entries],
        }


@dataclass
class EMMTransitionLog:
    """Log for mode transitions."""
    entries: List[EMMTransitionLogEntry] = field(default_factory=list)
    
    def add_entry(self, entry: EMMTransitionLogEntry) -> None:
        """Add entry to log."""
        self.entries.append(entry)
    
    def get_successful_transitions(self) -> List[EMMTransitionLogEntry]:
        """Get successful transitions."""
        return [e for e in self.entries if e.success]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "transition_count": len(self.entries),
            "successful_transitions": len(self.get_successful_transitions()),
            "transitions": [e.to_dict() for e in self.entries],
        }


@dataclass
class EMMFailureLog:
    """Log for EMM failures."""
    entries: List[EMMFailureLogEntry] = field(default_factory=list)
    
    def add_entry(self, entry: EMMFailureLogEntry) -> None:
        """Add entry to log."""
        self.entries.append(entry)
    
    def get_blocking_failures(self) -> List[EMMFailureLogEntry]:
        """Get blocking failures."""
        return [e for e in self.entries if e.blocks_orchestration]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "failure_count": len(self.entries),
            "blocking_failures": len(self.get_blocking_failures()),
            "failures": [e.to_dict() for e in self.entries],
        }


class EMMRuntime:
    """EMM runtime integration."""
    
    def __init__(self):
        """Initialize EMM runtime."""
        self.execution_id = str(uuid.uuid4())
        self.selector = EMMSelector()
        self.enforcer = EMMEnforcer()
        self.failure_handler = EMMFailureHandler()
        
        self.emm_log = EMMLog()
        self.transition_log = EMMTransitionLog()
        self.failure_log = EMMFailureLog()
        
        self.current_mode: Optional[EMMMode] = None
    
    def initialize_modes(self) -> bool:
        """Initialize available modes."""
        from cognition.runtime_orchestration.emm_mode_model import (
            EMMNormalMode, EMMStressTestMode, EMMFaultInjectionMode,
            EMMCertificationMode, EMMReplayDeterminismMode, EMMProviderCertificationMode
        )
        
        modes = [
            EMMNormalMode.create(),
            EMMStressTestMode.create(),
            EMMFaultInjectionMode.create(),
            EMMCertificationMode.create(),
            EMMReplayDeterminismMode.create(),
            EMMProviderCertificationMode.create(),
        ]
        
        for mode in modes:
            self.selector.register_mode(mode)
        
        entry = EMMLogEntry(
            execution_id=self.execution_id,
            event_type="initialization",
            status="modes_registered",
            details={"mode_count": len(modes)},
        )
        self.emm_log.add_entry(entry)
        return True
    
    def select_mode_explicit(self, mode: EMMMode, context: EMMContext) -> bool:
        """Explicitly select a mode."""
        result = self.selector.explicit_select(mode, context)
        
        entry = EMMLogEntry(
            execution_id=self.execution_id,
            event_type="mode_selection",
            mode_name=mode.mode_name.value,
            status="selected" if result.success else "failed",
            details={"reason": result.reason, "method": "explicit"},
        )
        self.emm_log.add_entry(entry)
        
        if result.success:
            self._transition_to_mode(mode)
            return True
        return False
    
    def select_mode_implicit(self, context: EMMContext) -> bool:
        """Implicitly select a mode."""
        result = self.selector.implicit_select(context)
        
        entry = EMMLogEntry(
            execution_id=self.execution_id,
            event_type="mode_selection",
            mode_name=result.selected_mode.mode_name.value if result.selected_mode else "none",
            status="selected" if result.success else "failed",
            details={"reason": result.reason, "method": "implicit"},
        )
        self.emm_log.add_entry(entry)
        
        if result.success:
            self._transition_to_mode(result.selected_mode)
            return True
        return False
    
    def _transition_to_mode(self, mode: EMMMode) -> bool:
        """Transition to a mode."""
        from_mode = self.current_mode.mode_name.value if self.current_mode else "none"
        to_mode = mode.mode_name.value
        
        # Enforce mode
        enforcement_result = self.enforcer.enforce_mode(mode)
        
        transition_entry = EMMTransitionLogEntry(
            execution_id=self.execution_id,
            from_mode=from_mode,
            to_mode=to_mode,
            reason=f"Transitioning from {from_mode} to {to_mode}",
            success=enforcement_result.success,
        )
        self.transition_log.add_entry(transition_entry)
        
        if enforcement_result.success:
            self.current_mode = mode
            
            entry = EMMLogEntry(
                execution_id=self.execution_id,
                event_type="mode_enforcement",
                mode_name=to_mode,
                status="enforced",
                details={
                    "rol_applied": enforcement_result.rol_applied,
                    "mes_applied": enforcement_result.mes_applied,
                    "dre_applied": enforcement_result.dre_applied,
                },
            )
            self.emm_log.add_entry(entry)
            return True
        
        # Log failure
        entry = EMMLogEntry(
            execution_id=self.execution_id,
            event_type="mode_enforcement",
            mode_name=to_mode,
            status="failed",
            details={"error": enforcement_result.error_message},
        )
        self.emm_log.add_entry(entry)
        return False
    
    def validate_mode_selection(self, mode_name: str, context: EMMContext) -> bool:
        """Validate mode selection."""
        # Check for invalid mode
        passed, failure = self.failure_handler.check_invalid_mode(mode_name, self.execution_id)
        if not passed:
            self._log_failure(failure)
            return False
        
        # Check safety constraints
        passed, failure = self.failure_handler.check_unsafe_mode_selection(
            mode_name, context.safety_level, self.execution_id
        )
        if not passed:
            self._log_failure(failure)
            return False
        
        # Check determinism
        passed, failure = self.failure_handler.check_determinism_threshold(
            mode_name, context.determinism_score, self.execution_id
        )
        if not passed:
            self._log_failure(failure)
            return False
        
        # Check provider certification
        passed, failure = self.failure_handler.check_provider_certification(
            mode_name, context.provider_certified, self.execution_id
        )
        if not passed:
            self._log_failure(failure)
            return False
        
        return True
    
    def _log_failure(self, failure) -> None:
        """Log a failure."""
        if failure is None:
            return
        
        failure_entry = EMMFailureLogEntry(
            execution_id=self.execution_id,
            failure_id=failure.failure_id,
            failure_type=failure.failure_type.value,
            severity=failure.severity.value,
            error_code=failure.error_code,
            error_message=failure.error_message,
            blocks_orchestration=failure.blocks_orchestration,
        )
        self.failure_log.add_entry(failure_entry)
    
    def get_audit_trail(self) -> Dict[str, Any]:
        """Get audit trail."""
        return {
            "execution_id": self.execution_id,
            "current_mode": self.current_mode.mode_name.value if self.current_mode else None,
            "emm_log": self.emm_log.to_dict(),
            "transition_log": self.transition_log.to_dict(),
            "failure_log": self.failure_log.to_dict(),
        }
    
    def generate_report(self) -> str:
        """Generate EMM report."""
        report = f"""
# EMM 1.0 Runtime Report

**Execution ID:** {self.execution_id}
**Current Mode:** {self.current_mode.mode_name.value if self.current_mode else "None"}

## Mode Selection History
- Total Selections: {len(self.selector.get_selection_history())}

## Mode Transitions
- Total Transitions: {len(self.transition_log.entries)}
- Successful Transitions: {len(self.transition_log.get_successful_transitions())}

## Failures
- Total Failures: {len(self.failure_log.entries)}
- Blocking Failures: {len(self.failure_log.get_blocking_failures())}

"""
        return report
    
    def get_verification_status(self) -> Dict[str, Any]:
        """Get verification status."""
        status = "success" if not self.failure_handler.should_stop_orchestration() else "failed"
        
        return {
            "execution_id": self.execution_id,
            "status": status,
            "current_mode": self.current_mode.mode_name.value if self.current_mode else None,
            "selection_count": len(self.selector.get_selection_history()),
            "transition_count": len(self.transition_log.entries),
            "failure_count": len(self.failure_log.entries),
            "blocking_failures": len(self.failure_log.get_blocking_failures()),
        }


class EMMRuntimeValidator:
    """Validator for EMM runtime."""
    
    @staticmethod
    def validate_runtime_ready(runtime: EMMRuntime) -> tuple:
        """Validate runtime is ready."""
        if len(runtime.selector.available_modes) < 6:
            return False, f"Expected 6 modes, got {len(runtime.selector.available_modes)}"
        return True, None
    
    @staticmethod
    def validate_audit_trail(runtime: EMMRuntime) -> tuple:
        """Validate audit trail."""
        trail = runtime.get_audit_trail()
        if "execution_id" not in trail:
            return False, "Missing execution_id in audit trail"
        if "emm_log" not in trail or "transition_log" not in trail:
            return False, "Missing logs in audit trail"
        return True, None
    
    @staticmethod
    def validate_current_mode(runtime: EMMRuntime) -> tuple:
        """Validate current mode is properly set."""
        if runtime.current_mode is None:
            return True, None
        if not runtime.enforcer.current_mode:
            return False, "Enforcer current mode not set"
        if runtime.current_mode.mode_name != runtime.enforcer.current_mode.mode_name:
            return False, "Runtime and enforcer modes mismatch"
        return True, None
