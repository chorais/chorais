"""
Unit tests for unified Chorais-Sutarti registry projection (CEIT-2.7.0 Phase 5)
Tests: Distributed registry projection, consistency, version vectors, provenance
"""

import pytest


@pytest.mark.slow
class TestUnifiedRegistryProjection:
    """Tests for unified registry projection"""

    def test_registry_projection_basic(self):
        """Registry projection should work correctly"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        entries = {'e1': {'id': 'e1', 'type': 'model'}}
        vector = (1, 2, 3, 4)
        
        result = bridge.project_registry(
            entries,
            partition_id='p1',
            version_vector=vector,
        )
        
        assert result.projected_entries == entries
        assert result.partition_id == 'p1'

    def test_registry_hash_computation(self):
        """Registry hash should be computed correctly"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        entries = {'e1': {'data': 'test'}}
        
        result = bridge.project_registry(
            entries,
            partition_id='p1',
            version_vector=(1, 2, 3, 4),
        )
        
        assert result.registry_hash is not None
        assert len(result.registry_hash) == 64

    def test_registry_projection_id_generation(self):
        """Registry projection should generate unique IDs"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        entries = {'e1': {}}
        
        result1 = bridge.project_registry(
            entries, partition_id='p1', version_vector=(1, 2, 3, 4)
        )
        
        # Same entries should produce same projection ID
        result2 = bridge.project_registry(
            entries, partition_id='p1', version_vector=(1, 2, 3, 4)
        )
        
        assert result1.projection_id == result2.projection_id


@pytest.mark.slow
class TestRegistryVersionVectors:
    """Tests for registry version vector handling"""

    def test_version_vector_preservation(self):
        """Version vectors should be preserved"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        vectors = [
            (1, 0, 0, 0),
            (2, 1, 0, 0),
            (3, 2, 1, 0),
            (5, 3, 2, 1),
        ]
        
        for vector in vectors:
            result = bridge.project_registry(
                {'e1': {}},
                partition_id='p1',
                version_vector=vector,
            )
            assert result.version_vector == vector

    def test_version_vector_monotonicity(self):
        """Version vectors should support monotonicity checking"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        vector1 = (1, 0, 0, 0)
        vector2 = (2, 1, 0, 0)
        
        result1 = bridge.project_registry(
            {'e1': {}}, partition_id='p1', version_vector=vector1
        )
        result2 = bridge.project_registry(
            {'e1': {}}, partition_id='p1', version_vector=vector2
        )
        
        # Both should succeed
        assert result1.version_vector == vector1
        assert result2.version_vector == vector2


@pytest.mark.slow
class TestRegistryConsistency:
    """Tests for registry consistency across partitions"""

    def test_registry_consistency_same_entries(self):
        """Same entries should have same hash"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        entries = {'e1': {'type': 'model'}, 'e2': {'type': 'dataset'}}
        
        result1 = bridge.project_registry(
            entries, partition_id='p1', version_vector=(1, 1, 1, 1)
        )
        result2 = bridge.project_registry(
            entries, partition_id='p2', version_vector=(1, 1, 1, 1)
        )
        
        assert result1.registry_hash == result2.registry_hash

    def test_registry_consistency_different_partitions(self):
        """Different partitions should track separately"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        entries = {'e1': {}}
        
        result1 = bridge.project_registry(
            entries, partition_id='partition-1', version_vector=(1, 1, 1, 1)
        )
        result2 = bridge.project_registry(
            entries, partition_id='partition-2', version_vector=(1, 1, 1, 1)
        )
        
        assert result1.partition_id != result2.partition_id
        assert result1.registry_hash == result2.registry_hash  # Content is same


@pytest.mark.slow
class TestRegistryProvenance:
    """Tests for registry provenance tracking"""

    def test_registry_provenance_chain(self):
        """Registry should track provenance chain"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        result = bridge.project_registry(
            {'e1': {}},
            partition_id='partition-a',
            version_vector=(1, 2, 3, 4),
        )
        
        assert result.provenance_chain == ('partition-a',)

    def test_registry_trust_metadata(self):
        """Registry projection should include trust metadata"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        result = bridge.project_registry(
            {'e1': {}},
            partition_id='partition-x',
            version_vector=(1, 1, 1, 1),
        )
        
        assert 'trust_metadata' in dir(result)
        assert result.trust_metadata is not None


@pytest.mark.slow
class TestRegistryEntryTracking:
    """Tests for registry entry tracking"""

    def test_registry_single_entry(self):
        """Registry with single entry"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        entries = {'e1': {'name': 'entry1'}}
        
        result = bridge.project_registry(
            entries, partition_id='p1', version_vector=(1, 0, 0, 0)
        )
        
        assert len(result.projected_entries) == 1

    def test_registry_multiple_entries(self):
        """Registry with multiple entries"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        entries = {f'e{i}': {'id': f'e{i}'} for i in range(10)}
        
        result = bridge.project_registry(
            entries, partition_id='p1', version_vector=(10, 0, 0, 0)
        )
        
        assert len(result.projected_entries) == 10

    def test_registry_empty_entries(self):
        """Registry with no entries"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        result = bridge.project_registry(
            {}, partition_id='p1', version_vector=(0, 0, 0, 0)
        )
        
        assert len(result.projected_entries) == 0


@pytest.mark.slow
class TestRegistryDeterminism:
    """Tests for registry determinism"""

    def test_registry_deterministic_hash(self):
        """Registry hashes should be deterministic"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        entries = {'e1': {'a': 1, 'b': 2}, 'e2': {'x': 10}}
        
        result1 = bridge.project_registry(
            entries, partition_id='p1', version_vector=(1, 2, 3, 4)
        )
        result2 = bridge.project_registry(
            entries, partition_id='p1', version_vector=(1, 2, 3, 4)
        )
        
        assert result1.registry_hash == result2.registry_hash
        assert result1.projection_id == result2.projection_id

    def test_registry_order_independence(self):
        """Registry hash should be order-independent"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        # Create same entries in different order
        entries1 = {'a': {}, 'b': {}, 'c': {}}
        entries2 = {'c': {}, 'a': {}, 'b': {}}
        
        result1 = bridge.project_registry(
            entries1, partition_id='p1', version_vector=(3, 0, 0, 0)
        )
        result2 = bridge.project_registry(
            entries2, partition_id='p1', version_vector=(3, 0, 0, 0)
        )
        
        # Hashes should be same (canonical ordering)
        assert result1.registry_hash == result2.registry_hash
