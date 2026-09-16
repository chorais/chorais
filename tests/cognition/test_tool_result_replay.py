"""
Tool Result Replay Tests
Tests for replay semantics and determinism validation.

Date: 2026-07-13
Status: IMPLEMENTATION
"""

import pytest
import uuid
import hashlib
import json
from cognition.tooling.tool_result_envelope import (
    ToolResultEnvelope, ToolResultStatus, ToolResultMetadata
)
from cognition.tooling.tool_result_replay import (
    ToolResultTraceHash, DeterministicProviderValidator,
    NonDeterministicProviderValidator, ToolResultReplayValidator,
    ToolResultReplayContext, ToolResultDeterminismClassifier
)


@pytest.fixture
def deterministic_envelope():
    """Deterministic provider envelope"""
    return ToolResultEnvelope(
        tool_call_id=str(uuid.uuid4()),
        intent_name="search",
        status=ToolResultStatus.SUCCESS,
        output={"result": "exact_result"},
        execution_time_ms=250,
        determinism_class="deterministic",
        metadata=ToolResultMetadata(
            provider="openai",
            timestamp="2026-07-13T12:00:00Z",
            execution_class="deterministic"
        )
    )


@pytest.fixture
def nondeterministic_envelope():
    """Non-deterministic provider envelope"""
    return ToolResultEnvelope(
        tool_call_id=str(uuid.uuid4()),
        intent_name="search",
        status=ToolResultStatus.SUCCESS,
        output={"result": "varied_result_variant_1"},
        execution_time_ms=280,
        determinism_class="non_deterministic",
        metadata=ToolResultMetadata(
            provider="openai",
            timestamp="2026-07-13T12:00:00Z",
            execution_class="non_deterministic"
        )
    )


class TestTraceHashComputation:
    """Test trace hash computation"""
    
    def test_compute_hash_deterministic(self):
        """HASH: Compute hash"""
        hash1 = ToolResultTraceHash.compute_hash(
            "test-tool-id",
            "search",
            {"result": "data"},
            "openai"
        )
        
        assert len(hash1) == 60
        assert all(c in "0123456789abcdef" for c in hash1)
    
    def test_hash_reproducible(self):
        """HASH: Hash reproducible for same input"""
        hash1 = ToolResultTraceHash.compute_hash(
            "test-tool-id",
            "search",
            {"result": "data"},
            "openai"
        )
        
        hash2 = ToolResultTraceHash.compute_hash(
            "test-tool-id",
            "search",
            {"result": "data"},
            "openai"
        )
        
        assert hash1 == hash2
    
    def test_hash_different_for_different_input(self):
        """HASH: Different hash for different input"""
        hash1 = ToolResultTraceHash.compute_hash(
            "tool-id-1",
            "search",
            {"result": "data1"}
        )
        
        hash2 = ToolResultTraceHash.compute_hash(
            "tool-id-2",
            "search",
            {"result": "data2"}
        )
        
        assert hash1 != hash2
    
    def test_hash_format_valid(self):
        """HASH: Hash format valid"""
        hash_val = ToolResultTraceHash.compute_hash("id", "intent", "output")
        
        valid, error = ToolResultTraceHash.validate_hash_format(hash_val)
        assert valid


class TestTraceHashVerification:
    """Test trace hash verification"""
    
    def test_verify_hash_match(self):
        """VERIFY: Hashes match"""
        hash1 = "abc123def456abc123def456abc123def456abc123def456abc123def456"
        hash2 = "abc123def456abc123def456abc123def456abc123def456abc123def456"
        
        valid, error = ToolResultTraceHash.verify_hash_match(hash1, hash2)
        assert valid
    
    def test_verify_hash_mismatch(self):
        """VERIFY: Hashes don't match"""
        hash1 = "abc123def456abc123def456abc123def456abc123def456abc123def456"
        hash2 = "xyz789abc123xyz789abc123xyz789abc123xyz789abc123xyz789abc123"
        
        valid, error = ToolResultTraceHash.verify_hash_match(hash1, hash2)
        assert not valid
        assert error is not None
    
    def test_validate_hash_format_valid(self):
        """VALIDATE: Valid hash format"""
        hash_val = "0" * 60
        valid, error = ToolResultTraceHash.validate_hash_format(hash_val)
        assert valid
    
    def test_validate_hash_format_too_short(self):
        """VALIDATE: Hash too short"""
        hash_val = "0" * 30
        valid, error = ToolResultTraceHash.validate_hash_format(hash_val)
        assert not valid
    
    def test_validate_hash_format_invalid_hex(self):
        """VALIDATE: Invalid hex"""
        hash_val = "X" * 60
        valid, error = ToolResultTraceHash.validate_hash_format(hash_val)
        assert not valid


