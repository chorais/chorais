"""
FIM 1.0: Fault-Injection Matrix - Matrix Generator

Implements deterministic 8x8 fault-injection matrix.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple
from enum import Enum
import hashlib


class FaultType(Enum):
    """8 fault types."""
    PROVIDER = "provider"
    TOOL = "tool"
    MEMORY = "memory"
    PERSONA = "persona"
    SAFETY = "safety"
    REPLAY = "replay"
    CONTRACT = "contract"
    PIPELINE = "pipeline"


class FaultMode(Enum):
    """Fault modes."""
    TRANSIENT = "transient"
    PERMANENT = "permanent"
    INTERMITTENT = "intermittent"
    CASCADING = "cascading"


@dataclass
class FaultScenario:
    """Represents a single fault scenario."""
    scenario_id: int
    fault_type: FaultType
    fault_mode: FaultMode
    target_component: str
    injection_point: str
    failure_pattern: str
    recovery_path: str
    scenario_hash: str = ""
    
    def __post_init__(self):
        """Compute scenario hash."""
        hash_input = (
            f"{self.fault_type.value}:{self.fault_mode.value}:{self.target_component}:"
            f"{self.injection_point}:{self.failure_pattern}:{self.recovery_path}"
        )
        self.scenario_hash = hashlib.sha256(hash_input.encode()).hexdigest()[:16]


class FIMMatrix:
    """Generates FIM fault-injection matrix."""
    
    def __init__(self):
        """Initialize FIM matrix."""
        self.scenarios: List[FaultScenario] = []
        self._generate_matrix()
    
    def _generate_matrix(self):
        """Generate 8x8 fault matrix."""
        fault_types = list(FaultType)
        fault_modes = list(FaultMode)
        
        components = {
            FaultType.PROVIDER: ["openai", "claude"],
            FaultType.TOOL: ["registry", "invocation"],
            FaultType.MEMORY: ["extraction", "visibility"],
            FaultType.PERSONA: ["mutation", "transition"],
            FaultType.SAFETY: ["escalation", "monotonicity"],
            FaultType.REPLAY: ["hash_mismatch", "schema_mismatch"],
            FaultType.CONTRACT: ["breaking", "additive"],
            FaultType.PIPELINE: ["ordering", "determinism"]
        }
        
        scenario_id = 0
        for fault_type in fault_types:
            for fault_mode in fault_modes:
                for component in components.get(fault_type, ["default"]):
                    scenario = FaultScenario(
                        scenario_id=scenario_id,
                        fault_type=fault_type,
                        fault_mode=fault_mode,
                        target_component=component,
                        injection_point=f"{fault_type.value}_entry",
                        failure_pattern=f"{fault_mode.value}_pattern",
                        recovery_path=f"{fault_type.value}_recovery",
                    )
                    self.scenarios.append(scenario)
                    scenario_id += 1
    
    def scenario_count(self) -> int:
        """Get scenario count."""
        return len(self.scenarios)
    
    def get_scenario(self, scenario_id: int) -> Optional[FaultScenario]:
        """Get scenario by ID."""
        for scenario in self.scenarios:
            if scenario.scenario_id == scenario_id:
                return scenario
        return None
    
    def get_scenarios(self) -> List[FaultScenario]:
        """Get all scenarios."""
        return self.scenarios
    
    def get_scenarios_by_fault_type(self, fault_type: FaultType) -> List[FaultScenario]:
        """Get scenarios by fault type."""
        return [s for s in self.scenarios if s.fault_type == fault_type]
    
    def get_scenarios_by_fault_mode(self, fault_mode: FaultMode) -> List[FaultScenario]:
        """Get scenarios by fault mode."""
        return [s for s in self.scenarios if s.fault_mode == fault_mode]


class MatrixValidator:
    """Validates FIM matrix."""
    
    @staticmethod
    def validate_scenario(scenario: FaultScenario) -> Tuple[bool, Optional[str]]:
        """Validate a scenario."""
        if scenario.scenario_id < 0:
            return False, "Invalid scenario ID"
        
        if not scenario.scenario_hash:
            return False, "Scenario hash not computed"
        
        if len(scenario.scenario_hash) != 16:
            return False, "Invalid scenario hash length"
        
        return True, None
    
    @staticmethod
    def validate_matrix(matrix: FIMMatrix) -> Tuple[bool, Optional[str]]:
        """Validate a matrix."""
        if matrix.scenario_count() == 0:
            return False, "Matrix has no scenarios"
        
        for scenario in matrix.get_scenarios():
            valid, error = MatrixValidator.validate_scenario(scenario)
            if not valid:
                return False, error
        
        # Check coverage of fault types
        covered_types = set()
        for scenario in matrix.get_scenarios():
            covered_types.add(scenario.fault_type)
        
        if len(covered_types) < 8:
            return False, "Not all fault types covered"
        
        return True, None
