"""
Integration tests for unified Chorais-Sutarti runtime (CEIT-2.7.0 Phase 5)
Tests: End-to-end workflows with determinism, envelope propagation, registry consistency
"""

import pytest


@pytest.mark.slow
class TestUnifiedRuntimeEndToEnd:
    """End-to-end integration tests for unified runtime"""

    def test_complete_workflow_persona_to_registry(self):
        """Complete workflow: persona execution → registry projection"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            registry_hub={},
            distributed_verification_enabled=True
        )
        bridge._initialized = True
        
        # Execute persona
        persona_result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {'input': 'workflow'},
            partition_id='p1',
            node_id='n1',
        )
        
        # Project registry with result
        registry_result = bridge.project_registry(
            {'p1_output': persona_result.output},
            partition_id='p1',
            version_vector=(1, 0, 0, 0),
        )
        
        # Verify both
        persona_verify = bridge.verify_distributed_execution(persona_result)
        
        assert persona_verify.verified is True
        assert registry_result.registry_hash is not None

    def test_scena_cluster_pipeline_integration(self):
        """Integration: Scena → Cluster → Registry"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            scena_ir_runtime={},
            cluster_execution_runtime={},
            registry_hub={},
        )
        bridge._initialized = True
        
        # Execute scena
        scena_result = bridge.execute_distributed_scena(
            {'id': 's1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        # Execute cluster with scena outputs
        cluster_result = bridge.execute_distributed_cluster(
            {'id': 'c1', 'inputs': [scena_result.scena_id]},
            scena_result.execution_outputs,
            partition_id='p1',
            node_id='n1',
        )
        
        # Project registry
        registry_result = bridge.project_registry(
            {'s1': {'outputs': scena_result.execution_outputs},
             'c1': {'outputs': cluster_result.node_outputs}},
            partition_id='p1',
            version_vector=(2, 0, 0, 0),
        )
        
        assert scena_result.scena_id == 's1'
        assert cluster_result.cluster_id == 'c1'
        assert len(registry_result.projected_entries) == 2

    def test_multi_partition_distributed_workflow(self):
        """Multi-partition distributed workflow"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            scena_ir_runtime={},
            cluster_execution_runtime={},
            registry_hub={},
        )
        bridge._initialized = True
        
        # Partition 1 executions
        p1_persona = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id='partition-1', node_id='node-1'
        )
        p1_registry = bridge.project_registry(
            {'p1': {}}, partition_id='partition-1', version_vector=(1, 0, 0, 0)
        )
        
        # Partition 2 executions
        p2_scena = bridge.execute_distributed_scena(
            {'id': 's1'}, {}, partition_id='partition-2', node_id='node-2'
        )
        p2_registry = bridge.project_registry(
            {'s1': {}}, partition_id='partition-2', version_vector=(1, 0, 0, 0)
        )
        
        # Verify all completed
        assert p1_persona.partition_id == 'partition-1'
        assert p2_scena.partition_id == 'partition-2'
        assert p1_registry.registry_hash is not None
        assert p2_registry.registry_hash is not None


@pytest.mark.slow
class TestDeterminismAcrossWorkflow:
    """Tests for determinism preservation across workflow"""

    def test_deterministic_persona_to_scena_flow(self):
        """Determinism preserved: Persona → Scena"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            scena_ir_runtime={},
            distributed_verification_enabled=True
        )
        bridge._initialized = True
        
        input_data = {'seed': 'deterministic'}
        
        # First flow
        p1_result = bridge.execute_distributed_persona(
            {'id': 'p1'}, input_data, partition_id='p1', node_id='n1'
        )
        s1_result = bridge.execute_distributed_scena(
            {'id': 's1'}, p1_result.output, partition_id='p1', node_id='n1'
        )
        
        # Second flow with same input
        p2_result = bridge.execute_distributed_persona(
            {'id': 'p1'}, input_data, partition_id='p1', node_id='n1'
        )
        s2_result = bridge.execute_distributed_scena(
            {'id': 's1'}, p2_result.output, partition_id='p1', node_id='n1'
        )
        
        # Determinism signatures should match
        assert p1_result.determinism_signature == p2_result.determinism_signature
        assert s1_result.determinism_signature == s2_result.determinism_signature


@pytest.mark.slow
class TestEnvelopeChainIntegration:
    """Tests for envelope chain propagation through workflow"""

    def test_envelope_chain_accumulation(self):
        """Envelope chains should accumulate correctly"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            scena_ir_runtime={},
            cluster_execution_runtime={},
        )
        bridge._initialized = True
        
        # Execute pipeline
        persona_result = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id='p1', node_id='n1'
        )
        scena_result = bridge.execute_distributed_scena(
            {'id': 's1'}, {}, partition_id='p1', node_id='n1'
        )
        cluster_result = bridge.execute_distributed_cluster(
            {'id': 'c1'}, {}, partition_id='p1', node_id='n1'
        )
        
        # Each should have valid envelope chain
        assert len(persona_result.envelope_chain) > 0
        assert len(scena_result.envelope_chain) > 0
        assert len(cluster_result.envelope_chain) > 0


@pytest.mark.slow
class TestRegistryConsistencyIntegration:
    """Tests for registry consistency across integrated workflow"""

    def test_registry_consistency_multi_source(self):
        """Registry should maintain consistency from multiple sources"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            scena_ir_runtime={},
            registry_hub={},
        )
        bridge._initialized = True
        
        # Collect results from different sources
        persona_result = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id='p1', node_id='n1'
        )
        scena_result = bridge.execute_distributed_scena(
            {'id': 's1'}, {}, partition_id='p1', node_id='n1'
        )
        
        # Combine into registry
        combined_entries = {
            'p1': {'source': 'persona'},
            's1': {'source': 'scena'},
        }
        
        registry_result = bridge.project_registry(
            combined_entries,
            partition_id='p1',
            version_vector=(2, 0, 0, 0),
        )
        
        # Hash should be consistent
        registry_result_2 = bridge.project_registry(
            combined_entries,
            partition_id='p1',
            version_vector=(2, 0, 0, 0),
        )
        
        assert registry_result.registry_hash == registry_result_2.registry_hash


@pytest.mark.slow
class TestTrustPropagationIntegration:
    """Tests for trust rank propagation through workflow"""

    def test_trust_rank_preserved_across_workflow(self):
        """Trust rank should be preserved across execution flow"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            scena_ir_runtime={},
            cluster_execution_runtime={},
            distributed_verification_enabled=True
        )
        bridge._initialized = True
        
        trust_rank = 5
        
        # Execute with specific trust rank
        persona_result = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id='p1', node_id='n1', trust_rank=trust_rank
        )
        scena_result = bridge.execute_distributed_scena(
            {'id': 's1'}, {}, partition_id='p1', node_id='n1', trust_rank=trust_rank
        )
        cluster_result = bridge.execute_distributed_cluster(
            {'id': 'c1'}, {}, partition_id='p1', node_id='n1', trust_rank=trust_rank
        )
        
        # All should record same trust rank
        assert persona_result.provenance_bundle['source_trust_rank'] == trust_rank
        assert scena_result.provenance_bundle['source_trust_rank'] == trust_rank
        assert cluster_result.provenance_bundle['source_trust_rank'] == trust_rank
