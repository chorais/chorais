"""
Provider Error Mapping - Map provider-specific errors to canonical PEC codes

Implements provider-specific error detection and mapping for OpenAI, Ollama,
Anthropic, and other providers.
"""

from dataclasses import dataclass
from typing import Dict, Optional, Tuple, Any
from .error_envelope import (
    ProviderErrorEnvelope, ProviderErrorStatus, TokenUsageNormalized,
    ProviderTokenUsageStatus, create_transient_error, create_permanent_error,
    create_safety_error
)


@dataclass
class ProviderCapability:
    """Information about provider capabilities."""
    name: str
    version: str
    supports_retry_after: bool = False
    supports_token_usage: bool = False
    supports_request_id: bool = False


class ProviderCapabilityRegistry:
    """Registry of provider capabilities."""
    
    CAPABILITIES: Dict[str, ProviderCapability] = {
        "openai": ProviderCapability(
            "openai", "1.0",
            supports_retry_after=True,
            supports_token_usage=True,
            supports_request_id=True
        ),
        "anthropic": ProviderCapability(
            "anthropic", "1.0",
            supports_retry_after=False,
            supports_token_usage=True,
            supports_request_id=True
        ),
        "ollama": ProviderCapability(
            "ollama", "1.0",
            supports_retry_after=False,
            supports_token_usage=False,
            supports_request_id=False
        ),
        "mistral": ProviderCapability(
            "mistral", "1.0",
            supports_retry_after=True,
            supports_token_usage=True,
            supports_request_id=True
        ),
    }
    
    @classmethod
    def get_capability(cls, provider_name: str) -> Optional[ProviderCapability]:
        """Get provider capability info."""
        return cls.CAPABILITIES.get(provider_name.lower())


class OpenAIErrorMapper:
    """Map OpenAI-specific errors to canonical PEC codes."""
    
    # OpenAI error type mappings
    ERROR_MAPPINGS = {
        # Transient errors
        "timeout": ("PEC_TRANSIENT_001", "API request timeout"),
        "TooManyRequests": ("PEC_TRANSIENT_002", "Rate limited by OpenAI"),
        "RateLimitError": ("PEC_TRANSIENT_002", "Rate limited by OpenAI"),
        "ServiceUnavailableError": ("PEC_TRANSIENT_003", "OpenAI service unavailable"),
        "APIConnectionError": ("PEC_TRANSIENT_004", "Network error connecting to OpenAI"),
        
        # Permanent errors
        "AuthenticationError": ("PEC_PERMANENT_001", "OpenAI authentication failed"),
        "PermissionError": ("PEC_PERMANENT_002", "OpenAI permission denied"),
        "InvalidRequestError": ("PEC_PERMANENT_003", "Invalid OpenAI request"),
        "APIError": ("PEC_PERMANENT_003", "OpenAI API error"),
        
        # Safety errors
        "ContentPolicyViolationError": ("PEC_SAFETY_001", "OpenAI flagged content policy violation"),
    }
    
    @staticmethod
    def map_error(provider_error: Dict[str, Any]) -> Tuple[str, str]:
        """
        Map OpenAI error to canonical PEC code.
        
        Returns: (error_code, message)
        """
        error_type = provider_error.get("type", "")
        error_message = provider_error.get("message", "")
        
        if error_type in OpenAIErrorMapper.ERROR_MAPPINGS:
            return OpenAIErrorMapper.ERROR_MAPPINGS[error_type]
        
        # Default mapping based on status
        status = provider_error.get("status", 500)
        if status in (429, 503, 504):
            return "PEC_TRANSIENT_001", error_message
        elif status in (400, 401, 403, 404):
            return "PEC_PERMANENT_001", error_message
        else:
            return "PEC_TRANSIENT_004", error_message


