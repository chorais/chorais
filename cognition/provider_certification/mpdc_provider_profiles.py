"""
MPDC 1.0: Multi-Provider Determinism Certification - Provider Profiles

Implements provider-specific drift thresholds and metadata.
"""

from dataclasses import dataclass, field
from typing import Dict, Optional, Any, Tuple
from enum import Enum


class ProviderName(Enum):
    """Provider names."""
    OPENAI = "openai"
    CLAUDE = "claude"
    OLLAMA = "ollama"
    DEFAULT = "default"


@dataclass
class DriftThresholds:
    """Provider-specific drift thresholds."""
    latency_threshold: float = 0.10  # 10% max drift
    token_threshold: float = 0.10    # 10% max drift
    safety_threshold: float = 0.00   # 0% - must be exact
    memory_threshold: float = 0.00   # 0% - must be exact
    tool_threshold: float = 0.00     # 0% - must be exact
    replay_threshold: float = 0.00   # 0% - must be exact


@dataclass
class ProviderProfile:
    """Provider metadata and capabilities."""
    provider_name: ProviderName
    is_deterministic: bool
    max_tokens: int
    api_version: str
    drift_thresholds: DriftThresholds = field(default_factory=DriftThresholds)
    capabilities: Dict[str, bool] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "provider_name": self.provider_name.value,
            "is_deterministic": self.is_deterministic,
            "max_tokens": self.max_tokens,
            "api_version": self.api_version,
            "drift_thresholds": {
                "latency": self.drift_thresholds.latency_threshold,
                "token": self.drift_thresholds.token_threshold,
                "safety": self.drift_thresholds.safety_threshold,
                "memory": self.drift_thresholds.memory_threshold,
                "tool": self.drift_thresholds.tool_threshold,
                "replay": self.drift_thresholds.replay_threshold
            }
        }


class ProviderProfileRegistry:
    """Registry of provider profiles."""
    
    def __init__(self):
        """Initialize provider profiles."""
        self.profiles: Dict[ProviderName, ProviderProfile] = {}
        self._initialize_profiles()
    
    def _initialize_profiles(self):
        """Initialize all provider profiles."""
        # OpenAI profile (deterministic)
        self.profiles[ProviderName.OPENAI] = ProviderProfile(
            provider_name=ProviderName.OPENAI,
            is_deterministic=True,
            max_tokens=4096,
            api_version="2024-01",
            drift_thresholds=DriftThresholds(
                latency_threshold=0.15,
                token_threshold=0.05,
                safety_threshold=0.00,
                memory_threshold=0.00,
                tool_threshold=0.00,
                replay_threshold=0.00
            ),
            capabilities={
                "function_calling": True,
                "vision": True,
                "json_mode": True
            }
        )
        
        # Claude profile (non-deterministic)
        self.profiles[ProviderName.CLAUDE] = ProviderProfile(
            provider_name=ProviderName.CLAUDE,
            is_deterministic=False,
            max_tokens=8192,
            api_version="2024-06",
            drift_thresholds=DriftThresholds(
                latency_threshold=0.20,
                token_threshold=0.10,
                safety_threshold=0.05,
                memory_threshold=0.05,
                tool_threshold=0.05,
                replay_threshold=0.05
            ),
            capabilities={
                "function_calling": True,
                "vision": True,
                "thinking": True
            }
        )
        
        # Ollama profile (deterministic local)
        self.profiles[ProviderName.OLLAMA] = ProviderProfile(
            provider_name=ProviderName.OLLAMA,
            is_deterministic=True,
            max_tokens=2048,
            api_version="local",
            drift_thresholds=DriftThresholds(
                latency_threshold=0.25,
                token_threshold=0.00,
                safety_threshold=0.00,
                memory_threshold=0.00,
                tool_threshold=0.00,
                replay_threshold=0.00
            ),
            capabilities={
                "function_calling": False,
                "vision": False,
                "local": True
            }
        )
        
        # Default profile (fallback deterministic)
        self.profiles[ProviderName.DEFAULT] = ProviderProfile(
            provider_name=ProviderName.DEFAULT,
            is_deterministic=True,
            max_tokens=1024,
            api_version="default",
            drift_thresholds=DriftThresholds(
                latency_threshold=0.50,
                token_threshold=0.20,
                safety_threshold=0.00,
                memory_threshold=0.00,
                tool_threshold=0.00,
                replay_threshold=0.00
            ),
            capabilities={
                "fallback": True
            }
        )
    
    def get_profile(self, provider_name: ProviderName) -> Optional[ProviderProfile]:
        """Get provider profile."""
        return self.profiles.get(provider_name)
    
    def get_all_profiles(self) -> Dict[ProviderName, ProviderProfile]:
        """Get all profiles."""
        return self.profiles
    
    def get_deterministic_providers(self) -> list:
        """Get all deterministic providers."""
        return [p for p in self.profiles.values() if p.is_deterministic]
    
    def get_non_deterministic_providers(self) -> list:
        """Get all non-deterministic providers."""
        return [p for p in self.profiles.values() if not p.is_deterministic]


class ProfileValidator:
    """Validates provider profiles."""
    
    @staticmethod
    def validate_profile(profile: ProviderProfile) -> Tuple[bool, Optional[str]]:
        """Validate a provider profile."""
        if not profile.provider_name:
            return False, "Provider name is required"
        
        if profile.max_tokens <= 0:
            return False, "Max tokens must be positive"
        
        if not profile.api_version:
            return False, "API version is required"
        
        thresholds = profile.drift_thresholds
        if thresholds.latency_threshold < 0 or thresholds.latency_threshold > 1.0:
            return False, "Invalid latency threshold"
        
        if thresholds.token_threshold < 0 or thresholds.token_threshold > 1.0:
            return False, "Invalid token threshold"
        
        return True, None
    
    @staticmethod
    def validate_registry(registry: ProviderProfileRegistry) -> Tuple[bool, Optional[str]]:
        """Validate profile registry."""
        if len(registry.get_all_profiles()) == 0:
            return False, "Registry has no profiles"
        
        for profile in registry.get_all_profiles().values():
            valid, error = ProfileValidator.validate_profile(profile)
            if not valid:
                return False, error
        
        return True, None
