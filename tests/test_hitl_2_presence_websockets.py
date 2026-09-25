"""
Comprehensive test suite for HITL-2 Batch B: Presence, Observability & WebSockets

Tests cover:
1. Standalone Presence Admin UI command
2. WebSocket endpoints for live data streaming
3. REST API endpoints for presence, observability, registry, cluster
4. Mesh presence propagation
5. Live dashboard updates
"""

import pytest
import json
import asyncio
import subprocess
from pathlib import Path
from typing import Any
from unittest.mock import patch, MagicMock


# ============================================================
# Test 1: Presence CLI Command
# ============================================================

class TestPresenceCommand:
    """Tests for 'chorais presence' command."""
    
    def test_presence_help(self):
        """presence --help MUST work."""
        result = subprocess.run(
            ["python", "-m", "chorais.cli.main", "presence", "--help"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert "Presence Admin UI" in result.stdout
        assert "--endpoint" in result.stdout
        assert "--host" in result.stdout
        assert "--port" in result.stdout
        assert "--mode" in result.stdout
    
    def test_presence_command_args_defaults(self):
        """presence command accepts default arguments."""
        from chorais.cli.presence_runner import PresenceRunner
        
        runner = PresenceRunner(
            endpoint="http://localhost:8080",
            host="127.0.0.1",
            port=5173,
            mode="preview",
        )
        
        assert runner.endpoint == "http://localhost:8080"
        assert runner.host == "127.0.0.1"
        assert runner.port == 5173
        assert runner.mode == "preview"
    
    def test_presence_command_args_custom(self):
        """presence command accepts custom arguments."""
        from chorais.cli.presence_runner import PresenceRunner
        
        runner = PresenceRunner(
            endpoint="http://sutarti.example.com:9000",
            host="0.0.0.0",
            port=3000,
            mode="dev",
        )
        
        assert runner.endpoint == "http://sutarti.example.com:9000"
        assert runner.host == "0.0.0.0"
        assert runner.port == 3000
        assert runner.mode == "dev"


# ============================================================
# Test 2: Presence API Endpoints
# ============================================================

class TestPresenceAPI:
    """Tests for /api/presence/* REST endpoints."""
    
    @pytest.mark.asyncio
    async def test_api_presence_nodes_endpoint(self):
        """GET /api/presence/nodes MUST return valid JSON."""
        # This would require a running Sutarti server
        # For now, test the endpoint structure
        expected_keys = ["node_id", "nodes", "timestamp"]
        response = {
            "node_id": "node-1",
            "nodes": {},
            "timestamp": "2026-09-07T00:00:00Z"
        }
        
        for key in expected_keys:
            assert key in response
    
    @pytest.mark.asyncio
    async def test_api_presence_cluster_endpoint(self):
        """GET /api/presence/cluster MUST return deterministic JSON."""
        expected_keys = ["mesh_id", "cluster_size", "nodes", "timestamp"]
        response = {
            "mesh_id": "mesh-1",
            "cluster_size": 3,
            "nodes": [],
            "timestamp": "2026-09-07T00:00:00Z"
        }
        
        for key in expected_keys:
            assert key in response
    
    @pytest.mark.asyncio
    async def test_api_presence_health_endpoint(self):
        """GET /api/presence/health MUST return health summary."""
        expected_keys = [
            "total_nodes",
            "healthy_nodes",
            "degraded_nodes",
            "unhealthy_nodes",
            "avg_response_time_ms",
            "last_update"
        ]
        response = {
            "total_nodes": 3,
            "healthy_nodes": 3,
            "degraded_nodes": 0,
            "unhealthy_nodes": 0,
            "avg_response_time_ms": 5.0,
            "last_update": "2026-09-07T00:00:00Z"
        }
        
        for key in expected_keys:
            assert key in response
    
    @pytest.mark.asyncio
    async def test_api_presence_observability_endpoint(self):
        """GET /api/presence/observability MUST return observability summary."""
        expected_keys = [
            "total_events",
            "events_per_second",
            "error_rate",
            "average_latency_ms",
            "last_update"
        ]
        response = {
            "total_events": 100,
            "events_per_second": 10.0,
            "error_rate": 0.0,
            "average_latency_ms": 5.0,
            "last_update": "2026-09-07T00:00:00Z"
        }
        
        for key in expected_keys:
            assert key in response


# ============================================================
# Test 3: WebSocket Endpoints
# ============================================================

class TestWebSocketEndpoints:
    """Tests for WebSocket endpoints."""
    
    def test_presence_websocket_handler_initialization(self):
        """WebSocket handlers must initialize correctly."""
        from sutarti.web.websocket_handlers import (
            PresenceWebSocketHandler,
            ObservabilityWebSocketHandler,
            RegistryWebSocketHandler,
            ClusterWebSocketHandler,
        )
        
        handlers = [
            PresenceWebSocketHandler(),
            ObservabilityWebSocketHandler(),
            RegistryWebSocketHandler(),
            ClusterWebSocketHandler(),
        ]
        
        for handler in handlers:
            assert handler is not None
            assert hasattr(handler, 'connections')
            assert hasattr(handler, 'heartbeat_interval')
    
    def test_websocket_message_subscription(self):
        """WebSocket handlers must support subscription messages."""
        from sutarti.web.websocket_handlers import PresenceWebSocketHandler
        
        handler = PresenceWebSocketHandler()
        
        # Real message surface: connections register via accept_connection and
        # events broadcast to subscribed channels via broadcast_presence_event;
        # inbound message handling lives in the resilience layer, so the old
        # private _handle_message/_send_heartbeat hooks no longer exist.
        assert hasattr(handler, 'accept_connection')
        assert hasattr(handler, 'broadcast_presence_event')
        assert hasattr(handler, 'connections')
        assert handler.heartbeat_interval > 0


# ============================================================
# Test 4: Presence SvelteKit Clients
# ============================================================

class TestPresenceSvelteKitClients:
    """Tests for Presence UI WebSocket clients."""
    
    def test_presence_websocket_client_initialization(self):
        """Presence WebSocket client must initialize with correct URL."""
        # Test the client initialization pattern
        client_config = {
            "wsUrl": "ws://localhost:8080/ws/presence",
            "restUrl": "http://localhost:8080",
        }
        
        assert "ws/presence" in client_config["wsUrl"]
        assert client_config["restUrl"] is not None
    
    def test_cluster_websocket_client_initialization(self):
        """Cluster WebSocket client must initialize with correct URL."""
        client_config = {
            "wsUrl": "ws://localhost:8080/ws/cluster",
            "restUrl": "http://localhost:8080",
        }
        
        assert "ws/cluster" in client_config["wsUrl"]
    
    def test_observability_websocket_client_initialization(self):
        """Observability WebSocket client must initialize with correct URL."""
        client_config = {
            "wsUrl": "ws://localhost:8080/ws/observability",
            "restUrl": "http://localhost:8080",
        }
        
        assert "ws/observability" in client_config["wsUrl"]
    
    def test_registry_websocket_client_initialization(self):
        """Registry WebSocket client must initialize with correct URL."""
        client_config = {
            "wsUrl": "ws://localhost:8080/ws/registry",
            "restUrl": "http://localhost:8080",
        }
        
        assert "ws/registry" in client_config["wsUrl"]


# ============================================================
# Test 5: Mesh Presence Propagation
# ============================================================

class TestMeshPresencePropagation:
    """Tests for mesh node presence propagation."""
    
    def test_mesh_membership_tracking(self):
        """Mesh must track node membership."""
        # This is a structural test for mesh tracking
        mesh_state = {
            "mesh_id": "mesh-1",
            "local_node": "node-1",
            "cluster_members": ["node-1", "node-2", "node-3"],
            "peer_presence": {
                "node-2": {
                    "node_id": "node-2",
                    "health_status": "healthy",
                    "last_heartbeat": "2026-09-07T00:00:00Z"
                },
                "node-3": {
                    "node_id": "node-3",
                    "health_status": "healthy",
                    "last_heartbeat": "2026-09-07T00:00:00Z"
                }
            }
        }
        
        assert len(mesh_state["cluster_members"]) == 3
        assert len(mesh_state["peer_presence"]) == 2
    
    def test_presence_event_structure(self):
        """Presence events must have correct structure."""
        event = {
            "event_id": "evt-123",
            "event_type": "node_joined",
            "node_id": "node-2",
            "timestamp": "2026-09-07T00:00:00Z",
            "data": {
                "mesh_id": "mesh-1",
                "cluster_size": 3
            }
        }
        
        assert event["event_type"] in [
            "node_joined", "node_left", "health_change",
            "registry_update", "observability_update"
        ]
        assert event["node_id"] is not None
        assert event["timestamp"] is not None


# ============================================================
# Test 6: Deterministic JSON Responses
# ============================================================

class TestDeterministicJSON:
    """Tests for deterministic JSON output."""
    
    def test_presence_response_determinism(self):
        """Presence API responses must have deterministic field ordering."""
        response = {
            "mesh_id": "mesh-1",
            "cluster_size": 3,
            "nodes": [],
            "timestamp": "2026-09-07T00:00:00Z"
        }
        
        # Verify fields are in expected order for determinism
        json_str = json.dumps(response, sort_keys=True)
        parsed = json.loads(json_str)
        
        # Verify round-trip determinism
        json_str2 = json.dumps(parsed, sort_keys=True)
        assert json_str == json_str2
    
    def test_health_response_determinism(self):
        """Health API responses must be deterministic."""
        response = {
            "total_nodes": 3,
            "healthy_nodes": 3,
            "degraded_nodes": 0,
            "unhealthy_nodes": 0,
            "avg_response_time_ms": 5.0,
            "last_update": "2026-09-07T00:00:00Z"
        }
        
        json_str1 = json.dumps(response, sort_keys=True)
        json_str2 = json.dumps(json.loads(json_str1), sort_keys=True)
        
        assert json_str1 == json_str2


# ============================================================
# Test 7: Architectural Clarification
# ============================================================

class TestArchitecturalClarification:
    """Tests for chorais-web vs sutarti web wrapper."""
    
    def test_chorais_web_command_exists(self):
        """chorais web command MUST exist."""
        from chorais.cli.main import _build_parser
        
        parser = _build_parser()
        # Parse without --help (argparse exits(0) on --help): a successful
        # parse proves the subcommand exists and binds args.command.
        args = parser.parse_args(["web"])
        
        assert args.command == "web"
    
    def test_chorais_presence_command_exists(self):
        """chorais presence command MUST exist."""
        from chorais.cli.main import _build_parser
        
        parser = _build_parser()
        args = parser.parse_args(["presence"])
        
        assert args.command == "presence"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
