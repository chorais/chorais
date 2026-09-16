"""
Tests for Provider Error Envelope (PEC 1.0)

Tests canonical error envelope schema, validation, and serialization.
"""

import pytest
from datetime import datetime
from cognition.provider.error_envelope import (
    ProviderErrorStatus, ProviderErrorEnvelope, ProviderErrorMetadata,
    TokenUsageNormalized, ProviderTokenUsageStatus, ProviderErrorEnvelopeBuilder,
    create_transient_error, create_permanent_error, create_safety_error
)


class TestProviderErrorEnvelopeSchema:
    """Test PEC 1.0 envelope schema validation."""
    
    def test_valid_transient_envelope(self):
        """Create valid transient error envelope."""
        envelope = create_transient_error(
            provider_name="openai",
            provider_error_code="RateLimitError",
            provider_error_message="Rate limit exceeded"
        )
        
        assert envelope.error_code == "PEC_TRANSIENT_001"
        assert envelope.error_category == ProviderErrorStatus.TRANSIENT
        assert envelope.provider_name == "openai"
        assert envelope.is_retryable is True
    
    def test_valid_permanent_envelope(self):
        """Create valid permanent error envelope."""
        envelope = create_permanent_error(
            provider_name="openai",
            provider_error_code="AuthenticationError",
            provider_error_message="Invalid API key"
        )
        
        assert envelope.error_code == "PEC_PERMANENT_001"
        assert envelope.error_category == ProviderErrorStatus.PERMANENT
        assert envelope.is_retryable is False
    
    def test_valid_safety_envelope(self):
        """Create valid safety error envelope."""
        envelope = create_safety_error(
            provider_name="openai",
            provider_error_code="ContentPolicyViolation",
            provider_error_message="Content violates policy"
        )
        
        assert envelope.error_code == "PEC_SAFETY_001"
        assert envelope.error_category == ProviderErrorStatus.SAFETY_VIOLATION
        assert envelope.is_retryable is False
    
    def test_invalid_error_code_prefix(self):
        """Reject error code without PEC_ prefix."""
        with pytest.raises(ValueError, match="must start with 'PEC_'"):
            ProviderErrorEnvelope(
                error_code="INVALID_001",
                error_category=ProviderErrorStatus.TRANSIENT,
                message="Test",
                provider_name="test",
                provider_error_code="test",
                provider_error_message="test",
                timestamp="2026-07-13T00:00:00Z",
                is_retryable=True
            )
    
    def test_category_mismatch_detection(self):
        """Detect error category vs code mismatch."""
        with pytest.raises(ValueError, match="does not match"):
            ProviderErrorEnvelope(
                error_code="PEC_TRANSIENT_001",
                error_category=ProviderErrorStatus.PERMANENT,
                message="Test",
                provider_name="test",
                provider_error_code="test",
                provider_error_message="test",
                timestamp="2026-07-13T00:00:00Z",
                is_retryable=True
            )
    
    def test_permanent_error_cannot_be_retryable(self):
        """Permanent errors cannot be retryable."""
        with pytest.raises(ValueError, match="cannot be retryable"):
            ProviderErrorEnvelope(
                error_code="PEC_PERMANENT_001",
                error_category=ProviderErrorStatus.PERMANENT,
                message="Test",
                provider_name="test",
                provider_error_code="test",
                provider_error_message="test",
                timestamp="2026-07-13T00:00:00Z",
                is_retryable=True
            )
    
    def test_retry_count_consistency(self):
        """Non-retryable errors cannot have retry_count > 0."""
        with pytest.raises(ValueError, match="cannot have retry_count"):
            ProviderErrorEnvelope(
                error_code="PEC_PERMANENT_001",
                error_category=ProviderErrorStatus.PERMANENT,
                message="Test",
                provider_name="test",
                provider_error_code="test",
                provider_error_message="test",
                timestamp="2026-07-13T00:00:00Z",
                is_retryable=False,
                retry_count=1
            )


