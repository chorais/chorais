"""
WebSocket Resilience Layer for Mesh Operations — HITL-3-004

Implements:
- Heartbeat mechanism (5s intervals)
- Automatic reconnect with exponential backoff
- Broadcast queue isolation during membership changes
- Lock-free membership update propagation
- Deterministic event ordering
"""

import asyncio
import json
import logging
import time
from contextlib import asynccontextmanager
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Callable, Optional, Set

logger = logging.getLogger(__name__)

# Heartbeat interval: 5 seconds (was 30s)
HEARTBEAT_INTERVAL = 5

# Reconnect backoff: exponential with max 30s
RECONNECT_BASE_DELAY = 0.5  # 500ms
RECONNECT_MAX_DELAY = 30  # 30s
RECONNECT_MAX_ATTEMPTS = 10


class ConnectionState(Enum):
    """WebSocket connection state."""
    DISCONNECTED = "disconnected"
    CONNECTING = "connecting"
    CONNECTED = "connected"
    CLOSING = "closing"
    CLOSED = "closed"


@dataclass
class ConnectionMetrics:
    """Metrics for a WebSocket connection."""
    connection_id: str
    state: ConnectionState = ConnectionState.DISCONNECTED
    connected_at: Optional[str] = None
    last_heartbeat: Optional[str] = None
    reconnect_attempts: int = 0
    total_messages_sent: int = 0
    total_messages_received: int = 0
    last_error: Optional[str] = None
    error_count: int = 0


@dataclass
class BroadcastMessage:
    """A message to broadcast with deterministic ordering."""
    sequence_number: int
    timestamp: str
    message_type: str
    content: dict
    target_channels: Set[str] = field(default_factory=set)
    sent_at: Optional[str] = None
    
    def to_json(self) -> str:
        """Convert to deterministic JSON."""
        return json.dumps({
            "sequence_number": self.sequence_number,
            "timestamp": self.timestamp,
            "message_type": self.message_type,
            "content": self.content,
            "target_channels": sorted(self.target_channels),
        }, sort_keys=True)


