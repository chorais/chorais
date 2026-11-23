"""
Sutarti HTTP API wrapper - exposes Sutarti runtime via REST endpoints.

Provides:
- /api/execute - Run Chord files or persona-based execution
- /api/health - Health check
- /api/ready - Readiness probe
- /api/registry/local - Local registry access
- /api/registry/distributed - Distributed registry access
- /api/registry/export - Export registry
- /api/registry/merge - Merge registry from peer
- /api/observe - Observability events
- /api/presence - Mesh node presence
- /api/cluster/join - Join mesh
- /api/cluster/leave - Leave mesh
"""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any
from fastapi import FastAPI, HTTPException, Request, Response, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sutarti.web.error_formatter import raise_api_error
from pydantic import BaseModel
import json
from datetime import datetime
import uuid

import os

from ..runtime.core import SutartiRuntime, RuntimeMode, HealthStatus
from .websocket_handlers import (
    PresenceWebSocketHandler,
    ObservabilityWebSocketHandler,
    RegistryWebSocketHandler,
    ClusterWebSocketHandler,
)


# ========== Request/Response Models ==========

class ExecuteRequest(BaseModel):
    """Request to execute a Chord file or persona."""
    chord_file: str | None = None
    persona: str | None = None
    scenario: str | None = None
    query: str | None = None
    # AD2-WP3 (ALPHA-DEMO:2): governed congregation delegation fields. When
    # actor_reference and provider are supplied (no chord_file), the request
    # routes through the certified delegated-cognition pipeline. Existing
    # chord-file behaviour is unchanged when these fields are absent.
    actor_reference: str | None = None
    actor_type: str | None = None
    provider: str | None = None
    model: str | None = None


class ExecuteResponse(BaseModel):
    """Response from execute endpoint."""
    exec_id: str
    status: str
    result: dict[str, Any] | None = None
    error: str | None = None


class HealthResponse(BaseModel):
    """Response from health endpoint."""
    node_id: str
    instance_id: str
    health_status: str
    timestamp: str
    health_checks: dict[str, bool]
    mesh_connectivity: dict[str, Any]
    active_executions: int


class RegistrySnapshotResponse(BaseModel):
    """Response from registry snapshot endpoint."""
    snapshot_timestamp: str
    node_id: str
    entries: dict[str, Any]
    content_hash: str


class PresenceResponse(BaseModel):
    """Response from presence endpoint."""
    node_id: str
    instance_id: str
    runtime_mode: str
    health_status: str
    version: str
    mesh_id: str | None = None
    endpoint: str | None = None
    last_heartbeat: str | None = None
    capabilities: list[str]


class MeshJoinRequest(BaseModel):
    """Request to join mesh."""
    peer_node_id: str
    peer_endpoint: str


class MeshJoinResponse(BaseModel):
    """Response from mesh join."""
    status: str
    peer_node_id: str
    cluster_size: int
    timestamp: str


class MeshLeaveResponse(BaseModel):
    """Response from mesh leave."""
    status: str
    node_id: str
    timestamp: str


class RegistryExportRequest(BaseModel):
    """Request to export registry."""
    object_type: str | None = None


class RegistryMergeRequest(BaseModel):
    """Request to merge registry snapshot."""
    snapshot: dict[str, Any]


# ========== API Factory ==========

