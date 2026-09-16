"""
Test suite for query_hash.py - QNC 1.0 query hashing and determinism.
"""

import pytest

from cognition.query.query_hash import (
    QueryHasher, QueryHashRecord, DeterminismVerifier,
    QueryHashValidator
)


class TestQueryHasher:
    """Test query hash computation."""
    
    def test_compute_query_hash_simple(self):
        query = "Hello, World!"
        hash_val = QueryHasher.compute_query_hash(query)
        
        assert isinstance(hash_val, str)
        assert len(hash_val) == 64  # SHA-256 hex
        assert all(c in '0123456789abcdef' for c in hash_val)
    
    def test_compute_query_hash_deterministic(self):
        query = "Hello, World!"
        hash1 = QueryHasher.compute_query_hash(query)
        hash2 = QueryHasher.compute_query_hash(query)
        
        assert hash1 == hash2
    
    def test_compute_query_hash_different_inputs(self):
        hash1 = QueryHasher.compute_query_hash("Hello")
        hash2 = QueryHasher.compute_query_hash("World")
        
        assert hash1 != hash2
    
    def test_compute_query_hash_bytes_direct(self):
        query_bytes = b"Hello, World!"
        hash_val = QueryHasher.compute_query_hash_bytes(query_bytes)
        
        assert isinstance(hash_val, str)
        assert len(hash_val) == 64
    
    def test_compute_query_hash_bytes_matches_string(self):
        query_str = "Hello, World!"
        hash_str = QueryHasher.compute_query_hash(query_str)
        hash_bytes = QueryHasher.compute_query_hash_bytes(query_str.encode('utf-8'))
        
        assert hash_str == hash_bytes
    
    def test_compute_query_hash_unicode(self):
        query = "Café ☕"
        hash_val = QueryHasher.compute_query_hash(query)
        
        assert isinstance(hash_val, str)
        assert len(hash_val) == 64
    
    def test_compute_query_hash_multiline(self):
        query = "Line 1\nLine 2\nLine 3"
        hash_val = QueryHasher.compute_query_hash(query)
        
        assert isinstance(hash_val, str)
        assert len(hash_val) == 64
    
    def test_create_hash_record(self):
        query = "Hello, World!"
        record = QueryHasher.create_hash_record(query)
        
        assert isinstance(record, QueryHashRecord)
        assert record.normalized_query == query
        assert len(record.query_hash) == 64
        assert record.normalized_query_bytes == query.encode('utf-8')
    
    def test_create_hash_record_with_query_id(self):
        query = "Hello"
        query_id = "custom_id"
        record = QueryHasher.create_hash_record(query, query_id)
        
        assert record.query_id == "custom_id"
    
    def test_hash_query_parameters(self):
        hash_val = QueryHasher.hash_query_parameters(
            max_tokens=2048,
            timeout_ms=30000,
            temperature=0.7,
            provider="openai"
        )
        
        assert isinstance(hash_val, str)
        assert len(hash_val) == 64
    
    def test_hash_query_parameters_deterministic(self):
        hash1 = QueryHasher.hash_query_parameters(2048, 30000, 0.7, "openai")
        hash2 = QueryHasher.hash_query_parameters(2048, 30000, 0.7, "openai")
        
        assert hash1 == hash2
    
    def test_hash_combined(self):
        combined_hash = QueryHasher.hash_combined(
            normalized_query="Hello",
            max_tokens=2048,
            timeout_ms=30000,
            temperature=0.7,
            provider="openai"
        )
        
        assert isinstance(combined_hash, str)
        assert len(combined_hash) == 64


