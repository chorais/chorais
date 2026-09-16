"""
Tests for Provider Error Mapping

Tests provider-specific error detection, mapping, and canonicalization.
"""

import pytest
from cognition.provider.error_mapping import (
    ProviderErrorMapper, OpenAIErrorMapper, OllamaErrorMapper, AnthropicErrorMapper,
    TokenUsageNormalizer, ProviderCapabilityRegistry, ProviderErrorMappingValidator
)
from cognition.provider.error_envelope import (
    ProviderErrorEnvelope, ProviderTokenUsageStatus
)


class TestOpenAIErrorMapper:
    """Test OpenAI error mapping."""
    
    def test_map_timeout_error(self):
        """Map OpenAI timeout to canonical code."""
        provider_error = {
            "type": "timeout",
            "message": "Request timeout"
        }
        
        code, msg = OpenAIErrorMapper.map_error(provider_error)
        assert code == "PEC_TRANSIENT_001"
        assert "timeout" in msg.lower()
    
    def test_map_rate_limit_error(self):
        """Map OpenAI rate limit to canonical code."""
        provider_error = {
            "type": "RateLimitError",
            "message": "Rate limit exceeded"
        }
        
        code, msg = OpenAIErrorMapper.map_error(provider_error)
        assert code == "PEC_TRANSIENT_002"
    
    def test_map_auth_error(self):
        """Map OpenAI auth error to canonical code."""
        provider_error = {
            "type": "AuthenticationError",
            "message": "Invalid API key"
        }
        
        code, msg = OpenAIErrorMapper.map_error(provider_error)
        assert code == "PEC_PERMANENT_001"
    
    def test_map_content_policy_error(self):
        """Map OpenAI content policy error."""
        provider_error = {
            "type": "ContentPolicyViolationError",
            "message": "Content violates policy"
        }
        
        code, msg = OpenAIErrorMapper.map_error(provider_error)
        assert code == "PEC_SAFETY_001"
    
    def test_fallback_mapping_by_status(self):
        """Fallback to status-based mapping."""
        provider_error = {
            "message": "Service error",
            "status": 503
        }
        
        code, msg = OpenAIErrorMapper.map_error(provider_error)
        assert code == "PEC_TRANSIENT_001"


class TestOllamaErrorMapper:
    """Test Ollama error mapping."""
    
    def test_map_model_not_found(self):
        """Map Ollama model not found error."""
        provider_error = {
            "message": "model not found in memory"
        }
        
        code, msg = OllamaErrorMapper.map_error(provider_error)
        assert code == "PEC_TRANSIENT_005"
    
    def test_map_connection_refused(self):
        """Map Ollama connection refused."""
        provider_error = {
            "message": "connection refused"
        }
        
        code, msg = OllamaErrorMapper.map_error(provider_error)
        assert code == "PEC_TRANSIENT_004"
    
    def test_map_unauthorized(self):
        """Map Ollama unauthorized error."""
        provider_error = {
            "message": "unauthorized request"
        }
        
        code, msg = OllamaErrorMapper.map_error(provider_error)
        assert code == "PEC_PERMANENT_001"
    
    def test_map_invalid_request(self):
        """Map Ollama invalid request."""
        provider_error = {
            "message": "invalid request format"
        }
        
        code, msg = OllamaErrorMapper.map_error(provider_error)
        assert code == "PEC_PERMANENT_003"


class TestAnthropicErrorMapper:
    """Test Anthropic error mapping."""
    
    def test_map_timeout_error(self):
        """Map Anthropic timeout."""
        provider_error = {
            "type": "timeout",
            "message": "Request timeout"
        }
        
        code, msg = AnthropicErrorMapper.map_error(provider_error)
        assert code == "PEC_TRANSIENT_001"
    
    def test_map_overloaded_error(self):
        """Map Anthropic overloaded error."""
        provider_error = {
            "type": "overloaded_error",
            "message": "API overloaded"
        }
        
        code, msg = AnthropicErrorMapper.map_error(provider_error)
        assert code == "PEC_TRANSIENT_003"
    
    def test_map_authentication_error(self):
        """Map Anthropic authentication error."""
        provider_error = {
            "type": "authentication_error",
            "message": "Invalid API key"
        }
        
        code, msg = AnthropicErrorMapper.map_error(provider_error)
        assert code == "PEC_PERMANENT_001"
    
    def test_map_content_blocked(self):
        """Map Anthropic content blocked."""
        provider_error = {
            "type": "content_blocked_error",
            "message": "Content blocked by policy"
        }
        
        code, msg = AnthropicErrorMapper.map_error(provider_error)
        assert code == "PEC_SAFETY_001"


