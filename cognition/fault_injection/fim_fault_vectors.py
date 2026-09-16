"""
FIM 1.0: Fault-Injection Matrix - Fault Vectors

Implements 8 deterministic fault vector types.
"""

from dataclasses import dataclass, field
from typing import Dict, Any, Optional, Tuple
from enum import Enum
import hashlib


class RetrySchedule(Enum):
    """Retry schedules."""
    EXPONENTIAL = "exponential"
    LINEAR = "linear"
    ADAPTIVE = "adaptive"


@dataclass
class FaultVector:
    """Base fault vector."""
    vector_id: str
    target: str
    injection_params: Dict[str, Any] = field(default_factory=dict)
    vector_hash: str = ""
    fault_type: str = field(default="", init=False)
    
    def compute_hash(self):
        """Compute vector hash."""
        params_str = ",".join(f"{k}={v}" for k, v in sorted(self.injection_params.items()))
        hash_input = f"{self.fault_type}:{self.target}:{params_str}"
        self.vector_hash = hashlib.sha256(hash_input.encode()).hexdigest()[:16]


@dataclass
class ProviderFaultVector(FaultVector):
    """Provider fault vector."""
    provider_name: str = ""
    error_code: str = ""
    fallback_provider: Optional[str] = None
    
    def __post_init__(self):
        """Initialize provider fault vector."""
        self.fault_type = "provider"
        self.compute_hash()


@dataclass
class ToolFaultVector(FaultVector):
    """Tool fault vector."""
    tool_name: str = ""
    error_type: str = "execution_error"
    fallback_tool: Optional[str] = None
    
    def __post_init__(self):
        """Initialize tool fault vector."""
        self.fault_type = "tool"
        self.compute_hash()


@dataclass
class MemoryFaultVector(FaultVector):
    """Memory fault vector."""
    memory_type: str = "extraction"
    error_code: str = ""
    memory_rollback_enabled: bool = True
    
    def __post_init__(self):
        """Initialize memory fault vector."""
        self.fault_type = "memory"
        self.compute_hash()


@dataclass
class PersonaFaultVector(FaultVector):
    """Persona fault vector."""
    persona_type: str = "initiator"
    error_code: str = ""
    persona_rollback_enabled: bool = True
    
    def __post_init__(self):
        """Initialize persona fault vector."""
        self.fault_type = "persona"
        self.compute_hash()


@dataclass
class SafetyFaultVector(FaultVector):
    """Safety fault vector."""
    safety_gate: str = "escalation"
    error_code: str = ""
    safety_override_allowed: bool = False
    
    def __post_init__(self):
        """Initialize safety fault vector."""
        self.fault_type = "safety"
        self.compute_hash()


@dataclass
class ReplayFaultVector(FaultVector):
    """Replay fault vector."""
    replay_type: str = "hash_mismatch"
    error_code: str = ""
    replay_reattempt_enabled: bool = True
    
    def __post_init__(self):
        """Initialize replay fault vector."""
        self.fault_type = "replay"
        self.compute_hash()


@dataclass
class ContractFaultVector(FaultVector):
    """Contract fault vector."""
    contract_type: str = ""
    violation_type: str = "breaking"
    freeze_enforcement: bool = True
    
    def __post_init__(self):
        """Initialize contract fault vector."""
        self.fault_type = "contract"
        self.compute_hash()


@dataclass
class PipelineFaultVector(FaultVector):
    """Pipeline fault vector."""
    pipeline_stage: str = ""
    error_code: str = ""
    pipeline_recovery_enabled: bool = True
    
    def __post_init__(self):
        """Initialize pipeline fault vector."""
        self.fault_type = "pipeline"
        self.compute_hash()


