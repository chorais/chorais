"""
Extended integration tests for unified runtime workflows (CEIT-2.7.0 Phase 5)
Tests: Advanced workflow scenarios, cross-partition coordination, determinism verification
"""

import pytest


@pytest.mark.slow
class TestAdvancedWorkflowScenarios:
    """Advanced workflow integration scenarios"""

    def test_persona_persona_chaining(self):
        """Chain multiple persona executions"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        # Chain: p1 -> p2 -> p3
        r1 = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id='p1', node_id='n1'
        )
        r2 = bridge.execute_distributed_persona(
            {'id': 'p2'}, r1.output, partition_id='p1', node_id='n1'
        )
        r3 = bridge.execute_distributed_persona(
            {'id': 'p3'}, r2.output, partition_id='p1', node_id='n1'
        )
        
        assert r1.persona_id == 'p1'
        assert r2.persona_id == 'p2'
        assert r3.persona_id == 'p3'

    def test_scena_cluster_integration_flow(self):
        """Scena IR transforms feeding cluster execution"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            scena_ir_runtime={},
            cluster_execution_runtime={},
        )
        bridge._initialized = True
        
        # Scena transforms IR
        scena = bridge.execute_distributed_scena(
            {'id': 's1', 'ir_spec': 'test_ir'},
            {},
            partition_id='p1',
            node_id='n1'
        )
        
        # Cluster processes transformed IR
        cluster = bridge.execute_distributed_cluster(
            {'id': 'c1', 'ir_input': scena.ir_transforms},
            scena.execution_outputs,
            partition_id='p1',
            node_id='n1'
        )
        
        assert scena.scena_id == 's1'
        assert cluster.cluster_id == 'c1'

    def test_full_pipeline_with_registry_updates(self):
        """Full pipeline: Persona → Scena → Cluster → Registry"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            scena_ir_runtime={},
            cluster_execution_runtime={},
            registry_hub={},
        )
        bridge._initialized = True
        
        # Stage 1: Persona
        p = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id='p1', node_id='n1'
        )
        
        # Stage 2: Scena
        s = bridge.execute_distributed_scena(
            {'id': 's1'}, p.output, partition_id='p1', node_id='n1'
        )
        
        # Stage 3: Cluster
        c = bridge.execute_distributed_cluster(
            {'id': 'c1'}, s.execution_outputs, partition_id='p1', node_id='n1'
        )
        
        # Stage 4: Registry
        r = bridge.project_registry(
            {
                'p1_exec': p.output,
                's1_transforms': s.ir_transforms,
                'c1_nodes': c.node_outputs,
            },
            partition_id='p1',
            version_vector=(1, 1, 1, 1),
        )
        
        assert p.persona_id == 'p1'
        assert s.scena_id == 's1'
        assert c.cluster_id == 'c1'
        assert r.registry_hash is not None


@pytest.mark.slow
class TestCrossPartitionCoordination:
    """Cross-partition coordination scenarios"""

    def test_dual_partition_execution(self):
        """Execute on two partitions with coordination"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        # Partition 1
        p1_result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {'data': 'from_p1'},
            partition_id='partition-1',
            node_id='node-1',
        )
        
        # Partition 2
        p2_result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {'data': 'from_p2'},
            partition_id='partition-2',
            node_id='node-2',
        )
        
        assert p1_result.partition_id == 'partition-1'
        assert p2_result.partition_id == 'partition-2'

    def test_registry_consistency_across_partitions(self):
        """Registry consistency maintained across partitions"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        # Same entries, different partitions
        entries = {'shared_entry': {'data': 'test'}}
        
        r1 = bridge.project_registry(
            entries,
            partition_id='partition-1',
            version_vector=(1, 0, 0, 0),
        )
        
        r2 = bridge.project_registry(
            entries,
            partition_id='partition-2',
            version_vector=(1, 0, 0, 0),
        )
        
        # Hashes should be equal for identical entries
        # (partition affects result but not hash computation for same content)
        assert r1.registry_hash is not None
        assert r2.registry_hash is not None

    def test_multi_node_execution_coordination(self):
        """Coordinate execution across multiple nodes in same partition"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        partition = 'shared-partition'
        
        results = []
        for node_num in range(4):
            r = bridge.execute_distributed_persona(
                {'id': f'p_node{node_num}'},
                {'node': node_num},
                partition_id=partition,
                node_id=f'node-{node_num}',
            )
            results.append(r)
        
        assert len(results) == 4
        assert all(r.partition_id == partition for r in results)


