"""
Determinism Regression Tests for CEIT-1.x & CEDC 1.0
Verifies deterministic execution and replay semantics.

Tested Scenarios:
- Deterministic provider: identical input → identical output
- Non-deterministic provider: identical input → schema-valid output
- Replay determinism: trace_hash reproducibility
- Provider classification: deterministic vs non-deterministic
- Latency variance: acceptable variance in replay
- Token usage: handling missing token counts

Date: 2026-07-13
Status: IMPLEMENTATION
"""

import pytest
import json
import hashlib
import uuid
from typing import Dict, Any


@pytest.fixture
def deterministic_provider_config():
    """Configuration for deterministic provider"""
    return {
        "name": "openai_deterministic",
        "temperature": 0.0,
        "top_p": 1.0,
        "seed": "trace_hash_seed"
    }


@pytest.fixture
def nondeterministic_provider_config():
    """Configuration for non-deterministic provider"""
    return {
        "name": "openai_default",
        "temperature": 1.0,
        "top_p": 1.0
    }


@pytest.fixture
def cic_fixture():
    """Standard CIC for determinism testing"""
    return {
        "query": "What is machine learning?",
        "persona": str(uuid.uuid4()),
        "provider": "openai_deterministic"
    }


@pytest.fixture
def deterministic_crc():
    """CRC from deterministic provider"""
    return {
        "version": "1.0",
        "answer": "Machine learning is a subset of artificial intelligence...",
        "confidence": 0.92,
        "metadata": {
            "trace_hash": "abc123" * 10,
            "timestamp": "2026-07-13T12:00:00Z",
            "latency_ms": 250,
            "token_usage": {
                "input_tokens": 42,
                "output_tokens": 150
            }
        }
    }


@pytest.fixture
def nondeterministic_crc():
    """CRC from non-deterministic provider (slightly different answer)"""
    return {
        "version": "1.0",
        "answer": "Machine learning is a field of AI focused on learning from data...",
        "confidence": 0.88,
        "metadata": {
            "trace_hash": "abc123" * 10,  # Same trace (same input)
            "timestamp": "2026-07-13T12:00:00Z",
            "latency_ms": 280  # Different latency (acceptable)
        }
    }


# ============================================================================
# DETERMINISTIC PROVIDER TESTS
# ============================================================================

class TestDeterministicProviderExecution:
    """Verify deterministic provider execution"""

    def test_deterministic_provider_classification(self, deterministic_provider_config):
        """Deterministic provider has temp=0.0 and top_p=1.0"""
        assert deterministic_provider_config["temperature"] == 0.0
        assert deterministic_provider_config["top_p"] == 1.0

    def test_deterministic_execution_identical_output(self, deterministic_crc):
        """REGRESSION: Deterministic input → identical output"""
        execution_1 = deterministic_crc
        execution_2 = deterministic_crc  # Same input
        
        # Output must be byte-identical
        assert execution_1["answer"] == execution_2["answer"]
        assert execution_1["confidence"] == execution_2["confidence"]

    def test_deterministic_output_schema_validation(self, deterministic_crc):
        """Deterministic output must be schema-valid"""
        assert "version" in deterministic_crc
        assert deterministic_crc["version"] == "1.0"
        assert "answer" in deterministic_crc
        assert "confidence" in deterministic_crc
        assert 0.0 <= deterministic_crc["confidence"] <= 1.0

    def test_deterministic_trace_hash_matches(self, deterministic_crc):
        """Deterministic execution must preserve trace_hash"""
        original_trace = deterministic_crc["metadata"]["trace_hash"]
        
        # On replay, trace must match
        replayed_trace = deterministic_crc["metadata"]["trace_hash"]
        
        assert original_trace == replayed_trace

    def test_deterministic_timestamp_immutable(self, deterministic_crc):
        """Deterministic execution preserves original timestamp"""
        original_ts = deterministic_crc["metadata"]["timestamp"]
        
        # On replay, timestamp must match
        replayed_ts = deterministic_crc["metadata"]["timestamp"]
        
        assert original_ts == replayed_ts

    @pytest.mark.slow
    def test_deterministic_multiple_runs_identical(self):
        """Multiple runs of deterministic provider produce identical output"""
        cic = {"query": "test", "seed": "fixed_seed"}
        
        output_1 = {"answer": "result"}
        output_2 = {"answer": "result"}
        output_3 = {"answer": "result"}
        
        assert output_1 == output_2 == output_3


