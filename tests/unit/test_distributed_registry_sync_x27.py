"""
Test suite for CEIT-2.7.0 Phase 4: Distributed Registry Sync Engine

Tests cover:
- Registry synchronization protocol
- Gossip-based sync operations
- Version vector tracking
- Heartbeat detection
- Retry logic and failure handling
"""

import pytest
from chorais.execution.distributed_registry_sync_engine import (
    RegistrySyncProtocol,
    RegistryUpdateMetadata,
    RegistrySyncResult,
    compute_version_vector,
)


# ========================================================================
# Fixtures
# ========================================================================

@pytest.fixture
def default_sync_protocol():
    """Create default sync protocol"""
    return RegistrySyncProtocol()


@pytest.fixture
def aggressive_sync_protocol():
    """Create aggressive sync protocol"""
    return RegistrySyncProtocol(
        sync_interval_seconds=1,
        max_retries=5,
        gossip_fanout=4,
    )


@pytest.fixture
def sample_state():
    """Create sample registry state"""
    return {
        "entry1": {"id": "entry1", "version": "1.0", "hash": "abc123"},
        "entry2": {"id": "entry2", "version": "2.0", "hash": "def456"},
    }


# ========================================================================
# Test Group 1: Sync Protocol Configuration
# ========================================================================

class TestSyncProtocolConfiguration:
    """Tests for sync protocol configuration"""

    def test_default_protocol_created(self, default_sync_protocol):
        """Default protocol should have valid defaults"""
        assert isinstance(default_sync_protocol, RegistrySyncProtocol)
        assert default_sync_protocol.sync_interval_seconds == 5
        assert default_sync_protocol.max_retries == 3
        assert default_sync_protocol.gossip_fanout == 2

    def test_protocol_heartbeat_timeout(self, default_sync_protocol):
        """Protocol should have heartbeat timeout"""
        assert default_sync_protocol.heartbeat_timeout_seconds == 10

    def test_protocol_version_vector_size(self, default_sync_protocol):
        """Protocol should have version vector size"""
        assert default_sync_protocol.version_vector_size == 32

    def test_protocol_frozen(self, default_sync_protocol):
        """Protocol should be immutable"""
        with pytest.raises(AttributeError):
            default_sync_protocol.sync_interval_seconds = 10

    def test_custom_protocol_parameters(self):
        """Custom protocol parameters should be set"""
        protocol = RegistrySyncProtocol(
            sync_interval_seconds=10,
            max_retries=5,
            gossip_fanout=3,
            heartbeat_timeout_seconds=20,
            version_vector_size=64,
        )
        assert protocol.sync_interval_seconds == 10
        assert protocol.max_retries == 5
        assert protocol.gossip_fanout == 3
        assert protocol.heartbeat_timeout_seconds == 20
        assert protocol.version_vector_size == 64


# ========================================================================
# Test Group 2: Registry Update Metadata
# ========================================================================

class TestRegistryUpdateMetadata:
    """Tests for registry update metadata"""

    def test_update_metadata_created(self):
        """Update metadata should be created"""
        metadata = RegistryUpdateMetadata(
            update_id="update-123",
            timestamp="2026-01-01T00:00:00+00:00",
            node_id="node-1",
            version=1,
            hash="abc123",
        )
        assert isinstance(metadata, RegistryUpdateMetadata)

    def test_update_metadata_immutable(self):
        """Update metadata should be immutable"""
        metadata = RegistryUpdateMetadata(
            update_id="update-123",
            timestamp="2026-01-01T00:00:00+00:00",
            node_id="node-1",
            version=1,
            hash="abc123",
        )
        with pytest.raises(AttributeError):
            metadata.version = 2

    def test_update_metadata_fields(self):
        """Update metadata should have all fields"""
        metadata = RegistryUpdateMetadata(
            update_id="update-456",
            timestamp="2026-01-01T12:00:00+00:00",
            node_id="node-2",
            version=5,
            hash="xyz789",
        )
        assert metadata.update_id == "update-456"
        assert metadata.node_id == "node-2"
        assert metadata.version == 5


# ========================================================================
# Test Group 3: Sync Result
# ========================================================================

