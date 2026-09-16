"""
Test suite for query_runtime_integration.py - QNC 1.0 runtime integration.
"""

import pytest

from cognition.query.query_runtime_integration import (
    NormalizationLogEventType, QueryNormalizationLogEntry, QueryHashLogEntry,
    NormalizationErrorLogEntry, QueryNormalizationExecutor, RuntimeIntegrationValidator
)


class TestNormalizationLogEventType:
    """Test normalization event types."""
    
    def test_event_types(self):
        assert NormalizationLogEventType.NORMALIZATION_STARTED.value == "NORMALIZATION_STARTED"
        assert NormalizationLogEventType.NORMALIZATION_SUCCESS.value == "NORMALIZATION_SUCCESS"
        assert NormalizationLogEventType.NORMALIZATION_FAILED.value == "NORMALIZATION_FAILED"
        assert NormalizationLogEventType.VALIDATION_SUCCESS.value == "VALIDATION_SUCCESS"


class TestQueryNormalizationLogEntry:
    """Test normalization log entries."""
    
    def test_create_normalization_log_entry(self):
        entry = QueryNormalizationLogEntry(
            memory_id="query_normalization_env_1",
            envelope_id="env_1",
            input_query_bytes_length=100,
            input_query_length_chars=100,
            normalized_query_length_chars=90,
            normalized_query_bytes_length=90,
            provider="openai",
            normalization_success=True
        )
        
        assert entry.envelope_id == "env_1"
        assert entry.normalization_success is True
    
    def test_normalization_log_entry_to_dict(self):
        entry = QueryNormalizationLogEntry(
            memory_id="query_normalization_env_1",
            envelope_id="env_1",
            input_query_bytes_length=100,
            input_query_length_chars=100,
            normalized_query_length_chars=90,
            normalized_query_bytes_length=90,
            provider="openai",
            normalization_success=True
        )
        
        d = entry.to_dict()
        assert d["envelope_id"] == "env_1"
        assert d["normalization_success"] is True
        assert "timestamp" in d
    
    def test_normalization_log_entry_error(self):
        entry = QueryNormalizationLogEntry(
            memory_id="query_normalization_env_1",
            envelope_id="env_1",
            input_query_bytes_length=100,
            input_query_length_chars=100,
            normalized_query_length_chars=0,
            normalized_query_bytes_length=0,
            provider="openai",
            normalization_success=False,
            error_code="QNC_ENCODING_001",
            error_message="Invalid UTF-8"
        )
        
        assert entry.error_code == "QNC_ENCODING_001"


class TestQueryHashLogEntry:
    """Test hash log entries."""
    
    def test_create_hash_log_entry(self):
        entry = QueryHashLogEntry(
            memory_id="query_hash_abc123",
            query_id="abc123",
            envelope_id="env_1",
            query_hash="a" * 64,
            normalized_query_length=50,
            normalized_query_bytes_length=50
        )
        
        assert entry.query_id == "abc123"
        assert len(entry.query_hash) == 64
    
    def test_hash_log_entry_to_dict(self):
        entry = QueryHashLogEntry(
            memory_id="query_hash_abc123",
            query_id="abc123",
            envelope_id="env_1",
            query_hash="a" * 64,
            normalized_query_length=50,
            normalized_query_bytes_length=50
        )
        
        d = entry.to_dict()
        assert d["query_id"] == "abc123"
        assert d["query_hash"] == "a" * 64


class TestNormalizationErrorLogEntry:
    """Test error log entries."""
    
    def test_create_error_log_entry(self):
        entry = NormalizationErrorLogEntry(
            memory_id="normalization_error_env_1",
            envelope_id="env_1",
            error_code="QNC_ENCODING_001",
            error_message="Invalid UTF-8 sequence",
            error_type="ENCODING"
        )
        
        assert entry.error_code == "QNC_ENCODING_001"
        assert entry.error_type == "ENCODING"
    
    def test_error_log_entry_to_dict(self):
        entry = NormalizationErrorLogEntry(
            memory_id="normalization_error_env_1",
            envelope_id="env_1",
            error_code="QNC_LENGTH_001",
            error_message="Query exceeds limit",
            error_type="LENGTH",
            severity="ERROR"
        )
        
        d = entry.to_dict()
        assert d["error_type"] == "LENGTH"
        assert d["severity"] == "ERROR"


