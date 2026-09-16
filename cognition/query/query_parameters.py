"""
QNC 1.0: Query Normalization Contract - Query Parameters Module

Normalizes query parameters (max_tokens, timeout, temperature) with provider constraints.
"""

from dataclasses import dataclass, field
from typing import Dict, Optional, Any
from enum import Enum


class ParameterNormalizationErrorCode(Enum):
    """Error codes for parameter normalization."""
    INVALID_MAX_TOKENS = "QNC_PARAM_001"
    INVALID_TIMEOUT = "QNC_PARAM_002"
    INVALID_TEMPERATURE = "QNC_PARAM_003"
    PROVIDER_UNSUPPORTED = "QNC_PARAM_004"


@dataclass
class ProviderParameterConstraints:
    """Provider-specific parameter constraints."""
    supports_temperature: bool = True
    min_temperature: float = 0.0
    max_temperature: float = 2.0
    default_max_tokens: int = 2048
    max_allowable_tokens: int = 4096
    min_timeout_ms: int = 1000
    max_timeout_ms: int = 300000


PROVIDER_PARAM_CONSTRAINTS = {
    "openai": ProviderParameterConstraints(
        supports_temperature=True,
        min_temperature=0.0,
        max_temperature=2.0,
        default_max_tokens=2048,
        max_allowable_tokens=4096
    ),
    "claude": ProviderParameterConstraints(
        supports_temperature=True,
        min_temperature=0.0,
        max_temperature=1.0,
        default_max_tokens=2048,
        max_allowable_tokens=100000
    ),
    "ollama": ProviderParameterConstraints(
        supports_temperature=True,
        min_temperature=0.0,
        max_temperature=2.0,
        default_max_tokens=2048,
        max_allowable_tokens=8000
    ),
    "default": ProviderParameterConstraints()
}


@dataclass
class NormalizedQueryParameters:
    """Canonical normalized query parameters."""
    max_tokens: int = 2048
    timeout_ms: int = 30000
    temperature: float = 0.0
    provider: str = "default"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "max_tokens": self.max_tokens,
            "timeout_ms": self.timeout_ms,
            "temperature": self.temperature,
            "provider": self.provider
        }
    
    def to_json_dict(self) -> Dict[str, Any]:
        """Convert to JSON-serializable dictionary."""
        return self.to_dict()