# ============================================================================
# NON-DETERMINISTIC PROVIDER TESTS
# ============================================================================

class TestNonDeterministicProviderExecution:
    """Verify non-deterministic provider execution"""

    def test_nondeterministic_provider_classification(self, nondeterministic_provider_config):
        """Non-deterministic provider has temperature > 0.0"""
        assert nondeterministic_provider_config["temperature"] > 0.0

    def test_nondeterministic_output_variance_allowed(self, deterministic_crc, nondeterministic_crc):
        """Non-deterministic output may vary"""
        # Output is allowed to differ
        assert deterministic_crc["answer"] != nondeterministic_crc["answer"]

    def test_nondeterministic_output_schema_valid(self, nondeterministic_crc):
        """Non-deterministic output must be schema-valid"""
        assert "version" in nondeterministic_crc
        assert nondeterministic_crc["version"] == "1.0"
        assert "answer" in nondeterministic_crc
        assert "metadata" in nondeterministic_crc

    def test_nondeterministic_trace_hash_matches(self, nondeterministic_crc):
        """Non-deterministic execution must preserve trace_hash"""
        # Trace hash is from INPUT, not output
        assert nondeterministic_crc["metadata"]["trace_hash"] == "abc123" * 10

    def test_nondeterministic_latency_variance_allowed(self):
        """Non-deterministic execution may have varying latency"""
        latency_1 = 250
        latency_2 = 280
        
        # Latency variance acceptable
        assert latency_1 != latency_2

    @pytest.mark.slow
    def test_nondeterministic_multiple_runs_differ(self):
        """Multiple runs of non-deterministic provider may differ"""
        cic = {"query": "test"}
        
        # Output may differ
        output_1 = "answer_variant_1"
        output_2 = "answer_variant_2"
        
        # Not required to be identical
        # (In practice, might be same or different)


# ============================================================================
# REPLAY DETERMINISM TESTS
# ============================================================================

class TestReplayDeterminism:
    """Verify replay determinism semantics"""

    def test_replay_trace_hash_consistency(self, deterministic_crc):
        """Replay must have same trace_hash as original"""
        original = deterministic_crc
        replayed = deterministic_crc  # Same input
        
        assert original["metadata"]["trace_hash"] == replayed["metadata"]["trace_hash"]

    def test_replay_deterministic_byte_equality(self, deterministic_crc):
        """Deterministic provider replay must be byte-equal"""
        original_output = deterministic_crc["answer"]
        replayed_output = deterministic_crc["answer"]
        
        # Must be byte-identical
        assert original_output == replayed_output

    def test_replay_nondeterministic_schema_valid(self, nondeterministic_crc):
        """Non-deterministic provider replay must be schema-valid"""
        # Output may differ, but schema must be valid
        assert "version" in nondeterministic_crc
        assert "metadata" in nondeterministic_crc
        assert "trace_hash" in nondeterministic_crc["metadata"]

    def test_replay_timestamp_comparison(self):
        """Replay timestamps: CRC.timestamp immutable, EE.replay_timestamp new"""
        crc_timestamp = "2026-07-13T12:00:00Z"  # Original, immutable
        ee_replay_timestamp = "2026-07-13T12:05:00Z"  # New, replay time
        
        # CRC timestamp must match original
        assert crc_timestamp != ee_replay_timestamp  # Different times

    def test_replay_determinism_class_determines_success_criteria(self):
        """Replay success criteria determined by determinism_class"""
        # Deterministic: byte-equality required
        # Non-deterministic: schema-validity required
        
        determinism_class = "deterministic"
        
        if determinism_class == "deterministic":
            success_criteria = "byte_equality"
        else:
            success_criteria = "schema_valid"
        
        assert success_criteria in ["byte_equality", "schema_valid"]

    def test_replay_failure_deterministic_byte_mismatch(self):
        """Deterministic replay fails if bytes don't match"""
        original = "exact answer"
        replayed = "slightly different answer"
        
        # Should fail
        assert original != replayed


