"""
Test suite for query_parameters.py - QNC 1.0 parameter normalization.
"""

import pytest

from cognition.query.query_parameters import (
    ParameterNormalizationErrorCode, NormalizedQueryParameters,
    QueryParameterNormalizer, QueryParameterValidator
)


class TestParameterNormalizationErrorCode:
    """Test parameter error codes."""
    
    def test_error_codes(self):
        assert ParameterNormalizationErrorCode.INVALID_MAX_TOKENS.value == "QNC_PARAM_001"
        assert ParameterNormalizationErrorCode.INVALID_TIMEOUT.value == "QNC_PARAM_002"
        assert ParameterNormalizationErrorCode.INVALID_TEMPERATURE.value == "QNC_PARAM_003"


class TestNormalizedQueryParameters:
    """Test normalized query parameters dataclass."""
    
    def test_create_normalized_parameters(self):
        params = NormalizedQueryParameters(
            max_tokens=1024,
            timeout_ms=30000,
            temperature=0.7,
            provider="openai"
        )
        assert params.max_tokens == 1024
        assert params.timeout_ms == 30000
        assert params.temperature == 0.7
        assert params.provider == "openai"
    
    def test_default_values(self):
        params = NormalizedQueryParameters()
        assert params.max_tokens == 2048
        assert params.timeout_ms == 30000
        assert params.temperature == 0.0
        assert params.provider == "default"
    
    def test_to_dict(self):
        params = NormalizedQueryParameters(max_tokens=1024, provider="claude")
        d = params.to_dict()
        assert d["max_tokens"] == 1024
        assert d["provider"] == "claude"
    
    def test_to_json_dict(self):
        params = NormalizedQueryParameters(temperature=0.5)
        d = params.to_json_dict()
        assert d["temperature"] == 0.5


class TestMaxTokensNormalization:
    """Test max_tokens parameter normalization."""
    
    def test_normalize_max_tokens_none(self):
        success, value, error = QueryParameterNormalizer.normalize_max_tokens(None)
        assert success is True
        assert value == 2048  # Default
        assert error is None
    
    def test_normalize_max_tokens_valid(self):
        success, value, error = QueryParameterNormalizer.normalize_max_tokens(1024)
        assert success is True
        assert value == 1024
        assert error is None
    
    def test_normalize_max_tokens_invalid_type(self):
        success, value, error = QueryParameterNormalizer.normalize_max_tokens("1024")
        assert success is False
        assert value is None
        assert error == "QNC_PARAM_001"
    
    def test_normalize_max_tokens_zero(self):
        success, value, error = QueryParameterNormalizer.normalize_max_tokens(0)
        assert success is False
        assert error == "QNC_PARAM_001"
    
    def test_normalize_max_tokens_negative(self):
        success, value, error = QueryParameterNormalizer.normalize_max_tokens(-100)
        assert success is False
        assert error == "QNC_PARAM_001"
    
    def test_normalize_max_tokens_exceeds_openai(self):
        success, value, error = QueryParameterNormalizer.normalize_max_tokens(5000, "openai")
        assert success is False
        assert error == "QNC_PARAM_001"
    
    def test_normalize_max_tokens_exceeds_claude(self):
        success, value, error = QueryParameterNormalizer.normalize_max_tokens(100001, "claude")
        assert success is False
        assert error == "QNC_PARAM_001"
    
    def test_normalize_max_tokens_provider_case_insensitive(self):
        success, value, error = QueryParameterNormalizer.normalize_max_tokens(1024, "OpenAI")
        assert success is True


class TestTimeoutNormalization:
    """Test timeout parameter normalization."""
    
    def test_normalize_timeout_none(self):
        success, value, error = QueryParameterNormalizer.normalize_timeout(None)
        assert success is True
        assert value == 30000  # Default
        assert error is None
    
    def test_normalize_timeout_valid(self):
        success, value, error = QueryParameterNormalizer.normalize_timeout(60000)
        assert success is True
        assert value == 60000
        assert error is None
    
    def test_normalize_timeout_invalid_type(self):
        success, value, error = QueryParameterNormalizer.normalize_timeout("30000")
        assert success is False
        assert error == "QNC_PARAM_002"
    
    def test_normalize_timeout_below_minimum(self):
        success, value, error = QueryParameterNormalizer.normalize_timeout(500)
        assert success is False
        assert error == "QNC_PARAM_002"
    
    def test_normalize_timeout_minimum_valid(self):
        success, value, error = QueryParameterNormalizer.normalize_timeout(1000)
        assert success is True
        assert value == 1000
    
    def test_normalize_timeout_exceeds_maximum(self):
        success, value, error = QueryParameterNormalizer.normalize_timeout(400000)
        assert success is False
        assert error == "QNC_PARAM_002"