class TestProviderErrorMapper:
    """Test unified provider error mapper."""
    
    def test_map_openai_error(self):
        """Map OpenAI error via unified mapper."""
        provider_error = {
            "type": "timeout",
            "message": "Timeout"
        }
        
        code, msg = ProviderErrorMapper.map_provider_error("openai", provider_error)
        assert code == "PEC_TRANSIENT_001"
    
    def test_map_ollama_error(self):
        """Map Ollama error via unified mapper."""
        provider_error = {
            "message": "connection refused"
        }
        
        code, msg = ProviderErrorMapper.map_provider_error("ollama", provider_error)
        assert code == "PEC_TRANSIENT_004"
    
    def test_map_anthropic_error(self):
        """Map Anthropic error via unified mapper."""
        provider_error = {
            "type": "timeout",
            "message": "Timeout"
        }
        
        code, msg = ProviderErrorMapper.map_provider_error("anthropic", provider_error)
        assert code == "PEC_TRANSIENT_001"
    
    def test_map_unknown_provider_fallback(self):
        """Fallback for unknown provider."""
        provider_error = {
            "message": "Some error"
        }
        
        code, msg = ProviderErrorMapper.map_provider_error("unknown_provider", provider_error)
        assert code.startswith("PEC_")
    
    def test_create_canonical_envelope(self):
        """Create canonical envelope from provider error."""
        provider_error = {
            "type": "timeout",
            "message": "Request timeout"
        }
        
        envelope = ProviderErrorMapper.create_canonical_envelope(
            "openai",
            provider_error,
            trace_hash="trace_123",
            tool_call_id="tool_456"
        )
        
        assert envelope.error_code == "PEC_TRANSIENT_001"
        assert envelope.provider_name == "openai"
        assert envelope.trace_hash == "trace_123"
        assert envelope.tool_call_id == "tool_456"


class TestProviderCapabilityRegistry:
    """Test provider capability registry."""
    
    def test_openai_capabilities(self):
        """Check OpenAI capabilities."""
        cap = ProviderCapabilityRegistry.get_capability("openai")
        
        assert cap is not None
        assert cap.supports_token_usage is True
        assert cap.supports_retry_after is True
    
    def test_ollama_capabilities(self):
        """Check Ollama capabilities."""
        cap = ProviderCapabilityRegistry.get_capability("ollama")
        
        assert cap is not None
        assert cap.supports_token_usage is False
        assert cap.supports_retry_after is False
    
    def test_anthropic_capabilities(self):
        """Check Anthropic capabilities."""
        cap = ProviderCapabilityRegistry.get_capability("anthropic")
        
        assert cap is not None
        assert cap.supports_token_usage is True
        assert cap.supports_retry_after is False
    
    def test_case_insensitive_lookup(self):
        """Capability lookup is case-insensitive."""
        cap1 = ProviderCapabilityRegistry.get_capability("openai")
        cap2 = ProviderCapabilityRegistry.get_capability("OPENAI")
        cap3 = ProviderCapabilityRegistry.get_capability("OpenAI")
        
        assert cap1 is not None
        assert cap1 == cap2
        assert cap1 == cap3


