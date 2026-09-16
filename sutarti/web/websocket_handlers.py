"""
WebSocket handlers for presence, observability, registry, and cluster live data.

These handlers support streaming live data from the Sutarti runtime to connected clients.
"""

import asyncio
import json
import logging
from datetime import datetime, timezone
from typing import Any, Callable, Optional, Set
from dataclasses import asdict, dataclass

from chorais.web.live.resilience import (
    WebSocketResilientConnection,
    MembershipUpdateContext,
    BroadcastMessage,
    register_connection,
    unregister_connection,
    broadcast_to_all,
)
from sutarti.web.ws_error_formatter import create_ws_error_message

logger = logging.getLogger(__name__)


@dataclass
class ConnectionContext:
    """Context for a WebSocket connection."""
    connection_id: str
    client_address: str
    connected_at: str
    subscriptions: Set[str]


class PresenceWebSocketHandler:
    """Handles presence WebSocket connections."""
    
    # Heartbeat interval managed by resilience layer (5 seconds)
    HEARTBEAT_INTERVAL = 5
    
    def __init__(self):
        self.connections: dict[str, WebSocketResilientConnection] = {}
    
    @property
    def heartbeat_interval(self) -> int:
        """Backward compatibility property for heartbeat interval."""
        return self.HEARTBEAT_INTERVAL
    
    async def accept_connection(self, websocket: Any, connection_id: str) -> None:
        """Accept and manage a WebSocket connection using resilience layer."""
        # Create resilient connection
        conn = WebSocketResilientConnection(
            connection_id=connection_id,
            websocket=websocket,
            client_address=str(websocket.client),
            on_disconnect=lambda cid: self._on_connection_disconnect(cid),
        )
        
        # Register connection
        self.connections[connection_id] = conn
        await register_connection(conn)
        
        logger.info(f"[PresenceWS] Resilient connection accepted: {connection_id}")
        
        try:
            # Establish connection
            success = await conn.connect()
            if not success:
                logger.error(f"[PresenceWS] Failed to establish connection {connection_id}")
                error_frame = create_ws_error_message(
                    RuntimeError("Failed to establish connection"),
                    stage_id="web.ws.presence",
                    context={"connection_id": connection_id}
                )
                try:
                    await websocket.send_json(error_frame)
                except Exception as send_err:
                    logger.error(f"[PresenceWS] Failed to send error frame: {send_err}")
                return
            
            # Subscribe to default channels
            await conn.subscribe({"presence", "cluster", "health"})
            
            # Handle lifecycle
            await conn.handle_connection_lifecycle()
            
        except Exception as e:
            logger.error(f"[PresenceWS] Connection error {connection_id}: {e}")
            error_frame = create_ws_error_message(
                e,
                stage_id="web.ws.presence",
                context={"connection_id": connection_id, "error_type": type(e).__name__}
            )
            try:
                await websocket.send_json(error_frame)
            except Exception as send_err:
                logger.error(f"[PresenceWS] Failed to send error frame: {send_err}")
        finally:
            await unregister_connection(connection_id)
            logger.info(f"[PresenceWS] Connection closed: {connection_id}")
    
    def _on_connection_disconnect(self, connection_id: str) -> None:
        """Handle connection disconnect."""
        if connection_id in self.connections:
            del self.connections[connection_id]
            logger.info(f"[PresenceWS] Connection removed: {connection_id}")
    
    async def broadcast_presence_event(self, event: dict, channels: list[str]) -> None:
        """Broadcast a presence event using deterministic messaging."""
        message = BroadcastMessage(
            sequence_number=0,  # Will be set by resilience layer
            timestamp=datetime.now(timezone.utc).isoformat() + "Z",
            message_type="presence_event",
            content=event,
            target_channels=set(channels),
        )
        
        # Broadcast through resilience layer
        stats = await broadcast_to_all(
            message_type="presence_event",
            content=event,
            target_channels=set(channels),
        )
        
        logger.info(f"[PresenceWS] Broadcast to {stats['successful']} connections")


class ObservabilityWebSocketHandler:
    """Handles observability WebSocket connections."""
    
    # Heartbeat interval managed by resilience layer (5 seconds)
    HEARTBEAT_INTERVAL = 5
    
    def __init__(self):
        self.connections: dict[str, WebSocketResilientConnection] = {}
    
    @property
    def heartbeat_interval(self) -> int:
        """Backward compatibility property for heartbeat interval."""
        return self.HEARTBEAT_INTERVAL
    
    async def accept_connection(self, websocket: Any, connection_id: str) -> None:
        """Accept and manage a WebSocket connection using resilience layer."""
        # Create resilient connection
        conn = WebSocketResilientConnection(
            connection_id=connection_id,
            websocket=websocket,
            client_address=str(websocket.client),
            on_disconnect=lambda cid: self._on_connection_disconnect(cid),
        )
        
        # Register connection
        self.connections[connection_id] = conn
        await register_connection(conn)
        
        logger.info(f"[ObservabilityWS] Resilient connection accepted: {connection_id}")
        
        try:
            # Establish connection
            success = await conn.connect()
            if not success:
                logger.error(f"[ObservabilityWS] Failed to establish connection {connection_id}")
                return
            
            # Handle lifecycle
            await conn.handle_connection_lifecycle()
            
        except Exception as e:
            logger.error(f"[ObservabilityWS] Connection error {connection_id}: {e}")
        finally:
            await unregister_connection(connection_id)
            logger.info(f"[ObservabilityWS] Connection closed: {connection_id}")
    
    def _on_connection_disconnect(self, connection_id: str) -> None:
        """Handle connection disconnect."""
        if connection_id in self.connections:
            del self.connections[connection_id]
            logger.info(f"[ObservabilityWS] Connection removed: {connection_id}")
    
    async def broadcast_observability_event(self, event: dict, channels: list[str]) -> None:
        """Broadcast an observability event using deterministic messaging."""
        # Broadcast through resilience layer
        stats = await broadcast_to_all(
            message_type="observability_event",
            content=event,
            target_channels=set(channels),
        )
        
        logger.info(f"[ObservabilityWS] Broadcast to {stats['successful']} connections")