class TestProviderErrorStatus:
    """Test error status enum."""
    
    def test_transient_status_value(self):
        """Transient status has correct value."""
        assert ProviderErrorStatus.TRANSIENT.value == "transient"
    
    def test_permanent_status_value(self):
        """Permanent status has correct value."""
        assert ProviderErrorStatus.PERMANENT.value == "permanent"
    
    def test_safety_status_value(self):
        """Safety status has correct value."""
        assert ProviderErrorStatus.SAFETY_VIOLATION.value == "safety_violation"


class TestTokenUsageNormalized:
    """Test token usage normalization."""
    
    def test_available_token_usage(self):
        """Create token usage with available status."""
        usage = TokenUsageNormalized(
            input_tokens=100,
            output_tokens=50,
            total_tokens=150,
            status=ProviderTokenUsageStatus.AVAILABLE
        )
        
        assert usage.input_tokens == 100
        assert usage.output_tokens == 50
        assert usage.total_tokens == 150
        assert usage.status == ProviderTokenUsageStatus.AVAILABLE
    
    def test_estimated_token_usage(self):
        """Create token usage with estimated status."""
        usage = TokenUsageNormalized(
            input_tokens=100,
            output_tokens=50,
            total_tokens=150,
            status=ProviderTokenUsageStatus.ESTIMATED
        )
        
        assert usage.status == ProviderTokenUsageStatus.ESTIMATED
    
    def test_unavailable_token_usage(self):
        """Create token usage with unavailable status."""
        usage = TokenUsageNormalized()
        
        assert usage.input_tokens == 0
        assert usage.output_tokens == 0
        assert usage.total_tokens == 0
        assert usage.status == ProviderTokenUsageStatus.UNAVAILABLE
    
    def test_token_usage_to_dict(self):
        """Serialize token usage to dict."""
        usage = TokenUsageNormalized(
            input_tokens=100,
            output_tokens=50,
            total_tokens=150,
            status=ProviderTokenUsageStatus.AVAILABLE
        )
        
        result = usage.to_dict()
        assert result["input_tokens"] == 100
        assert result["output_tokens"] == 50
        assert result["total_tokens"] == 150
        assert result["status"] == "available"


class TestProviderErrorMetadata:
    """Test provider error metadata."""
    
    def test_metadata_to_dict(self):
        """Serialize metadata to dict."""
        metadata = ProviderErrorMetadata(
            provider_name="openai",
            provider_version="1.0",
            provider_error_code="RateLimitError",
            provider_error_message="Rate limited",
            timestamp="2026-07-13T00:00:00Z",
            request_id="req-123"
        )
        
        result = metadata.to_dict()
        assert result["provider_name"] == "openai"
        assert result["provider_version"] == "1.0"
        assert result["request_id"] == "req-123"


class TestProviderErrorEnvelopeBuilder:
    """Test builder pattern for envelopes."""
    
    def test_builder_creates_transient_error(self):
        """Build transient error with builder."""
        envelope = ProviderErrorEnvelopeBuilder() \
            .with_error_code("PEC_TRANSIENT_002") \
            .with_category(ProviderErrorStatus.TRANSIENT) \
            .with_message("Rate limited") \
            .with_provider("openai", "1.0") \
            .with_provider_error("RateLimitError", "Rate limit exceeded") \
            .with_retry_info(True, 0, 0) \
            .build()
        
        assert envelope.error_code == "PEC_TRANSIENT_002"
        assert envelope.provider_name == "openai"
        assert envelope.is_retryable is True
    
    def test_builder_with_trace_hash(self):
        """Builder accepts trace hash."""
        envelope = ProviderErrorEnvelopeBuilder() \
            .with_error_code("PEC_TRANSIENT_001") \
            .with_category(ProviderErrorStatus.TRANSIENT) \
            .with_message("Timeout") \
            .with_provider("openai") \
            .with_provider_error("timeout", "Request timeout") \
            .with_retry_info(True, 0, 0) \
            .with_trace_hash("abc123def456") \
            .build()
        
        assert envelope.trace_hash == "abc123def456"
    
    def test_builder_with_token_usage(self):
        """Builder accepts token usage."""
        usage = TokenUsageNormalized(
            input_tokens=100,
            output_tokens=50,
            total_tokens=150,
            status=ProviderTokenUsageStatus.AVAILABLE
        )
        
        envelope = ProviderErrorEnvelopeBuilder() \
            .with_error_code("PEC_TRANSIENT_001") \
            .with_category(ProviderErrorStatus.TRANSIENT) \
            .with_message("Timeout") \
            .with_provider("openai") \
            .with_provider_error("timeout", "Request timeout") \
            .with_retry_info(True, 0, 0) \
            .with_token_usage(usage) \
            .build()
        
        assert envelope.token_usage.input_tokens == 100


