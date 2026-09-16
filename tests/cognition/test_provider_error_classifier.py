"""
Tests for Provider Error Classifier

Tests error classification, categorization, and retry determination.
"""

import pytest
from cognition.provider.error_classifier import (
    ErrorClassification, ProviderErrorClassifier, ProviderErrorCodeRegistry,
    ProviderErrorValidator
)
from cognition.provider.error_envelope import (
    create_transient_error, create_permanent_error, create_safety_error,
    ProviderErrorStatus
)


class TestErrorClassification:
    """Test error classification enum."""
    
    def test_transient_classification(self):
        """Transient classification has correct value."""
        assert ErrorClassification.TRANSIENT.value == "transient"
    
    def test_permanent_classification(self):
        """Permanent classification has correct value."""
        assert ErrorClassification.PERMANENT.value == "permanent"
    
    def test_safety_classification(self):
        """Safety classification has correct value."""
        assert ErrorClassification.SAFETY_VIOLATION.value == "safety_violation"
    
    def test_unknown_classification(self):
        """Unknown classification has correct value."""
        assert ErrorClassification.UNKNOWN.value == "unknown"


class TestProviderErrorCodeRegistry:
    """Test error code registry."""
    
    def test_registry_has_transient_codes(self):
        """Registry contains transient error codes."""
        codes = ProviderErrorCodeRegistry.list_all_transient_errors()
        assert len(codes) == 5
        assert "PEC_TRANSIENT_001" in codes
        assert "PEC_TRANSIENT_002" in codes
    
    def test_registry_has_permanent_codes(self):
        """Registry contains permanent error codes."""
        codes = ProviderErrorCodeRegistry.list_all_permanent_errors()
        assert len(codes) == 6
        assert "PEC_PERMANENT_001" in codes
    
    def test_registry_has_safety_codes(self):
        """Registry contains safety error codes."""
        codes = ProviderErrorCodeRegistry.list_all_safety_errors()
        assert len(codes) == 3
        assert "PEC_SAFETY_001" in codes
    
    def test_is_valid_error_code(self):
        """Validate error code membership."""
        assert ProviderErrorCodeRegistry.is_valid_error_code("PEC_TRANSIENT_001")
        assert ProviderErrorCodeRegistry.is_valid_error_code("PEC_PERMANENT_001")
        assert ProviderErrorCodeRegistry.is_valid_error_code("PEC_SAFETY_001")
        assert not ProviderErrorCodeRegistry.is_valid_error_code("INVALID_001")
    
    def test_get_error_info(self):
        """Get error code information."""
        info = ProviderErrorCodeRegistry.get_error_info("PEC_TRANSIENT_001")
        assert info is not None
        assert info.code == "PEC_TRANSIENT_001"
        assert info.category == ErrorClassification.TRANSIENT
        assert info.is_retryable is True
    
    def test_get_error_description(self):
        """Get error description."""
        info = ProviderErrorCodeRegistry.get_error_info("PEC_TRANSIENT_001")
        assert "timeout" in info.description.lower()


