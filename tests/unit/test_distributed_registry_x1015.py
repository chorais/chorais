"""
CIET-2.10.1.5 — Distributed Registry Lock

Comprehensive test suite for distributed registry determinism validation.
Tests 3+ nodes (Node A, B, C) across 6 determinism categories.

Author: Zed (Chorais Architect)
Date: 2026-08-25
"""

import json
import hashlib
import pytest
from typing import Dict, List, Tuple, Any
from copy import deepcopy

from ensemble.personas.loader import PersonaBundleLoader
from ensemble.scena_library.loader import ScenaLibraryLoader
from ensemble.providers.loader import ProviderBundleLoader


def canonical_hash(data: Any) -> str:
    """Compute SHA256 canonical hash of JSON-serializable data."""
    json_str = json.dumps(data, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(json_str.encode()).hexdigest()


class SimulatedDistributedNode:
    """Simulates a single node in the distributed registry cluster."""
    
    def __init__(self, node_id: str):
        self.node_id = node_id
        self.logical_timestamp = 0
        self.persona_registry = {}
        self.scena_registry = {}
        self.provider_registry = {}
        self.runtime_registry = {}
        self.snapshot_history = []
        self.propagation_log = []
        self.conflict_log = []
        
    def load_registries(self):
        """Load all registries from fresh loaders (simulates cold start)."""
        # Persona registry
        persona_loader = PersonaBundleLoader()
        persona_loader.load()
        for persona_id in persona_loader.list_persona_ids():
            # Store minimal metadata for determinism testing
            self.persona_registry[persona_id] = {
                'persona_id': persona_id,
            }
        
        # Scena registry (simplified: store template IDs)
        scena_loader = ScenaLibraryLoader()
        scena_loader.load()
        for library_id in scena_loader.list_library_ids():
            templates = {}
            for template_id in scena_loader.list_template_ids():
                # For this test, we just track template existence
                templates[template_id] = {'template_id': template_id}
            self.scena_registry[library_id] = {
                'library_id': library_id,
                'templates': templates,
            }
        
        # Provider registry
        provider_loader = ProviderBundleLoader()
        provider_loader.load()
        for provider_id in provider_loader.list_provider_ids():
            self.provider_registry[provider_id] = {
                'provider_id': provider_id,
            }
        
        # Runtime registry (empty on init; populated by merge)
        self.runtime_registry = {}
    
    def increment_logical_timestamp(self) -> int:
        """Increment logical clock and return new value."""
        self.logical_timestamp += 1
        return self.logical_timestamp
    
    def create_snapshot(self) -> Dict[str, Any]:
        """Create deterministic snapshot of all registries."""
        snapshot_data = {
            'node_id': self.node_id,
            'logical_timestamp': self.increment_logical_timestamp(),
            'persona_registry': dict(sorted(self.persona_registry.items())),
            'scena_registry': dict(sorted(self.scena_registry.items())),
            'provider_registry': dict(sorted(self.provider_registry.items())),
            'runtime_registry': dict(sorted(self.runtime_registry.items())),
        }
        
        # Compute canonical hash
        canonical = canonical_hash(snapshot_data)
        
        snapshot = {
            'snapshot_id': canonical[:16],
            'data': snapshot_data,
            'canonical_hash': canonical,
        }
        
        self.snapshot_history.append(snapshot)
        return snapshot
    
    def merge_snapshot(self, remote_snapshot: Dict[str, Any]) -> Dict[str, str]:
        """Merge remote snapshot deterministically."""
        remote_data = remote_snapshot['data']
        
        # Merge persona registry (union, sorted)
        merged_persona = {**self.persona_registry, **remote_data['persona_registry']}
        merged_persona = dict(sorted(merged_persona.items()))
        
        # Merge scena registry (union, sorted)
        merged_scena = {**self.scena_registry, **remote_data['scena_registry']}
        merged_scena = dict(sorted(merged_scena.items()))
        
        # Merge provider registry (union, sorted)
        merged_provider = {**self.provider_registry, **remote_data['provider_registry']}
        merged_provider = dict(sorted(merged_provider.items()))
        
        # Merge runtime registry (last-write-wins by logical_timestamp + node_id)
        merged_runtime = self._merge_runtime_registry(
            self.runtime_registry,
            remote_data['runtime_registry']
        )
        
        # Update local state
        self.persona_registry = merged_persona
        self.scena_registry = merged_scena
        self.provider_registry = merged_provider
        self.runtime_registry = merged_runtime
        
        # Compute merge hash
        merge_data = {
            'merged_persona': merged_persona,
            'merged_scena': merged_scena,
            'merged_provider': merged_provider,
            'merged_runtime': merged_runtime,
        }
        
        return {
            'merge_hash': canonical_hash(merge_data),
            'merge_data': merge_data,
        }
    
    def _merge_runtime_registry(self, local: Dict, remote: Dict) -> Dict:
        """Merge runtime registries using last-write-wins with logical clock."""
        merged = {}
        
        # Process local entries
        for key, value in local.items():
            merged[key] = value
        
        # Process remote entries
        for key, remote_value in remote.items():
            if key not in merged:
                merged[key] = remote_value
            else:
                # Compare by (logical_timestamp, node_id)
                local_value = merged[key]
                local_order = (
                    local_value.get('logical_timestamp', 0),
                    local_value.get('node_id', '')
                )
                remote_order = (
                    remote_value.get('logical_timestamp', 0),
                    remote_value.get('node_id', '')
                )
                
                if remote_order > local_order:
                    merged[key] = remote_value
        
        return dict(sorted(merged.items()))
    
    def lookup_persona(self, persona_id: str) -> Dict[str, Any]:
        """Deterministic persona lookup."""
        if persona_id in self.persona_registry:
            return {
                'found': True,
                'persona_id': persona_id,
                'metadata': self.persona_registry[persona_id],
                'source_node': self.node_id,
            }
        else:
            return {
                'found': False,
                'persona_id': persona_id,
                'error': 'NOT_FOUND',
                'source_node': self.node_id,
            }
    
    def lookup_scena(self, library_id: str, template_id: str) -> Dict[str, Any]:
        """Deterministic scena lookup."""
        if library_id in self.scena_registry:
            library_data = self.scena_registry[library_id]
            if template_id in library_data.get('templates', {}):
                return {
                    'found': True,
                    'library_id': library_id,
                    'template_id': template_id,
                    'definition': library_data['templates'][template_id],
                    'source_node': self.node_id,
                }
        
        return {
            'found': False,
            'library_id': library_id,
            'template_id': template_id,
            'error': 'NOT_FOUND',
            'source_node': self.node_id,
        }
    
    def lookup_provider(self, provider_id: str) -> Dict[str, Any]:
        """Deterministic provider lookup."""
        if provider_id in self.provider_registry:
            return {
                'found': True,
                'provider_id': provider_id,
                'metadata': self.provider_registry[provider_id],
                'source_node': self.node_id,
            }
        else:
            return {
                'found': False,
                'provider_id': provider_id,
                'error': 'NOT_FOUND',
                'source_node': self.node_id,
            }
    
    def lookup_runtime(self, executor_id: str) -> Dict[str, Any]:
        """Deterministic runtime lookup."""
        if executor_id in self.runtime_registry:
            return {
                'found': True,
                'executor_id': executor_id,
                'state': self.runtime_registry[executor_id],
                'source_node': self.node_id,
            }
        else:
            return {
                'found': False,
                'executor_id': executor_id,
                'error': 'NOT_FOUND',
                'source_node': self.node_id,
            }
    
    def get_all_canonical_hashes(self) -> Dict[str, str]:
        """Collect all canonical hashes for this node."""
        return {
            'persona_hash': canonical_hash(dict(sorted(self.persona_registry.items()))),
            'scena_hash': canonical_hash(dict(sorted(self.scena_registry.items()))),
            'provider_hash': canonical_hash(dict(sorted(self.provider_registry.items()))),
            'runtime_hash': canonical_hash(dict(sorted(self.runtime_registry.items()))),
            'integration_hash': canonical_hash({
                'persona': dict(sorted(self.persona_registry.items())),
                'scena': dict(sorted(self.scena_registry.items())),
                'provider': dict(sorted(self.provider_registry.items())),
                'runtime': dict(sorted(self.runtime_registry.items())),
            }),
        }


# ============================================================================
# Test Classes
# ============================================================================

class TestDistributedSnapshotDeterminism:
    """Test snapshot construction determinism across nodes."""
    
    def test_snapshot_identical_across_three_nodes(self):
        """Three nodes create snapshots with identical registry content."""
        nodes = [
            SimulatedDistributedNode('node-a'),
            SimulatedDistributedNode('node-b'),
            SimulatedDistributedNode('node-c'),
        ]
        
        for node in nodes:
            node.load_registries()
        
        # All nodes should have identical registries (same sources, deterministic load)
        registry_hashes_a = [
            canonical_hash(node.persona_registry),
            canonical_hash(node.scena_registry),
            canonical_hash(node.provider_registry),
        ]
        
        # Verify all nodes have same registry hashes
        for i, node in enumerate(nodes[1:], start=1):
            registry_hashes_i = [
                canonical_hash(node.persona_registry),
                canonical_hash(node.scena_registry),
                canonical_hash(node.provider_registry),
            ]
            assert registry_hashes_a == registry_hashes_i, \
                f"Node {i} registries differ from node 0"
    
    def test_snapshot_serialization_determinism(self):
        """Snapshot serialization produces identical JSON across runs."""
        node = SimulatedDistributedNode('node-a')
        node.load_registries()
        
        # Create multiple snapshots from same state
        snapshot1 = node.create_snapshot()
        
        # Reset node to same state and create again
        node2 = SimulatedDistributedNode('node-a')
        node2.load_registries()
        snapshot2 = node2.create_snapshot()
        
        # Hashes should match (same content)
        assert snapshot1['canonical_hash'] == snapshot2['canonical_hash']
    
    def test_snapshot_id_derivation(self):
        """Snapshot ID is deterministically derived from content hash."""
        node = SimulatedDistributedNode('node-a')
        node.load_registries()
        snapshot = node.create_snapshot()
        
        # snapshot_id should be first 16 chars of canonical_hash
        expected_id = snapshot['canonical_hash'][:16]
        assert snapshot['snapshot_id'] == expected_id
    
    def test_snapshot_contains_all_registries(self):
        """Snapshot contains all four registries."""
        node = SimulatedDistributedNode('node-a')
        node.load_registries()
        snapshot = node.create_snapshot()
        
        data = snapshot['data']
        assert 'persona_registry' in data
        assert 'scena_registry' in data
        assert 'provider_registry' in data
        assert 'runtime_registry' in data
    
    def test_snapshot_logical_timestamp_monotonic(self):
        """Snapshot logical timestamps are monotonically increasing."""
        node = SimulatedDistributedNode('node-a')
        node.load_registries()
        
        snapshots = [node.create_snapshot() for _ in range(3)]
        timestamps = [s['data']['logical_timestamp'] for s in snapshots]
        
        assert timestamps[0] < timestamps[1] < timestamps[2]


class TestDistributedPropagationDeterminism:
    """Test distributed propagation determinism."""
    
    def test_propagation_ordering_deterministic(self):
        """Propagation order is deterministic across nodes."""
        # Node A creates initial snapshot
        node_a = SimulatedDistributedNode('node-a')
        node_a.load_registries()
        snapshot_a = node_a.create_snapshot()
        
        # Node B and C merge snapshot from A
        node_b = SimulatedDistributedNode('node-b')
        node_b.load_registries()
        merge_b = node_b.merge_snapshot(snapshot_a)
        
        node_c = SimulatedDistributedNode('node-c')
        node_c.load_registries()
        merge_c = node_c.merge_snapshot(snapshot_a)
        
        # Merge results should be identical
        assert merge_b['merge_hash'] == merge_c['merge_hash']
    
    def test_propagation_idempotency(self):
        """Propagating same snapshot twice produces identical result."""
        node_a = SimulatedDistributedNode('node-a')
        node_a.load_registries()
        snapshot = node_a.create_snapshot()
        
        node_b = SimulatedDistributedNode('node-b')
        node_b.load_registries()
        
        # Merge twice
        merge1 = node_b.merge_snapshot(snapshot)
        merge2 = node_b.merge_snapshot(snapshot)
        
        # Results should be identical
        assert merge1['merge_hash'] == merge2['merge_hash']
    
    def test_propagation_state_convergence(self):
        """After propagation, all nodes have identical state hashes."""
        nodes = [
            SimulatedDistributedNode('node-a'),
            SimulatedDistributedNode('node-b'),
            SimulatedDistributedNode('node-c'),
        ]
        
        for node in nodes:
            node.load_registries()
        
        # Node A creates snapshot
        snapshot_a = nodes[0].create_snapshot()
        
        # All nodes merge snapshot
        for node in nodes[1:]:
            node.merge_snapshot(snapshot_a)
        
        # All nodes should have identical hashes
        hashes = [node.get_all_canonical_hashes()['integration_hash'] for node in nodes]
        assert hashes[0] == hashes[1] == hashes[2]
    
    def test_propagation_preserves_persona_integrity(self):
        """Propagated snapshots preserve persona registry integrity."""
        node_a = SimulatedDistributedNode('node-a')
        node_a.load_registries()
        snapshot = node_a.create_snapshot()
        
        node_b = SimulatedDistributedNode('node-b')
        node_b.load_registries()
        node_b.merge_snapshot(snapshot)
        
        # Persona registries should be identical
        persona_hash_a = canonical_hash(dict(sorted(node_a.persona_registry.items())))
        persona_hash_b = canonical_hash(dict(sorted(node_b.persona_registry.items())))
        assert persona_hash_a == persona_hash_b


class TestDistributedMergeDeterminism:
    """Test distributed merge determinism."""
    
    def test_merge_commutativity_two_nodes(self):
        """Merging (A, B) == Merging (B, A) — merge is commutative."""
        node_a = SimulatedDistributedNode('node-a')
        node_a.load_registries()
        snap_a = node_a.create_snapshot()
        
        node_b = SimulatedDistributedNode('node-b')
        node_b.load_registries()
        snap_b = node_b.create_snapshot()
        
        # Merge B into A
        node_a_copy = SimulatedDistributedNode('node-a')
        node_a_copy.load_registries()
        merge_ab = node_a_copy.merge_snapshot(snap_b)
        
        # Merge A into B
        node_b_copy = SimulatedDistributedNode('node-b')
        node_b_copy.load_registries()
        merge_ba = node_b_copy.merge_snapshot(snap_a)
        
        # Results should be identical
        assert merge_ab['merge_hash'] == merge_ba['merge_hash']
    
    def test_merge_associativity_three_nodes(self):
        """Merging (A, B, C) produces same result regardless of order."""
        node_a = SimulatedDistributedNode('node-a')
        node_a.load_registries()
        snap_a = node_a.create_snapshot()
        
        node_b = SimulatedDistributedNode('node-b')
        node_b.load_registries()
        snap_b = node_b.create_snapshot()
        
        node_c = SimulatedDistributedNode('node-c')
        node_c.load_registries()
        snap_c = node_c.create_snapshot()
        
        # Merge order: (A, B, C)
        node1 = SimulatedDistributedNode('node-1')
        node1.load_registries()
        node1.merge_snapshot(snap_a)
        node1.merge_snapshot(snap_b)
        node1.merge_snapshot(snap_c)
        hash1 = node1.get_all_canonical_hashes()['integration_hash']
        
        # Merge order: (C, B, A)
        node2 = SimulatedDistributedNode('node-2')
        node2.load_registries()
        node2.merge_snapshot(snap_c)
        node2.merge_snapshot(snap_b)
        node2.merge_snapshot(snap_a)
        hash2 = node2.get_all_canonical_hashes()['integration_hash']
        
        # Results should be identical
        assert hash1 == hash2
    
    def test_merge_sorted_output(self):
        """Merged registries are sorted by entity ID."""
        node_a = SimulatedDistributedNode('node-a')
        node_a.load_registries()
        snap_a = node_a.create_snapshot()
        
        node_b = SimulatedDistributedNode('node-b')
        node_b.load_registries()
        node_b.merge_snapshot(snap_a)
        
        # Verify persona registry is sorted
        persona_ids = list(node_b.persona_registry.keys())
        assert persona_ids == sorted(persona_ids)
    
    def test_merge_union_property(self):
        """Merge produces union of registries."""
        # Create nodes with overlapping registries
        node_a = SimulatedDistributedNode('node-a')
        node_a.load_registries()
        
        node_b = SimulatedDistributedNode('node-b')
        node_b.load_registries()
        
        snap_a = node_a.create_snapshot()
        node_b.merge_snapshot(snap_a)
        
        # After merge, node_b should have all entities from node_a
        for persona_id in node_a.persona_registry.keys():
            assert persona_id in node_b.persona_registry


class TestDistributedConflictResolution:
    """Test distributed conflict resolution determinism."""
    
    def test_runtime_conflict_resolution_by_logical_timestamp(self):
        """Runtime conflicts resolved by logical_timestamp + node_id."""
        # Create two nodes with conflicting runtime state
        node_a = SimulatedDistributedNode('node-a')
        node_a.load_registries()
        node_a.runtime_registry['executor-1'] = {
            'logical_timestamp': 5,
            'node_id': 'node-a',
            'state': 'state-a',
        }
        
        node_b = SimulatedDistributedNode('node-b')
        node_b.load_registries()
        node_b.runtime_registry['executor-1'] = {
            'logical_timestamp': 3,
            'node_id': 'node-b',
            'state': 'state-b',
        }
        
        snap_b = node_b.create_snapshot()
        node_a.merge_snapshot(snap_b)
        
        # Node A should keep its state (higher timestamp)
        assert node_a.runtime_registry['executor-1']['state'] == 'state-a'
    
    def test_conflict_resolution_lexicographic_tiebreak(self):
        """When timestamps equal, node_id breaks tie lexicographically."""
        # Create conflict with equal timestamps
        node_a = SimulatedDistributedNode('node-a')
        node_a.load_registries()
        node_a.runtime_registry['executor-1'] = {
            'logical_timestamp': 5,
            'node_id': 'node-3',
            'state': 'state-from-node-3',
        }
        
        node_b = SimulatedDistributedNode('node-b')
        node_b.load_registries()
        node_b.runtime_registry['executor-1'] = {
            'logical_timestamp': 5,
            'node_id': 'node-1',
            'state': 'state-from-node-1',
        }
        
        snap_b = node_b.create_snapshot()
        node_a.merge_snapshot(snap_b)
        
        # "node-3" > "node-1" lexicographically, so node-3 wins
        assert node_a.runtime_registry['executor-1']['node_id'] == 'node-3'
    
    def test_conflict_resolution_deterministic_across_nodes(self):
        """Same conflict resolved identically on different nodes."""
        # Create identical conflict on two nodes
        conflict_state_a = {
            'logical_timestamp': 5,
            'node_id': 'node-a',
            'state': 'state-a',
        }
        conflict_state_b = {
            'logical_timestamp': 3,
            'node_id': 'node-b',
            'state': 'state-b',
        }
        
        # Resolve on Node 1
        node_1a = SimulatedDistributedNode('node-1a')
        node_1a.load_registries()
        node_1a.runtime_registry['executor-1'] = conflict_state_a
        
        node_1b = SimulatedDistributedNode('node-1b')
        node_1b.load_registries()
        node_1b.runtime_registry['executor-1'] = conflict_state_b
        
        snap_1b = node_1b.create_snapshot()
        node_1a.merge_snapshot(snap_1b)
        winner_1 = node_1a.runtime_registry['executor-1']['node_id']
        
        # Resolve on Node 2
        node_2a = SimulatedDistributedNode('node-2a')
        node_2a.load_registries()
        node_2a.runtime_registry['executor-1'] = conflict_state_a
        
        node_2b = SimulatedDistributedNode('node-2b')
        node_2b.load_registries()
        node_2b.runtime_registry['executor-1'] = conflict_state_b
        
        snap_2b = node_2b.create_snapshot()
        node_2a.merge_snapshot(snap_2b)
        winner_2 = node_2a.runtime_registry['executor-1']['node_id']
        
        # Winners should be identical
        assert winner_1 == winner_2


class TestMultiNodeLookupDeterminism:
    """Test multi-node lookup determinism."""
    
    def test_persona_lookup_identical_across_nodes(self):
        """Persona lookup returns identical results across nodes."""
        nodes = [
            SimulatedDistributedNode('node-a'),
            SimulatedDistributedNode('node-b'),
            SimulatedDistributedNode('node-c'),
        ]
        
        for node in nodes:
            node.load_registries()
        
        # Synchronize all nodes
        snap_a = nodes[0].create_snapshot()
        for node in nodes[1:]:
            node.merge_snapshot(snap_a)
        
        # All nodes lookup same persona
        persona_id = list(nodes[0].persona_registry.keys())[0]
        results = [node.lookup_persona(persona_id) for node in nodes]
        
        # All results should have same found/persona_id/metadata (ignoring source_node)
        for r in results:
            assert r['found'] == True
            assert r['persona_id'] == persona_id
            assert r['metadata'] == results[0]['metadata']
    
    def test_scena_lookup_identical_across_nodes(self):
        """Scena lookup returns identical results across nodes."""
        nodes = [
            SimulatedDistributedNode('node-a'),
            SimulatedDistributedNode('node-b'),
        ]
        
        for node in nodes:
            node.load_registries()
        
        snap_a = nodes[0].create_snapshot()
        nodes[1].merge_snapshot(snap_a)
        
        # Lookup scena
        library_id = list(nodes[0].scena_registry.keys())[0]
        templates = nodes[0].scena_registry[library_id].get('templates', {})
        template_id = list(templates.keys())[0] if templates else None
        
        if template_id:
            results = [node.lookup_scena(library_id, template_id) for node in nodes]
            
            # All results should have same found/library_id/template_id/definition
            for r in results:
                assert r['found'] == True
                assert r['library_id'] == library_id
                assert r['template_id'] == template_id
    
    def test_provider_lookup_identical_across_nodes(self):
        """Provider lookup returns identical results across nodes."""
        nodes = [
            SimulatedDistributedNode('node-a'),
            SimulatedDistributedNode('node-b'),
        ]
        
        for node in nodes:
            node.load_registries()
        
        snap_a = nodes[0].create_snapshot()
        nodes[1].merge_snapshot(snap_a)
        
        # Lookup provider
        provider_id = list(nodes[0].provider_registry.keys())[0]
        results = [node.lookup_provider(provider_id) for node in nodes]
        
        # All results should have same found/provider_id/metadata
        for r in results:
            assert r['found'] == True
            assert r['provider_id'] == provider_id
            assert r['metadata'] == results[0]['metadata']
    
    def test_runtime_lookup_eventual_consistency(self):
        """Runtime lookup achieves eventual consistency after propagation."""
        node_a = SimulatedDistributedNode('node-a')
        node_a.load_registries()
        node_a.runtime_registry['executor-1'] = {
            'logical_timestamp': 1,
            'node_id': 'node-a',
            'state': 'completed',
        }
        
        node_b = SimulatedDistributedNode('node-b')
        node_b.load_registries()
        
        # Before propagation, node_b doesn't have executor
        result_before = node_b.lookup_runtime('executor-1')
        assert not result_before['found']
        
        # After propagation, node_b has executor
        snap_a = node_a.create_snapshot()
        node_b.merge_snapshot(snap_a)
        result_after = node_b.lookup_runtime('executor-1')
        assert result_after['found']


class TestDistributedCanonicalHashAlignment:
    """Test distributed canonical hash alignment."""
    
    def test_all_nodes_hash_alignment_after_propagation(self):
        """All nodes produce identical hashes after propagation."""
        nodes = [
            SimulatedDistributedNode('node-a'),
            SimulatedDistributedNode('node-b'),
            SimulatedDistributedNode('node-c'),
        ]
        
        for node in nodes:
            node.load_registries()
        
        # Propagate snapshot from node-a to all
        snap_a = nodes[0].create_snapshot()
        for node in nodes[1:]:
            node.merge_snapshot(snap_a)
        
        # All nodes should have identical integration hash
        hashes = [node.get_all_canonical_hashes()['integration_hash'] for node in nodes]
        assert hashes[0] == hashes[1] == hashes[2]
    
    def test_hash_matrix_all_entries_match(self):
        """Canonical hash matrix shows all entries aligned."""
        nodes = [
            SimulatedDistributedNode('node-a'),
            SimulatedDistributedNode('node-b'),
        ]
        
        for node in nodes:
            node.load_registries()
        
        snap_a = nodes[0].create_snapshot()
        nodes[1].merge_snapshot(snap_a)
        
        # Collect hashes
        hashes_a = nodes[0].get_all_canonical_hashes()
        hashes_b = nodes[1].get_all_canonical_hashes()
        
        # All hashes should match
        assert hashes_a['persona_hash'] == hashes_b['persona_hash']
        assert hashes_a['scena_hash'] == hashes_b['scena_hash']
        assert hashes_a['provider_hash'] == hashes_b['provider_hash']
        assert hashes_a['integration_hash'] == hashes_b['integration_hash']
    
    def test_no_drift_after_multiple_propagations(self):
        """Multiple propagation cycles don't introduce drift."""
        node_a = SimulatedDistributedNode('node-a')
        node_a.load_registries()
        
        node_b = SimulatedDistributedNode('node-b')
        node_b.load_registries()
        
        # First propagation
        snap1 = node_a.create_snapshot()
        node_b.merge_snapshot(snap1)
        
        hash_b_1 = node_b.get_all_canonical_hashes()['integration_hash']
        
        # Second propagation (identical content)
        snap2 = node_a.create_snapshot()
        node_b.merge_snapshot(snap2)
        
        hash_b_2 = node_b.get_all_canonical_hashes()['integration_hash']
        
        # Hashes should remain identical (no drift)
        assert hash_b_1 == hash_b_2
    
    def test_integration_hash_includes_all_registries(self):
        """Integration hash changes when any registry changes."""
        node = SimulatedDistributedNode('node-a')
        node.load_registries()
        
        hash1 = node.get_all_canonical_hashes()['integration_hash']
        
        # Modify runtime registry
        node.runtime_registry['executor-1'] = {'state': 'test'}
        hash2 = node.get_all_canonical_hashes()['integration_hash']
        
        # Hashes should differ
        assert hash1 != hash2
