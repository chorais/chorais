"""
RDBC 1.0: Replay Determinism Boundaries Contract - Replay Classifier Module

Classifies providers as deterministic or non-deterministic based on configuration.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Optional, Dict, Tuple
from cognition.replay.replay_envelope import ProviderDeterminismType


class ProviderType(Enum):
    """Provider types."""
    OPENAI = "openai"
    CLAUDE = "claude"
    OLLAMA = "ollama"
    DEFAULT = "default"


@dataclass
class ProviderDeterminismConfig:
    """Provider-specific determinism configuration."""
    provider_name: str
    supports_seed: bool = False
    default_temperature: float = 0.0
    supports_deterministic_mode: bool = True
    min_temperature_for_determinism: float = 0.0
    max_temperature_for_determinism: float = 0.0


PROVIDER_DETERMINISM_CONFIG = {
    "openai": ProviderDeterminismConfig(
        provider_name="openai",
        supports_seed=True,
        default_temperature=0.0,
        supports_deterministic_mode=True,
        min_temperature_for_determinism=0.0,
        max_temperature_for_determinism=0.0
    ),
    "claude": ProviderDeterminismConfig(
        provider_name="claude",
        supports_seed=False,
        default_temperature=1.0,
        supports_deterministic_mode=False,
        min_temperature_for_determinism=0.0,
        max_temperature_for_determinism=0.0
    ),
    "ollama": ProviderDeterminismConfig(
        provider_name="ollama",
        supports_seed=True,
        default_temperature=0.0,
        supports_deterministic_mode=True,
        min_temperature_for_determinism=0.0,
        max_temperature_for_determinism=0.0
    ),
    "default": ProviderDeterminismConfig(
        provider_name="default",
        supports_seed=False,
        default_temperature=0.7,
        supports_deterministic_mode=False,
        min_temperature_for_determinism=0.0,
        max_temperature_for_determinism=0.0
    )
}


class ReplayClassifier:
    """Classifies providers for replay determinism."""
    
    @staticmethod
    def classify_provider(
        provider_name: str,
        temperature: Optional[float] = None,
        seed: Optional[int] = None,
        model_type: Optional[str] = None
    ) -> Tuple[bool, ProviderDeterminismType, Optional[str]]:
        """
        Classify provider as deterministic or non-deterministic.
        Returns (success, determinism_type, error_code).
        """
        config = PROVIDER_DETERMINISM_CONFIG.get(
            provider_name.lower(),
            PROVIDER_DETERMINISM_CONFIG["default"]
        )
        
        # Default temperature if not provided
        if temperature is None:
            temperature = config.default_temperature
        
        # Validate temperature type
        if not isinstance(temperature, (int, float)):
            return False, ProviderDeterminismType.NON_DETERMINISTIC, "RDBC_CLASS_001"
        
        # Check if provider can be deterministic
        if not config.supports_deterministic_mode:
            return True, ProviderDeterminismType.NON_DETERMINISTIC, None
        
        # For deterministic providers, temperature must be 0.0
        if temperature != config.min_temperature_for_determinism:
            return True, ProviderDeterminismType.NON_DETERMINISTIC, None
        
        # If provider supports seed, check if seed is available
        if config.supports_seed and seed is None:
            return False, ProviderDeterminismType.DETERMINISTIC, "RDBC_CLASS_002"
        
        return True, ProviderDeterminismType.DETERMINISTIC, None
    
    @staticmethod
    def is_provider_deterministic(
        provider_name: str,
        temperature: float = 0.0,
        seed: Optional[int] = None
    ) -> bool:
        """Check if provider is in deterministic mode."""
        success, determinism_type, _ = ReplayClassifier.classify_provider(
            provider_name, temperature, seed
        )
        return success and determinism_type == ProviderDeterminismType.DETERMINISTIC
    
    @staticmethod
    def get_provider_config(provider_name: str) -> ProviderDeterminismConfig:
        """Get provider determinism configuration."""
        return PROVIDER_DETERMINISM_CONFIG.get(
            provider_name.lower(),
            PROVIDER_DETERMINISM_CONFIG["default"]
        )
    
    @staticmethod
    def get_determinism_requirements(
        provider_name: str
    ) -> Dict[str, any]:
        """Get determinism requirements for provider."""
        config = ReplayClassifier.get_provider_config(provider_name)
        
        return {
            "supports_deterministic_mode": config.supports_deterministic_mode,
            "requires_temperature_zero": config.supports_deterministic_mode,
            "requires_seed": config.supports_seed and config.supports_deterministic_mode,
            "supports_seed": config.supports_seed,
            "default_temperature": config.default_temperature
        }


class ReplayClassifierValidator:
    """Validates replay classifier operations."""
    
    @staticmethod
    def validate_provider_name(provider_name: str) -> bool:
        """Validate provider name."""
        if not isinstance(provider_name, str):
            return False
        
        return provider_name.lower() in PROVIDER_DETERMINISM_CONFIG or provider_name.lower() == "default"
    
    @staticmethod
    def validate_temperature(temperature: float) -> bool:
        """Validate temperature value."""
        if not isinstance(temperature, (int, float)):
            return False
        
        return 0.0 <= temperature <= 2.0
    
    @staticmethod
    def validate_seed(seed: Optional[int]) -> bool:
        """Validate seed value."""
        if seed is None:
            return True
        
        if not isinstance(seed, int):
            return False
        
        return seed > 0
    
    @staticmethod
    def validate_classification_config(provider_name: str) -> bool:
        """Validate provider has valid classification config."""
        config = PROVIDER_DETERMINISM_CONFIG.get(
            provider_name.lower(),
            PROVIDER_DETERMINISM_CONFIG["default"]
        )
        
        return (
            config.provider_name
            and isinstance(config.supports_seed, bool)
            and isinstance(config.supports_deterministic_mode, bool)
        )