class TestQueryHashRecord:
    """Test query hash record."""
    
    def test_create_hash_record(self):
        record = QueryHashRecord(
            query_hash="a" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        
        assert record.query_hash == "a" * 64
        assert record.normalized_query == "Hello"
    
    def test_hash_record_timestamp_auto(self):
        record = QueryHashRecord(
            query_hash="a" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        
        assert record.hash_timestamp
        assert "T" in record.hash_timestamp  # ISO-8601 format
    
    def test_hash_record_query_id_auto(self):
        record = QueryHashRecord(
            query_hash="abcdef1234567890" + "a" * 48,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        
        assert record.query_id == "abcdef1234567890"
    
    def test_hash_record_to_dict(self):
        record = QueryHashRecord(
            query_hash="a" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        
        d = record.to_dict()
        assert d["query_hash"] == "a" * 64
        assert d["normalized_query"] == "Hello"
        assert "normalized_query_bytes_length" in d
    
    def test_hash_record_is_deterministic_match(self):
        record1 = QueryHashRecord(
            query_hash="a" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        record2 = QueryHashRecord(
            query_hash="a" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        
        assert record1.is_deterministic_match(record2) is True
    
    def test_hash_record_deterministic_mismatch_hash(self):
        record1 = QueryHashRecord(
            query_hash="a" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        record2 = QueryHashRecord(
            query_hash="b" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        
        assert record1.is_deterministic_match(record2) is False
    
    def test_hash_record_deterministic_mismatch_bytes(self):
        record1 = QueryHashRecord(
            query_hash="a" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        record2 = QueryHashRecord(
            query_hash="a" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"World"
        )
        
        assert record1.is_deterministic_match(record2) is False


class TestDeterminismVerifier:
    """Test determinism verification."""
    
    def test_verify_replay_determinism_match(self):
        record1 = QueryHashRecord(
            query_hash="a" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        record2 = QueryHashRecord(
            query_hash="a" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        
        matches, diff = DeterminismVerifier.verify_replay_determinism(record1, record2)
        assert matches is True
        assert diff is None
    
    def test_verify_replay_determinism_hash_mismatch(self):
        record1 = QueryHashRecord(
            query_hash="a" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        record2 = QueryHashRecord(
            query_hash="b" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        
        matches, diff = DeterminismVerifier.verify_replay_determinism(record1, record2)
        assert matches is False
        assert diff == "query_hash_mismatch"
    
    def test_verify_replay_determinism_bytes_mismatch(self):
        record1 = QueryHashRecord(
            query_hash="a" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        record2 = QueryHashRecord(
            query_hash="a" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"World"
        )
        
        matches, diff = DeterminismVerifier.verify_replay_determinism(record1, record2)
        assert matches is False
        assert diff == "byte_content_mismatch"
    
    def test_verify_hash_consistency(self):
        query = "Hello"
        hash_val = QueryHasher.compute_query_hash(query)
        
        assert DeterminismVerifier.verify_hash_consistency(query, hash_val) is True
    
    def test_verify_hash_consistency_mismatch(self):
        query = "Hello"
        wrong_hash = "b" * 64
        
        assert DeterminismVerifier.verify_hash_consistency(query, wrong_hash) is False
    
    def test_verify_byte_identity(self):
        bytes1 = b"Hello"
        bytes2 = b"Hello"
        
        assert DeterminismVerifier.verify_byte_identity(bytes1, bytes2) is True
    
    def test_verify_byte_identity_different(self):
        bytes1 = b"Hello"
        bytes2 = b"World"
        
        assert DeterminismVerifier.verify_byte_identity(bytes1, bytes2) is False
    
    def test_get_hash_difference_report(self):
        record1 = QueryHashRecord(
            query_hash="a" * 64,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        record2 = QueryHashRecord(
            query_hash="b" * 64,
            normalized_query="World",
            normalized_query_bytes=b"World"
        )
        
        report = DeterminismVerifier.get_hash_difference_report(record1, record2)
        assert report["hash_match"] is False
        assert report["bytes_match"] is False
        assert report["text_match"] is False


class TestQueryHashValidator:
    """Test hash validation."""
    
    def test_validate_hash_format_valid(self):
        hash_val = "a" * 64
        assert QueryHashValidator.validate_hash_format(hash_val) is True
    
    def test_validate_hash_format_uppercase(self):
        hash_val = "A" * 64
        assert QueryHashValidator.validate_hash_format(hash_val) is True
    
    def test_validate_hash_format_mixed_case(self):
        hash_val = "aAbBcC" + "d" * 58
        assert QueryHashValidator.validate_hash_format(hash_val) is True
    
    def test_validate_hash_format_too_short(self):
        hash_val = "a" * 63
        assert QueryHashValidator.validate_hash_format(hash_val) is False
    
    def test_validate_hash_format_too_long(self):
        hash_val = "a" * 65
        assert QueryHashValidator.validate_hash_format(hash_val) is False
    
    def test_validate_hash_format_non_hex(self):
        hash_val = "z" * 64
        assert QueryHashValidator.validate_hash_format(hash_val) is False
    
    def test_validate_hash_format_not_string(self):
        assert QueryHashValidator.validate_hash_format(123) is False
    
    def test_validate_hash_record_valid(self):
        hash_val = QueryHasher.compute_query_hash("Hello")
        record = QueryHashRecord(
            query_hash=hash_val,
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        
        assert QueryHashValidator.validate_hash_record(record) is True
    
    def test_validate_hash_record_invalid_hash_format(self):
        record = QueryHashRecord(
            query_hash="invalid",
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        
        assert QueryHashValidator.validate_hash_record(record) is False
    
    def test_validate_hash_record_hash_mismatch(self):
        record = QueryHashRecord(
            query_hash="a" * 64,  # Wrong hash
            normalized_query="Hello",
            normalized_query_bytes=b"Hello"
        )
        
        assert QueryHashValidator.validate_hash_record(record) is False
    
    def test_validate_parameter_hash_format(self):
        hash_val = "a" * 64
        assert QueryHashValidator.validate_parameter_hash_format(hash_val) is True


@pytest.mark.slow
class TestQueryHashIntegration:
    """Integration tests for query hashing."""
    
    def test_hash_different_normalized_queries(self):
        queries = ["Hello", "hello", "  Hello  ", "Hello\nWorld"]
        hashes = [QueryHasher.compute_query_hash(q) for q in queries]
        
        # All should have unique hashes (assuming different normalization)
        assert len(set(hashes)) == len(hashes)
    
    def test_hash_record_lifecycle(self):
        query = "Test Query"
        
        # Create record
        record1 = QueryHasher.create_hash_record(query)
        
        # Recompute record from same query
        record2 = QueryHasher.create_hash_record(query)
        
        # Verify determinism
        assert DeterminismVerifier.verify_replay_determinism(record1, record2)[0] is True
    
    def test_combined_hash_vs_parameter_hash(self):
        combined = QueryHasher.hash_combined("Query", 2048, 30000, 0.7, "openai")
        param = QueryHasher.hash_query_parameters(2048, 30000, 0.7, "openai")
        
        # Should be different
        assert combined != param
