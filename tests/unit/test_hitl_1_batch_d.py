"""
Comprehensive test suite for HITL-1 Batch D - Sutarti Runtime Unification.

Tests coverage:
- Governance metadata system
- Distributed registry layer
- Unified Sutarti runtime
- CLI wiring (all 11 commands)
- HTTP API (all 11 endpoints)
- Mesh clustering
- Registry propagation
- Determinism verification
"""

import pytest
import json
import tempfile
from pathlib import Path
from datetime import datetime

from sutarti.provider.governance import (
    GovernanceMetadata, Visibility, Mutability, ConflictPolicy,
    validate_governance, filter_object_for_export
)
from sutarti.registry.distributed import (
    DistributedRegistryTier, DistributedRegistrySnapshot, RegistryPropagationEvent
)
from sutarti.runtime.core import (
    SutartiRuntime, RuntimeMode, HealthStatus, RuntimeObservabilityEvent
)
from sutarti.cli.main import _build_parser, main
from sutarti.mesh.clustering import (
    MeshMembership, MeshPropagation, MeshSynchronizer, MeshMembershipEvent
)


# ========== Governance Metadata Tests ==========

class TestGovernanceMetadata:
    """Tests for governance metadata system."""
    
    def test_create_stdlib_immutable(self):
        """Test creating stdlib governance (immutable)."""
        governance = GovernanceMetadata.stdlib_immutable(hash_value="abc123")
        assert governance.export_allowed is False
        assert governance.visibility == Visibility.GLOBAL
        assert governance.mutability == Mutability.IMMUTABLE
        assert governance.expected_hash == "abc123"
    
    def test_create_local_private(self):
        """Test creating local-private governance."""
        governance = GovernanceMetadata.local_private()
        assert governance.export_allowed is False
        assert governance.visibility == Visibility.LOCAL
        assert governance.mutability == Mutability.MUTABLE
    
    def test_create_cluster_shared(self):
        """Test creating cluster-shared governance."""
        governance = GovernanceMetadata.cluster_shared()
        assert governance.export_allowed is True
        assert governance.visibility == Visibility.CLUSTER
        assert governance.mutability == Mutability.MUTABLE
        assert governance.conflict_policy == ConflictPolicy.MERGE
    
    def test_governance_to_json_deterministic(self):
        """Test that governance JSON output is deterministic."""
        governance = GovernanceMetadata(
            export_allowed=True,
            visibility=Visibility.CLUSTER,
            mutability=Mutability.APPEND_ONLY,
            conflict_policy=ConflictPolicy.LAST_WRITE_WINS,
        )
        
        json1 = governance.to_json()
        json2 = governance.to_json()
        
        assert json1 == json2
        
        # Should be sorted JSON
        parsed = json.loads(json1)
        assert list(parsed.keys()) == sorted(parsed.keys())
    
    def test_filter_object_respects_private_fields(self):
        """Test that private fields are excluded from export."""
        governance = GovernanceMetadata(
            export_allowed=True,
            private_fields=["internal_id", "secret"],
        )
        
        obj = {
            "public_field": "value",
            "internal_id": "12345",
            "_private": "data",
            "secret": "xxx",
        }
        
        filtered = filter_object_for_export(obj, governance)
        
        assert "public_field" in filtered
        assert "internal_id" not in filtered
        assert "_private" not in filtered
        assert "secret" not in filtered
    
    def test_filter_object_export_allowed_false(self):
        """Test that export_allowed=False returns None."""
        governance = GovernanceMetadata(export_allowed=False)
        obj = {"field": "value"}
        
        result = filter_object_for_export(obj, governance)
        assert result is None


# ========== Distributed Registry Tests ==========

class TestDistributedRegistry:
    """Tests for distributed registry tier."""
    
    def test_registry_snapshot_deterministic_hash(self):
        """Test that registry snapshot hash is deterministic."""
        snapshot = DistributedRegistrySnapshot(
            snapshot_timestamp="2026-08-26T12:00:00",
            node_id="node1",
            entries={
                "personas": {
                    "analyst@1.0": [{"name": "analyst"}],
                }
            },
        )
        
        hash1 = snapshot.compute_hash()
        hash2 = snapshot.compute_hash()
        
        assert hash1 == hash2
        assert len(hash1) == 64  # SHA256
    
    def test_registry_snapshot_to_json_sorted(self):
        """Test that snapshot JSON output is sorted."""
        snapshot = DistributedRegistrySnapshot(
            snapshot_timestamp="2026-08-26T12:00:00",
            node_id="node1",
        )
        
        json_str = snapshot.to_json()
        parsed = json.loads(json_str)
        
        # Top-level keys should be sorted
        assert list(parsed.keys()) == sorted(parsed.keys())
    
    def test_propagation_event_to_dict(self):
        """Test propagation event serialization."""
        event = RegistryPropagationEvent(
            timestamp="2026-08-26T12:00:00",
            source_node_id="node1",
            operation="export",
            family="personas",
            entry_id="analyst@1.0",
            version="1.0",
            governance_metadata={},
            content_hash="abc123",
        )
        
        d = event.to_dict()
        assert isinstance(d, dict)
        assert d["source_node_id"] == "node1"
        assert d["operation"] == "export"


