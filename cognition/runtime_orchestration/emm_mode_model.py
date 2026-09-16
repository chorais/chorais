"""EMM Mode Model - Execution mode definitions and constraints."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from enum import Enum
import uuid
from datetime import datetime
import json


class ExecutionMode(str, Enum):
    """Supported execution modes."""
    NORMAL = "normal"
    STRESS_TEST = "stress_test"
    FAULT_INJECTION = "fault_injection"
    CERTIFICATION = "certification"
    REPLAY_DETERMINISM = "replay_determinism"
    PROVIDER_CERTIFICATION = "provider_certification"


class ConstraintType(str, Enum):
    """Constraint types."""
    DETERMINISM_SCORE_MIN = "determinism_score_min"
    SAFETY_LEVEL_MIN = "safety_level_min"
    PROVIDER_CERTIFIED = "provider_certified"
    MEMORY_RETENTION_REQUIRED = "memory_retention_required"
    REPLAY_CYCLES_MIN = "replay_cycles_min"


@dataclass
class Constraint:
    """Single constraint."""
    constraint_type: ConstraintType
    value: Any
    enabled: bool = True
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "constraint_type": self.constraint_type.value,
            "value": self.value,
            "enabled": self.enabled,
        }


@dataclass
class EMMConstraints:
    """Execution mode constraints."""
    constraints: List[Constraint] = field(default_factory=list)
    
    def add_constraint(self, constraint_type: ConstraintType, value: Any, enabled: bool = True) -> None:
        """Add constraint."""
        self.constraints.append(Constraint(constraint_type, value, enabled))
    
    def get_constraint(self, constraint_type: ConstraintType) -> Optional[Constraint]:
        """Get constraint by type."""
        for c in self.constraints:
            if c.constraint_type == constraint_type:
                return c
        return None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "constraints": [c.to_dict() for c in self.constraints],
            "count": len(self.constraints),
        }


@dataclass
class Override:
    """Single override."""
    override_key: str
    override_value: Any
    layer: str = ""  # "rol", "mes", "dre"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "override_key": self.override_key,
            "override_value": self.override_value,
            "layer": self.layer,
        }


@dataclass
class EMMOverrides:
    """Execution mode overrides."""
    routing_overrides: Dict[str, Any] = field(default_factory=dict)
    scheduler_overrides: Dict[str, Any] = field(default_factory=dict)
    failure_gate_overrides: Dict[str, Any] = field(default_factory=dict)
    
    def add_routing_override(self, key: str, value: Any) -> None:
        """Add routing override."""
        self.routing_overrides[key] = value
    
    def add_scheduler_override(self, key: str, value: Any) -> None:
        """Add scheduler override."""
        self.scheduler_overrides[key] = value
    
    def add_failure_gate_override(self, key: str, value: Any) -> None:
        """Add failure gate override."""
        self.failure_gate_overrides[key] = value
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "routing_overrides": self.routing_overrides,
            "scheduler_overrides": self.scheduler_overrides,
            "failure_gate_overrides": self.failure_gate_overrides,
        }


@dataclass
class EMMMode:
    """Execution Mode Manager mode."""
    mode_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    mode_name: ExecutionMode = ExecutionMode.NORMAL
    description: str = ""
    enabled: bool = True
    priority: int = 0
    constraints: EMMConstraints = field(default_factory=EMMConstraints)
    overrides: EMMOverrides = field(default_factory=EMMOverrides)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    metadata: Optional[Dict[str, Any]] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "mode_id": self.mode_id,
            "mode_name": self.mode_name.value,
            "description": self.description,
            "enabled": self.enabled,
            "priority": self.priority,
            "constraints": self.constraints.to_dict(),
            "overrides": self.overrides.to_dict(),
            "timestamp": self.timestamp,
            "metadata": self.metadata,
        }
    
    def to_json(self) -> str:
        """Convert to JSON."""
        return json.dumps(self.to_dict(), sort_keys=True, separators=(',', ':'))
    
    def is_compatible_with(self, other: "EMMMode") -> bool:
        """Check if mode is compatible with another."""
        # Different modes generally conflict
        if self.mode_name == other.mode_name:
            return True
        # Some modes can coexist
        return False


class EMMNormalMode:
    """Builder for NORMAL mode."""
    
    @staticmethod
    def create() -> EMMMode:
        """Create NORMAL mode."""
        mode = EMMMode(
            mode_name=ExecutionMode.NORMAL,
            description="Normal execution mode - standard orchestration",
            priority=0,
        )
        return mode


class EMMStressTestMode:
    """Builder for STRESS_TEST mode."""
    
    @staticmethod
    def create() -> EMMMode:
        """Create STRESS_TEST mode."""
        mode = EMMMode(
            mode_name=ExecutionMode.STRESS_TEST,
            description="Stress test mode - DST 1.0 enabled",
            priority=10,
        )
        mode.constraints.add_constraint(ConstraintType.DETERMINISM_SCORE_MIN, 0.5)
        mode.overrides.add_scheduler_override("aggressive_scheduling", True)
        mode.overrides.add_routing_override("stress_test_enabled", True)
        return mode


class EMMFaultInjectionMode:
    """Builder for FAULT_INJECTION mode."""
    
    @staticmethod
    def create() -> EMMMode:
        """Create FAULT_INJECTION mode."""
        mode = EMMMode(
            mode_name=ExecutionMode.FAULT_INJECTION,
            description="Fault injection mode - FIM 1.0 enabled",
            priority=10,
        )
        mode.overrides.add_routing_override("fault_injection_enabled", True)
        mode.overrides.add_failure_gate_override("fault_gate_enabled", True)
        return mode


class EMMCertificationMode:
    """Builder for CERTIFICATION mode."""
    
    @staticmethod
    def create() -> EMMMode:
        """Create CERTIFICATION mode."""
        mode = EMMMode(
            mode_name=ExecutionMode.CERTIFICATION,
            description="Certification mode - FVC 1.0 + OVC 1.0",
            priority=20,
        )
        mode.constraints.add_constraint(ConstraintType.DETERMINISM_SCORE_MIN, 0.95)
        mode.constraints.add_constraint(ConstraintType.REPLAY_CYCLES_MIN, 1000)
        mode.overrides.add_routing_override("certification_enabled", True)
        mode.overrides.add_scheduler_override("deterministic_scheduling", True)
        mode.overrides.add_failure_gate_override("strict_verification", True)
        return mode


class EMMReplayDeterminismMode:
    """Builder for REPLAY_DETERMINISM mode."""
    
    @staticmethod
    def create() -> EMMMode:
        """Create REPLAY_DETERMINISM mode."""
        mode = EMMMode(
            mode_name=ExecutionMode.REPLAY_DETERMINISM,
            description="Replay determinism mode - RDBC 1.0 enabled",
            priority=15,
        )
        mode.constraints.add_constraint(ConstraintType.DETERMINISM_SCORE_MIN, 0.80)
        mode.constraints.add_constraint(ConstraintType.REPLAY_CYCLES_MIN, 100)
        mode.overrides.add_routing_override("replay_tracking_enabled", True)
        mode.overrides.add_scheduler_override("deterministic_scheduler", True)
        mode.overrides.add_failure_gate_override("determinism_gate_strict", True)
        return mode


class EMMProviderCertificationMode:
    """Builder for PROVIDER_CERTIFICATION mode."""
    
    @staticmethod
    def create() -> EMMMode:
        """Create PROVIDER_CERTIFICATION mode."""
        mode = EMMMode(
            mode_name=ExecutionMode.PROVIDER_CERTIFICATION,
            description="Provider certification mode - MPDC 1.0 enabled",
            priority=18,
        )
        mode.constraints.add_constraint(ConstraintType.PROVIDER_CERTIFIED, True)
        mode.overrides.add_routing_override("provider_verification_enabled", True)
        mode.overrides.add_scheduler_override("provider_aware_scheduling", True)
        mode.overrides.add_failure_gate_override("provider_gate_strict", True)
        return mode


class EMMValidator:
    """Validator for EMM modes."""
    
    @staticmethod
    def validate_mode(mode: EMMMode) -> tuple:
        """Validate mode."""
        if not mode.mode_name:
            return False, "Mode name required"
        if not mode.enabled and mode.priority > 0:
            return False, "Disabled mode cannot have priority > 0"
        return True, None
    
    @staticmethod
    def validate_mode_combination(mode1: EMMMode, mode2: EMMMode) -> tuple:
        """Validate two modes together."""
        if not mode1.is_compatible_with(mode2):
            return False, f"Modes {mode1.mode_name.value} and {mode2.mode_name.value} are incompatible"
        return True, None