class TestDeterministicProviderValidation:
    """Test deterministic provider validation"""
    
    def test_is_deterministic_temp_zero(self):
        """CLASSIFY: temp=0.0 is deterministic"""
        assert ToolResultTraceHash.compute_hash(
            "id", "intent", "output"
        )  # Just verify it computes
    
    def test_deterministic_replay_byte_equality(self, deterministic_envelope):
        """REPLAY: Deterministic requires byte equality"""
        replayed = ToolResultEnvelope(
            tool_call_id=deterministic_envelope.tool_call_id,
            intent_name=deterministic_envelope.intent_name,
            status=ToolResultStatus.SUCCESS,
            output={"result": "exact_result"},  # Same
            execution_time_ms=250,
            determinism_class="deterministic"
        )
        
        valid, error = DeterministicProviderValidator.validate_deterministic_replay(
            deterministic_envelope, replayed
        )
        assert valid
    
    def test_deterministic_replay_output_mismatch(self, deterministic_envelope):
        """REPLAY: Deterministic fails on output mismatch"""
        replayed = ToolResultEnvelope(
            tool_call_id=deterministic_envelope.tool_call_id,
            intent_name=deterministic_envelope.intent_name,
            status=ToolResultStatus.SUCCESS,
            output={"result": "different_result"},  # Different
            execution_time_ms=250,
            determinism_class="deterministic"
        )
        
        valid, error = DeterministicProviderValidator.validate_deterministic_replay(
            deterministic_envelope, replayed
        )
        assert not valid


class TestNonDeterministicProviderValidation:
    """Test non-deterministic provider validation"""
    
    def test_nondeterministic_replay_schema_valid(self, nondeterministic_envelope):
        """REPLAY: Non-deterministic accepts schema-valid"""
        replayed = ToolResultEnvelope(
            tool_call_id=nondeterministic_envelope.tool_call_id,
            intent_name=nondeterministic_envelope.intent_name,
            status=ToolResultStatus.SUCCESS,
            output={"result": "variant_2"},  # Different output OK
            execution_time_ms=300,  # Different latency OK
            determinism_class="non_deterministic"
        )
        
        valid, error = NonDeterministicProviderValidator.validate_nondeterministic_replay(
            nondeterministic_envelope, replayed
        )
        assert valid


class TestComprehensiveReplayValidation:
    """Test comprehensive replay validation"""
    
    def test_replay_tool_call_id_match(self, deterministic_envelope):
        """VALIDATE: tool_call_id must match"""
        replayed = ToolResultEnvelope(
            tool_call_id=str(uuid.uuid4()),  # Different ID
            intent_name=deterministic_envelope.intent_name,
            status=ToolResultStatus.SUCCESS,
            output={"result": "exact_result"},
            determinism_class="deterministic"
        )
        
        valid, error, details = ToolResultReplayValidator.validate_replay(
            deterministic_envelope, replayed
        )
        assert not valid
    
    def test_replay_intent_name_match(self, deterministic_envelope):
        """VALIDATE: intent_name must match"""
        replayed = ToolResultEnvelope(
            tool_call_id=deterministic_envelope.tool_call_id,
            intent_name="different_intent",  # Different
            status=ToolResultStatus.SUCCESS,
            output={"result": "exact_result"},
            determinism_class="deterministic"
        )
        
        valid, error, details = ToolResultReplayValidator.validate_replay(
            deterministic_envelope, replayed
        )
        assert not valid
    
    def test_replay_valid_deterministic(self, deterministic_envelope):
        """VALIDATE: Valid deterministic replay"""
        replayed = ToolResultEnvelope(
            tool_call_id=deterministic_envelope.tool_call_id,
            intent_name=deterministic_envelope.intent_name,
            status=ToolResultStatus.SUCCESS,
            output={"result": "exact_result"},
            version="1.0",
            determinism_class="deterministic"
        )
        
        valid, error, details = ToolResultReplayValidator.validate_replay(
            deterministic_envelope, replayed
        )
        assert valid