class QueryParameterNormalizer:
    """Normalizes query parameters to canonical form."""
    
    @staticmethod
    def normalize_max_tokens(
        max_tokens: Optional[int],
        provider: str = "default"
    ) -> tuple[bool, Optional[int], Optional[str]]:
        """
        Normalize max_tokens parameter.
        Returns (success, normalized_value, error_code).
        Defaults to 2048 if not provided.
        """
        constraints = PROVIDER_PARAM_CONSTRAINTS.get(provider.lower(), PROVIDER_PARAM_CONSTRAINTS["default"])
        
        # If not provided, use default
        if max_tokens is None:
            return True, constraints.default_max_tokens, None
        
        # Validate type
        if not isinstance(max_tokens, int):
            return False, None, ParameterNormalizationErrorCode.INVALID_MAX_TOKENS.value
        
        # Validate range: must be > 0 and <= provider max
        if max_tokens <= 0:
            return False, None, ParameterNormalizationErrorCode.INVALID_MAX_TOKENS.value
        
        if max_tokens > constraints.max_allowable_tokens:
            return False, None, ParameterNormalizationErrorCode.INVALID_MAX_TOKENS.value
        
        return True, max_tokens, None
    
    @staticmethod
    def normalize_timeout(
        timeout_ms: Optional[int],
        provider: str = "default"
    ) -> tuple[bool, Optional[int], Optional[str]]:
        """
        Normalize timeout parameter in milliseconds.
        Returns (success, normalized_value, error_code).
        Defaults to 30000ms if not provided.
        Must be >= 1000ms.
        """
        constraints = PROVIDER_PARAM_CONSTRAINTS.get(provider.lower(), PROVIDER_PARAM_CONSTRAINTS["default"])
        
        # If not provided, use default
        if timeout_ms is None:
            return True, 30000, None
        
        # Validate type
        if not isinstance(timeout_ms, int):
            return False, None, ParameterNormalizationErrorCode.INVALID_TIMEOUT.value
        
        # Validate range: must be >= 1000ms
        if timeout_ms < constraints.min_timeout_ms:
            return False, None, ParameterNormalizationErrorCode.INVALID_TIMEOUT.value
        
        if timeout_ms > constraints.max_timeout_ms:
            return False, None, ParameterNormalizationErrorCode.INVALID_TIMEOUT.value
        
        return True, timeout_ms, None
    
    @staticmethod
    def normalize_temperature(
        temperature: Optional[float],
        provider: str = "default"
    ) -> tuple[bool, Optional[float], Optional[str]]:
        """
        Normalize temperature parameter.
        Returns (success, normalized_value, error_code).
        Defaults to 0.0 (deterministic) if not provided.
        If provider doesn't support temperature, defaults to 0.0 and logs warning.
        """
        constraints = PROVIDER_PARAM_CONSTRAINTS.get(provider.lower(), PROVIDER_PARAM_CONSTRAINTS["default"])
        
        # If not provided, use 0.0 for determinism
        if temperature is None:
            return True, 0.0, None
        
        # Validate type
        if not isinstance(temperature, (int, float)):
            return False, None, ParameterNormalizationErrorCode.INVALID_TEMPERATURE.value
        
        # If provider doesn't support temperature, return 0.0
        if not constraints.supports_temperature:
            return True, 0.0, None  # Not an error, just ignored
        
        # Validate range
        if temperature < constraints.min_temperature or temperature > constraints.max_temperature:
            return False, None, ParameterNormalizationErrorCode.INVALID_TEMPERATURE.value
        
        return True, float(temperature), None
    
    @staticmethod
    def normalize_parameters(
        max_tokens: Optional[int] = None,
        timeout_ms: Optional[int] = None,
        temperature: Optional[float] = None,
        provider: str = "default"
    ) -> tuple[bool, Optional[NormalizedQueryParameters], Optional[str]]:
        """
        Normalize all parameters together.
        Returns (success, normalized_params, error_code).
        """
        # Normalize max_tokens
        success, norm_tokens, error = QueryParameterNormalizer.normalize_max_tokens(max_tokens, provider)
        if not success:
            return False, None, error
        
        # Normalize timeout
        success, norm_timeout, error = QueryParameterNormalizer.normalize_timeout(timeout_ms, provider)
        if not success:
            return False, None, error
        
        # Normalize temperature
        success, norm_temp, error = QueryParameterNormalizer.normalize_temperature(temperature, provider)
        if not success:
            return False, None, error
        
        params = NormalizedQueryParameters(
            max_tokens=norm_tokens,
            timeout_ms=norm_timeout,
            temperature=norm_temp,
            provider=provider
        )
        
        return True, params, None


class QueryParameterValidator:
    """Validates normalized query parameters."""
    
    @staticmethod
    def validate_normalized_parameters(params: NormalizedQueryParameters) -> bool:
        """Validate normalized parameters are consistent."""
        if not isinstance(params, NormalizedQueryParameters):
            return False
        
        if params.max_tokens <= 0:
            return False
        
        if params.timeout_ms < 1000:
            return False
        
        if params.temperature < 0.0 or params.temperature > 2.0:
            return False
        
        return True
    
    @staticmethod
    def validate_max_tokens_constraint(max_tokens: int, provider: str = "default") -> bool:
        """Validate max_tokens respects provider constraint."""
        constraints = PROVIDER_PARAM_CONSTRAINTS.get(provider.lower(), PROVIDER_PARAM_CONSTRAINTS["default"])
        return 0 < max_tokens <= constraints.max_allowable_tokens
    
    @staticmethod
    def validate_timeout_constraint(timeout_ms: int, provider: str = "default") -> bool:
        """Validate timeout respects provider constraint."""
        constraints = PROVIDER_PARAM_CONSTRAINTS.get(provider.lower(), PROVIDER_PARAM_CONSTRAINTS["default"])
        return constraints.min_timeout_ms <= timeout_ms <= constraints.max_timeout_ms
    
    @staticmethod
    def validate_temperature_constraint(temperature: float, provider: str = "default") -> bool:
        """Validate temperature respects provider constraint."""
        constraints = PROVIDER_PARAM_CONSTRAINTS.get(provider.lower(), PROVIDER_PARAM_CONSTRAINTS["default"])
        if not constraints.supports_temperature:
            return temperature == 0.0
        return constraints.min_temperature <= temperature <= constraints.max_temperature