class TestProviderErrorClassifier:
    """Test error classifier."""
    
    def test_classify_transient_error(self):
        """Classify transient error code."""
        classifier = ProviderErrorClassifier()
        classification = classifier.classify_error("PEC_TRANSIENT_001")
        assert classification == ErrorClassification.TRANSIENT
    
    def test_classify_permanent_error(self):
        """Classify permanent error code."""
        classifier = ProviderErrorClassifier()
        classification = classifier.classify_error("PEC_PERMANENT_001")
        assert classification == ErrorClassification.PERMANENT
    
    def test_classify_safety_error(self):
        """Classify safety error code."""
        classifier = ProviderErrorClassifier()
        classification = classifier.classify_error("PEC_SAFETY_001")
        assert classification == ErrorClassification.SAFETY_VIOLATION
    
    def test_classify_unknown_error(self):
        """Classify unknown error code."""
        classifier = ProviderErrorClassifier()
        classification = classifier.classify_error("PEC_UNKNOWN_999")
        assert classification == ErrorClassification.UNKNOWN
    
    def test_is_retryable_transient(self):
        """Transient errors are retryable."""
        classifier = ProviderErrorClassifier()
        envelope = create_transient_error(
            provider_name="openai",
            provider_error_code="timeout",
            provider_error_message="Timeout"
        )
        
        assert classifier.is_retryable(envelope) is True
    
    def test_is_retryable_permanent(self):
        """Permanent errors are not retryable."""
        classifier = ProviderErrorClassifier()
        envelope = create_permanent_error(
            provider_name="openai",
            provider_error_code="auth_failed",
            provider_error_message="Auth failed"
        )
        
        assert classifier.is_retryable(envelope) is False
    
    def test_is_permanent_failure(self):
        """Check permanent failure detection."""
        classifier = ProviderErrorClassifier()
        envelope = create_permanent_error(
            provider_name="openai",
            provider_error_code="auth_failed",
            provider_error_message="Auth failed"
        )
        
        assert classifier.is_permanent_failure(envelope) is True
    
    def test_is_safety_violation(self):
        """Check safety violation detection."""
        classifier = ProviderErrorClassifier()
        envelope = create_safety_error(
            provider_name="openai",
            provider_error_code="content_policy",
            provider_error_message="Content policy"
        )
        
        assert classifier.is_safety_violation(envelope) is True
    
    def test_get_http_status(self):
        """Map error to HTTP status."""
        classifier = ProviderErrorClassifier()
        
        # Timeout -> 504
        envelope1 = create_transient_error(
            provider_name="openai",
            provider_error_code="timeout",
            provider_error_message="Timeout",
            error_code="PEC_TRANSIENT_001"
        )
        assert classifier.get_http_status(envelope1) == 504
        
        # Auth -> 401
        envelope2 = create_permanent_error(
            provider_name="openai",
            provider_error_code="auth_failed",
            provider_error_message="Auth failed",
            error_code="PEC_PERMANENT_001"
        )
        assert classifier.get_http_status(envelope2) == 401
        
        # Rate limit -> 429
        envelope3 = create_transient_error(
            provider_name="openai",
            provider_error_code="rate_limit",
            provider_error_message="Rate limited",
            error_code="PEC_TRANSIENT_002"
        )
        assert classifier.get_http_status(envelope3) == 429


class TestProviderErrorValidator:
    """Test error envelope validator."""
    
    def test_validate_valid_envelope(self):
        """Validate correct envelope."""
        validator = ProviderErrorValidator()
        envelope = create_transient_error(
            provider_name="openai",
            provider_error_code="timeout",
            provider_error_message="Timeout"
        )
        
        is_valid, error_msg = validator.validate_envelope(envelope)
        assert is_valid is True
        assert error_msg is None
    
    def test_validate_detects_unknown_code(self):
        """Validator rejects unknown error code."""
        from cognition.provider.error_envelope import ProviderErrorEnvelope
        
        validator = ProviderErrorValidator()
        
        # Creating an envelope with unknown category in error code should raise ValueError
        with pytest.raises(ValueError, match="Unknown category prefix"):
            envelope = ProviderErrorEnvelope(
                error_code="PEC_UNKNOWN_999",
                error_category=ProviderErrorStatus.TRANSIENT,
                message="Unknown",
                provider_name="test",
                provider_error_code="test",
                provider_error_message="test",
                timestamp="2026-07-13T00:00:00Z",
                is_retryable=True
            )
    
    def test_validate_requires_provider_name(self):
        """Validator requires provider name."""
        from cognition.provider.error_envelope import ProviderErrorEnvelope
        
        validator = ProviderErrorValidator()
        envelope = ProviderErrorEnvelope(
            error_code="PEC_TRANSIENT_001",
            error_category=ProviderErrorStatus.TRANSIENT,
            message="Timeout",
            provider_name="",  # Empty
            provider_error_code="timeout",
            provider_error_message="Timeout",
            timestamp="2026-07-13T00:00:00Z",
            is_retryable=True
        )
        
        is_valid, error_msg = validator.validate_envelope(envelope)
        assert is_valid is False
        assert "provider_name" in error_msg
    
    def test_validate_classification_consistency(self):
        """Validator checks classification consistency."""
        validator = ProviderErrorValidator()
        envelope = create_transient_error(
            provider_name="openai",
            provider_error_code="timeout",
            provider_error_message="Timeout"
        )
        
        is_valid, error_msg = validator.validate_classification_consistency(envelope)
        assert is_valid is True
        assert error_msg is None


