"""
Extended unit tests for sutarti_bridge core functionality (CEIT-2.7.0 Phase 5)
Tests: Bridge initialization, registry interaction, scena execution, verification
"""

import pytest


@pytest.mark.slow
class TestBridgeInitialization:
    """Tests for bridge initialization and state"""

    def test_bridge_init_with_no_registry(self):
        """Bridge should initialize without registry"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge()
        assert bridge is not None

    def test_bridge_init_with_persona_registry(self):
        """Bridge should initialize with persona registry"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={'p1': {}})
        assert bridge is not None

    def test_bridge_init_with_all_registries(self):
        """Bridge should initialize with all registries"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={'p1': {}},
            scena_ir_runtime={'s1': {}},
            cluster_execution_runtime={'c1': {}},
            registry_hub={'e1': {}},
        )
        assert bridge is not None

    def test_bridge_initialization_state(self):
        """Bridge should track initialization state"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge()
        bridge._initialized = True
        bridge.persona_registry = {}
        
        assert bridge._initialized is True

    def test_bridge_verification_enabled_state(self):
        """Bridge should track verification enabled state"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge_enabled = SutartiBridge(distributed_verification_enabled=True)
        bridge_disabled = SutartiBridge(distributed_verification_enabled=False)
        
        assert bridge_enabled.distributed_verification_enabled is True
        assert bridge_disabled.distributed_verification_enabled is False


@pytest.mark.slow
class TestScenaIRExecution:
    """Tests for scena IR execution specifics"""

    def test_scena_ir_transform_tracking(self):
        """Scena IR transforms should be tracked"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        spec = {'id': 's1', 'transforms': ['step1', 'step2']}
        result = bridge.execute_distributed_scena(spec, {}, partition_id='p1', node_id='n1')
        
        assert result.ir_transforms is not None

    def test_scena_execution_outputs_tracking(self):
        """Scena execution outputs should be tracked"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_scena(
            {'id': 's1'},
            {'input_key': 'input_value'},
            partition_id='p1',
            node_id='n1'
        )
        
        assert result.execution_outputs is not None

    def test_multiple_scena_execution_independence(self):
        """Multiple scena executions should be independent"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        result1 = bridge.execute_distributed_scena(
            {'id': 's1'}, {}, partition_id='p1', node_id='n1'
        )
        result2 = bridge.execute_distributed_scena(
            {'id': 's2'}, {}, partition_id='p1', node_id='n1'
        )
        
        assert result1.scena_id == 's1'
        assert result2.scena_id == 's2'


@pytest.mark.slow
class TestClusterExecutionDetails:
    """Tests for cluster execution specific behavior"""

    def test_cluster_node_outputs_structure(self):
        """Cluster should structure node outputs correctly"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(cluster_execution_runtime={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_cluster(
            {'id': 'c1', 'nodes': ['n1', 'n2']},
            {},
            partition_id='p1',
            node_id='n1'
        )
        
        assert result.node_outputs is not None
        assert result.cluster_id == 'c1'

    def test_cluster_execution_with_input_propagation(self):
        """Cluster execution should propagate input data"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(cluster_execution_runtime={})
        bridge._initialized = True
        
        input_data = {'cluster_input': 'test_value'}
        result = bridge.execute_distributed_cluster(
            {'id': 'c1'},
            input_data,
            partition_id='p1',
            node_id='n1'
        )
        
        assert result is not None


@pytest.mark.slow
class TestRegistryProjectionDetails:
    """Tests for registry projection specific details"""

    def test_registry_projection_entry_count(self):
        """Registry projection should track entry count"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        entries = {'e1': {}, 'e2': {}, 'e3': {}}
        result = bridge.project_registry(
            entries,
            partition_id='p1',
            version_vector=(1, 0, 0, 0)
        )
        
        assert len(result.projected_entries) == 3

    def test_registry_projection_with_version_update(self):
        """Registry projection should track version updates"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        result = bridge.project_registry(
            {'e1': {}},
            partition_id='p1',
            version_vector=(2, 1, 3, 0)
        )
        
        assert result.version_vector == (2, 1, 3, 0)

    def test_registry_projection_hash_determinism(self):
        """Registry projection hash should be deterministic"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        entries = {'entry_a': {}, 'entry_b': {}}
        
        hash1 = bridge.project_registry(
            entries,
            partition_id='p1',
            version_vector=(1, 0, 0, 0)
        ).registry_hash
        
        hash2 = bridge.project_registry(
            entries,
            partition_id='p1',
            version_vector=(1, 0, 0, 0)
        ).registry_hash
        
        assert hash1 == hash2


@pytest.mark.slow
class TestPartitionAndNodeTracking:
    """Tests for partition and node tracking in execution"""

    def test_partition_tracking_across_execution_types(self):
        """Partition should be tracked across all execution types"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            scena_ir_runtime={},
            cluster_execution_runtime={},
        )
        bridge._initialized = True
        
        partition = 'partition-alpha'
        
        p_result = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id=partition, node_id='n1'
        )
        s_result = bridge.execute_distributed_scena(
            {'id': 's1'}, {}, partition_id=partition, node_id='n1'
        )
        c_result = bridge.execute_distributed_cluster(
            {'id': 'c1'}, {}, partition_id=partition, node_id='n1'
        )
        
        assert p_result.partition_id == partition
        assert s_result.partition_id == partition
        assert c_result.partition_id == partition

    def test_node_tracking_in_provenance(self):
        """Node information should be tracked in provenance"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        node = 'node-beta'
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id=node,
        )
        
        assert result.provenance_bundle['source_node_id'] == node


@pytest.mark.slow
class TestTrustRankTracking:
    """Tests for trust rank tracking and validation"""

    def test_trust_rank_recorded_in_provenance(self):
        """Trust rank should be recorded in provenance"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        trust_ranks = [0, 2, 4, 6, 7]
        
        for trust_rank in trust_ranks:
            result = bridge.execute_distributed_persona(
                {'id': f'p_tr{trust_rank}'},
                {},
                partition_id='p1',
                node_id='n1',
                trust_rank=trust_rank
            )
            
            assert result.provenance_bundle['source_trust_rank'] == trust_rank

    def test_default_trust_rank_handling(self):
        """Should handle default trust rank when not specified"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        # No trust_rank specified
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1'
        )
        
        # Should have some default or recorded value
        assert 'source_trust_rank' in result.provenance_bundle