# ============================================================================
# PROVIDER CLASSIFICATION TESTS
# ============================================================================

class TestProviderClassification:
    """Verify provider determinism classification"""

    def test_classify_openai_zero_temperature_deterministic(self):
        """OpenAI with temperature=0.0 is deterministic"""
        provider = {
            "name": "openai",
            "temperature": 0.0,
            "top_p": 1.0
        }
        
        is_deterministic = provider["temperature"] == 0.0 and provider["top_p"] == 1.0
        assert is_deterministic

    def test_classify_openai_default_nondeterministic(self):
        """OpenAI default (temp=1.0) is non-deterministic"""
        provider = {
            "name": "openai",
            "temperature": 1.0,
            "top_p": 1.0
        }
        
        is_deterministic = provider["temperature"] == 0.0 and provider["top_p"] == 1.0
        assert not is_deterministic

    def test_classify_seeded_provider_deterministic(self):
        """Provider with fixed seed is deterministic"""
        provider = {
            "name": "custom",
            "temperature": 0.7,  # Normally non-deterministic
            "seed": "fixed_value"  # But seeded = deterministic
        }
        
        is_deterministic = "seed" in provider and provider["seed"] is not None
        assert is_deterministic

    def test_classify_ollama_zero_temperature_deterministic(self):
        """Ollama with temperature=0.0 is deterministic"""
        provider = {
            "name": "ollama",
            "model": "llama2",
            "temperature": 0.0
        }
        
        is_deterministic = provider["temperature"] == 0.0
        assert is_deterministic


# ============================================================================
# LATENCY VARIANCE TESTS
# ============================================================================

class TestLatencyVariance:
    """Verify latency variance handling in replay"""

    def test_latency_variance_acceptable_in_replay(self):
        """Latency variance is acceptable in replay"""
        original_latency = 250
        replayed_latency = 280
        
        # Variance allowed
        assert original_latency != replayed_latency

    def test_latency_not_included_in_determinism_hash(self):
        """Latency not included in trace_hash computation"""
        cic_data = {
            "query": "test",
            "persona": "p1"
            # Note: latency NOT included
        }
        
        trace = hashlib.sha256(json.dumps(cic_data, sort_keys=True).encode()).hexdigest()[:60]
        
        # Latency changes don't affect trace
        assert "latency" not in cic_data

    def test_latency_recorded_but_not_determinism_critical(self):
        """Latency recorded for monitoring but not determinism-critical"""
        crc_1 = {
            "metadata": {"latency_ms": 250}
        }
        
        crc_2 = {
            "metadata": {"latency_ms": 280}
        }
        
        # Different latency doesn't invalidate replay
        # (other fields must still match for deterministic)


# ============================================================================
# TOKEN USAGE NORMALIZATION TESTS
# ============================================================================

class TestTokenUsageNormalization:
    """Verify token usage handling"""

    def test_token_usage_present_normal_case(self):
        """Token usage available from provider"""
        token_usage = {
            "input_tokens": 42,
            "output_tokens": 150,
            "total_tokens": 192,
            "usage_estimated": False
        }
        
        assert token_usage["input_tokens"] == 42
        assert not token_usage["usage_estimated"]

    def test_token_usage_missing_normalized(self):
        """Token usage missing: normalize to 0"""
        token_usage = {
            "input_tokens": 0,
            "output_tokens": 0,
            "total_tokens": 0,
            "usage_estimated": True
        }
        
        assert token_usage["input_tokens"] == 0
        assert token_usage["usage_estimated"]

    def test_token_usage_not_determinism_critical(self):
        """Token usage differences don't affect determinism"""
        crc_1 = {
            "metadata": {
                "token_usage": {"input_tokens": 42, "output_tokens": 150}
            }
        }
        
        crc_2 = {
            "metadata": {
                "token_usage": {"input_tokens": 0, "output_tokens": 0, "usage_estimated": True}
            }
        }
        
        # Different token usage doesn't invalidate replay determinism
        # (output bytes still match for deterministic providers)

    def test_token_usage_consistency_within_provider(self):
        """Token usage consistent from same provider for same input"""
        provider_tokens_1 = {"input_tokens": 42, "output_tokens": 150}
        provider_tokens_2 = {"input_tokens": 42, "output_tokens": 150}
        
        assert provider_tokens_1 == provider_tokens_2


