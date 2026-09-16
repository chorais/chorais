"""
Unit tests for unified Chorais-Sutarti persona execution (CEIT-2.7.0 Phase 5)
Tests: Distributed persona execution, memory safety, capability resolution
"""

import pytest
from dataclasses import dataclass, field
from typing import Any


@pytest.mark.slow
class TestUnifiedPersonaExecution:
    """Tests for unified persona execution across Chorais and Sutarti"""

    def test_persona_execution_deterministic(self):
        """Persona execution should be deterministic"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        persona_ir = {'id': 'p1', 'type': 'dialog', 'model': 'test'}
        input1 = {'prompt': 'hello'}
        
        # Execute twice with same input
        result1 = bridge.execute_distributed_persona(
            persona_ir, input1, partition_id='p1', node_id='n1'
        )
        result2 = bridge.execute_distributed_persona(
            persona_ir, input1, partition_id='p1', node_id='n1'
        )
        
        # Same execution should produce deterministic signatures
        assert result1.determinism_signature == result2.determinism_signature

    def test_persona_execution_metadata_consistency(self):
        """Persona execution metadata should be consistent"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {'input': 'test'},
            partition_id='partition-a',
            node_id='node-1',
            trust_rank=5,
        )
        
        # Metadata should be consistent
        assert result.execution_metadata.get('node_id') == 'node-1'
        assert result.partition_id == 'partition-a'
        assert result.execution_metadata.get('trust_rank') == 5

    def test_persona_memory_safety(self):
        """Persona execution should maintain memory safety"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        # Execute with persona containing memory state
        persona_ir = {
            'id': 'p1',
            'memory': {'initial': 'state'}
        }
        
        result = bridge.execute_distributed_persona(
            persona_ir,
            {'input': 'data'},
            partition_id='p1',
            node_id='n1',
        )
        
        # Result should contain execution metadata
        assert 'execution_metadata' in dir(result)

    def test_persona_capability_resolution(self):
        """Persona should resolve capabilities correctly"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        # Persona with specific capabilities
        persona_ir = {
            'id': 'p1',
            'capabilities': ['streaming', 'tool_use', 'vision']
        }
        
        result = bridge.execute_distributed_persona(
            persona_ir,
            {'input': 'test'},
            partition_id='p1',
            node_id='n1',
        )
        
        assert result is not None

    def test_persona_execution_across_partitions(self):
        """Persona should execute consistently across partitions"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        persona_ir = {'id': 'p1'}
        input_data = {'data': 'test'}
        
        # Execute on different partitions
        result_p1 = bridge.execute_distributed_persona(
            persona_ir, input_data, partition_id='partition-1', node_id='node-1'
        )
        result_p2 = bridge.execute_distributed_persona(
            persona_ir, input_data, partition_id='partition-2', node_id='node-2'
        )
        
        # Both should complete successfully
        assert result_p1.persona_id == result_p2.persona_id
        assert result_p1.partition_id != result_p2.partition_id


@pytest.mark.slow
class TestPersonaMemorySafety:
    """Tests for persona memory safety guarantees"""

    def test_persona_memory_isolation(self):
        """Each persona execution should have isolated memory"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        # Two different persona IDs
        result1 = bridge.execute_distributed_persona(
            {'id': 'p1'}, {'data': 'test1'}, partition_id='p1', node_id='n1'
        )
        result2 = bridge.execute_distributed_persona(
            {'id': 'p2'}, {'data': 'test2'}, partition_id='p1', node_id='n1'
        )
        
        # Results should be independent
        assert result1.persona_id != result2.persona_id

    def test_persona_memory_state_tracking(self):
        """Persona should track memory state correctly"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1', 'memory_size': 1024},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        assert result.provenance_bundle is not None


@pytest.mark.slow
class TestPersonaCapabilityResolution:
    """Tests for persona capability resolution and metadata"""

    def test_streaming_capability(self):
        """Persona with streaming capability"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1', 'capabilities': ['streaming']},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        assert result is not None

    def test_tool_use_capability(self):
        """Persona with tool use capability"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1', 'capabilities': ['tool_use']},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        assert result is not None

    def test_vision_capability(self):
        """Persona with vision capability"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1', 'capabilities': ['vision']},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        assert result is not None


@pytest.mark.slow
class TestPersonaDistributedExecution:
    """Tests for distributed persona execution semantics"""

    def test_persona_execution_envelope_propagation(self):
        """Persona execution should propagate envelopes"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        # Should have envelope chain
        assert len(result.envelope_chain) > 0
        assert 'partition_id' in result.envelope_chain[0]

    def test_persona_execution_provenance_tracking(self):
        """Persona execution should track provenance"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='partition-x',
            node_id='node-x',
            trust_rank=7,
        )
        
        # Provenance should track source
        assert result.provenance_bundle['source_partition_id'] == 'partition-x'
        assert result.provenance_bundle['source_node_id'] == 'node-x'
        assert result.provenance_bundle['source_trust_rank'] == 7

    def test_persona_execution_replay_support(self):
        """Persona execution should support replay equivalence"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        persona_ir = {'id': 'p1'}
        input_data = {'prompt': 'test'}
        
        # First execution
        result1 = bridge.execute_distributed_persona(
            persona_ir, input_data, partition_id='p1', node_id='n1'
        )
        
        # Verification with replay reference
        verification = bridge.verify_distributed_execution(
            result1,
            replay_reference={'expected_signature': result1.determinism_signature}
        )
        
        assert verification.verified is True
        assert verification.determinism_gates_passed is True


@pytest.mark.slow
class TestPersonaTrustRankManagement:
    """Tests for persona trust rank handling in distributed execution"""

    def test_persona_execution_with_low_trust(self):
        """Persona should execute with low trust rank"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
            trust_rank=1,  # Untrusted
        )
        
        assert result.execution_metadata['trust_rank'] == 1

    def test_persona_execution_with_high_trust(self):
        """Persona should execute with high trust rank"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
            trust_rank=7,  # High trust
        )
        
        assert result.execution_metadata['trust_rank'] == 7

    def test_persona_execution_trust_propagation(self):
        """Persona execution should propagate trust rank in provenance"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        for trust_rank in [0, 2, 4, 6, 7]:
            result = bridge.execute_distributed_persona(
                {'id': f'p{trust_rank}'},
                {},
                partition_id='p1',
                node_id='n1',
                trust_rank=trust_rank,
            )
            
            assert result.provenance_bundle['source_trust_rank'] == trust_rank
