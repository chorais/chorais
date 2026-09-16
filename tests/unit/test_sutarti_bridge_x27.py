"""
Unit tests for Sutarti Bridge and unified Chorais-Sutarti runtime (CEIT-2.7.0 Phase 5)
Tests: Bridge initialization, distributed execution paths, envelope propagation, registry projection
"""

import pytest
from dataclasses import dataclass
from typing import Any

from chorais.execution.sutarti_bridge import (
    SutartiBridge,
    SutartiPersonaExecutionResult,
    SutartiScenaExecutionResult,
    SutartiClusterExecutionResult,
    SutartiRegistryProjection,
    SutartiVerificationResult,
)


@pytest.mark.slow
class TestSutartiBridgeInitialization:
    """Tests for bridge initialization and lifecycle"""

    def test_bridge_creates_successfully(self):
        """Bridge should initialize with default parameters"""
        bridge = SutartiBridge()
        assert bridge is not None
        assert not bridge.is_initialized()

    def test_bridge_accepts_registry_hub(self):
        """Bridge should accept registry_hub during construction"""
        bridge = SutartiBridge(registry_hub={})
        assert bridge.registry_hub is not None

    def test_bridge_configuration_options(self):
        """Bridge should support configuration options"""
        bridge = SutartiBridge(
            determinism_enforcement=True,
            envelope_propagation_enabled=True,
            registry_projection_enabled=True,
            distributed_verification_enabled=True,
        )
        assert bridge.determinism_enforcement is True
        assert bridge.envelope_propagation_enabled is True
        assert bridge.registry_projection_enabled is True
        assert bridge.distributed_verification_enabled is True

    def test_bridge_bootstrap_state_tracking(self):
        """Bridge should track bootstrap state"""
        bridge = SutartiBridge()
        state_before = bridge.get_bootstrap_state()
        
        # Initialize from mock engine
        class MockEngine:
            class State:
                registry_hub = {}
                persona_registry = {}
                persona_memory = {}
                scena_registry = {}
                scena_ir_runtime = {}
                cluster_registry = {}
                cluster_execution_runtime = {}
        
        mock_engine = MockEngine()
        mock_engine.state = MockEngine.State()
        bridge.initialize_from_sutarti_engine(mock_engine)
        
        state_after = bridge.get_bootstrap_state()
        assert state_after['phase'] == 'initialized'
        assert 'subsystems_loaded' in state_after


@pytest.mark.slow
class TestDistributedPersonaExecution:
    """Tests for distributed persona execution via Sutarti"""

    def test_persona_execution_returns_result(self):
        """Distributed persona execution should return typed result"""
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        persona_ir = {'id': 'test-persona', 'type': 'dialog'}
        input_data = {'prompt': 'hello'}
        
        result = bridge.execute_distributed_persona(
            persona_ir,
            input_data,
            partition_id='partition-1',
            node_id='node-1',
        )
        
        assert isinstance(result, SutartiPersonaExecutionResult)
        assert result.persona_id == 'test-persona'
        assert result.partition_id == 'partition-1'

    def test_persona_execution_includes_metadata(self):
        """Persona result should include execution metadata"""
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {'data': 'test'},
            partition_id='part-a',
            node_id='node-1',
            trust_rank=5,
        )
        
        assert result.execution_metadata['node_id'] == 'node-1'
        assert result.execution_metadata['trust_rank'] == 5
        assert 'execution_id' in result.execution_metadata

    def test_persona_execution_has_envelope_chain(self):
        """Persona execution should produce envelope chain"""
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        assert len(result.envelope_chain) > 0
        assert result.envelope_chain[0]['type'] == 'persona_execution'

    def test_persona_determinism_signature_computed(self):
        """Persona result should include determinism signature"""
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {'data': 'input'},
            partition_id='p1',
            node_id='n1',
        )
        
        assert result.determinism_signature is not None
        assert len(result.determinism_signature) == 64  # SHA256 hex length


