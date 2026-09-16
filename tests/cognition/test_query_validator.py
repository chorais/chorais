"""
Test suite for query_validator.py - QNC 1.0 query validation.
"""

import pytest

from cognition.query.query_validator import (
    ProviderType, ProviderLimitRegistry, QueryValidator,
    QueryLengthValidator, ComprehensiveQueryValidator
)


class TestProviderType:
    """Test provider types."""
    
    def test_provider_types_defined(self):
        assert ProviderType.OPENAI.value == "OPENAI"
        assert ProviderType.CLAUDE.value == "CLAUDE"
        assert ProviderType.OLLAMA.value == "OLLAMA"
        assert ProviderType.DEFAULT.value == "DEFAULT"


class TestProviderLimitRegistry:
    """Test provider limit registry."""
    
    def test_openai_constraints(self):
        constraints = ProviderLimitRegistry.get_constraints(ProviderType.OPENAI)
        assert constraints.max_chars == 4000
        assert constraints.max_bytes == 12000
    
    def test_claude_constraints(self):
        constraints = ProviderLimitRegistry.get_constraints(ProviderType.CLAUDE)
        assert constraints.max_chars == 5000
        assert constraints.max_bytes == 15000
    
    def test_ollama_constraints(self):
        constraints = ProviderLimitRegistry.get_constraints(ProviderType.OLLAMA)
        assert constraints.max_chars == 8000
        assert constraints.max_bytes == 24000
    
    def test_default_constraints(self):
        constraints = ProviderLimitRegistry.get_constraints(ProviderType.DEFAULT)
        assert constraints.max_chars == 10000
        assert constraints.max_bytes == 30000
    
    def test_get_constraint_string(self):
        constraint_str = ProviderLimitRegistry.get_constraint_string()
        assert "OPENAI" in constraint_str
        assert "CLAUDE" in constraint_str
        assert "OLLAMA" in constraint_str


class TestQueryValidator:
    """Test query validation."""
    
    def test_validate_query_within_openai_limit(self):
        query = "x" * 3000
        success, error = QueryValidator.validate_query_length(query, ProviderType.OPENAI)
        assert success is True
        assert error is None
    
    def test_validate_query_exceeds_openai_limit_char(self):
        query = "x" * 4001
        success, error = QueryValidator.validate_query_length(query, ProviderType.OPENAI)
        assert success is False
        assert error == "QNC_LENGTH_001"
    
    def test_validate_query_exceeds_openai_limit_bytes(self):
        # Create query that exceeds byte limit in OpenAI
        query = "€" * 6000  # Each € is 3 bytes, so 18000 bytes > 12000
        success, error = QueryValidator.validate_query_length(query, ProviderType.OPENAI)
        assert success is False
        assert error == "QNC_LENGTH_001"
    
    def test_validate_query_within_claude_limit(self):
        query = "x" * 5000
        success, error = QueryValidator.validate_query_length(query, ProviderType.CLAUDE)
        assert success is True
    
    def test_validate_query_exceeds_claude_limit(self):
        query = "x" * 5001
        success, error = QueryValidator.validate_query_length(query, ProviderType.CLAUDE)
        assert success is False
    
    def test_validate_query_non_empty(self):
        assert QueryValidator.validate_query_non_empty("Hello") is True
        assert QueryValidator.validate_query_non_empty("") is False
        assert QueryValidator.validate_query_non_empty("   ") is False
    
    def test_validate_query_type(self):
        assert QueryValidator.validate_query_type("query") is True
        assert QueryValidator.validate_query_type(123) is False
        assert QueryValidator.validate_query_type(None) is False
    
    def test_validate_query_format_valid(self):
        assert QueryValidator.validate_query_format("Hello World") is True
        assert QueryValidator.validate_query_format("Line 1\nLine 2") is True
    
    def test_validate_query_format_multiline_restriction(self):
        query = "Line 1\nLine 2"
        assert QueryValidator.validate_query_format(query, allow_multiline=True) is True
        assert QueryValidator.validate_query_format(query, allow_multiline=False) is False
    
    def test_validate_query_format_null_byte(self):
        query = "Hello\x00World"
        assert QueryValidator.validate_query_format(query) is False


