"""EMM Mode Enforcer - Apply modes to orchestration layers."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
import uuid
from datetime import datetime
import json

from cognition.runtime_orchestration.emm_mode_model import (
    EMMMode, ExecutionMode
)


@dataclass
class EnforcementResult:
    """Result of mode enforcement."""
    enforcement_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    mode: Optional[EMMMode] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    rol_applied: bool = False
    mes_applied: bool = False
    dre_applied: bool = False
    failure_gates_adjusted: bool = False
    success: bool = False
    error_message: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "enforcement_id": self.enforcement_id,
            "mode": self.mode.mode_name.value if self.mode else None,
            "rol_applied": self.rol_applied,
            "mes_applied": self.mes_applied,
            "dre_applied": self.dre_applied,
            "failure_gates_adjusted": self.failure_gates_adjusted,
            "success": self.success,
            "error_message": self.error_message,
            "timestamp": self.timestamp,
        }


@dataclass
class ROLEnforcement:
    """ROL enforcement configuration."""
    stress_enabled: bool = False
    deterministic_routing: bool = False
    provider_verification: bool = False
    certification_mode: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "stress_enabled": self.stress_enabled,
            "deterministic_routing": self.deterministic_routing,
            "provider_verification": self.provider_verification,
            "certification_mode": self.certification_mode,
        }


@dataclass
class MESEnforcement:
    """MES enforcement configuration."""
    aggressive_scheduling: bool = False
    deterministic_scheduler: bool = False
    provider_aware: bool = False
    replay_tracking: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "aggressive_scheduling": self.aggressive_scheduling,
            "deterministic_scheduler": self.deterministic_scheduler,
            "provider_aware": self.provider_aware,
            "replay_tracking": self.replay_tracking,
        }


@dataclass
class DREEnforcement:
    """DRE enforcement configuration."""
    stress_test_enabled: bool = False
    fault_injection_enabled: bool = False
    certification_enabled: bool = False
    replay_tracking_enabled: bool = False
    provider_verification_enabled: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "stress_test_enabled": self.stress_test_enabled,
            "fault_injection_enabled": self.fault_injection_enabled,
            "certification_enabled": self.certification_enabled,
            "replay_tracking_enabled": self.replay_tracking_enabled,
            "provider_verification_enabled": self.provider_verification_enabled,
        }


@dataclass
class FailureGateEnforcement:
    """Failure gate enforcement configuration."""
    determinism_gate_threshold: float = 0.50
    determinism_gate_strict: bool = False
    provider_gate_strict: bool = False
    fault_gate_enabled: bool = False
    strict_verification: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "determinism_gate_threshold": self.determinism_gate_threshold,
            "determinism_gate_strict": self.determinism_gate_strict,
            "provider_gate_strict": self.provider_gate_strict,
            "fault_gate_enabled": self.fault_gate_enabled,
            "strict_verification": self.strict_verification,
        }


class EMMEnforcer:
    """Execution Mode Manager enforcer."""
    
    def __init__(self):
        """Initialize enforcer."""
        self.current_mode: Optional[EMMMode] = None
        self.rol_enforcement = ROLEnforcement()
        self.mes_enforcement = MESEnforcement()
        self.dre_enforcement = DREEnforcement()
        self.failure_gate_enforcement = FailureGateEnforcement()
        self.enforcement_history: List[EnforcementResult] = []
    
    def enforce_mode(self, mode: EMMMode) -> EnforcementResult:
        """Enforce execution mode across all layers."""
        result = EnforcementResult(mode=mode)
        
        try:
            # Apply ROL enforcement
            self._apply_rol_enforcement(mode, result)
            result.rol_applied = True
            
            # Apply MES enforcement
            self._apply_mes_enforcement(mode, result)
            result.mes_applied = True
            
            # Apply DRE enforcement
            self._apply_dre_enforcement(mode, result)
            result.dre_applied = True
            
            # Apply failure gate enforcement
            self._apply_failure_gate_enforcement(mode, result)
            result.failure_gates_adjusted = True
            
            result.success = True
            self.current_mode = mode
            
        except Exception as e:
            result.success = False
            result.error_message = str(e)
        
        self.enforcement_history.append(result)
        return result
    
    def _apply_rol_enforcement(self, mode: EMMMode, result: EnforcementResult) -> None:
        """Apply ROL-specific enforcement."""
        self.rol_enforcement = ROLEnforcement()
        
        if mode.mode_name == ExecutionMode.STRESS_TEST:
            self.rol_enforcement.stress_enabled = True
        elif mode.mode_name == ExecutionMode.REPLAY_DETERMINISM:
            self.rol_enforcement.deterministic_routing = True
        elif mode.mode_name == ExecutionMode.PROVIDER_CERTIFICATION:
            self.rol_enforcement.provider_verification = True
        elif mode.mode_name == ExecutionMode.CERTIFICATION:
            self.rol_enforcement.certification_mode = True
            self.rol_enforcement.deterministic_routing = True
        
        # Apply routing overrides
        for key, value in mode.overrides.routing_overrides.items():
            if key == "stress_test_enabled" and value:
                self.rol_enforcement.stress_enabled = True
            elif key == "certification_enabled" and value:
                self.rol_enforcement.certification_mode = True
    
    def _apply_mes_enforcement(self, mode: EMMMode, result: EnforcementResult) -> None:
        """Apply MES-specific enforcement."""
        self.mes_enforcement = MESEnforcement()
        
        if mode.mode_name == ExecutionMode.STRESS_TEST:
            self.mes_enforcement.aggressive_scheduling = True
        elif mode.mode_name == ExecutionMode.REPLAY_DETERMINISM:
            self.mes_enforcement.deterministic_scheduler = True
            self.mes_enforcement.replay_tracking = True
        elif mode.mode_name == ExecutionMode.PROVIDER_CERTIFICATION:
            self.mes_enforcement.provider_aware = True
        elif mode.mode_name == ExecutionMode.CERTIFICATION:
            self.mes_enforcement.deterministic_scheduler = True
        
        # Apply scheduler overrides
        for key, value in mode.overrides.scheduler_overrides.items():
            if key == "aggressive_scheduling" and value:
                self.mes_enforcement.aggressive_scheduling = True
            elif key == "deterministic_scheduler" and value:
                self.mes_enforcement.deterministic_scheduler = True
            elif key == "provider_aware_scheduling" and value:
                self.mes_enforcement.provider_aware = True
    
    def _apply_dre_enforcement(self, mode: EMMMode, result: EnforcementResult) -> None:
        """Apply DRE-specific enforcement."""
        self.dre_enforcement = DREEnforcement()
        
        if mode.mode_name == ExecutionMode.STRESS_TEST:
            self.dre_enforcement.stress_test_enabled = True
        elif mode.mode_name == ExecutionMode.FAULT_INJECTION:
            self.dre_enforcement.fault_injection_enabled = True
        elif mode.mode_name == ExecutionMode.REPLAY_DETERMINISM:
            self.dre_enforcement.replay_tracking_enabled = True
        elif mode.mode_name == ExecutionMode.PROVIDER_CERTIFICATION:
            self.dre_enforcement.provider_verification_enabled = True
        elif mode.mode_name == ExecutionMode.CERTIFICATION:
            self.dre_enforcement.certification_enabled = True
            self.dre_enforcement.replay_tracking_enabled = True
        
        # Apply routing overrides
        for key, value in mode.overrides.routing_overrides.items():
            if key == "fault_injection_enabled" and value:
                self.dre_enforcement.fault_injection_enabled = True
            elif key == "certification_enabled" and value:
                self.dre_enforcement.certification_enabled = True
            elif key == "provider_verification_enabled" and value:
                self.dre_enforcement.provider_verification_enabled = True
    
    def _apply_failure_gate_enforcement(self, mode: EMMMode, result: EnforcementResult) -> None:
        """Apply failure gate enforcement."""
        self.failure_gate_enforcement = FailureGateEnforcement()
        
        if mode.mode_name == ExecutionMode.REPLAY_DETERMINISM:
            self.failure_gate_enforcement.determinism_gate_threshold = 0.80
            self.failure_gate_enforcement.determinism_gate_strict = True
        elif mode.mode_name == ExecutionMode.PROVIDER_CERTIFICATION:
            self.failure_gate_enforcement.provider_gate_strict = True
        elif mode.mode_name == ExecutionMode.CERTIFICATION:
            self.failure_gate_enforcement.determinism_gate_threshold = 0.95
            self.failure_gate_enforcement.determinism_gate_strict = True
            self.failure_gate_enforcement.strict_verification = True
        elif mode.mode_name == ExecutionMode.FAULT_INJECTION:
            self.failure_gate_enforcement.fault_gate_enabled = True
        
        # Apply failure gate overrides
        for key, value in mode.overrides.failure_gate_overrides.items():
            if key == "determinism_gate_strict" and value:
                self.failure_gate_enforcement.determinism_gate_strict = True
            elif key == "provider_gate_strict" and value:
                self.failure_gate_enforcement.provider_gate_strict = True
            elif key == "fault_gate_enabled" and value:
                self.failure_gate_enforcement.fault_gate_enabled = True
            elif key == "strict_verification" and value:
                self.failure_gate_enforcement.strict_verification = True
    
    def get_rol_enforcement(self) -> ROLEnforcement:
        """Get current ROL enforcement."""
        return self.rol_enforcement
    
    def get_mes_enforcement(self) -> MESEnforcement:
        """Get current MES enforcement."""
        return self.mes_enforcement
    
    def get_dre_enforcement(self) -> DREEnforcement:
        """Get current DRE enforcement."""
        return self.dre_enforcement
    
    def get_failure_gate_enforcement(self) -> FailureGateEnforcement:
        """Get current failure gate enforcement."""
        return self.failure_gate_enforcement
    
    def get_enforcement_history(self) -> List[EnforcementResult]:
        """Get enforcement history."""
        return self.enforcement_history


class EMMEnforcerValidator:
    """Validator for mode enforcer."""
    
    @staticmethod
    def validate_enforcement_result(result: EnforcementResult) -> Tuple[bool, Optional[str]]:
        """Validate enforcement result."""
        if result.success:
            if not (result.rol_applied and result.mes_applied and result.dre_applied):
                return False, "Success result must have all layers applied"
        return True, None
    
    @staticmethod
    def validate_enforcement_consistency(enforcer: EMMEnforcer) -> Tuple[bool, Optional[str]]:
        """Validate enforcer state consistency."""
        if enforcer.current_mode is None and len(enforcer.enforcement_history) == 0:
            return True, None
        
        if enforcer.current_mode is None and len(enforcer.enforcement_history) > 0:
            last_result = enforcer.enforcement_history[-1]
            if last_result.success:
                return False, "Current mode should be set after successful enforcement"
        
        return True, None