@pytest.mark.slow
class TestDistributedScenaExecution:
    """Tests for distributed scena IR execution"""

    def test_scena_execution_returns_result(self):
        """Distributed scena execution should return typed result"""
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        scena_spec = {'id': 'scena-1', 'nodes': []}
        context = {'initial': 'state'}
        
        result = bridge.execute_distributed_scena(
            scena_spec,
            context,
            partition_id='partition-1',
            node_id='node-1',
        )
        
        assert isinstance(result, SutartiScenaExecutionResult)
        assert result.scena_id == 'scena-1'
        assert result.partition_id == 'partition-1'

    def test_scena_execution_includes_ir_transforms(self):
        """Scena result should include IR transforms"""
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_scena(
            {'id': 's1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        assert len(result.ir_transforms) > 0
        assert result.ir_transforms[0]['type'] == 'scena_ir_transform'

    def test_scena_execution_has_envelope_chain(self):
        """Scena execution should produce envelope chain"""
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_scena(
            {'id': 's1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        assert len(result.envelope_chain) > 0
        assert result.envelope_chain[0]['type'] == 'scena_execution'

    def test_scena_determinism_consistency(self):
        """Same scena spec should produce same determinism signature"""
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        spec = {'id': 's1', 'nodes': []}
        ctx = {'data': 'test'}
        
        result1 = bridge.execute_distributed_scena(
            spec, ctx, partition_id='p1', node_id='n1'
        )
        result2 = bridge.execute_distributed_scena(
            spec, ctx, partition_id='p1', node_id='n1'
        )
        
        # Different execution IDs but deterministic signature should match
        # (since inputs are identical)
        assert result1.determinism_signature == result2.determinism_signature


@pytest.mark.slow
class TestDistributedClusterExecution:
    """Tests for distributed cluster execution"""

    def test_cluster_execution_returns_result(self):
        """Distributed cluster execution should return typed result"""
        bridge = SutartiBridge(cluster_execution_runtime={})
        bridge._initialized = True
        
        cluster_ir = {'id': 'cluster-1', 'nodes': []}
        input_data = {'config': {}}
        
        result = bridge.execute_distributed_cluster(
            cluster_ir,
            input_data,
            partition_id='partition-1',
            node_id='node-1',
        )
        
        assert isinstance(result, SutartiClusterExecutionResult)
        assert result.cluster_id == 'cluster-1'
        assert result.partition_id == 'partition-1'

    def test_cluster_execution_has_node_outputs(self):
        """Cluster result should include node outputs"""
        bridge = SutartiBridge(cluster_execution_runtime={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_cluster(
            {'id': 'c1'},
            {'input': 'data'},
            partition_id='p1',
            node_id='n1',
        )
        
        assert 'node_outputs' in dir(result)
        assert result.node_outputs is not None

    def test_cluster_execution_includes_provenance(self):
        """Cluster result should include provenance bundle"""
        bridge = SutartiBridge(cluster_execution_runtime={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_cluster(
            {'id': 'c1'},
            {},
            partition_id='p1',
            node_id='n1',
            trust_rank=6,
        )
        
        assert result.provenance_bundle['source_node_id'] == 'n1'
        assert result.provenance_bundle['source_partition_id'] == 'p1'
        assert result.provenance_bundle['source_trust_rank'] == 6


@pytest.mark.slow
class TestRegistryProjection:
    """Tests for registry projection via Sutarti"""

    def test_registry_projection_returns_typed_result(self):
        """Registry projection should return typed result"""
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        entries = {'e1': {'id': 'e1', 'type': 'model'}}
        version_vector = (1, 2, 3, 4)
        
        result = bridge.project_registry(
            entries,
            partition_id='partition-1',
            version_vector=version_vector,
        )
        
        assert isinstance(result, SutartiRegistryProjection)
        assert result.partition_id == 'partition-1'
        assert result.projected_entries == entries

    def test_registry_projection_computes_hash(self):
        """Registry projection should compute registry hash"""
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        result = bridge.project_registry(
            {'e1': {}},
            partition_id='p1',
            version_vector=(1, 2, 3, 4),
        )
        
        assert result.registry_hash is not None
        assert len(result.registry_hash) == 64  # SHA256 length

    def test_registry_projection_preserves_version_vector(self):
        """Registry projection should preserve version vector"""
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        vector = (5, 10, 15, 20)
        result = bridge.project_registry(
            {'e1': {}},
            partition_id='p1',
            version_vector=vector,
        )
        
        assert result.version_vector == vector


@pytest.mark.slow
class TestDistributedVerification:
    """Tests for distributed safety/verification via Sutarti"""

    def test_verification_with_valid_execution(self):
        """Verification should pass for valid execution"""
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        
        # Create a valid execution result
        bridge.persona_registry = {}
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {'input': 'test'},
            partition_id='p1',
            node_id='n1',
        )
        
        verification = bridge.verify_distributed_execution(result)
        assert verification.verified is True
        assert len(verification.violations) == 0

    def test_verification_checks_determinism(self):
        """Verification should validate determinism signature"""
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        # Verify with matching signature
        verification = bridge.verify_distributed_execution(
            result,
            replay_reference={'expected_signature': result.determinism_signature}
        )
        assert verification.determinism_gates_passed is True

    def test_verification_checks_envelope_consistency(self):
        """Verification should validate envelope consistency"""
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        verification = bridge.verify_distributed_execution(result)
        assert verification.envelope_consistency_verified is True

    def test_verification_checks_provenance(self):
        """Verification should validate provenance"""
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        verification = bridge.verify_distributed_execution(result)
        assert verification.provenance_valid is True


@pytest.mark.slow
class TestBridgeErrorHandling:
    """Tests for bridge error handling"""

    def test_uninitialized_bridge_raises_error_persona(self):
        """Uninitialized bridge should raise on persona execution"""
        bridge = SutartiBridge()
        
        with pytest.raises(RuntimeError):
            bridge.execute_distributed_persona(
                {'id': 'p1'},
                {},
                partition_id='p1',
                node_id='n1',
            )

    def test_uninitialized_bridge_raises_error_scena(self):
        """Uninitialized bridge should raise on scena execution"""
        bridge = SutartiBridge()
        
        with pytest.raises(RuntimeError):
            bridge.execute_distributed_scena(
                {'id': 's1'},
                {},
                partition_id='p1',
                node_id='n1',
            )

    def test_uninitialized_bridge_raises_error_cluster(self):
        """Uninitialized bridge should raise on cluster execution"""
        bridge = SutartiBridge()
        
        with pytest.raises(RuntimeError):
            bridge.execute_distributed_cluster(
                {'id': 'c1'},
                {},
                partition_id='p1',
                node_id='n1',
            )

    def test_missing_registry_hub_raises_on_projection(self):
        """Missing registry_hub should raise on projection"""
        bridge = SutartiBridge()
        bridge._initialized = True
        
        with pytest.raises(RuntimeError):
            bridge.project_registry(
                {'e1': {}},
                partition_id='p1',
                version_vector=(1, 2, 3, 4),
            )


@pytest.mark.slow
class TestBridgeIntegration:
    """Integration tests for bridge with execution engine (Phase 5)"""

    def test_bridge_can_be_instantiated_standalone(self):
        """Bridge should instantiate without ExecutionEngine"""
        bridge = SutartiBridge()
        assert bridge is not None

    def test_bridge_has_all_required_attributes(self):
        """Bridge should have all required attributes"""
        bridge = SutartiBridge()
        assert hasattr(bridge, 'execute_distributed_persona')
        assert hasattr(bridge, 'execute_distributed_scena')
        assert hasattr(bridge, 'execute_distributed_cluster')
        assert hasattr(bridge, 'project_registry')
        assert hasattr(bridge, 'verify_distributed_execution')

    def test_multiple_bridges_are_independent(self):
        """Multiple bridge instances should be independent"""
        bridge1 = SutartiBridge(persona_registry={'a': {}})
        bridge2 = SutartiBridge(persona_registry={'b': {}})
        
        bridge1._initialized = True
        
        assert bridge1.is_initialized()
        assert not bridge2.is_initialized()

    def test_bridge_preserves_configuration(self):
        """Bridge should preserve all configuration settings"""
        bridge = SutartiBridge(
            determinism_enforcement=False,
            envelope_propagation_enabled=False,
            registry_projection_enabled=False,
            distributed_verification_enabled=False,
        )
        
        assert bridge.determinism_enforcement is False
        assert bridge.envelope_propagation_enabled is False
        assert bridge.registry_projection_enabled is False
        assert bridge.distributed_verification_enabled is False