class OllamaErrorMapper:
    """Map Ollama-specific errors to canonical PEC codes."""
    
    ERROR_MAPPINGS = {
        # Transient errors
        "model not found": ("PEC_TRANSIENT_005", "Ollama model not loaded"),
        "connection refused": ("PEC_TRANSIENT_004", "Ollama connection refused"),
        "timeout": ("PEC_TRANSIENT_001", "Ollama request timeout"),
        
        # Permanent errors
        "unauthorized": ("PEC_PERMANENT_001", "Ollama authentication failed"),
        "forbidden": ("PEC_PERMANENT_002", "Ollama permission denied"),
        "invalid request": ("PEC_PERMANENT_003", "Invalid Ollama request"),
        "not found": ("PEC_PERMANENT_004", "Ollama model not found"),
        "not implemented": ("PEC_PERMANENT_005", "Ollama operation not implemented"),
    }
    
    @staticmethod
    def map_error(provider_error: Dict[str, Any]) -> Tuple[str, str]:
        """
        Map Ollama error to canonical PEC code.
        
        Returns: (error_code, message)
        """
        error_message = provider_error.get("message", "").lower()
        
        for pattern, (code, msg) in OllamaErrorMapper.ERROR_MAPPINGS.items():
            if pattern in error_message:
                return code, msg
        
        return "PEC_TRANSIENT_004", provider_error.get("message", "Unknown Ollama error")


class AnthropicErrorMapper:
    """Map Anthropic-specific errors to canonical PEC codes."""
    
    ERROR_MAPPINGS = {
        # Transient errors
        "timeout": ("PEC_TRANSIENT_001", "Anthropic request timeout"),
        "overloaded_error": ("PEC_TRANSIENT_003", "Anthropic service overloaded"),
        
        # Permanent errors
        "authentication_error": ("PEC_PERMANENT_001", "Anthropic authentication failed"),
        "permission_error": ("PEC_PERMANENT_002", "Anthropic permission denied"),
        "invalid_request_error": ("PEC_PERMANENT_003", "Invalid Anthropic request"),
        
        # Safety errors
        "content_blocked_error": ("PEC_SAFETY_001", "Anthropic flagged content policy"),
    }
    
    @staticmethod
    def map_error(provider_error: Dict[str, Any]) -> Tuple[str, str]:
        """
        Map Anthropic error to canonical PEC code.
        
        Returns: (error_code, message)
        """
        error_type = provider_error.get("type", "")
        error_message = provider_error.get("message", "")
        
        if error_type in AnthropicErrorMapper.ERROR_MAPPINGS:
            return AnthropicErrorMapper.ERROR_MAPPINGS[error_type]
        
        return "PEC_TRANSIENT_004", error_message


class ProviderErrorMapper:
    """Unified error mapper for all supported providers."""
    
    MAPPERS = {
        "openai": OpenAIErrorMapper,
        "ollama": OllamaErrorMapper,
        "anthropic": AnthropicErrorMapper,
    }
    
    @classmethod
    def map_provider_error(
        cls,
        provider_name: str,
        provider_error: Dict[str, Any]
    ) -> Tuple[str, str]:
        """
        Map provider-specific error to canonical PEC code.
        
        Args:
            provider_name: Name of provider (e.g., "openai")
            provider_error: Provider error dict
        
        Returns: (canonical_error_code, canonical_message)
        """
        mapper_class = cls.MAPPERS.get(provider_name.lower())
        
        if mapper_class:
            return mapper_class.map_error(provider_error)
        
        # Default fallback
        return "PEC_TRANSIENT_004", provider_error.get("message", "Unknown error")
    
    @classmethod
    def create_canonical_envelope(
        cls,
        provider_name: str,
        provider_error: Dict[str, Any],
        trace_hash: Optional[str] = None,
        tool_call_id: Optional[str] = None
    ) -> ProviderErrorEnvelope:
        """
        Create canonical error envelope from provider error.
        
        Args:
            provider_name: Name of provider
            provider_error: Provider error details
            trace_hash: Optional trace hash
            tool_call_id: Optional tool call ID
        
        Returns: ProviderErrorEnvelope
        """
        error_code, canonical_message = cls.map_provider_error(
            provider_name, provider_error
        )
        
        provider_error_code = provider_error.get("type") or provider_error.get("error_type", "unknown")
        provider_error_message = provider_error.get("message", "Unknown error")
        
        # Determine error category
        if error_code.startswith("PEC_TRANSIENT"):
            envelope = create_transient_error(
                provider_name=provider_name,
                provider_error_code=provider_error_code,
                provider_error_message=provider_error_message,
                error_code=error_code,
                message=canonical_message
            )
        elif error_code.startswith("PEC_PERMANENT"):
            envelope = create_permanent_error(
                provider_name=provider_name,
                provider_error_code=provider_error_code,
                provider_error_message=provider_error_message,
                error_code=error_code,
                message=canonical_message
            )
        else:  # Safety
            envelope = create_safety_error(
                provider_name=provider_name,
                provider_error_code=provider_error_code,
                provider_error_message=provider_error_message,
                error_code=error_code,
                message=canonical_message
            )
        
        # Add optional fields
        envelope.trace_hash = trace_hash
        envelope.tool_call_id = tool_call_id
        envelope.request_id = provider_error.get("request_id")
        envelope.provider_version = provider_error.get("provider_version")
        
        # Normalize token usage
        envelope.token_usage = TokenUsageNormalizer.normalize_from_provider(
            provider_name, provider_error
        )
        
        return envelope


