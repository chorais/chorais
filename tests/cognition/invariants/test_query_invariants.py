"""Test suite for query_invariants.py - SIT 1.0 query checks."""

import pytest
import hashlib
from cognition.invariants.query_invariants import QueryInvariantChecker, QueryInvariant
from cognition.invariants.invariant_base import InvariantType, InvariantSeverity


class TestQueryInvariantChecker:
    """Test query invariant checker."""
    
    def test_check_normalized_query_stability_same(self):
        query = "SELECT * FROM table"
        valid, error = QueryInvariantChecker.check_normalized_query_stability(query, query)
        assert valid is True
        assert error is None
    
    def test_check_normalized_query_stability_different(self):
        valid, error = QueryInvariantChecker.check_normalized_query_stability(
            "SELECT * FROM table", "SELECT * FROM table2"
        )
        assert valid is False
        assert error == "SIT_QUERY_001"
    
    def test_check_query_hash_correctness_valid(self):
        query = "SELECT * FROM table"
        expected_hash = hashlib.sha256(query.encode('utf-8')).hexdigest()
        
        valid, error = QueryInvariantChecker.check_query_hash_correctness(query, expected_hash)
        assert valid is True
        assert error is None
    
    def test_check_query_hash_correctness_invalid(self):
        query = "SELECT * FROM table"
        wrong_hash = "0" * 64
        
        valid, error = QueryInvariantChecker.check_query_hash_correctness(query, wrong_hash)
        assert valid is False
        assert error == "SIT_QUERY_002"
    
    def test_check_provider_limits_openai_valid(self):
        query = "x" * 3000  # Under 4000
        valid, error = QueryInvariantChecker.check_provider_limits("openai", len(query), len(query.encode('utf-8')))
        assert valid is True
        assert error is None
    
    def test_check_provider_limits_openai_exceeded(self):
        query = "x" * 5000  # Over 4000
        valid, error = QueryInvariantChecker.check_provider_limits("openai", len(query), len(query.encode('utf-8')))
        assert valid is False
        assert error == "SIT_QUERY_003"


class TestQueryInvariant:
    """Test query invariant class."""
    
    def test_query_invariant_check_passed(self):
        query = "SELECT * FROM table"
        hash_val = hashlib.sha256(query.encode('utf-8')).hexdigest()
        
        invariant = QueryInvariant()
        result = invariant.check(normalized_query=query, provided_hash=hash_val)
        
        assert result.passed is True
        assert result.invariant_type == InvariantType.QUERY
    
    def test_query_invariant_check_failed(self):
        invariant = QueryInvariant()
        result = invariant.check(
            normalized_query="SELECT * FROM table",
            provided_hash="0" * 64
        )
        
        assert result.passed is False
        assert result.error_code == "SIT_QUERY_002"


@pytest.mark.slow
class TestQueryInvariantIntegration:
    """Integration tests for query invariants."""
    
    def test_query_normalization_cycle(self):
        original = "SELECT * FROM users WHERE id = 1"
        normalized = original.strip().lower()
        
        # Check stability
        valid, error = QueryInvariantChecker.check_normalized_query_stability(
            normalized, normalized
        )
        assert valid is True
        
        # Check hash
        hash_val = hashlib.sha256(normalized.encode('utf-8')).hexdigest()
        valid, error = QueryInvariantChecker.check_query_hash_correctness(normalized, hash_val)
        assert valid is True
    
    def test_provider_limit_enforcement(self):
        providers = ["openai", "claude", "ollama"]
        query = "x" * 3000  # Should pass all
        
        for provider in providers:
            valid, error = QueryInvariantChecker.check_provider_limits(
                provider, len(query), len(query.encode('utf-8'))
            )
            assert valid is True