class TestProviderErrorEnvelopeSerialization:
    """Test envelope serialization."""
    
    def test_envelope_to_dict(self):
        """Serialize envelope to dict."""
        envelope = create_transient_error(
            provider_name="openai",
            provider_error_code="RateLimitError",
            provider_error_message="Rate limited"
        )
        
        result = envelope.to_dict()
        assert result["error_code"] == "PEC_TRANSIENT_001"
        assert result["error_category"] == "transient"
        assert result["provider_name"] == "openai"
        assert result["is_retryable"] is True
    
    def test_envelope_to_json(self):
        """Serialize envelope to JSON."""
        envelope = create_transient_error(
            provider_name="openai",
            provider_error_code="RateLimitError",
            provider_error_message="Rate limited"
        )
        
        json_str = envelope.to_json()
        assert "PEC_TRANSIENT_001" in json_str
        assert "openai" in json_str
        assert "transient" in json_str
    
    def test_json_is_canonical(self):
        """JSON serialization is canonical (sorted keys)."""
        envelope = create_transient_error(
            provider_name="openai",
            provider_error_code="RateLimitError",
            provider_error_message="Rate limited"
        )
        
        # Serialize twice and verify identical
        json1 = envelope.to_json()
        json2 = envelope.to_json()
        
        assert json1 == json2


class TestProviderErrorDerivedFields:
    """Test derived field calculations."""
    
    def test_transient_error_is_retryable(self):
        """Transient errors are retryable."""
        envelope = create_transient_error(
            provider_name="openai",
            provider_error_code="timeout",
            provider_error_message="Request timeout"
        )
        
        assert envelope.is_retryable is True
    
    def test_permanent_error_not_retryable(self):
        """Permanent errors are not retryable."""
        envelope = create_permanent_error(
            provider_name="openai",
            provider_error_code="auth_failed",
            provider_error_message="Authentication failed"
        )
        
        assert envelope.is_retryable is False
    
    def test_safety_error_not_retryable(self):
        """Safety errors are not retryable."""
        envelope = create_safety_error(
            provider_name="openai",
            provider_error_code="content_policy",
            provider_error_message="Content policy violation"
        )
        
        assert envelope.is_retryable is False


class TestProviderErrorFactoryFunctions:
    """Test factory function helpers."""
    
    def test_create_transient_error_factory(self):
        """Factory creates transient errors correctly."""
        envelope = create_transient_error(
            provider_name="openai",
            provider_error_code="timeout",
            provider_error_message="Request timeout",
            error_code="PEC_TRANSIENT_001",
            message="Timeout occurred"
        )
        
        assert envelope.error_code == "PEC_TRANSIENT_001"
        assert envelope.error_category == ProviderErrorStatus.TRANSIENT
        assert envelope.message == "Timeout occurred"
    
    def test_create_permanent_error_factory(self):
        """Factory creates permanent errors correctly."""
        envelope = create_permanent_error(
            provider_name="openai",
            provider_error_code="auth_failed",
            provider_error_message="Invalid API key",
            error_code="PEC_PERMANENT_001",
            message="Authentication failed"
        )
        
        assert envelope.error_code == "PEC_PERMANENT_001"
        assert envelope.error_category == ProviderErrorStatus.PERMANENT
        assert envelope.is_retryable is False
    
    def test_create_safety_error_factory(self):
        """Factory creates safety errors correctly."""
        envelope = create_safety_error(
            provider_name="openai",
            provider_error_code="content_policy",
            provider_error_message="Content violates policy",
            error_code="PEC_SAFETY_001",
            message="Safety violation detected"
        )
        
        assert envelope.error_code == "PEC_SAFETY_001"
        assert envelope.error_category == ProviderErrorStatus.SAFETY_VIOLATION