class TestTokenUsageNormalization:
    """Test token usage normalization."""
    
    def test_normalize_openai_usage(self):
        """Normalize OpenAI token usage."""
        provider_data = {
            "usage": {
                "prompt_tokens": 100,
                "completion_tokens": 50,
                "total_tokens": 150
            }
        }
        
        usage = TokenUsageNormalizer.normalize_from_provider("openai", provider_data)
        
        assert usage.input_tokens == 100
        assert usage.output_tokens == 50
        assert usage.total_tokens == 150
        assert usage.status == ProviderTokenUsageStatus.AVAILABLE
    
    def test_normalize_ollama_usage_unavailable(self):
        """Ollama doesn't provide token usage."""
        provider_data = {}
        
        usage = TokenUsageNormalizer.normalize_from_provider("ollama", provider_data)
        
        assert usage.status == ProviderTokenUsageStatus.UNAVAILABLE
        assert usage.input_tokens == 0
        assert usage.output_tokens == 0
    
    def test_normalize_missing_usage_field(self):
        """Handle missing usage field."""
        provider_data = {
            "message": "Success"
        }
        
        usage = TokenUsageNormalizer.normalize_from_provider("openai", provider_data)
        
        assert usage.status == ProviderTokenUsageStatus.UNAVAILABLE
    
    def test_create_estimated_usage(self):
        """Create estimated token usage."""
        usage = TokenUsageNormalizer.create_estimated(100, 50)
        
        assert usage.input_tokens == 100
        assert usage.output_tokens == 50
        assert usage.total_tokens == 150
        assert usage.status == ProviderTokenUsageStatus.ESTIMATED


class TestProviderErrorMappingValidator:
    """Test mapping validation."""
    
    def test_validate_correct_mapping(self):
        """Validate correct provider error mapping."""
        provider_error = {
            "type": "timeout",
            "message": "Timeout"
        }
        
        envelope = ProviderErrorMapper.create_canonical_envelope(
            "openai",
            provider_error
        )
        
        validator = ProviderErrorMappingValidator()
        is_valid, error_msg = validator.validate_mapping(
            "openai",
            provider_error,
            envelope
        )
        
        assert is_valid is True
        assert error_msg is None
    
    def test_validate_detects_invalid_canonical_code(self):
        """Validator detects invalid canonical error code."""
        import pytest
        validator = ProviderErrorMappingValidator()
        
        # Creating envelope with invalid code (not starting with PEC_) should raise ValueError
        with pytest.raises(ValueError, match="error_code must start with 'PEC_'"):
            envelope = ProviderErrorEnvelope(
                error_code="INVALID_001",
                error_category=None,
                message="Test",
                provider_name="openai",
                provider_error_code="timeout",
                provider_error_message="Timeout",
                timestamp="2026-07-13T00:00:00Z",
                is_retryable=True
            )
        
        # Will fail during validation (can't create with invalid code)
    
    def test_validate_detects_provider_mismatch(self):
        """Validator detects provider name mismatch."""
        provider_error = {
            "type": "timeout",
            "message": "Timeout"
        }
        
        envelope = ProviderErrorMapper.create_canonical_envelope(
            "openai",
            provider_error
        )
        
        # Manually change provider name
        envelope.provider_name = "ollama"
        
        validator = ProviderErrorMappingValidator()
        is_valid, error_msg = validator.validate_mapping(
            "openai",
            provider_error,
            envelope
        )
        
        assert is_valid is False
        assert "mismatch" in error_msg.lower()


class TestProviderErrorEnvelopeCreation:
    """Test canonical envelope creation from provider errors."""
    
    def test_create_transient_envelope_from_provider(self):
        """Create transient envelope from provider error."""
        provider_error = {
            "type": "timeout",
            "message": "Request timeout",
            "request_id": "req_123"
        }
        
        envelope = ProviderErrorMapper.create_canonical_envelope(
            "openai",
            provider_error
        )
        
        assert envelope.is_retryable is True
        assert envelope.error_category.value == "transient"
        assert envelope.request_id == "req_123"
    
    def test_create_permanent_envelope_from_provider(self):
        """Create permanent envelope from provider error."""
        provider_error = {
            "type": "AuthenticationError",
            "message": "Invalid API key"
        }
        
        envelope = ProviderErrorMapper.create_canonical_envelope(
            "openai",
            provider_error
        )
        
        assert envelope.is_retryable is False
        assert envelope.error_category.value == "permanent"
    
    def test_create_safety_envelope_from_provider(self):
        """Create safety envelope from provider error."""
        provider_error = {
            "type": "ContentPolicyViolationError",
            "message": "Content policy violated"
        }
        
        envelope = ProviderErrorMapper.create_canonical_envelope(
            "openai",
            provider_error
        )
        
        assert envelope.is_retryable is False
        assert envelope.error_category.value == "safety_violation"