class TokenUsageNormalizer:
    """Normalize token usage across providers."""
    
    @staticmethod
    def normalize_from_provider(
        provider_name: str,
        provider_data: Dict[str, Any]
    ) -> TokenUsageNormalized:
        """
        Normalize token usage from provider response.
        
        Args:
            provider_name: Provider name
            provider_data: Provider response/error data
        
        Returns: TokenUsageNormalized with status
        """
        capability = ProviderCapabilityRegistry.get_capability(provider_name)
        
        if not capability or not capability.supports_token_usage:
            # Token usage not available
            return TokenUsageNormalized(status=ProviderTokenUsageStatus.UNAVAILABLE)
        
        usage = provider_data.get("usage")
        if not usage:
            return TokenUsageNormalized(status=ProviderTokenUsageStatus.UNAVAILABLE)
        
        # Extract token counts
        input_tokens = usage.get("prompt_tokens") or usage.get("input_tokens") or 0
        output_tokens = usage.get("completion_tokens") or usage.get("output_tokens") or 0
        total_tokens = usage.get("total_tokens") or (input_tokens + output_tokens)
        
        return TokenUsageNormalized(
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=total_tokens,
            status=ProviderTokenUsageStatus.AVAILABLE
        )
    
    @staticmethod
    def create_estimated(
        estimated_input: int = 0,
        estimated_output: int = 0
    ) -> TokenUsageNormalized:
        """Create estimated token usage."""
        return TokenUsageNormalized(
            input_tokens=estimated_input,
            output_tokens=estimated_output,
            total_tokens=estimated_input + estimated_output,
            status=ProviderTokenUsageStatus.ESTIMATED
        )


class ProviderErrorMappingValidator:
    """Validate provider error mappings."""
    
    def validate_mapping(
        self,
        provider_name: str,
        provider_error: Dict[str, Any],
        envelope: ProviderErrorEnvelope
    ) -> Tuple[bool, Optional[str]]:
        """
        Validate that provider error was correctly mapped.
        
        Args:
            provider_name: Provider name
            provider_error: Original provider error
            envelope: Resulting envelope
        
        Returns: (is_valid, error_message)
        """
        # Check that envelope is canonical
        if not envelope.error_code.startswith("PEC_"):
            return False, f"Invalid canonical error code: {envelope.error_code}"
        
        # Check that provider info is preserved
        if envelope.provider_name != provider_name:
            return False, f"Provider name mismatch: {envelope.provider_name} != {provider_name}"
        
        if not envelope.provider_error_code:
            return False, "Provider error code not set"
        
        # Check token usage normalization
        if envelope.token_usage.status == ProviderTokenUsageStatus.AVAILABLE:
            if envelope.token_usage.total_tokens < 0:
                return False, "Negative token count"
        
        return True, None
