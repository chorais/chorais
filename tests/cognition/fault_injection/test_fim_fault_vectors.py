"""Test suite for fim_fault_vectors.py - FIM 1.0 fault vectors."""

import pytest
from cognition.fault_injection.fim_fault_vectors import (
    FaultVector, ProviderFaultVector, ToolFaultVector, MemoryFaultVector,
    PersonaFaultVector, SafetyFaultVector, ReplayFaultVector,
    ContractFaultVector, PipelineFaultVector, FaultVectorFactory, FaultVectorValidator
)


class TestProviderFaultVector:
    """Test provider fault vector."""
    
    def test_creation(self):
        vector = FaultVectorFactory.create_provider_fault("openai", "TIMEOUT")
        
        assert vector.provider_name == "openai"
        assert vector.error_code == "TIMEOUT"
    
    def test_has_hash(self):
        vector = FaultVectorFactory.create_provider_fault("openai", "TIMEOUT")
        
        assert vector.vector_hash is not None
        assert len(vector.vector_hash) == 16


class TestToolFaultVector:
    """Test tool fault vector."""
    
    def test_creation(self):
        vector = FaultVectorFactory.create_tool_fault("search", "EXECUTION_ERROR")
        
        assert vector.tool_name == "search"
        assert vector.error_type == "EXECUTION_ERROR"


class TestMemoryFaultVector:
    """Test memory fault vector."""
    
    def test_creation(self):
        vector = FaultVectorFactory.create_memory_fault("extraction", "PRIVACY_VIOLATION")
        
        assert vector.memory_type == "extraction"
        assert vector.error_code == "PRIVACY_VIOLATION"


class TestPersonaFaultVector:
    """Test persona fault vector."""
    
    def test_creation(self):
        vector = FaultVectorFactory.create_persona_fault("initiator", "MUTATION_ERROR")
        
        assert vector.persona_type == "initiator"
        assert vector.error_code == "MUTATION_ERROR"


class TestSafetyFaultVector:
    """Test safety fault vector."""
    
    def test_creation(self):
        vector = FaultVectorFactory.create_safety_fault("escalation", "MONOTONICITY_VIOLATED")
        
        assert vector.safety_gate == "escalation"
        assert vector.error_code == "MONOTONICITY_VIOLATED"


class TestReplayFaultVector:
    """Test replay fault vector."""
    
    def test_creation(self):
        vector = FaultVectorFactory.create_replay_fault("hash_mismatch", "DETERMINISM_FAILED")
        
        assert vector.replay_type == "hash_mismatch"
        assert vector.error_code == "DETERMINISM_FAILED"


class TestContractFaultVector:
    """Test contract fault vector."""
    
    def test_creation(self):
        vector = FaultVectorFactory.create_contract_fault("CIC", "breaking")
        
        assert vector.contract_type == "CIC"
        assert vector.violation_type == "breaking"


class TestPipelineFaultVector:
    """Test pipeline fault vector."""
    
    def test_creation(self):
        vector = FaultVectorFactory.create_pipeline_fault("CIC", "ORDERING_FAILED")
        
        assert vector.pipeline_stage == "CIC"
        assert vector.error_code == "ORDERING_FAILED"


class TestFaultVectorFactory:
    """Test fault vector factory."""
    
    def test_create_all_vectors(self):
        provider_v = FaultVectorFactory.create_provider_fault("openai", "ERROR")
        tool_v = FaultVectorFactory.create_tool_fault("search", "ERROR")
        memory_v = FaultVectorFactory.create_memory_fault("extraction", "ERROR")
        persona_v = FaultVectorFactory.create_persona_fault("initiator", "ERROR")
        safety_v = FaultVectorFactory.create_safety_fault("escalation", "ERROR")
        replay_v = FaultVectorFactory.create_replay_fault("hash_mismatch", "ERROR")
        contract_v = FaultVectorFactory.create_contract_fault("CIC", "breaking")
        pipeline_v = FaultVectorFactory.create_pipeline_fault("CIC", "ERROR")
        
        assert provider_v is not None
        assert tool_v is not None
        assert memory_v is not None
        assert persona_v is not None
        assert safety_v is not None
        assert replay_v is not None
        assert contract_v is not None
        assert pipeline_v is not None


class TestFaultVectorValidator:
    """Test fault vector validator."""
    
    def test_validate_valid_vector(self):
        vector = FaultVectorFactory.create_provider_fault("openai", "TIMEOUT")
        
        valid, error = FaultVectorValidator.validate_vector(vector)
        assert valid is True
        assert error is None
    
    def test_validate_invalid_vector_id(self):
        # Create with empty vector_id by using factory then modifying
        vector = FaultVectorFactory.create_provider_fault("openai", "TIMEOUT")
        vector.vector_id = ""
        
        valid, error = FaultVectorValidator.validate_vector(vector)
        assert valid is False
    
    def test_validate_invalid_fault_type(self):
        # Create with empty fault_type by using factory then modifying
        vector = FaultVectorFactory.create_provider_fault("openai", "TIMEOUT")
        vector.fault_type = ""
        
        valid, error = FaultVectorValidator.validate_vector(vector)
        assert valid is False


@pytest.mark.slow
class TestFaultVectorIntegration:
    """Integration tests for fault vectors."""
    
    def test_all_vectors_valid(self):
        vectors = [
            FaultVectorFactory.create_provider_fault("openai", "ERROR"),
            FaultVectorFactory.create_tool_fault("search", "ERROR"),
            FaultVectorFactory.create_memory_fault("extraction", "ERROR"),
            FaultVectorFactory.create_persona_fault("initiator", "ERROR"),
            FaultVectorFactory.create_safety_fault("escalation", "ERROR"),
            FaultVectorFactory.create_replay_fault("hash_mismatch", "ERROR"),
            FaultVectorFactory.create_contract_fault("CIC", "breaking"),
            FaultVectorFactory.create_pipeline_fault("CIC", "ERROR")
        ]
        
        for vector in vectors:
            valid, error = FaultVectorValidator.validate_vector(vector)
            assert valid, f"Invalid vector: {error}"
    
    def test_vector_hash_deterministic(self):
        v1 = FaultVectorFactory.create_provider_fault("openai", "TIMEOUT")
        v2 = FaultVectorFactory.create_provider_fault("openai", "TIMEOUT")
        
        assert v1.vector_hash == v2.vector_hash
    
    def test_vector_hash_different_for_different_params(self):
        v1 = FaultVectorFactory.create_provider_fault("openai", "TIMEOUT")
        v2 = FaultVectorFactory.create_provider_fault("claude", "TIMEOUT")
        
        assert v1.vector_hash != v2.vector_hash