class FaultVectorFactory:
    """Factory for creating fault vectors."""
    
    @staticmethod
    def create_provider_fault(provider_name: str, error_code: str, fallback: Optional[str] = None) -> ProviderFaultVector:
        """Create provider fault vector."""
        return ProviderFaultVector(
            vector_id=f"PFV_{provider_name}_{error_code}",
            provider_name=provider_name,
            error_code=error_code,
            fallback_provider=fallback,
            target=provider_name,
            injection_params={"provider": provider_name, "error_code": error_code}
        )
    
    @staticmethod
    def create_tool_fault(tool_name: str, error_type: str, fallback: Optional[str] = None) -> ToolFaultVector:
        """Create tool fault vector."""
        return ToolFaultVector(
            vector_id=f"TFV_{tool_name}_{error_type}",
            tool_name=tool_name,
            error_type=error_type,
            fallback_tool=fallback,
            target=tool_name,
            injection_params={"tool": tool_name, "error_type": error_type}
        )
    
    @staticmethod
    def create_memory_fault(memory_type: str, error_code: str) -> MemoryFaultVector:
        """Create memory fault vector."""
        return MemoryFaultVector(
            vector_id=f"MFV_{memory_type}_{error_code}",
            memory_type=memory_type,
            error_code=error_code,
            target=memory_type,
            injection_params={"memory_type": memory_type, "error_code": error_code}
        )
    
    @staticmethod
    def create_persona_fault(persona_type: str, error_code: str) -> PersonaFaultVector:
        """Create persona fault vector."""
        return PersonaFaultVector(
            vector_id=f"PeFV_{persona_type}_{error_code}",
            persona_type=persona_type,
            error_code=error_code,
            target=persona_type,
            injection_params={"persona_type": persona_type, "error_code": error_code}
        )
    
    @staticmethod
    def create_safety_fault(safety_gate: str, error_code: str) -> SafetyFaultVector:
        """Create safety fault vector."""
        return SafetyFaultVector(
            vector_id=f"SFV_{safety_gate}_{error_code}",
            safety_gate=safety_gate,
            error_code=error_code,
            target=safety_gate,
            injection_params={"safety_gate": safety_gate, "error_code": error_code}
        )
    
    @staticmethod
    def create_replay_fault(replay_type: str, error_code: str) -> ReplayFaultVector:
        """Create replay fault vector."""
        return ReplayFaultVector(
            vector_id=f"RFV_{replay_type}_{error_code}",
            replay_type=replay_type,
            error_code=error_code,
            target=replay_type,
            injection_params={"replay_type": replay_type, "error_code": error_code}
        )
    
    @staticmethod
    def create_contract_fault(contract_type: str, violation_type: str) -> ContractFaultVector:
        """Create contract fault vector."""
        return ContractFaultVector(
            vector_id=f"CFV_{contract_type}_{violation_type}",
            contract_type=contract_type,
            violation_type=violation_type,
            target=contract_type,
            injection_params={"contract_type": contract_type, "violation_type": violation_type}
        )
    
    @staticmethod
    def create_pipeline_fault(pipeline_stage: str, error_code: str) -> PipelineFaultVector:
        """Create pipeline fault vector."""
        return PipelineFaultVector(
            vector_id=f"PiFV_{pipeline_stage}_{error_code}",
            pipeline_stage=pipeline_stage,
            error_code=error_code,
            target=pipeline_stage,
            injection_params={"pipeline_stage": pipeline_stage, "error_code": error_code}
        )


class FaultVectorValidator:
    """Validates fault vectors."""
    
    @staticmethod
    def validate_vector(vector: FaultVector) -> Tuple[bool, Optional[str]]:
        """Validate a fault vector."""
        if not vector.vector_id:
            return False, "Vector ID is empty"
        
        if not vector.fault_type:
            return False, "Fault type is empty"
        
        if not vector.target:
            return False, "Target is empty"
        
        if not vector.vector_hash:
            return False, "Vector hash not computed"
        
        if len(vector.vector_hash) != 16:
            return False, "Invalid vector hash length"
        
        return True, None