class TestErrorCodeRegistryCompleteness:
    """Test registry completeness."""
    
    def test_all_error_codes_registered(self):
        """All error codes are registered."""
        all_codes = ProviderErrorCodeRegistry.list_all_error_codes()
        assert len(all_codes) == 14  # 5 + 6 + 3
    
    def test_no_duplicate_codes(self):
        """No duplicate error codes."""
        all_codes = ProviderErrorCodeRegistry.list_all_error_codes()
        assert len(all_codes) == len(set(all_codes))
    
    def test_all_codes_have_info(self):
        """All registered codes have info."""
        all_codes = ProviderErrorCodeRegistry.list_all_error_codes()
        for code in all_codes:
            info = ProviderErrorCodeRegistry.get_error_info(code)
            assert info is not None
            assert info.code == code


class TestErrorHTTPStatusMapping:
    """Test HTTP status code mapping."""
    
    def test_timeout_maps_to_504(self):
        """Timeout error maps to 504 Gateway Timeout."""
        classifier = ProviderErrorClassifier()
        info = ProviderErrorCodeRegistry.get_error_info("PEC_TRANSIENT_001")
        assert info.http_status == 504
    
    def test_rate_limit_maps_to_429(self):
        """Rate limit maps to 429 Too Many Requests."""
        info = ProviderErrorCodeRegistry.get_error_info("PEC_TRANSIENT_002")
        assert info.http_status == 429
    
    def test_unavailable_maps_to_503(self):
        """Service unavailable maps to 503."""
        info = ProviderErrorCodeRegistry.get_error_info("PEC_TRANSIENT_003")
        assert info.http_status == 503
    
    def test_auth_failure_maps_to_401(self):
        """Authentication failure maps to 401."""
        info = ProviderErrorCodeRegistry.get_error_info("PEC_PERMANENT_001")
        assert info.http_status == 401
    
    def test_permission_maps_to_403(self):
        """Permission denied maps to 403."""
        info = ProviderErrorCodeRegistry.get_error_info("PEC_PERMANENT_002")
        assert info.http_status == 403
    
    def test_invalid_request_maps_to_400(self):
        """Invalid request maps to 400."""
        info = ProviderErrorCodeRegistry.get_error_info("PEC_PERMANENT_003")
        assert info.http_status == 400


class TestProviderErrorCategoryBounds:
    """Test error category boundary detection."""
    
    def test_get_transient_codes(self):
        """Get all transient codes."""
        from cognition.provider.error_classifier import ProviderErrorCategoryBounds
        
        codes = ProviderErrorCategoryBounds.get_transient_codes()
        assert len(codes) == 5
        assert "PEC_TRANSIENT_001" in codes
    
    def test_get_permanent_codes(self):
        """Get all permanent codes."""
        from cognition.provider.error_classifier import ProviderErrorCategoryBounds
        
        codes = ProviderErrorCategoryBounds.get_permanent_codes()
        assert len(codes) == 6
        assert "PEC_PERMANENT_001" in codes
    
    def test_get_safety_codes(self):
        """Get all safety codes."""
        from cognition.provider.error_classifier import ProviderErrorCategoryBounds
        
        codes = ProviderErrorCategoryBounds.get_safety_codes()
        assert len(codes) == 3
        assert "PEC_SAFETY_001" in codes