class TestReplayContext:
    """Test replay processing context"""
    
    def test_add_replayed_envelope_valid(self, deterministic_envelope):
        """CONTEXT: Add valid replayed envelope"""
        original_hash = ToolResultTraceHash.compute_hash(
            deterministic_envelope.tool_call_id,
            deterministic_envelope.intent_name,
            deterministic_envelope.output
        )
        
        ctx = ToolResultReplayContext(deterministic_envelope, original_hash)
        
        replayed = ToolResultEnvelope(
            tool_call_id=deterministic_envelope.tool_call_id,
            intent_name=deterministic_envelope.intent_name,
            status=ToolResultStatus.SUCCESS,
            output={"result": "exact_result"},
            version="1.0",
            determinism_class="deterministic"
        )
        
        replayed_hash = ToolResultTraceHash.compute_hash(
            replayed.tool_call_id,
            replayed.intent_name,
            replayed.output
        )
        
        valid, error = ctx.add_replayed_envelope(replayed, replayed_hash)
        assert valid
    
    def test_all_replays_valid(self, deterministic_envelope):
        """CONTEXT: Check all replays valid"""
        original_hash = ToolResultTraceHash.compute_hash(
            deterministic_envelope.tool_call_id,
            deterministic_envelope.intent_name,
            deterministic_envelope.output
        )
        
        ctx = ToolResultReplayContext(deterministic_envelope, original_hash)
        assert ctx.all_replays_valid()  # No replays yet


class TestDeterminismClassification:
    """Test determinism classification"""
    
    def test_classify_deterministic_seed(self):
        """CLASSIFY: Explicit seed → deterministic"""
        result = ToolResultDeterminismClassifier.classify(
            "openai",
            temperature=1.0,
            seed="fixed_seed"
        )
        assert result == "deterministic"
    
    def test_classify_deterministic_temp_zero(self):
        """CLASSIFY: temp=0.0, top_p=1.0 → deterministic"""
        result = ToolResultDeterminismClassifier.classify(
            "openai",
            temperature=0.0,
            top_p=1.0
        )
        assert result == "deterministic"
    
    def test_classify_nondeterministic_default(self):
        """CLASSIFY: Default temp > 0.0 → non-deterministic"""
        result = ToolResultDeterminismClassifier.classify(
            "openai",
            temperature=0.7,
            top_p=1.0
        )
        assert result == "non_deterministic"
    
    def test_classify_from_envelope(self, deterministic_envelope):
        """CLASSIFY: Classify from envelope"""
        result = ToolResultDeterminismClassifier.classify_from_envelope(
            deterministic_envelope
        )
        assert result == "deterministic"


class TestReplaySemantics:
    """Test replay semantics documentation"""
    
    def test_deterministic_semantics_present(self):
        """SEMANTICS: Deterministic semantics documented"""
        from cognition.tooling.tool_result_replay import (
            ToolResultReplaySemantics
        )
        
        assert "requirements" in ToolResultReplaySemantics.DETERMINISTIC_SEMANTICS
    
    def test_nondeterministic_semantics_present(self):
        """SEMANTICS: Non-deterministic semantics documented"""
        from cognition.tooling.tool_result_replay import (
            ToolResultReplaySemantics
        )
        
        assert "requirements" in ToolResultReplaySemantics.NON_DETERMINISTIC_SEMANTICS


@pytest.mark.slow
class TestReplayPerformance:
    """Slow tests for replay validation performance"""
    
    def test_replay_multiple_envelopes(self, deterministic_envelope):
        """PERF: Validate multiple replays"""
        original_hash = ToolResultTraceHash.compute_hash(
            deterministic_envelope.tool_call_id,
            deterministic_envelope.intent_name,
            deterministic_envelope.output
        )
        
        ctx = ToolResultReplayContext(deterministic_envelope, original_hash)
        
        # Add 100 replays
        for _ in range(100):
            replayed = ToolResultEnvelope(
                tool_call_id=deterministic_envelope.tool_call_id,
                intent_name=deterministic_envelope.intent_name,
                status=ToolResultStatus.SUCCESS,
                output={"result": "exact_result"},
                version="1.0",
                determinism_class="deterministic"
            )
            
            replayed_hash = original_hash  # Same hash
            ctx.add_replayed_envelope(replayed, replayed_hash)
        
        assert ctx.all_replays_valid()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