class TestQueryNormalizationExecutor:
    """Test query normalization executor."""
    
    def test_normalize_query_complete_success(self):
        executor = QueryNormalizationExecutor()
        raw_bytes = b"  Hello World  "
        
        success, normalized, error = executor.normalize_query_complete(
            raw_bytes, "env_1", "openai"
        )
        
        assert success is True
        assert normalized == "Hello World"
        assert error is None
        assert len(executor.normalization_log) == 1
    
    def test_normalize_query_complete_invalid_utf8(self):
        executor = QueryNormalizationExecutor()
        raw_bytes = b'\xff\xfe'
        
        success, normalized, error = executor.normalize_query_complete(
            raw_bytes, "env_1", "openai"
        )
        
        assert success is False
        assert normalized is None
        assert error is not None
        assert len(executor.error_log) == 1
    
    def test_normalize_query_complete_exceeds_length(self):
        executor = QueryNormalizationExecutor()
        raw_bytes = b"x" * 4001
        
        success, normalized, error = executor.normalize_query_complete(
            raw_bytes, "env_1", "openai"
        )
        
        assert success is False
        assert error is not None
    
    def test_compute_query_hash(self):
        executor = QueryNormalizationExecutor()
        query = "Hello World"
        
        hash_record = executor.compute_query_hash(query, "env_1")
        
        assert hash_record is not None
        assert len(hash_record.query_hash) == 64
        assert len(executor.hash_log) == 1
    
    def test_normalize_parameters(self):
        executor = QueryNormalizationExecutor()
        
        success, params, error = executor.normalize_parameters(
            max_tokens=1024,
            timeout_ms=30000,
            temperature=0.7,
            provider="openai"
        )
        
        assert success is True
        assert params.max_tokens == 1024
    
    def test_get_normalization_log(self):
        executor = QueryNormalizationExecutor()
        executor.normalize_query_complete(b"Test", "env_1")
        
        log = executor.get_normalization_log()
        assert len(log) == 1
        assert log[0]["envelope_id"] == "env_1"
    
    def test_get_hash_log(self):
        executor = QueryNormalizationExecutor()
        executor.compute_query_hash("Test", "env_1")
        
        log = executor.get_hash_log()
        assert len(log) == 1
    
    def test_get_error_log(self):
        executor = QueryNormalizationExecutor()
        executor.normalize_query_complete(b'\xff\xfe', "env_1")
        
        log = executor.get_error_log()
        assert len(log) == 1
    
    def test_get_envelope_audit_trail(self):
        executor = QueryNormalizationExecutor()
        
        executor.normalize_query_complete(b"Test Query", "env_1")
        executor.compute_query_hash("Test Query", "env_1")
        
        trail = executor.get_envelope_audit_trail("env_1")
        assert trail["envelope_id"] == "env_1"
        assert len(trail["normalizations"]) == 1
        assert len(trail["hashes"]) == 1
    
    def test_provider_string_to_type_conversion(self):
        executor = QueryNormalizationExecutor()
        
        # Test various provider strings
        success, _, _ = executor.normalize_query_complete(b"test", "env", "OPENAI")
        assert success is True
        
        success, _, _ = executor.normalize_query_complete(b"test", "env", "claude")
        assert success is True
        
        success, _, _ = executor.normalize_query_complete(b"test", "env", "unknown")
        assert success is True  # Should default


