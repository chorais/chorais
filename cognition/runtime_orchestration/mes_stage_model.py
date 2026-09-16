"""MES Stage Model - 5-stage execution model for MES 1.0."""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, Tuple
from enum import Enum
import uuid
from datetime import datetime


class StageType(Enum):
    """5-stage execution model."""
    ENTRY = "entry"
    PRE_VERIFICATION = "pre_verification"
    EXECUTION = "execution"
    POST_VERIFICATION = "post_verification"
    EXIT = "exit"


class RoutingStrategy(Enum):
    """Routing strategies for stage scheduling."""
    DETERMINISTIC = "deterministic"
    REPLAY_STABLE = "replay_stable"
    PERSONA_AWARE = "persona_aware"
    SAFETY_AWARE = "safety_aware"
    MEMORY_AWARE = "memory_aware"
    TOOL_AWARE = "tool_aware"
    PROVIDER_AWARE = "provider_aware"
    INVARIANT_AWARE = "invariant_aware"


@dataclass
class StageMetadata:
    """Metadata for a stage."""
    stage_type: StageType
    execution_order: int
    subsystem_count: int
    timeout_ms: int
    retry_count: int
    concurrent: bool
    critical: bool
    routing_strategies: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "stage_type": self.stage_type.value,
            "execution_order": self.execution_order,
            "subsystem_count": self.subsystem_count,
            "timeout_ms": self.timeout_ms,
            "retry_count": self.retry_count,
            "concurrent": self.concurrent,
            "critical": self.critical,
            "routing_strategies": self.routing_strategies
        }


@dataclass
class MESStage:
    """Single MES stage."""
    stage_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    stage_type: StageType = StageType.ENTRY
    execution_order: int = 0
    subsystems: List[str] = field(default_factory=list)
    metadata: StageMetadata = field(default_factory=lambda: StageMetadata(
        stage_type=StageType.ENTRY,
        execution_order=0,
        subsystem_count=0,
        timeout_ms=5000,
        retry_count=0,
        concurrent=False,
        critical=False
    ))
    state: Dict[str, Any] = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "stage_id": self.stage_id,
            "stage_type": self.stage_type.value,
            "execution_order": self.execution_order,
            "subsystem_count": len(self.subsystems),
            "timeout_ms": self.metadata.timeout_ms,
            "retry_count": self.metadata.retry_count,
            "concurrent": self.metadata.concurrent,
            "critical": self.metadata.critical,
            "timestamp": self.timestamp
        }
    
    def update_state(self, key: str, value: Any) -> None:
        """Update stage state."""
        self.state[key] = value
    
    def get_state(self, key: str) -> Any:
        """Get stage state value."""
        return self.state.get(key)
    
    def validate(self) -> Tuple[bool, Optional[str]]:
        """Validate stage."""
        if not self.subsystems:
            return False, "No subsystems in stage"
        
        if self.metadata.timeout_ms <= 0:
            return False, "Invalid timeout_ms"
        
        if self.metadata.retry_count < 0:
            return False, "Invalid retry_count"
        
        return True, None


class StageValidator:
    """Validates MES stages."""
    
    @staticmethod
    def validate_stage_type(stage: MESStage) -> Tuple[bool, Optional[str]]:
        """Validate stage type."""
        if not isinstance(stage.stage_type, StageType):
            return False, "Invalid stage_type"
        
        return True, None
    
    @staticmethod
    def validate_execution_order(stage: MESStage) -> Tuple[bool, Optional[str]]:
        """Validate execution order."""
        if stage.execution_order < 0 or stage.execution_order > 4:
            return False, f"Invalid execution_order: {stage.execution_order}"
        
        return True, None
    
    @staticmethod
    def validate_subsystem_coverage(stage: MESStage) -> Tuple[bool, Optional[str]]:
        """Validate subsystem coverage."""
        if len(stage.subsystems) == 0:
            return False, "Stage has no subsystems"
        
        return True, None
    
    @staticmethod
    def validate_stage_completeness(stages: List[MESStage]) -> Tuple[bool, Optional[str]]:
        """Validate all 5 stages present."""
        if len(stages) != 5:
            return False, f"Expected 5 stages, got {len(stages)}"
        
        stage_types = {s.stage_type for s in stages}
        expected = {StageType.ENTRY, StageType.PRE_VERIFICATION, StageType.EXECUTION, 
                   StageType.POST_VERIFICATION, StageType.EXIT}
        
        if stage_types != expected:
            return False, "Missing or duplicate stage types"
        
        return True, None
    
    @staticmethod
    def validate_stage_ordering(stages: List[MESStage]) -> Tuple[bool, Optional[str]]:
        """Validate deterministic stage ordering."""
        sorted_stages = sorted(stages, key=lambda s: s.execution_order)
        
        for i, stage in enumerate(sorted_stages):
            if stage.execution_order != i:
                return False, f"Invalid ordering at position {i}"
        
        return True, None