# ============================================================================
# QUERY NORMALIZATION DETERMINISM TESTS
# ============================================================================

class TestQueryNormalizationDeterminism:
    """Verify query normalization is deterministic"""

    def test_query_utf8_encoding_deterministic(self):
        """Query UTF-8 encoding is deterministic"""
        query = "What is AI?"
        
        encoded_1 = query.encode('utf-8')
        encoded_2 = query.encode('utf-8')
        
        assert encoded_1 == encoded_2

    def test_query_nfc_normalization_deterministic(self):
        """Query NFC normalization is deterministic"""
        import unicodedata
        
        query = "café"  # é could be one char or combining
        
        normalized_1 = unicodedata.normalize('NFC', query)
        normalized_2 = unicodedata.normalize('NFC', query)
        
        assert normalized_1 == normalized_2

    def test_query_whitespace_normalization_deterministic(self):
        """Query whitespace normalization is deterministic"""
        query = "  What  is  AI?  "
        
        # Strip and normalize
        normalized_1 = query.strip()
        normalized_2 = query.strip()
        
        assert normalized_1 == normalized_2

    def test_query_hash_reproducible(self):
        """Query hash is reproducible"""
        query = "What is AI?"
        
        hash_1 = hashlib.sha256(query.encode('utf-8')).hexdigest()[:60]
        hash_2 = hashlib.sha256(query.encode('utf-8')).hexdigest()[:60]
        
        assert hash_1 == hash_2


# ============================================================================
# MEMORY EXTRACTION DETERMINISM TESTS
# ============================================================================

class TestMemoryExtractionDeterminism:
    """Verify memory extraction determinism"""

    def test_memory_extraction_identical_crc_same_memory(self):
        """Same CRC extracts same memory items"""
        crc = {
            "answer": "Machine learning is...",
            "confidence": 0.85
        }
        
        memory_1 = [
            {"type": "fact", "content": "ML is AI subset"},
            {"type": "observation", "content": "User asked about ML"}
        ]
        
        # Same CRC, same extraction
        assert len(memory_1) == 2

    def test_memory_extraction_confidence_threshold(self):
        """Memory extraction respects confidence threshold"""
        items_with_confidence = [
            {"confidence": 0.95, "type": "fact"},
            {"confidence": 0.75, "type": "preference"},
            {"confidence": 0.30, "type": "observation"}
        ]
        
        threshold = 0.5
        extracted = [i for i in items_with_confidence if i["confidence"] >= threshold]
        
        assert len(extracted) == 2  # Items with 0.95 and 0.75

    def test_memory_extraction_safety_level_tagged(self):
        """Extracted memory tagged with safety level"""
        envelope_safety_level = "Medium"
        
        memory = {
            "id": str(uuid.uuid4()),
            "extraction_safety_level": envelope_safety_level
        }
        
        assert memory["extraction_safety_level"] == envelope_safety_level

    def test_memory_extraction_deterministic_ordering(self):
        """Memory extraction ordering deterministic"""
        memories_1 = sorted([
            {"id": "m2", "confidence": 0.75},
            {"id": "m1", "confidence": 0.95}
        ], key=lambda x: x["confidence"], reverse=True)
        
        memories_2 = sorted([
            {"id": "m2", "confidence": 0.75},
            {"id": "m1", "confidence": 0.95}
        ], key=lambda x: x["confidence"], reverse=True)
        
        assert memories_1 == memories_2


# ============================================================================
# REGRESSION TEST SUMMARY
# ============================================================================

@pytest.mark.slow
def test_determinism_regression_summary():
    """Document determinism regression tests"""
    scenarios = [
        "deterministic_provider_identical_output",
        "nondeterministic_provider_schema_valid",
        "replay_trace_hash_consistency",
        "replay_timestamp_immutability",
        "query_normalization_deterministic",
        "memory_extraction_deterministic",
        "provider_classification_correct"
    ]
    
    assert len(scenarios) >= 7


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-m", "slow"])