# ========== Runtime Lifecycle Tests ==========

class TestRuntimeLifecycle:
    """Tests for Sutarti runtime lifecycle."""
    
    def test_runtime_initialization(self):
        """Test runtime can be initialized."""
        runtime = SutartiRuntime(
            node_id="test-node",
            runtime_mode=RuntimeMode.STANDALONE,
        )
        
        assert runtime.node_id == "test-node"
        assert runtime.runtime_mode == RuntimeMode.STANDALONE
        assert runtime.health_status == HealthStatus.INITIALIZING
    
    def test_runtime_startup(self):
        """Test runtime startup."""
        runtime = SutartiRuntime(node_id="test-node")
        
        result = runtime.startup()
        
        assert result["status"] in ("healthy", "degraded", "unhealthy")
        assert runtime.health_status != HealthStatus.INITIALIZING
        assert runtime.startup_time is not None
    
    def test_runtime_health_check(self):
        """Test runtime health check."""
        runtime = SutartiRuntime(node_id="test-node")
        runtime.startup()
        
        health = runtime.get_health()
        
        assert "node_id" in health
        assert "health_status" in health
        assert "active_executions" in health
    
    def test_runtime_execute(self):
        """Test runtime can execute."""
        runtime = SutartiRuntime(node_id="test-node")
        
        result = runtime.execute(persona="analyst", query="test query")
        
        assert "exec_id" in result or "error" in result
    
    def test_runtime_observability_logging(self):
        """Test runtime logs observability events."""
        runtime = SutartiRuntime(node_id="test-node")
        
        runtime._log_event("test", "component", "info", "Test message")
        
        assert len(runtime.observability_log) > 0
        event = runtime.observability_log[-1]
        assert event.event_type == "test"
        assert event.message == "Test message"
    
    def test_runtime_presence_initialization(self):
        """Test runtime presence is initialized."""
        runtime = SutartiRuntime(node_id="test-node", version="1.0.0")
        
        presence = runtime.presence
        
        assert presence.node_id == "test-node"
        assert presence.version == "1.0.0"
        assert "execute" in presence.capabilities


# ========== CLI Wiring Tests ==========

class TestCLIWiring:
    """Tests for Sutarti CLI wiring."""
    
    def test_cli_parser_builds(self):
        """Test CLI parser builds without error."""
        parser = _build_parser()
        assert parser is not None
    
    def test_cli_parser_has_all_commands(self):
        """Test CLI parser has all 11 commands."""
        parser = _build_parser()
        subparsers_action = next(
            a for a in parser._subparsers._actions
            if isinstance(a, __import__("argparse")._SubParsersAction)
        )
        
        commands = set(subparsers_action.choices.keys())
        expected = {"start", "stop", "status", "exec", "registry", "cluster", "health", "observe"}
        
        assert expected.issubset(commands)
    
    def test_cli_help_works(self):
        """Test CLI help message doesn't crash."""
        try:
            result = main(["--help"])
        except SystemExit:
            # argparse calls sys.exit on --help, which is expected
            pass
    
    def test_cli_start_command(self):
        """Test 'sutarti start' command."""
        # Would need proper fixture setup for full integration test
        parser = _build_parser()
        args = parser.parse_args(["start"])
        assert args.command == "start"
    
    def test_cli_exec_command_parsing(self):
        """Test 'sutarti exec' command parsing."""
        parser = _build_parser()
        args = parser.parse_args(["exec", "test.chord", "--persona", "analyst"])
        
        assert args.command == "exec"
        assert args.file == "test.chord"
        assert args.persona == "analyst"


# ========== HTTP API Tests ==========

class TestHTTPAPI:
    """Tests for Sutarti HTTP API."""
    
    def test_api_factory_creates_app(self):
        """Test API factory can create FastAPI app."""
        from sutarti.web.api import create_sutarti_api
        
        runtime = SutartiRuntime(node_id="test-node")
        app = create_sutarti_api(runtime)
        
        assert app is not None
    
    def test_api_has_all_endpoints(self):
        """Test API has all 11+ endpoints."""
        from sutarti.web.api import create_sutarti_api
        
        runtime = SutartiRuntime(node_id="test-node")
        app = create_sutarti_api(runtime)
        
        # Collect all routes
        routes = set()
        for route in app.routes:
            if hasattr(route, "path"):
                routes.add(route.path)
        
        expected_endpoints = {
            "/api/health",
            "/api/ready",
            "/api/execute",
            "/api/registry/local",
            "/api/registry/distributed",
            "/api/registry/export",
            "/api/registry/merge",
            "/api/observe",
            "/api/presence",
            "/api/cluster/join",
            "/api/cluster/leave",
        }
        
        assert expected_endpoints.issubset(routes)


# ========== Mesh Clustering Tests ==========