class RegistryWebSocketHandler:
    """Handles distributed registry WebSocket connections."""
    
    # Heartbeat interval managed by resilience layer (5 seconds)
    HEARTBEAT_INTERVAL = 5
    
    def __init__(self):
        self.connections: dict[str, WebSocketResilientConnection] = {}
    
    @property
    def heartbeat_interval(self) -> int:
        """Backward compatibility property for heartbeat interval."""
        return self.HEARTBEAT_INTERVAL
    
    async def accept_connection(self, websocket: Any, connection_id: str) -> None:
        """Accept and manage a WebSocket connection using resilience layer."""
        # Create resilient connection
        conn = WebSocketResilientConnection(
            connection_id=connection_id,
            websocket=websocket,
            client_address=str(websocket.client),
            on_disconnect=lambda cid: self._on_connection_disconnect(cid),
        )
        
        # Register connection
        self.connections[connection_id] = conn
        await register_connection(conn)
        
        logger.info(f"[RegistryWS] Resilient connection accepted: {connection_id}")
        
        try:
            # Establish connection
            success = await conn.connect()
            if not success:
                logger.error(f"[RegistryWS] Failed to establish connection {connection_id}")
                return
            
            # Handle lifecycle
            await conn.handle_connection_lifecycle()
            
        except Exception as e:
            logger.error(f"[RegistryWS] Connection error {connection_id}: {e}")
        finally:
            await unregister_connection(connection_id)
            logger.info(f"[RegistryWS] Connection closed: {connection_id}")
    
    def _on_connection_disconnect(self, connection_id: str) -> None:
        """Handle connection disconnect."""
        if connection_id in self.connections:
            del self.connections[connection_id]
            logger.info(f"[RegistryWS] Connection removed: {connection_id}")
    
    async def broadcast_registry_event(self, event: dict, channels: list[str]) -> None:
        """Broadcast a registry event using deterministic messaging."""
        # Broadcast through resilience layer
        stats = await broadcast_to_all(
            message_type="registry_event",
            content=event,
            target_channels=set(channels),
        )
        
        logger.info(f"[RegistryWS] Broadcast to {stats['successful']} connections")


class ClusterWebSocketHandler:
    """Handles mesh cluster WebSocket connections."""
    
    # Heartbeat interval managed by resilience layer (5 seconds)
    HEARTBEAT_INTERVAL = 5
    
    def __init__(self):
        self.connections: dict[str, WebSocketResilientConnection] = {}
    
    @property
    def heartbeat_interval(self) -> int:
        """Backward compatibility property for heartbeat interval."""
        return self.HEARTBEAT_INTERVAL
    
    async def accept_connection(self, websocket: Any, connection_id: str) -> None:
        """Accept and manage a WebSocket connection using resilience layer."""
        # Create resilient connection
        conn = WebSocketResilientConnection(
            connection_id=connection_id,
            websocket=websocket,
            client_address=str(websocket.client),
            on_disconnect=lambda cid: self._on_connection_disconnect(cid),
        )
        
        # Register connection
        self.connections[connection_id] = conn
        await register_connection(conn)
        
        logger.info(f"[ClusterWS] Resilient connection accepted: {connection_id}")
        
        try:
            # Establish connection
            success = await conn.connect()
            if not success:
                logger.error(f"[ClusterWS] Failed to establish connection {connection_id}")
                return
            
            # Subscribe to default channels
            await conn.subscribe({"topology", "membership", "health"})
            
            # Handle lifecycle
            await conn.handle_connection_lifecycle()
            
        except Exception as e:
            logger.error(f"[ClusterWS] Connection error {connection_id}: {e}")
        finally:
            await unregister_connection(connection_id)
            logger.info(f"[ClusterWS] Connection closed: {connection_id}")
    
    def _on_connection_disconnect(self, connection_id: str) -> None:
        """Handle connection disconnect."""
        if connection_id in self.connections:
            del self.connections[connection_id]
            logger.info(f"[ClusterWS] Connection removed: {connection_id}")
    
    async def broadcast_cluster_event(self, event: dict, channels: list[str]) -> None:
        """Broadcast a cluster event using deterministic messaging."""
        # Broadcast through resilience layer
        stats = await broadcast_to_all(
            message_type="cluster_event",
            content=event,
            target_channels=set(channels),
        )
        
        logger.info(f"[ClusterWS] Broadcast to {stats['successful']} connections")