class StageBuilder:
    """Builder for MES stages."""
    
    @staticmethod
    def create_entry_stage(subsystems: List[str]) -> MESStage:
        """Create ENTRY stage."""
        stage = MESStage()
        stage.stage_type = StageType.ENTRY
        stage.execution_order = 0
        stage.subsystems = subsystems
        stage.metadata = StageMetadata(
            stage_type=StageType.ENTRY,
            execution_order=0,
            subsystem_count=len(subsystems),
            timeout_ms=5000,
            retry_count=0,
            concurrent=False,
            critical=True,
            routing_strategies=["deterministic", "replay_stable"]
        )
        return stage
    
    @staticmethod
    def create_pre_verification_stage(subsystems: List[str]) -> MESStage:
        """Create PRE_VERIFICATION stage."""
        stage = MESStage()
        stage.stage_type = StageType.PRE_VERIFICATION
        stage.execution_order = 1
        stage.subsystems = subsystems
        stage.metadata = StageMetadata(
            stage_type=StageType.PRE_VERIFICATION,
            execution_order=1,
            subsystem_count=len(subsystems),
            timeout_ms=10000,
            retry_count=2,
            concurrent=True,
            critical=True,
            routing_strategies=["persona_aware", "safety_aware", "memory_aware"]
        )
        return stage
    
    @staticmethod
    def create_execution_stage(subsystems: List[str]) -> MESStage:
        """Create EXECUTION stage."""
        stage = MESStage()
        stage.stage_type = StageType.EXECUTION
        stage.execution_order = 2
        stage.subsystems = subsystems
        stage.metadata = StageMetadata(
            stage_type=StageType.EXECUTION,
            execution_order=2,
            subsystem_count=len(subsystems),
            timeout_ms=15000,
            retry_count=1,
            concurrent=True,
            critical=True,
            routing_strategies=["tool_aware", "provider_aware"]
        )
        return stage
    
    @staticmethod
    def create_post_verification_stage(subsystems: List[str]) -> MESStage:
        """Create POST_VERIFICATION stage."""
        stage = MESStage()
        stage.stage_type = StageType.POST_VERIFICATION
        stage.execution_order = 3
        stage.subsystems = subsystems
        stage.metadata = StageMetadata(
            stage_type=StageType.POST_VERIFICATION,
            execution_order=3,
            subsystem_count=len(subsystems),
            timeout_ms=10000,
            retry_count=1,
            concurrent=True,
            critical=True,
            routing_strategies=["invariant_aware", "fault_aware"]
        )
        return stage
    
    @staticmethod
    def create_exit_stage(subsystems: List[str]) -> MESStage:
        """Create EXIT stage."""
        stage = MESStage()
        stage.stage_type = StageType.EXIT
        stage.execution_order = 4
        stage.subsystems = subsystems
        stage.metadata = StageMetadata(
            stage_type=StageType.EXIT,
            execution_order=4,
            subsystem_count=len(subsystems),
            timeout_ms=5000,
            retry_count=0,
            concurrent=False,
            critical=False,
            routing_strategies=["deterministic"]
        )
        return stage