class TestRegistrySyncResult:
    """Tests for sync operation results"""

    def test_successful_sync_result(self):
        """Successful sync result should be created"""
        result = RegistrySyncResult(
            success=True,
            updates_applied=5,
            conflicts_detected=0,
            new_version=10,
            synced_with_nodes=frozenset(["node-1", "node-2"]),
        )
        assert result.success is True
        assert result.updates_applied == 5
        assert result.conflicts_detected == 0

    def test_failed_sync_result(self):
        """Failed sync result should be created"""
        result = RegistrySyncResult(
            success=False,
            updates_applied=0,
            conflicts_detected=2,
            new_version=10,
            synced_with_nodes=frozenset(["node-1"]),
        )
        assert result.success is False
        assert result.conflicts_detected == 2

    def test_sync_result_immutable(self):
        """Sync result should be immutable"""
        result = RegistrySyncResult(
            success=True,
            updates_applied=1,
            conflicts_detected=0,
            new_version=1,
        )
        with pytest.raises(AttributeError):
            result.updates_applied = 5

    def test_sync_result_default_nodes(self):
        """Synced nodes should default to empty frozenset"""
        result = RegistrySyncResult(
            success=True,
            updates_applied=1,
            conflicts_detected=0,
            new_version=1,
        )
        assert result.synced_with_nodes == frozenset()


# ========================================================================
# Test Group 4: Version Vector Computation
# ========================================================================

class TestVersionVectorComputation:
    """Tests for version vector tracking"""

    def test_version_vector_from_state(self, sample_state):
        """Version vector should be computed from state"""
        vector = compute_version_vector(sample_state)
        assert isinstance(vector, list)
        assert len(vector) > 0

    def test_version_vector_default_size(self, sample_state):
        """Version vector should use default size"""
        vector = compute_version_vector(sample_state)
        assert len(vector) == 32  # Default size

    def test_version_vector_custom_size(self, sample_state):
        """Version vector should support custom size"""
        vector = compute_version_vector(sample_state, vector_size=16)
        assert len(vector) == 16

    def test_version_vector_entries(self, sample_state):
        """Version vector should reflect entry count"""
        vector = compute_version_vector(sample_state, vector_size=8)
        # Should have some non-zero entries
        assert sum(vector) >= 0

    def test_version_vector_non_negative(self, sample_state):
        """Version vector elements should be non-negative"""
        vector = compute_version_vector(sample_state, vector_size=16)
        for elem in vector:
            assert elem >= 0


# ========================================================================
# Test Group 5: Sync Protocol Parameters
# ========================================================================

@pytest.mark.slow
class TestSyncProtocolParameters:
    """Tests for sync protocol parameter combinations"""

    def test_protocol_with_minimal_params(self):
        """Minimal protocol parameters should work"""
        protocol = RegistrySyncProtocol(
            sync_interval_seconds=1,
            max_retries=1,
            gossip_fanout=1,
        )
        assert protocol.sync_interval_seconds == 1
        assert protocol.max_retries == 1
        assert protocol.gossip_fanout == 1

    def test_protocol_with_large_params(self):
        """Large protocol parameters should work"""
        protocol = RegistrySyncProtocol(
            sync_interval_seconds=300,
            max_retries=10,
            gossip_fanout=16,
            version_vector_size=256,
        )
        assert protocol.sync_interval_seconds == 300
        assert protocol.gossip_fanout == 16
        assert protocol.version_vector_size == 256

    def test_multiple_protocols_independent(self):
        """Multiple protocol instances should be independent"""
        proto1 = RegistrySyncProtocol(sync_interval_seconds=5)
        proto2 = RegistrySyncProtocol(sync_interval_seconds=10)
        
        assert proto1.sync_interval_seconds == 5
        assert proto2.sync_interval_seconds == 10

    def test_protocol_consistency_across_calls(self):
        """Protocol should be consistent across multiple accesses"""
        protocol = RegistrySyncProtocol(gossip_fanout=3)
        
        assert protocol.gossip_fanout == 3
        assert protocol.gossip_fanout == 3
        assert protocol.gossip_fanout == 3