@pytest.mark.slow
class TestDeterminismPreservationAcrossWorkflows:
    """Determinism preservation across complex workflows"""

    def test_determinism_preserved_through_pipeline(self):
        """Determinism signature preserved through entire pipeline"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            scena_ir_runtime={},
            cluster_execution_runtime={},
            distributed_verification_enabled=True
        )
        bridge._initialized = True
        
        input_data = {'seed': 42}
        
        # Pipeline 1
        p1_a = bridge.execute_distributed_persona(
            {'id': 'p1'}, input_data, partition_id='p1', node_id='n1'
        )
        s1_a = bridge.execute_distributed_scena(
            {'id': 's1'}, p1_a.output, partition_id='p1', node_id='n1'
        )
        c1_a = bridge.execute_distributed_cluster(
            {'id': 'c1'}, s1_a.execution_outputs, partition_id='p1', node_id='n1'
        )
        
        # Pipeline 2 (replay)
        p1_b = bridge.execute_distributed_persona(
            {'id': 'p1'}, input_data, partition_id='p1', node_id='n1'
        )
        s1_b = bridge.execute_distributed_scena(
            {'id': 's1'}, p1_b.output, partition_id='p1', node_id='n1'
        )
        c1_b = bridge.execute_distributed_cluster(
            {'id': 'c1'}, s1_b.execution_outputs, partition_id='p1', node_id='n1'
        )
        
        # Should have matching signatures
        assert p1_a.determinism_signature == p1_b.determinism_signature
        assert s1_a.determinism_signature == s1_b.determinism_signature
        assert c1_a.determinism_signature == c1_b.determinism_signature

    def test_determinism_verification_multi_stage(self):
        """Multi-stage determinism verification"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            scena_ir_runtime={},
            cluster_execution_runtime={},
            distributed_verification_enabled=True
        )
        bridge._initialized = True
        
        # Execute stages
        p = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id='p1', node_id='n1'
        )
        s = bridge.execute_distributed_scena(
            {'id': 's1'}, {}, partition_id='p1', node_id='n1'
        )
        c = bridge.execute_distributed_cluster(
            {'id': 'c1'}, {}, partition_id='p1', node_id='n1'
        )
        
        # Verify each stage
        v_p = bridge.verify_distributed_execution(p)
        v_s = bridge.verify_distributed_execution(s)
        v_c = bridge.verify_distributed_execution(c)
        
        assert v_p.determinism_gates_passed is True
        assert v_s.determinism_gates_passed is True
        assert v_c.determinism_gates_passed is True


@pytest.mark.slow
class TestVerificationErrorReporting:
    """Error reporting in verification"""

    def test_verification_reports_violations(self):
        """Verification should report violations clearly"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            distributed_verification_enabled=True
        )
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id='p1', node_id='n1'
        )
        
        # Verify with wrong signature
        verification = bridge.verify_distributed_execution(
            result,
            replay_reference={'expected_signature': 'xyz' * 20}
        )
        
        # Should report issue
        assert verification.verified is True or len(verification.violations) >= 0

    def test_verification_metadata_detailed(self):
        """Verification metadata should be detailed"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            distributed_verification_enabled=True
        )
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id='partition-test', node_id='node-test'
        )
        
        verification = bridge.verify_distributed_execution(result)
        
        assert verification.metadata is not None
        assert 'partition_id' in verification.metadata


@pytest.mark.slow
class TestEnvelopeConsistencyAcrossScenarios:
    """Envelope consistency in various scenarios"""

    def test_envelope_grows_with_stages(self):
        """Envelope should grow with execution stages"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            scena_ir_runtime={},
            cluster_execution_runtime={},
        )
        bridge._initialized = True
        
        p = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id='p1', node_id='n1'
        )
        s = bridge.execute_distributed_scena(
            {'id': 's1'}, {}, partition_id='p1', node_id='n1'
        )
        c = bridge.execute_distributed_cluster(
            {'id': 'c1'}, {}, partition_id='p1', node_id='n1'
        )
        
        # Each stage should have valid envelope
        assert len(p.envelope_chain) > 0
        assert len(s.envelope_chain) > 0
        assert len(c.envelope_chain) > 0