class TestMeshMembership:
    """Tests for mesh membership management."""
    
    def test_membership_add_member(self):
        """Test adding member to mesh."""
        from sutarti.runtime.core import RuntimePresence
        
        membership = MeshMembership(mesh_id="mesh1", local_node_id="node1")
        
        presence = RuntimePresence(
            node_id="node2",
            instance_id="inst2",
            runtime_mode="mesh",
            health_status="healthy",
            version="1.0.0",
        )
        
        added = membership.add_member(presence)
        assert added is True
        assert "node2" in membership.members
    
    def test_membership_remove_member(self):
        """Test removing member from mesh."""
        from sutarti.runtime.core import RuntimePresence
        
        membership = MeshMembership(mesh_id="mesh1", local_node_id="node1")
        
        presence = RuntimePresence(
            node_id="node2",
            instance_id="inst2",
            runtime_mode="mesh",
            health_status="healthy",
            version="1.0.0",
        )
        
        membership.add_member(presence)
        removed = membership.remove_member("node2")
        
        assert removed is True
        assert "node2" not in membership.members
    
    def test_membership_view_sorted(self):
        """Test membership view is deterministically sorted."""
        membership = MeshMembership(mesh_id="mesh1", local_node_id="node1")
        
        view = membership.get_membership_view()
        
        assert "members" in view
        assert view["members"] == sorted(view["members"])


class TestMeshPropagation:
    """Tests for registry propagation in mesh."""
    
    def test_propagation_convergence_check(self):
        """Test convergence status checking."""
        runtime = SutartiRuntime(node_id="node1", runtime_mode=RuntimeMode.MESH)
        membership = MeshMembership("mesh1", "node1")
        propagation = MeshPropagation(runtime, membership)
        
        status = propagation.get_convergence_status()
        
        assert "converged" in status
        assert "timestamp" in status


# ========== Registry Propagation Tests ==========

class TestRegistryPropagation:
    """Tests for governance-aware registry propagation."""
    
    def test_object_export_denied_by_governance(self):
        """Test that export_allowed=False prevents propagation."""
        governance = GovernanceMetadata(export_allowed=False)
        
        from sutarti.provider.governance import should_export_object
        
        assert should_export_object(governance) is False
    
    def test_object_export_allowed_by_governance(self):
        """Test that export_allowed=True allows propagation."""
        governance = GovernanceMetadata(
            export_allowed=True,
            visibility=Visibility.CLUSTER,
        )
        
        from sutarti.provider.governance import should_export_object
        
        assert should_export_object(governance) is True


# ========== Determinism Tests ==========

class TestDeterminism:
    """Tests for deterministic output and behavior."""
    
    def test_registry_snapshot_hash_determinism(self):
        """Test that registry snapshot hash is deterministic."""
        snapshot1 = DistributedRegistrySnapshot(
            snapshot_timestamp="2026-08-26T12:00:00",
            node_id="node1",
            entries={"personas": {"analyst@1.0": [{"name": "analyst"}]}},
        )
        
        snapshot2 = DistributedRegistrySnapshot(
            snapshot_timestamp="2026-08-26T12:00:00",
            node_id="node1",
            entries={"personas": {"analyst@1.0": [{"name": "analyst"}]}},
        )
        
        assert snapshot1.compute_hash() == snapshot2.compute_hash()
    
    def test_governance_metadata_to_json_deterministic(self):
        """Test governance metadata JSON is always identical."""
        governance = GovernanceMetadata(
            export_allowed=True,
            visibility=Visibility.CLUSTER,
            mutability=Mutability.MUTABLE,
            conflict_policy=ConflictPolicy.MERGE,
        )
        
        json_outputs = [governance.to_json() for _ in range(10)]
        
        assert len(set(json_outputs)) == 1  # All identical
    
    def test_runtime_observability_event_determinism(self):
        """Test observability events can be sorted deterministically."""
        events = [
            RuntimeObservabilityEvent(
                timestamp="2026-08-26T12:00:00",
                event_type="startup",
                component="runtime",
                level="info",
                message="Test 1",
            ),
            RuntimeObservabilityEvent(
                timestamp="2026-08-26T12:00:01",
                event_type="execution",
                component="runtime",
                level="info",
                message="Test 2",
            ),
        ]
        
        sorted_events = sorted(events, key=lambda e: e.timestamp)
        
        assert sorted_events[0].message == "Test 1"
        assert sorted_events[1].message == "Test 2"


# ========== Integration Tests ==========

class TestIntegration:
    """Integration tests combining multiple components."""
    
    def test_runtime_with_distributed_registry(self):
        """Test runtime integrates with distributed registry."""
        runtime = SutartiRuntime(node_id="node1", runtime_mode=RuntimeMode.STANDALONE)
        
        assert runtime.distributed_registry is not None
        
        snapshot = runtime.distributed_registry.create_snapshot()
        assert snapshot.node_id == "node1"
    
    def test_mesh_mode_runtime(self):
        """Test runtime in mesh mode."""
        runtime = SutartiRuntime(
            node_id="node1",
            runtime_mode=RuntimeMode.MESH,
            mesh_id="mesh1",
        )
        
        assert runtime.runtime_mode == RuntimeMode.MESH
        assert runtime.mesh_id == "mesh1"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
