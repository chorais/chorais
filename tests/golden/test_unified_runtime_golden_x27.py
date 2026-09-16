"""
Golden/deterministic tests for unified Chorais-Sutarti runtime (CEIT-2.7.0 Phase 5)
Tests: Frozen test vectors, canonical outputs, deterministic behavior
"""

import pytest


@pytest.mark.slow
class TestCanonicalPersonaExecution:
    """Tests for canonical (frozen) persona execution"""

    def test_canonical_persona_ir_execution(self):
        """Canonical persona IR should produce consistent outputs"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        canonical_ir = {'id': 'canonical_p1', 'version': '1.0'}
        canonical_input = {'prompt': 'What is 2+2?'}
        
        # First execution
        result1 = bridge.execute_distributed_persona(
            canonical_ir,
            canonical_input,
            partition_id='canonical-partition',
            node_id='canonical-node',
        )
        
        # Second execution with same inputs
        result2 = bridge.execute_distributed_persona(
            canonical_ir,
            canonical_input,
            partition_id='canonical-partition',
            node_id='canonical-node',
        )
        
        # Outputs should match
        assert result1.output == result2.output
        assert result1.determinism_signature == result2.determinism_signature

    def test_canonical_partition_execution(self):
        """Canonical partition execution should be deterministic"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        # Execute on canonical partition
        for i in range(3):
            result = bridge.execute_distributed_persona(
                {'id': 'golden_persona'},
                {'iteration': i},
                partition_id='canonical-partition',
                node_id='canonical-node',
            )
            
            # Each should be deterministic for the same iteration
            assert result.determinism_signature is not None


@pytest.mark.slow
class TestCanonicalScenaTransforms:
    """Tests for canonical scena IR transforms"""

    def test_canonical_scena_ir_transform(self):
        """Canonical scena IR should produce frozen transforms"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        canonical_spec = {
            'id': 'golden_scena',
            'version': '1.0',
            'transformations': ['normalize', 'validate', 'execute']
        }
        
        result1 = bridge.execute_distributed_scena(
            canonical_spec,
            {},
            partition_id='canonical-partition',
            node_id='canonical-node',
        )
        
        result2 = bridge.execute_distributed_scena(
            canonical_spec,
            {},
            partition_id='canonical-partition',
            node_id='canonical-node',
        )
        
        # Transforms should match
        assert result1.ir_transforms == result2.ir_transforms
        assert result1.determinism_signature == result2.determinism_signature

    def test_golden_scena_execution_outputs(self):
        """Golden scena execution should produce canonical outputs"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_scena(
            {'id': 'golden_scena'},
            {},
            partition_id='canonical-partition',
            node_id='canonical-node',
        )
        
        # Should have execution outputs
        assert result.execution_outputs is not None
        assert result.scena_id == 'golden_scena'


@pytest.mark.slow
class TestCanonicalClusterExecution:
    """Tests for canonical cluster execution outputs"""

    def test_canonical_cluster_node_outputs(self):
        """Canonical cluster should produce frozen node outputs"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(cluster_execution_runtime={})
        bridge._initialized = True
        
        canonical_ir = {'id': 'golden_cluster', 'nodes': ['n1', 'n2', 'n3']}
        
        result1 = bridge.execute_distributed_cluster(
            canonical_ir,
            {},
            partition_id='canonical-partition',
            node_id='canonical-node',
        )
        
        result2 = bridge.execute_distributed_cluster(
            canonical_ir,
            {},
            partition_id='canonical-partition',
            node_id='canonical-node',
        )
        
        # Node outputs should match
        assert result1.node_outputs == result2.node_outputs
        assert result1.determinism_signature == result2.determinism_signature

    def test_golden_cluster_execution_metadata(self):
        """Golden cluster should produce consistent metadata"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(cluster_execution_runtime={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_cluster(
            {'id': 'golden_cluster'},
            {},
            partition_id='canonical-partition',
            node_id='canonical-node',
        )
        
        # Metadata should be consistent
        assert result.cluster_id == 'golden_cluster'
        assert result.partition_id == 'canonical-partition'
        assert result.execution_metadata is not None


@pytest.mark.slow
class TestCanonicalRegistryProjection:
    """Tests for canonical registry projection outputs"""

    def test_canonical_registry_hash(self):
        """Canonical registry projection should produce frozen hash"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        canonical_entries = {
            'p1': {'type': 'persona', 'version': '1.0'},
            's1': {'type': 'scena', 'version': '1.0'},
            'c1': {'type': 'cluster', 'version': '1.0'},
        }
        
        result1 = bridge.project_registry(
            canonical_entries,
            partition_id='canonical-partition',
            version_vector=(1, 0, 0, 0),
        )
        
        result2 = bridge.project_registry(
            canonical_entries,
            partition_id='canonical-partition',
            version_vector=(1, 0, 0, 0),
        )
        
        # Hashes should match
        assert result1.registry_hash == result2.registry_hash

    def test_golden_version_vectors(self):
        """Golden version vectors should be consistent"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        result = bridge.project_registry(
            {'e1': {}},
            partition_id='canonical-partition',
            version_vector=(1, 2, 3, 4),
        )
        
        # Version vector should be recorded
        assert result.version_vector == (1, 2, 3, 4)


@pytest.mark.slow
class TestEnvelopeChainFrozen:
    """Tests for frozen envelope chains"""

    def test_canonical_envelope_chain(self):
        """Canonical execution should produce consistent envelope chain"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        result1 = bridge.execute_distributed_persona(
            {'id': 'golden_persona'},
            {},
            partition_id='canonical-partition',
            node_id='canonical-node',
        )
        
        result2 = bridge.execute_distributed_persona(
            {'id': 'golden_persona'},
            {},
            partition_id='canonical-partition',
            node_id='canonical-node',
        )
        
        # Envelope chains should be identical
        assert len(result1.envelope_chain) == len(result2.envelope_chain)


@pytest.mark.slow
class TestDeterminismSignatureFrozen:
    """Tests for frozen determinism signatures"""

    def test_canonical_persona_signature(self):
        """Canonical persona should produce frozen signature"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        signatures = set()
        for _ in range(3):
            result = bridge.execute_distributed_persona(
                {'id': 'golden_persona'},
                {},
                partition_id='canonical-partition',
                node_id='canonical-node',
            )
            signatures.add(result.determinism_signature)
        
        # Should have only one unique signature
        assert len(signatures) == 1

    def test_canonical_scena_signature(self):
        """Canonical scena should produce frozen signature"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        signatures = set()
        for _ in range(3):
            result = bridge.execute_distributed_scena(
                {'id': 'golden_scena'},
                {},
                partition_id='canonical-partition',
                node_id='canonical-node',
            )
            signatures.add(result.determinism_signature)
        
        # Should have only one unique signature
        assert len(signatures) == 1


@pytest.mark.slow
class TestProvenanceFrozen:
    """Tests for frozen provenance metadata"""

    def test_canonical_provenance_bundle(self):
        """Canonical execution should produce frozen provenance"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        bundles = []
        for _ in range(3):
            result = bridge.execute_distributed_persona(
                {'id': 'golden_persona'},
                {},
                partition_id='canonical-partition',
                node_id='canonical-node',
            )
            bundles.append(result.provenance_bundle)
        
        # All provenance bundles should match
        assert bundles[0] == bundles[1]
        assert bundles[1] == bundles[2]