class TestRuntimeIntegrationValidator:
    """Test runtime integration validator."""
    
    def test_validate_normalization_log_entry_valid(self):
        entry = QueryNormalizationLogEntry(
            memory_id="query_normalization_env_1",
            envelope_id="env_1",
            input_query_bytes_length=100,
            input_query_length_chars=100,
            normalized_query_length_chars=90,
            normalized_query_bytes_length=90,
            provider="openai",
            normalization_success=True
        )
        
        assert RuntimeIntegrationValidator.validate_normalization_log_entry(entry) is True
    
    def test_validate_normalization_log_entry_invalid_bytes(self):
        entry = QueryNormalizationLogEntry(
            memory_id="query_normalization_env_1",
            envelope_id="env_1",
            input_query_bytes_length=-1,  # Invalid
            input_query_length_chars=100,
            normalized_query_length_chars=90,
            normalized_query_bytes_length=90,
            provider="openai",
            normalization_success=True
        )
        
        assert RuntimeIntegrationValidator.validate_normalization_log_entry(entry) is False
    
    def test_validate_hash_log_entry_valid(self):
        entry = QueryHashLogEntry(
            memory_id="query_hash_abc123",
            query_id="abc123",
            envelope_id="env_1",
            query_hash="a" * 64,
            normalized_query_length=50,
            normalized_query_bytes_length=50
        )
        
        assert RuntimeIntegrationValidator.validate_hash_log_entry(entry) is True
    
    def test_validate_hash_log_entry_invalid_hash(self):
        entry = QueryHashLogEntry(
            memory_id="query_hash_abc123",
            query_id="abc123",
            envelope_id="env_1",
            query_hash="invalid",  # Wrong length
            normalized_query_length=50,
            normalized_query_bytes_length=50
        )
        
        assert RuntimeIntegrationValidator.validate_hash_log_entry(entry) is False
    
    def test_validate_error_log_entry_valid(self):
        entry = NormalizationErrorLogEntry(
            memory_id="normalization_error_env_1",
            envelope_id="env_1",
            error_code="QNC_ENCODING_001",
            error_message="Invalid UTF-8",
            error_type="ENCODING"
        )
        
        assert RuntimeIntegrationValidator.validate_error_log_entry(entry) is True
    
    def test_validate_error_log_entry_invalid_type(self):
        entry = NormalizationErrorLogEntry(
            memory_id="normalization_error_env_1",
            envelope_id="env_1",
            error_code="QNC_ENCODING_001",
            error_message="Invalid UTF-8",
            error_type="INVALID_TYPE"
        )
        
        assert RuntimeIntegrationValidator.validate_error_log_entry(entry) is False


@pytest.mark.slow
class TestRuntimeIntegrationComplete:
    """Complete runtime integration tests."""
    
    def test_complete_normalization_pipeline(self):
        executor = QueryNormalizationExecutor()
        
        # Normalize query
        success, normalized, error = executor.normalize_query_complete(
            b"  Test Query  ", "env_1"
        )
        assert success is True
        
        # Compute hash
        hash_record = executor.compute_query_hash(normalized, "env_1")
        
        # Normalize parameters
        success, params, error = executor.normalize_parameters(
            max_tokens=2048, timeout_ms=30000, temperature=0.7
        )
        assert success is True
        
        # Get audit trail
        trail = executor.get_envelope_audit_trail("env_1")
        assert len(trail["normalizations"]) == 1
        assert len(trail["hashes"]) == 1
    
    def test_error_handling_in_pipeline(self):
        executor = QueryNormalizationExecutor()
        
        # Try invalid UTF-8
        executor.normalize_query_complete(b'\xff\xfe', "env_error")
        
        # Try parameter validation
        executor.normalize_parameters(max_tokens=-1)
        
        # Check logs
        assert len(executor.error_log) >= 1
        assert len(executor.normalization_log) >= 1
    
    def test_multiple_envelope_tracking(self):
        executor = QueryNormalizationExecutor()
        
        for i in range(3):
            envelope_id = f"env_{i}"
            executor.normalize_query_complete(f"Query {i}".encode(), envelope_id)
            executor.compute_query_hash(f"Query {i}", envelope_id)
        
        assert len(executor.normalization_log) == 3
        assert len(executor.hash_log) == 3