class TestQueryLengthValidator:
    """Test query length validation and analysis."""
    
    def test_get_query_stats(self):
        query = "Hello\nWorld Test"
        stats = QueryLengthValidator.get_query_stats(query)
        assert stats["char_count"] == len(query)
        assert stats["byte_count"] == len(query.encode('utf-8'))
        assert stats["line_count"] == 2
        assert stats["word_count"] == 3
    
    def test_get_remaining_capacity_openai(self):
        query = "x" * 1000
        capacity = QueryLengthValidator.get_remaining_capacity(query, ProviderType.OPENAI)
        assert capacity["remaining_chars"] == 3000
        assert capacity["remaining_bytes"] == 11000
        assert capacity["max_chars"] == 4000
        assert capacity["max_bytes"] == 12000
    
    def test_is_near_limit_below_threshold(self):
        query = "x" * 3000
        assert QueryLengthValidator.is_near_limit(query, ProviderType.OPENAI, 0.9) is False
    
    def test_is_near_limit_above_threshold(self):
        query = "x" * 3700
        assert QueryLengthValidator.is_near_limit(query, ProviderType.OPENAI, 0.9) is True
    
    def test_is_near_limit_custom_threshold(self):
        query = "x" * 2000
        # 2000/4000 = 0.5, which is exactly at 0.5 threshold, should be considered near
        assert QueryLengthValidator.is_near_limit(query, ProviderType.OPENAI, 0.49) is True
        assert QueryLengthValidator.is_near_limit(query, ProviderType.OPENAI, 0.51) is False


class TestComprehensiveQueryValidator:
    """Test comprehensive validation."""
    
    def test_validate_valid_query(self):
        result = ComprehensiveQueryValidator.validate("Hello World", ProviderType.DEFAULT)
        assert result.valid is True
        assert result.error_code is None
    
    def test_validate_invalid_type(self):
        result = ComprehensiveQueryValidator.validate(123, ProviderType.DEFAULT)
        assert result.valid is False
        assert result.error_code == "QNC_VALIDATION_002"
    
    def test_validate_empty_query(self):
        result = ComprehensiveQueryValidator.validate("", ProviderType.DEFAULT)
        assert result.valid is False
        assert result.error_code == "QNC_VALIDATION_001"
    
    def test_validate_exceeds_length(self):
        query = "x" * 4001
        result = ComprehensiveQueryValidator.validate(query, ProviderType.OPENAI)
        assert result.valid is False
        assert result.error_code == "QNC_LENGTH_001"
    
    def test_validate_with_bool_operator(self):
        result_valid = ComprehensiveQueryValidator.validate("Hello", ProviderType.DEFAULT)
        assert bool(result_valid) is True
        
        result_invalid = ComprehensiveQueryValidator.validate("", ProviderType.DEFAULT)
        assert bool(result_invalid) is False
    
    def test_validate_to_dict(self):
        result = ComprehensiveQueryValidator.validate("Hello", ProviderType.DEFAULT)
        d = result.to_dict()
        assert "valid" in d
        assert d["valid"] is True


@pytest.mark.slow
class TestQueryValidatorIntegration:
    """Integration tests for query validation."""
    
    def test_validate_provider_specific_limits(self):
        providers = [ProviderType.OPENAI, ProviderType.CLAUDE, ProviderType.OLLAMA]
        query = "x" * 5000
        
        for provider in providers:
            constraints = ProviderLimitRegistry.get_constraints(provider)
            if len(query) <= constraints.max_chars:
                success, _ = QueryValidator.validate_query_length(query, provider)
                assert success is True
    
    def test_validate_multilingual_queries(self):
        queries = [
            "Hello World",
            "Café café",
            "你好世界",
            "مرحبا",
            "🎯🎪🎨"
        ]
        
        for query in queries:
            result = ComprehensiveQueryValidator.validate(query, ProviderType.DEFAULT)
            assert result.valid is True