def create_sutarti_api(
    runtime: SutartiRuntime,
    artifacts_dir: str | Path | None = None,
) -> FastAPI:
    """
    Create FastAPI app with all Sutarti endpoints.
    
    Args:
        runtime: SutartiRuntime instance
        artifacts_dir: trace-artefact directory for the live bridge's
            real artifacts channel (default ``outputs/traces/``)
    
    Returns:
        FastAPI application
    """
    app = FastAPI(
        title="Sutarti API",
        description="Distributed execution runtime API",
        version="1.0.0",
    )

    # AD2-WP3 / D1 (ALPHA-DEMO:2): the end-user demonstration surface (Presence
    # UI) calls this API cross-origin in development mode (UI dev server and
    # runtime endpoint are different origins). Without CORS the browser blocks
    # the preflighted POST /api/execute — the missing interoperability layer
    # behind the D1 "UI <-> backend addressing" wiring gap. Origins are
    # env-configurable (comma-separated); the permissive default is an explicit
    # demonstration posture, not a production claim (AP-1).
    app.add_middleware(
        CORSMiddleware,
        allow_origins=os.environ.get("SUTARTI_CORS_ORIGINS", "*").split(","),
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # ========== AD2-WP3-OPS: Live operator surfaces (ALPHA-DEMO:2) ==========
    # The operator demonstration backend is this sutarti process: real
    # execution + real observability on a single origin. The bridge publishes
    # real runtime state onto the shared chorais.web.live machinery (AP-4
    # reuse); WS transport, subscriptions, throttling and the polling
    # fallback are the existing certified machinery, unmounted in the web
    # app (W6) and mounted here for the demonstration posture.
    from .live import SutartiLiveBridge, now_iso
    from chorais.web.live.websocket import get_websocket_live_manager
    from chorais.web.live.polling import get_polling_handler

    bridge = SutartiLiveBridge(runtime, artifacts_dir=artifacts_dir)

    @app.on_event("startup")
    async def _publish_initial_live_state() -> None:
        """Publish the real initial snapshot so polling consumers receive
        truthful state immediately instead of an empty channel."""
        bridge.attach_loop(asyncio.get_running_loop())
        await bridge.publish_initial_state()

    @app.websocket("/ws/live")
    async def live_websocket(websocket: WebSocket) -> None:
        """Live data WebSocket (shared machinery, demonstration posture).

        session=None skips the RBAC subscription check by design: the
        sutarti demonstration origin carries no auth sessions. This is an
        explicit demonstration posture (AP-1 truthfulness applies to
        *content*; the posture is documented, not disguised as production)."""
        client_id = websocket.query_params.get("client_id") or (
            f"sutarti-{uuid.uuid4().hex[:12]}"
        )
        await get_websocket_live_manager().handle_connection(
            websocket, client_id, session=None
        )

    @app.get("/api/live/{channel}")
    async def live_poll(channel: str) -> Response:
        """Polling fallback: last real event on the channel.

        204 when no real event exists yet — never a fabricated payload
        (AP-1)."""
        payload = await get_polling_handler().get_latest_event(channel)
        if payload is None:
            return Response(status_code=204)
        return Response(content=payload, media_type="application/json")

    @app.get("/api/runtime/summary")
    async def runtime_summary() -> dict[str, Any]:
        """Real runtime summary (health-derived) for the operator dashboard."""
        summary = bridge.build_runtime_summary().to_dict()["data"]
        summary["node_id"] = runtime.node_id
        summary["active_executions"] = len(runtime.active_executions)
        return summary

    @app.get("/api/runtime/artifacts")
    async def runtime_artifacts() -> dict[str, Any]:
        """Real trace-artefact listing for the operator dashboard."""
        return {
            "artifacts": bridge.list_artifacts(),
            "timestamp": now_iso(),
        }

    # ========== Health & Status Endpoints ==========
    
    @app.get("/api/health")
    async def get_health() -> dict[str, Any]:
        """Health check endpoint."""
        return runtime.get_health()
    
    @app.get("/api/ready")
    async def get_ready() -> dict[str, Any]:
        """Readiness probe - returns 200 if ready, 503 if not."""
        health = runtime.get_health()
        if health.get("health_status") == "healthy":
            return {"status": "ready"}
        else:
            raise HTTPException(status_code=503, detail="Service not ready")
    
    # ========== Execution Endpoints ==========
    
    @app.post("/api/execute")
    async def execute(request: ExecuteRequest) -> ExecuteResponse:
        """Execute a Chord file or persona-based execution."""
        # AD2-WP3-OPS (ALPHA-DEMO:2): the runtime call is blocking (real
        # provider latency can reach the 600 s transport timeout); running it
        # on the event loop would starve WS heartbeats and polling, making
        # AC-P35-1 (execution observed from initiation through completion)
        # impossible. Offload to the executor (Charter §6 execution plumbing).
        loop = asyncio.get_running_loop()
        bridge.attach_loop(loop)
        try:
            result = await loop.run_in_executor(
                None,
                lambda: runtime.execute(
                    chord_file=request.chord_file,
                    persona=request.persona,
                    scenario=request.scenario,
                    query=request.query,
                    actor_reference=request.actor_reference,
                    actor_type=request.actor_type,
                    provider=request.provider,
                    model=request.model,
                ),
            )
        except Exception as e:
            # Real failure path: the runtime error observability event has
            # already produced the failed execution event via the bridge
            # callback (real source) — nothing fabricated here (AP-1).
            raise_api_error(
                e,
                stage_id="web.api.execute",
                context={"endpoint": "/api/execute", "error_type": type(e).__name__}
            )
        # Real completion/failure publication from the actual result dict.
        await bridge.publish_execution_result(result)
        return ExecuteResponse(
            exec_id=result.get("exec_id", "unknown"),
            status="completed",
            result=result,
        )
    
    # ========== Registry Endpoints - Local ==========
    
    @app.get("/api/registry/local")
    async def get_local_registry() -> dict[str, Any]:
        """Get local registry state."""
        try:
            # Would access via runtime.chorais_runtime_hub if available
            return {
                "node_id": runtime.node_id,
                "registry_type": "local",
                "families": {},  # Would populate from local registry
            }
        except Exception as e:
            raise_api_error(
                e,
                stage_id="web.api.registry",
                context={"endpoint": "/api/registry/local", "error_type": type(e).__name__}
            )
    
    # ========== Registry Endpoints - Distributed ==========
    
    @app.get("/api/registry/distributed")
    async def get_distributed_registry() -> RegistrySnapshotResponse:
        """Get distributed registry snapshot."""
        try:
            snapshot = runtime.distributed_registry.create_snapshot()
            return RegistrySnapshotResponse(
                snapshot_timestamp=snapshot.snapshot_timestamp,
                node_id=snapshot.node_id,
                entries=snapshot.entries,
                content_hash=snapshot.content_hash,
            )
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.post("/api/registry/export")
    async def export_registry(request: RegistryExportRequest) -> dict[str, Any]:
        """Export local registry to distributed tier."""
        try:
            # Would iterate through local registry and export objects
            # based on governance metadata
            return {
                "status": "exported",
                "node_id": runtime.node_id,
                "object_type": request.object_type,
                "timestamp": datetime.utcnow().isoformat(),
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.post("/api/registry/merge")
    async def merge_registry(request: RegistryMergeRequest) -> dict[str, Any]:
        """Merge distributed registry snapshot from peer."""
        try:
            # Deserialize and merge snapshot
            # This would use DistributedRegistrySnapshot.from_dict() in real implementation
            return {
                "status": "merged",
                "node_id": runtime.node_id,
                "timestamp": datetime.utcnow().isoformat(),
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    # ========== Observability Endpoints ==========
    
    @app.get("/api/observe")
    async def get_observability(
        tail: int = 50,
        filter_type: str | None = None,
    ) -> dict[str, Any]:
        """Get observability events."""
        try:
            events = runtime.observability_log
            
            # Filter if specified
            if filter_type:
                events = [e for e in events if filter_type in e.event_type]
            
            # Tail
            events = events[-tail:]
            
            return {
                "node_id": runtime.node_id,
                "event_count": len(events),
                "events": [e.to_dict() for e in events],
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    # ========== Presence Endpoints ==========
    
    @app.get("/api/presence")
    async def get_presence() -> PresenceResponse:
        """Get this node's presence information."""
        runtime.presence.last_heartbeat = datetime.utcnow().isoformat()
        return PresenceResponse(**runtime.presence.to_dict())
    
    @app.get("/api/presence/cluster")
    async def get_cluster_presence() -> dict[str, Any]:
        """Get presence of all nodes in cluster."""
        return {
            "mesh_id": runtime.mesh_id,
            "local_node": runtime.node_id,
            "cluster_members": list(runtime.cluster_membership),
            "peer_presence": {
                peer_id: peer.to_dict()
                for peer_id, peer in runtime.mesh_peers.items()
            },
            "timestamp": datetime.utcnow().isoformat(),
        }
    
    # ========== Cluster (Mesh) Endpoints ==========
    
    @app.post("/api/cluster/join")
    async def join_cluster(request: MeshJoinRequest) -> MeshJoinResponse:
        """Join mesh cluster."""
        try:
            if runtime.runtime_mode != RuntimeMode.MESH:
                raise HTTPException(status_code=400, detail="Not in mesh mode")
            
            result = runtime.join_mesh(
                request.peer_node_id,
                request.peer_endpoint,
            )
            return MeshJoinResponse(**result)
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.post("/api/cluster/leave")
    async def leave_cluster() -> MeshLeaveResponse:
        """Leave mesh cluster."""
        try:
            result = runtime.leave_mesh()
            return MeshLeaveResponse(**result)
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.get("/api/cluster/list")
    async def list_cluster_members() -> dict[str, Any]:
        """List all cluster members with their presence info."""
        members = []
        
        # Add local node
        members.append({
            "node_id": runtime.node_id,
            "instance_id": runtime.instance_id,
            "endpoint": runtime.endpoint,
            "runtime_mode": runtime.runtime_mode.value,
            "health_status": runtime.health_status.value,
            "is_local": True,
        })
        
        # Add peer nodes
        for peer_id, peer_presence in runtime.mesh_peers.items():
            members.append({
                "node_id": peer_id,
                "instance_id": peer_presence.instance_id,
                "endpoint": peer_presence.endpoint,
                "runtime_mode": peer_presence.runtime_mode,
                "health_status": peer_presence.health_status,
                "is_local": False,
            })
        
        return {
            "mesh_id": runtime.mesh_id,
            "local_node_id": runtime.node_id,
            "member_count": len(members),
            "members": sorted(members, key=lambda m: m["node_id"]),
            "timestamp": datetime.utcnow().isoformat(),
        }
    
    @app.post("/api/cluster/proxy")
    async def proxy_request(request: Request) -> dict[str, Any]:
        """Proxy a request to another cluster node."""
        try:
            body = await request.json()
            peer_node_id = body.get("peer_node_id")
            method = body.get("method", "GET").upper()
            path = body.get("path", "")
            data = body.get("data")
            
            # Find peer endpoint
            peer_endpoint = None
            for peer_id, peer_presence in runtime.mesh_peers.items():
                if peer_id == peer_node_id:
                    peer_endpoint = peer_presence.endpoint
                    break
            
            if not peer_endpoint:
                raise HTTPException(status_code=404, detail=f"Peer node {peer_node_id} not found")
            
            # Make proxy request
            import httpx
            async with httpx.AsyncClient() as client:
                if method == "GET":
                    resp = await client.get(f"{peer_endpoint}{path}")
                elif method == "POST":
                    resp = await client.post(f"{peer_endpoint}{path}", json=data)
                else:
                    raise HTTPException(status_code=400, detail=f"Unsupported method: {method}")
                
                return {
                    "status": "proxied",
                    "peer_node_id": peer_node_id,
                    "peer_endpoint": peer_endpoint,
                    "response": resp.json(),
                    "timestamp": datetime.utcnow().isoformat(),
                }
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.post("/api/shutdown")
    async def shutdown() -> dict[str, Any]:
        """Shutdown the runtime server."""
        try:
            result = runtime.shutdown()
            # Note: In a real implementation, we'd use a background task to shutdown the server
            return {
                "status": "shutting_down",
                "node_id": runtime.node_id,
                "timestamp": datetime.utcnow().isoformat(),
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    # ========== Diagnostics Endpoints ==========
    
    @app.get("/api/diagnostics")
    async def get_diagnostics() -> dict[str, Any]:
        """Get detailed diagnostics."""
        return {
            "node_id": runtime.node_id,
            "instance_id": runtime.instance_id,
            "runtime_mode": runtime.runtime_mode.value,
            "health_status": runtime.health_status.value,
            "mesh_id": runtime.mesh_id,
            "startup_time": runtime.startup_time,
            "cluster_members": sorted(runtime.cluster_membership),
            "active_executions": len(runtime.active_executions),
            "observability_events": len(runtime.observability_log),
            "registry_convergence": runtime.distributed_registry.get_convergence_status(),
        }
    
    # ========== WebSocket Endpoints (HITL-2) ==========
    
    # Initialize WebSocket handlers
    presence_ws = PresenceWebSocketHandler()
    observability_ws = ObservabilityWebSocketHandler()
    registry_ws = RegistryWebSocketHandler()
    cluster_ws = ClusterWebSocketHandler()
    
    @app.websocket("/ws/presence")
    async def websocket_presence(websocket: WebSocket) -> None:
        """WebSocket endpoint for presence live updates."""
        await websocket.accept()
        connection_id = str(uuid.uuid4())
        try:
            await presence_ws.accept_connection(websocket, connection_id)
        except WebSocketDisconnect:
            pass
    
    @app.websocket("/ws/observability")
    async def websocket_observability(websocket: WebSocket) -> None:
        """WebSocket endpoint for observability live updates."""
        await websocket.accept()
        connection_id = str(uuid.uuid4())
        try:
            await observability_ws.accept_connection(websocket, connection_id)
        except WebSocketDisconnect:
            pass
    
    @app.websocket("/ws/registry")
    async def websocket_registry(websocket: WebSocket) -> None:
        """WebSocket endpoint for distributed registry updates."""
        await websocket.accept()
        connection_id = str(uuid.uuid4())
        try:
            await registry_ws.accept_connection(websocket, connection_id)
        except WebSocketDisconnect:
            pass
    
    @app.websocket("/ws/cluster")
    async def websocket_cluster(websocket: WebSocket) -> None:
        """WebSocket endpoint for mesh cluster updates."""
        await websocket.accept()
        connection_id = str(uuid.uuid4())
        try:
            await cluster_ws.accept_connection(websocket, connection_id)
        except WebSocketDisconnect:
            pass
    
    # ========== Presence REST API Endpoints (HITL-2) ==========
    
    @app.get("/api/presence/nodes")
    async def get_presence_nodes() -> dict[str, Any]:
        """Get all node presence data."""
        return {
            "node_id": runtime.node_id,
            "nodes": {
                pid: {
                    "node_id": pid,
                    "node_health": peer.health_status if hasattr(peer, 'health_status') else "healthy",
                    "node_runtime_state": getattr(peer, 'runtime_state', {}),
                    "node_registry_state": getattr(peer, 'registry_state', {}),
                    "node_observability_state": getattr(peer, 'observability_state', {}),
                    "last_heartbeat": getattr(peer, 'last_heartbeat', datetime.utcnow().isoformat()),
                    "timestamp": datetime.utcnow().isoformat(),
                }
                for pid, peer in runtime.mesh_peers.items()
            },
            "timestamp": datetime.utcnow().isoformat(),
        }
    
    @app.get("/api/presence/nodes/{node_id}")
    async def get_presence_node(node_id: str) -> dict[str, Any]:
        """Get specific node presence data."""
        if node_id == runtime.node_id:
            # Local node
            return {
                "node_id": runtime.node_id,
                "node_health": "healthy",
                "node_runtime_state": {},
                "node_registry_state": {},
                "node_observability_state": {},
                "last_heartbeat": datetime.utcnow().isoformat(),
                "timestamp": datetime.utcnow().isoformat(),
            }
        elif node_id in runtime.mesh_peers:
            peer = runtime.mesh_peers[node_id]
            return {
                "node_id": node_id,
                "node_health": getattr(peer, 'health_status', 'healthy'),
                "node_runtime_state": getattr(peer, 'runtime_state', {}),
                "node_registry_state": getattr(peer, 'registry_state', {}),
                "node_observability_state": getattr(peer, 'observability_state', {}),
                "last_heartbeat": getattr(peer, 'last_heartbeat', datetime.utcnow().isoformat()),
                "timestamp": datetime.utcnow().isoformat(),
            }
        else:
            raise HTTPException(status_code=404, detail=f"Node not found: {node_id}")
    
    @app.get("/api/presence/cluster")
    async def get_presence_cluster() -> dict[str, Any]:
        """Get cluster presence data."""
        return {
            "mesh_id": runtime.mesh_id or "unknown",
            "cluster_size": len(runtime.cluster_membership) + 1,  # +1 for self
            "nodes": [
                {
                    "node_id": runtime.node_id,
                    "node_health": "healthy",
                    "endpoint": getattr(runtime, 'endpoint', 'unknown'),
                    "last_heartbeat": datetime.utcnow().isoformat(),
                }
            ] + [
                {
                    "node_id": pid,
                    "node_health": getattr(peer, 'health_status', 'healthy'),
                    "endpoint": getattr(peer, 'endpoint', 'unknown'),
                    "last_heartbeat": getattr(peer, 'last_heartbeat', datetime.utcnow().isoformat()),
                }
                for pid, peer in runtime.mesh_peers.items()
            ],
            "timestamp": datetime.utcnow().isoformat(),
        }
    
    @app.get("/api/presence/health")
    async def get_presence_health() -> dict[str, Any]:
        """Get presence health summary.

        AD2-WP3.3 (AP-1): node health is now derived from actual peer
        health status (previously only the local node was counted
        healthy); ``avg_response_time_ms`` was a hardcoded constant with
        no measurement source and is removed rather than fabricated.
        """
        nodes = runtime.cluster_membership | {runtime.node_id}
        peers = {p.node_id: p for p in runtime.mesh_peers.values()}
        healthy_count = 0
        for node_id in nodes:
            if node_id == runtime.node_id:
                if runtime.health_status.value == "healthy":
                    healthy_count += 1
            else:
                peer = peers.get(node_id)
                if peer is not None and peer.health_status == "healthy":
                    healthy_count += 1

        return {
            "total_nodes": len(nodes),
            "healthy_nodes": healthy_count,
            "degraded_nodes": 0,
            "unhealthy_nodes": len(nodes) - healthy_count,
            "last_update": datetime.utcnow().isoformat(),
        }
    
    @app.get("/api/presence/observability")
    async def get_presence_observability() -> dict[str, Any]:
        """Get presence observability summary.

        AD2-WP3.3 (AP-1): previously reported ``events_per_second``,
        ``error_rate`` and ``average_latency_ms`` as hardcoded constants
        with no measurement source; they are removed rather than fabricated.
        ``total_events`` is real (observability log length).
        """
        return {
            "total_events": len(runtime.observability_log),
            "last_update": datetime.utcnow().isoformat(),
        }

    # ========== AD2-WP3.1: Operator surface reachable through the platform ==========
    # Serve the Presence SPA (built into chorais/web/static by the Presence
    # build) from this origin so the operator/end-user surfaces are reachable
    # through the running platform (AC-P31-1). Mounted last so API and WS
    # routes registered above take precedence.
    static_dir = Path(__file__).resolve().parents[2] / "chorais" / "web" / "static"
    if static_dir.is_dir():
        app.mount("/", StaticFiles(directory=str(static_dir), html=True), name="static")

    return app