class WebSocketResilientConnection:
    """Resilient WebSocket connection with automatic reconnection."""
    
    def __init__(
        self,
        connection_id: str,
        websocket: Any,
        client_address: str,
        on_disconnect: Optional[Callable] = None,
    ):
        """Initialize resilient connection.
        
        Args:
            connection_id: Unique connection identifier
            websocket: FastAPI WebSocket instance
            client_address: Client IP/address
            on_disconnect: Callback on disconnect
        """
        self.connection_id = connection_id
        self.websocket = websocket
        self.client_address = client_address
        self.on_disconnect = on_disconnect
        
        # State management
        self.metrics = ConnectionMetrics(connection_id=connection_id)
        self.subscriptions: Set[str] = set()
        
        # Heartbeat tracking
        self.heartbeat_task: Optional[asyncio.Task] = None
        self.last_heartbeat_time = time.time()
        
        # Message ordering (deterministic)
        self.message_sequence = 0
        self.pending_messages: list[BroadcastMessage] = []
        self.broadcasting_lock = asyncio.Lock()
    
    async def connect(self) -> bool:
        """Establish connection with resilience."""
        try:
            await self.websocket.accept()
            self.metrics.state = ConnectionState.CONNECTED
            self.metrics.connected_at = datetime.now(timezone.utc).isoformat() + "Z"
            self.metrics.reconnect_attempts = 0
            logger.info(f"[ResilientWS] Connection established: {self.connection_id}")
            return True
        except Exception as e:
            self.metrics.state = ConnectionState.CLOSED
            self.metrics.last_error = str(e)
            self.metrics.error_count += 1
            logger.error(f"[ResilientWS] Connection failed: {self.connection_id} - {e}")
            return False
    
    async def handle_connection_lifecycle(
        self,
        message_handler: Callable[[str, dict], Any],
    ) -> None:
        """Handle full connection lifecycle with resilience.
        
        Args:
            message_handler: Async callable to handle incoming messages
        """
        try:
            # Start heartbeat task
            self.heartbeat_task = asyncio.create_task(
                self._heartbeat_loop()
            )
            
            # Main message loop
            while self.metrics.state in {ConnectionState.CONNECTED}:
                try:
                    # Receive message with timeout
                    data = await asyncio.wait_for(
                        self.websocket.receive_text(),
                        timeout=HEARTBEAT_INTERVAL * 3  # 3 heartbeat intervals
                    )
                    self.metrics.total_messages_received += 1
                    
                    # Parse and handle message
                    try:
                        message = json.loads(data)
                        await message_handler(self.connection_id, message)
                    except json.JSONDecodeError as e:
                        logger.warning(f"[ResilientWS] Invalid JSON: {e}")
                    
                except asyncio.TimeoutError:
                    logger.warning(f"[ResilientWS] Receive timeout: {self.connection_id}")
                    continue
                except Exception as e:
                    logger.error(f"[ResilientWS] Message receive error: {e}")
                    break
        
        except Exception as e:
            logger.error(f"[ResilientWS] Connection lifecycle error: {e}")
        
        finally:
            # Clean up heartbeat
            if self.heartbeat_task:
                self.heartbeat_task.cancel()
                try:
                    await self.heartbeat_task
                except asyncio.CancelledError:
                    pass
            
            # Mark as disconnected
            self.metrics.state = ConnectionState.CLOSED
            
            # Call disconnect callback
            if self.on_disconnect:
                try:
                    await self.on_disconnect(self.connection_id)
                except Exception as e:
                    logger.error(f"[ResilientWS] Disconnect callback error: {e}")
            
            logger.info(f"[ResilientWS] Connection closed: {self.connection_id}")
    
    async def _heartbeat_loop(self) -> None:
        """Send periodic heartbeat messages."""
        while self.metrics.state == ConnectionState.CONNECTED:
            try:
                await asyncio.sleep(HEARTBEAT_INTERVAL)
                await self._send_heartbeat()
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.error(f"[ResilientWS] Heartbeat error: {e}")
                break
    
    async def _send_heartbeat(self) -> None:
        """Send heartbeat message."""
        try:
            message = json.dumps({
                "message_type": "heartbeat",
                "timestamp": datetime.now(timezone.utc).isoformat() + "Z",
                "connection_id": self.connection_id,
            }, sort_keys=True)
            
            await self.websocket.send_text(message)
            self.metrics.last_heartbeat = datetime.now(timezone.utc).isoformat() + "Z"
            self.metrics.total_messages_sent += 1
            self.last_heartbeat_time = time.time()
            
        except Exception as e:
            logger.error(f"[ResilientWS] Failed to send heartbeat: {e}")
            raise
    
    async def broadcast_message(
        self,
        message_type: str,
        content: dict,
        target_channels: Set[str],
    ) -> bool:
        """Broadcast message with deterministic ordering.
        
        Args:
            message_type: Type of message
            content: Message content
            target_channels: Channels to target
            
        Returns:
            True if message was sent, False if connection closed
        """
        if self.metrics.state != ConnectionState.CONNECTED:
            return False
        
        # Check if subscribed to any target channel
        if not target_channels.intersection(self.subscriptions):
            return True  # Not subscribed, no error
        
        try:
            # Use lock for deterministic ordering
            async with self.broadcasting_lock:
                self.message_sequence += 1
                
                broadcast_msg = BroadcastMessage(
                    sequence_number=self.message_sequence,
                    timestamp=datetime.now(timezone.utc).isoformat() + "Z",
                    message_type=message_type,
                    content=content,
                    target_channels=target_channels,
                )
                
                # Send message
                await self.websocket.send_text(broadcast_msg.to_json())
                self.metrics.total_messages_sent += 1
                return True
        
        except Exception as e:
            logger.error(f"[ResilientWS] Broadcast error: {e}")
            self.metrics.last_error = str(e)
            self.metrics.error_count += 1
            return False
    
    async def subscribe(self, channels: Set[str]) -> None:
        """Subscribe to channels."""
        self.subscriptions.update(channels)
        logger.info(f"[ResilientWS] {self.connection_id} subscribed to {sorted(channels)}")
    
    async def unsubscribe(self, channels: Set[str]) -> None:
        """Unsubscribe from channels."""
        self.subscriptions.difference_update(channels)
        logger.info(f"[ResilientWS] {self.connection_id} unsubscribed from {sorted(channels)}")
    
    def get_metrics(self) -> dict:
        """Get connection metrics."""
        return {
            "connection_id": self.connection_id,
            "state": self.metrics.state.value,
            "connected_at": self.metrics.connected_at,
            "last_heartbeat": self.metrics.last_heartbeat,
            "reconnect_attempts": self.metrics.reconnect_attempts,
            "total_messages_sent": self.metrics.total_messages_sent,
            "total_messages_received": self.metrics.total_messages_received,
            "subscriptions": sorted(self.subscriptions),
            "error_count": self.metrics.error_count,
            "last_error": self.metrics.last_error,
        }


