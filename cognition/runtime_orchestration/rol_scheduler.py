"""ROL Scheduler - Pipeline and stage scheduling."""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, Tuple
from enum import Enum
import uuid
from datetime import datetime


class StageType(Enum):
    """Pipeline execution stages."""
    ENTRY = "entry"
    VERIFICATION = "verification"
    EXECUTION = "execution"
    VALIDATION = "validation"
    EXIT = "exit"


@dataclass
class ScheduledStage:
    """Single scheduled stage."""
    stage_id: str
    stage_type: StageType
    stage_name: str
    execution_order: int
    subsystems: List[str] = field(default_factory=list)
    concurrent: bool = False
    timeout_ms: int = 30000
    retry_count: int = 0
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "stage_id": self.stage_id,
            "stage_type": self.stage_type.value,
            "stage_name": self.stage_name,
            "execution_order": self.execution_order,
            "subsystems": self.subsystems,
            "concurrent": self.concurrent,
            "timeout_ms": self.timeout_ms,
            "retry_count": self.retry_count
        }


@dataclass
class PipelineSchedule:
    """Complete pipeline schedule."""
    schedule_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    stages: List[ScheduledStage] = field(default_factory=list)
    deterministic: bool = True
    replay_stable: bool = True
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "schedule_id": self.schedule_id,
            "stage_count": len(self.stages),
            "deterministic": self.deterministic,
            "replay_stable": self.replay_stable,
            "timestamp": self.timestamp,
            "stages": [s.to_dict() for s in self.stages]
        }
    
    def add_stage(self, stage: ScheduledStage) -> None:
        """Add stage to schedule."""
        self.stages.append(stage)
    
    def get_stage_by_type(self, stage_type: StageType) -> Optional[ScheduledStage]:
        """Get stage by type."""
        return next((s for s in self.stages if s.stage_type == stage_type), None)
    
    def validate_schedule(self) -> Tuple[bool, Optional[str]]:
        """Validate schedule."""
        if len(self.stages) != 5:
            return False, f"Expected 5 stages, got {len(self.stages)}"
        
        expected_types = {StageType.ENTRY, StageType.VERIFICATION, StageType.EXECUTION, 
                         StageType.VALIDATION, StageType.EXIT}
        actual_types = {s.stage_type for s in self.stages}
        
        if expected_types != actual_types:
            return False, f"Stage types mismatch: {actual_types}"
        
        return True, None


class PipelineScheduler:
    """Deterministic pipeline scheduler."""
    
    def __init__(self):
        """Initialize scheduler."""
        self.schedule = PipelineSchedule()
    
    def generate_canonical_schedule(self) -> "PipelineScheduler":
        """Generate canonical 5-stage pipeline schedule."""
        # Entry stage
        entry_stage = ScheduledStage(
            stage_id=str(uuid.uuid4()),
            stage_type=StageType.ENTRY,
            stage_name="Pipeline Entry",
            execution_order=0,
            subsystems=["cic"],
            concurrent=False,
            timeout_ms=5000,
            retry_count=0
        )
        self.schedule.add_stage(entry_stage)
        
        # Verification stage (CIC, CRC, CEC, CMC, CTC-R)
        verification_stage = ScheduledStage(
            stage_id=str(uuid.uuid4()),
            stage_type=StageType.VERIFICATION,
            stage_name="Contract Verification",
            execution_order=1,
            subsystems=["cic", "crc", "cec", "cmc", "ctc_r"],
            concurrent=False,
            timeout_ms=10000,
            retry_count=2
        )
        self.schedule.add_stage(verification_stage)
        
        # Execution stage (PEC, QNC, RDBC, CEPS)
        execution_stage = ScheduledStage(
            stage_id=str(uuid.uuid4()),
            stage_type=StageType.EXECUTION,
            stage_name="Pipeline Execution",
            execution_order=2,
            subsystems=["pec", "qnc", "rdbc", "ceps"],
            concurrent=False,
            timeout_ms=15000,
            retry_count=1
        )
        self.schedule.add_stage(execution_stage)
        
        # Validation stage (CEG, PWI, DST, FIM)
        validation_stage = ScheduledStage(
            stage_id=str(uuid.uuid4()),
            stage_type=StageType.VALIDATION,
            stage_name="Result Validation",
            execution_order=3,
            subsystems=["ceg", "pwi", "dst", "fim"],
            concurrent=False,
            timeout_ms=10000,
            retry_count=1
        )
        self.schedule.add_stage(validation_stage)
        
        # Exit stage (MPDC)
        exit_stage = ScheduledStage(
            stage_id=str(uuid.uuid4()),
            stage_type=StageType.EXIT,
            stage_name="Pipeline Exit",
            execution_order=4,
            subsystems=["mpdc"],
            concurrent=False,
            timeout_ms=5000,
            retry_count=0
        )
        self.schedule.add_stage(exit_stage)
        
        self.schedule.timestamp = datetime.utcnow().isoformat() + "Z"
        return self
    
    def build(self) -> PipelineSchedule:
        """Build schedule."""
        self.schedule.validate_schedule()
        return self.schedule


class ScheduleValidator:
    """Validates pipeline schedule."""
    
    @staticmethod
    def validate_stage_count(schedule: PipelineSchedule) -> Tuple[bool, Optional[str]]:
        """Validate stage count."""
        if len(schedule.stages) != 5:
            return False, f"Expected 5 stages, got {len(schedule.stages)}"
        
        return True, None
    
    @staticmethod
    def validate_stage_ordering(schedule: PipelineSchedule) -> Tuple[bool, Optional[str]]:
        """Validate stage execution ordering."""
        for i, stage in enumerate(sorted(schedule.stages, key=lambda s: s.execution_order)):
            if stage.execution_order != i:
                return False, f"Stage ordering incorrect at position {i}"
        
        return True, None
    
    @staticmethod
    def validate_subsystem_coverage(schedule: PipelineSchedule) -> Tuple[bool, Optional[str]]:
        """Validate all 14 subsystems covered."""
        all_subsystems = set()
        for stage in schedule.stages:
            all_subsystems.update(stage.subsystems)
        
        expected = {"cic", "crc", "cec", "cmc", "ctc_r", "pec", "qnc", "rdbc", 
                   "ceps", "ceg", "pwi", "dst", "fim", "mpdc"}
        
        if all_subsystems != expected:
            return False, f"Subsystem coverage mismatch: {all_subsystems}"
        
        return True, None
    
    @staticmethod
    def validate_deterministic_model(schedule: PipelineSchedule) -> Tuple[bool, Optional[str]]:
        """Validate deterministic concurrency model."""
        if not schedule.deterministic:
            return False, "Schedule not marked as deterministic"
        
        # All stages should be non-concurrent in deterministic model
        for stage in schedule.stages:
            if stage.concurrent:
                return False, f"Stage {stage.stage_name} marked concurrent in deterministic model"
        
        return True, None
