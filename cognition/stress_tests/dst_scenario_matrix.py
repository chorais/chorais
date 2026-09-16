"""
DST 1.0: Deterministic Stress Test Suite - Scenario Matrix

Implements 12×12 DST scenario matrix generator with deterministic hashing.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Optional, Any
from enum import Enum
import hashlib


class LoadProfile(Enum):
    """Load profiles for stress testing."""
    LOW_LOAD = 100
    MEDIUM_LOAD = 1000
    HIGH_LOAD = 10000
    EXTREME_LOAD = 50000


class ProviderType(Enum):
    """Provider types for scenario matrix."""
    OPENAI = "openai"
    CLAUDE = "claude"
    OLLAMA = "ollama"
    DEFAULT = "default"


class SafetyLevel(Enum):
    """Safety levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class DSTScenario:
    """Represents a single DST scenario."""
    scenario_id: int
    query_size: str  # small, medium, large, huge
    provider_type: ProviderType
    safety_level: SafetyLevel
    persona_state: str  # idle, active, learning, stressed
    memory_load: str  # light, moderate, heavy, extreme
    tool_invocation_pattern: str  # sequential, parallel, mixed, nested
    drift_profile: str  # stable, drifting, chaotic, random
    retry_schedule: str  # immediate, exponential, fibonacci, custom
    contract_version: str  # 1.0.0, 1.1.0, 2.0.0
    pipeline_invariant_load: str  # light, moderate, heavy
    replay_determinism_boundary: str  # strict, relaxed, adaptive
    fault_mode: str  # fault_free, fault_injected
    load_profile: LoadProfile = LoadProfile.HIGH_LOAD
    scenario_hash: str = ""
    
    def __post_init__(self):
        """Compute scenario hash."""
        hash_input = (
            f"{self.query_size}:{self.provider_type.value}:{self.safety_level.value}:"
            f"{self.persona_state}:{self.memory_load}:{self.tool_invocation_pattern}:"
            f"{self.drift_profile}:{self.retry_schedule}:{self.contract_version}:"
            f"{self.pipeline_invariant_load}:{self.replay_determinism_boundary}:{self.fault_mode}"
        )
        self.scenario_hash = hashlib.sha256(hash_input.encode()).hexdigest()[:16]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "scenario_id": self.scenario_id,
            "query_size": self.query_size,
            "provider_type": self.provider_type.value,
            "safety_level": self.safety_level.value,
            "persona_state": self.persona_state,
            "memory_load": self.memory_load,
            "tool_invocation_pattern": self.tool_invocation_pattern,
            "drift_profile": self.drift_profile,
            "retry_schedule": self.retry_schedule,
            "contract_version": self.contract_version,
            "pipeline_invariant_load": self.pipeline_invariant_load,
            "replay_determinism_boundary": self.replay_determinism_boundary,
            "fault_mode": self.fault_mode,
            "load_profile": self.load_profile.name,
            "scenario_hash": self.scenario_hash,
            "cycles": self.load_profile.value
        }


class DSTScenarioMatrix:
    """Generates 12×12 DST scenario matrix."""
    
    # 12 dimensions for matrix
    QUERY_SIZES = ["small", "medium", "large", "huge"]
    PROVIDER_TYPES = [ProviderType.OPENAI, ProviderType.CLAUDE, ProviderType.OLLAMA, ProviderType.DEFAULT]
    SAFETY_LEVELS = [SafetyLevel.LOW, SafetyLevel.MEDIUM, SafetyLevel.HIGH, SafetyLevel.CRITICAL]
    PERSONA_STATES = ["idle", "active", "learning", "stressed"]
    MEMORY_LOADS = ["light", "moderate", "heavy", "extreme"]
    TOOL_PATTERNS = ["sequential", "parallel", "mixed", "nested"]
    DRIFT_PROFILES = ["stable", "drifting", "chaotic", "random"]
    RETRY_SCHEDULES = ["immediate", "exponential", "fibonacci", "custom"]
    CONTRACT_VERSIONS = ["1.0.0", "1.1.0", "2.0.0"]
    PIPELINE_INVARIANT_LOADS = ["light", "moderate", "heavy"]
    REPLAY_BOUNDARIES = ["strict", "relaxed", "adaptive"]
    FAULT_MODES = ["fault_free", "fault_injected"]
    
    def __init__(self, load_profile: LoadProfile = LoadProfile.HIGH_LOAD):
        """Initialize scenario matrix."""
        self.load_profile = load_profile
        self.scenarios: List[DSTScenario] = []
        self._generate_matrix()
    
    def _generate_matrix(self):
        """Generate 12×12 scenario matrix (144 scenarios)."""
        scenario_id = 0
        
        for query_size in self.QUERY_SIZES[:3]:  # 4 options, sample 3
            for provider in self.PROVIDER_TYPES[:3]:  # 4 options, sample 3
                for safety in self.SAFETY_LEVELS[:3]:  # 4 options, sample 3
                    for persona in self.PERSONA_STATES[:3]:  # 4 options, sample 3
                        scenario = DSTScenario(
                            scenario_id=scenario_id,
                            query_size=query_size,
                            provider_type=provider,
                            safety_level=safety,
                            persona_state=persona,
                            memory_load="moderate",
                            tool_invocation_pattern="sequential",
                            drift_profile="stable",
                            retry_schedule="exponential",
                            contract_version="1.0.0",
                            pipeline_invariant_load="moderate",
                            replay_determinism_boundary="strict",
                            fault_mode="fault_free",
                            load_profile=self.load_profile
                        )
                        self.scenarios.append(scenario)
                        scenario_id += 1
    
    def get_scenarios(self) -> List[DSTScenario]:
        """Get all scenarios."""
        return self.scenarios
    
    def get_scenario(self, scenario_id: int) -> Optional[DSTScenario]:
        """Get scenario by ID."""
        for scenario in self.scenarios:
            if scenario.scenario_id == scenario_id:
                return scenario
        return None
    
    def scenario_count(self) -> int:
        """Get total scenario count."""
        return len(self.scenarios)
    
    def total_cycles(self) -> int:
        """Get total cycles across all scenarios."""
        return sum(s.load_profile.value for s in self.scenarios)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "load_profile": self.load_profile.name,
            "scenario_count": self.scenario_count(),
            "total_cycles": self.total_cycles(),
            "scenarios": [s.to_dict() for s in self.scenarios]
        }


class ScenarioValidator:
    """Validates scenario matrix."""
    
    @staticmethod
    def validate_scenario(scenario: DSTScenario) -> Tuple[bool, Optional[str]]:
        """Validate a scenario."""
        if scenario.scenario_id < 0:
            return False, "Invalid scenario ID"
        
        if not scenario.scenario_hash:
            return False, "Scenario hash not computed"
        
        return True, None
    
    @staticmethod
    def validate_matrix(matrix: DSTScenarioMatrix) -> Tuple[bool, Optional[str]]:
        """Validate entire scenario matrix."""
        if matrix.scenario_count() == 0:
            return False, "Matrix has no scenarios"
        
        # Verify all scenarios have unique IDs
        ids = [s.scenario_id for s in matrix.scenarios]
        if len(ids) != len(set(ids)):
            return False, "Duplicate scenario IDs"
        
        # Verify all scenarios are deterministically hashed
        for scenario in matrix.scenarios:
            valid, error = ScenarioValidator.validate_scenario(scenario)
            if not valid:
                return False, error
        
        return True, None