class TestTemperatureNormalization:
    """Test temperature parameter normalization."""
    
    def test_normalize_temperature_none(self):
        success, value, error = QueryParameterNormalizer.normalize_temperature(None)
        assert success is True
        assert value == 0.0  # Default
        assert error is None
    
    def test_normalize_temperature_valid(self):
        success, value, error = QueryParameterNormalizer.normalize_temperature(0.7)
        assert success is True
        assert value == 0.7
        assert error is None
    
    def test_normalize_temperature_from_int(self):
        success, value, error = QueryParameterNormalizer.normalize_temperature(1)
        assert success is True
        assert value == 1.0
        assert isinstance(value, float)
    
    def test_normalize_temperature_invalid_type(self):
        success, value, error = QueryParameterNormalizer.normalize_temperature("0.7")
        assert success is False
        assert error == "QNC_PARAM_003"
    
    def test_normalize_temperature_below_minimum(self):
        success, value, error = QueryParameterNormalizer.normalize_temperature(-0.1)
        assert success is False
        assert error == "QNC_PARAM_003"
    
    def test_normalize_temperature_exceeds_maximum(self):
        success, value, error = QueryParameterNormalizer.normalize_temperature(2.5)
        assert success is False
        assert error == "QNC_PARAM_003"
    
    def test_normalize_temperature_boundary_values(self):
        success, value, error = QueryParameterNormalizer.normalize_temperature(0.0)
        assert success is True
        
        success, value, error = QueryParameterNormalizer.normalize_temperature(2.0)
        assert success is True


class TestParametersNormalizationComplete:
    """Test complete parameter normalization."""
    
    def test_normalize_parameters_all_defaults(self):
        success, params, error = QueryParameterNormalizer.normalize_parameters()
        assert success is True
        assert params.max_tokens == 2048
        assert params.timeout_ms == 30000
        assert params.temperature == 0.0
    
    def test_normalize_parameters_custom_values(self):
        success, params, error = QueryParameterNormalizer.normalize_parameters(
            max_tokens=1024,
            timeout_ms=60000,
            temperature=0.7,
            provider="openai"
        )
        assert success is True
        assert params.max_tokens == 1024
        assert params.timeout_ms == 60000
        assert params.temperature == 0.7
    
    def test_normalize_parameters_invalid_max_tokens(self):
        success, params, error = QueryParameterNormalizer.normalize_parameters(
            max_tokens=-1
        )
        assert success is False
        assert error == "QNC_PARAM_001"
    
    def test_normalize_parameters_invalid_timeout(self):
        success, params, error = QueryParameterNormalizer.normalize_parameters(
            timeout_ms=500
        )
        assert success is False
        assert error == "QNC_PARAM_002"
    
    def test_normalize_parameters_invalid_temperature(self):
        success, params, error = QueryParameterNormalizer.normalize_parameters(
            temperature=3.0
        )
        assert success is False
        assert error == "QNC_PARAM_003"


class TestQueryParameterValidator:
    """Test parameter validation."""
    
    def test_validate_normalized_parameters_valid(self):
        params = NormalizedQueryParameters(
            max_tokens=1024,
            timeout_ms=30000,
            temperature=0.5
        )
        assert QueryParameterValidator.validate_normalized_parameters(params) is True
    
    def test_validate_normalized_parameters_zero_tokens(self):
        params = NormalizedQueryParameters(max_tokens=0)
        assert QueryParameterValidator.validate_normalized_parameters(params) is False
    
    def test_validate_normalized_parameters_negative_timeout(self):
        params = NormalizedQueryParameters(timeout_ms=-1)
        assert QueryParameterValidator.validate_normalized_parameters(params) is False
    
    def test_validate_normalized_parameters_invalid_type(self):
        assert QueryParameterValidator.validate_normalized_parameters("not a param") is False
    
    def test_validate_max_tokens_constraint(self):
        assert QueryParameterValidator.validate_max_tokens_constraint(1024, "openai") is True
        assert QueryParameterValidator.validate_max_tokens_constraint(5000, "openai") is False
        assert QueryParameterValidator.validate_max_tokens_constraint(0, "openai") is False
    
    def test_validate_timeout_constraint(self):
        assert QueryParameterValidator.validate_timeout_constraint(30000) is True
        assert QueryParameterValidator.validate_timeout_constraint(500) is False
        assert QueryParameterValidator.validate_timeout_constraint(500000) is False
    
    def test_validate_temperature_constraint(self):
        assert QueryParameterValidator.validate_temperature_constraint(0.5) is True
        assert QueryParameterValidator.validate_temperature_constraint(-0.1) is False
        assert QueryParameterValidator.validate_temperature_constraint(2.5) is False


@pytest.mark.slow
class TestParameterNormalizationIntegration:
    """Integration tests for parameter normalization."""
    
    def test_normalize_multiple_providers(self):
        providers = ["openai", "claude", "ollama", "default"]
        
        for provider in providers:
            success, params, error = QueryParameterNormalizer.normalize_parameters(
                max_tokens=2048,
                timeout_ms=30000,
                temperature=0.7,
                provider=provider
            )
            assert success is True
            assert params.provider == provider
    
    def test_normalize_extreme_but_valid_values(self):
        success, params, error = QueryParameterNormalizer.normalize_parameters(
            max_tokens=90000,  # Claude max is 100000
            timeout_ms=300000,  # Max
            temperature=1.0,  # Claude max is 1.0 (not 2.0 like OpenAI)
            provider="claude"
        )
        assert success is True