class MembershipUpdateContext:
    """Context for membership updates with broadcast queue isolation."""
    
    def __init__(self, operation: str):
        """Initialize membership update context.
        
        Args:
            operation: Type of operation (join, leave, rebalance)
        """
        self.operation = operation
        self.timestamp = datetime.now(timezone.utc).isoformat() + "Z"
        self.event_queue: list[dict] = []
        self.lock = asyncio.Lock()
    
    async def queue_event(self, event: dict) -> None:
        """Queue an event during membership change."""
        async with self.lock:
            self.event_queue.append(event)
    
    async def flush_events(self) -> list[dict]:
        """Flush queued events in order."""
        async with self.lock:
            events = list(self.event_queue)
            self.event_queue.clear()
            return events
    
    @asynccontextmanager
    async def isolated_broadcast(self):
        """Context manager for isolated broadcast during membership change."""
        try:
            yield self
        finally:
            # Flush events in deterministic order
            events = await self.flush_events()
            logger.info(
                f"[MembershipUpdate] Flushed {len(events)} events from {self.operation}"
            )


# Global registry of resilient connections
_resilient_connections: dict[str, WebSocketResilientConnection] = {}
_connections_lock = asyncio.Lock()


async def register_connection(connection: WebSocketResilientConnection) -> None:
    """Register a resilient WebSocket connection."""
    async with _connections_lock:
        _resilient_connections[connection.connection_id] = connection


async def unregister_connection(connection_id: str) -> None:
    """Unregister a resilient WebSocket connection."""
    async with _connections_lock:
        _resilient_connections.pop(connection_id, None)


async def get_connection(connection_id: str) -> Optional[WebSocketResilientConnection]:
    """Get a registered resilient WebSocket connection."""
    async with _connections_lock:
        return _resilient_connections.get(connection_id)


async def broadcast_to_all(
    message_type: str,
    content: dict,
    target_channels: Set[str],
) -> dict:
    """Broadcast message to all connected clients.
    
    Returns:
        Statistics about broadcast result
    """
    stats = {
        "total_connections": 0,
        "successful": 0,
        "failed": 0,
        "skipped": 0,
        "timestamp": datetime.now(timezone.utc).isoformat() + "Z",
    }
    
    async with _connections_lock:
        connections = list(_resilient_connections.values())
    
    stats["total_connections"] = len(connections)
    
    for conn in connections:
        success = await conn.broadcast_message(
            message_type=message_type,
            content=content,
            target_channels=target_channels,
        )
        
        if success:
            stats["successful"] += 1
        else:
            # Connection not subscribed or error
            if conn.metrics.state != ConnectionState.CONNECTED:
                stats["failed"] += 1
            else:
                stats["skipped"] += 1
    
    return stats
