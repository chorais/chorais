"""
MPDC 1.0: Multi-Provider Determinism Certification - Provider Matrix

Implements 4×4 provider determinism matrix.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple
from enum import Enum
import hashlib


class ProviderType(Enum):
    """Supported provider types."""
    OPENAI = "openai"
    CLAUDE = "claude"
    OLLAMA = "ollama"
    DEFAULT = "default"


class ProviderDeterminism(Enum):
    """Provider determinism capability."""
    DETERMINISTIC = "deterministic"
    NON_DETERMINISTIC = "non_deterministic"


@dataclass
class ProviderScenario:
    """Represents a provider certification scenario."""
    scenario_id: int
    origin_provider: ProviderType
    origin_determinism: ProviderDeterminism
    target_provider: ProviderType
    target_determinism: ProviderDeterminism
    cycle_count: int = 5000
    scenario_hash: str = ""
    
    def __post_init__(self):
        """Compute scenario hash."""
        hash_input = (
            f"{self.origin_provider.value}:{self.origin_determinism.value}:"
            f"{self.target_provider.value}:{self.target_determinism.value}:"
            f"{self.cycle_count}"
        )
        self.scenario_hash = hashlib.sha256(hash_input.encode()).hexdigest()[:16]


class MPDCMatrix:
    """Generates MPDC 4×4 provider determinism matrix."""
    
    def __init__(self):
        """Initialize MPDC matrix."""
        self.scenarios: List[ProviderScenario] = []
        self._generate_matrix()
    
    def _generate_matrix(self):
        """Generate 4×4 provider matrix."""
        providers = [ProviderType.OPENAI, ProviderType.CLAUDE, ProviderType.OLLAMA, ProviderType.DEFAULT]
        determinism_map = {
            ProviderType.OPENAI: ProviderDeterminism.DETERMINISTIC,
            ProviderType.CLAUDE: ProviderDeterminism.NON_DETERMINISTIC,
            ProviderType.OLLAMA: ProviderDeterminism.DETERMINISTIC,
            ProviderType.DEFAULT: ProviderDeterminism.DETERMINISTIC
        }
        
        scenario_id = 0
        for origin in providers:
            for target in providers:
                scenario = ProviderScenario(
                    scenario_id=scenario_id,
                    origin_provider=origin,
                    origin_determinism=determinism_map[origin],
                    target_provider=target,
                    target_determinism=determinism_map[target],
                    cycle_count=5000
                )
                self.scenarios.append(scenario)
                scenario_id += 1
    
    def scenario_count(self) -> int:
        """Get scenario count."""
        return len(self.scenarios)
    
    def get_scenario(self, scenario_id: int) -> Optional[ProviderScenario]:
        """Get scenario by ID."""
        for scenario in self.scenarios:
            if scenario.scenario_id == scenario_id:
                return scenario
        return None
    
    def get_scenarios(self) -> List[ProviderScenario]:
        """Get all scenarios."""
        return self.scenarios
    
    def get_scenarios_by_determinism(self, determinism: ProviderDeterminism) -> List[ProviderScenario]:
        """Get scenarios by determinism pattern."""
        return [s for s in self.scenarios if s.origin_determinism == determinism or s.target_determinism == determinism]
    
    def get_provider_pairs(self) -> List[Tuple[ProviderType, ProviderType]]:
        """Get all provider pairs."""
        pairs = []
        for scenario in self.scenarios:
            pair = (scenario.origin_provider, scenario.target_provider)
            if pair not in pairs:
                pairs.append(pair)
        return pairs


class MatrixValidator:
    """Validates MPDC matrix."""
    
    @staticmethod
    def validate_scenario(scenario: ProviderScenario) -> Tuple[bool, Optional[str]]:
        """Validate a scenario."""
        if scenario.scenario_id < 0:
            return False, "Invalid scenario ID"
        
        if not scenario.scenario_hash:
            return False, "Scenario hash not computed"
        
        if len(scenario.scenario_hash) != 16:
            return False, "Invalid scenario hash length"
        
        if scenario.cycle_count != 5000:
            return False, "Invalid cycle count (must be 5000)"
        
        return True, None
    
    @staticmethod
    def validate_matrix(matrix: MPDCMatrix) -> Tuple[bool, Optional[str]]:
        """Validate a matrix."""
        if matrix.scenario_count() != 16:
            return False, f"Matrix must have 16 scenarios, got {matrix.scenario_count()}"
        
        for scenario in matrix.get_scenarios():
            valid, error = MatrixValidator.validate_scenario(scenario)
            if not valid:
                return False, error
        
        return True, None
