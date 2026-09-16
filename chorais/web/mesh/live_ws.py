"""Live WebSocket telemetry stream handler (CEIT-2.8.5.3).

Manages WebSocket connections for live mesh telemetry streaming with
subscription filtering, RBAC enforcement, and automatic reconnection support.
"""

from __future__ import annotations

import asyncio
import json
from typing import Dict, List, Set
from datetime import datetime, timezone

from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends, status
from fastapi.exceptions import WebSocketException

from chorais.web.rbac.enforcer import enforce_permission
from chorais.web.security.envelope import get_current_envelope, SecurityEnvelopeRequest

from .telemetry_models import (
    LiveTelemetryEvent,
    Subscription,
    SubscriptionType,
    TelemetryMessage,
)

router = APIRouter(prefix="/api/mesh/telemetry", tags=["mesh_telemetry"])

# Global connection manager
class ConnectionManager:
    """Manages WebSocket connections and subscriptions."""

    def __init__(self):
        """Initialize connection manager."""
        self.active_connections: Dict[str, WebSocket] = {}
        self.subscriptions: Dict[str, List[Subscription]] = {}
        self.client_envelopes: Dict[str, SecurityEnvelopeRequest] = {}
        self.lock = asyncio.Lock()

    async def connect(self, client_id: str, websocket: WebSocket, envelope: SecurityEnvelopeRequest):
        """Register client connection."""
        await websocket.accept()
        async with self.lock:
            self.active_connections[client_id] = websocket
            self.subscriptions[client_id] = []
            self.client_envelopes[client_id] = envelope

    async def disconnect(self, client_id: str):
        """Unregister client connection."""
        async with self.lock:
            if client_id in self.active_connections:
                del self.active_connections[client_id]
                del self.subscriptions[client_id]
                del self.client_envelopes[client_id]

    async def add_subscription(self, client_id: str, subscription: Subscription):
        """Add subscription for client."""
        async with self.lock:
            if client_id in self.subscriptions:
                self.subscriptions[client_id].append(subscription)

    async def broadcast_event(self, event: LiveTelemetryEvent):
        """Broadcast event to matching subscribers."""
        event_dict = event.to_dict()
        message = TelemetryMessage(
            message_type="event",
            event=event,
            timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
        )
        message_json = json.dumps(message.to_dict(), sort_keys=True)

        async with self.lock:
            disconnected_clients = []
            for client_id, subs in self.subscriptions.items():
                # Check if client has matching subscription
                for sub in subs:
                    if sub.matches(event):
                        # Send event to client
                        try:
                            websocket = self.active_connections.get(client_id)
                            if websocket:
                                await websocket.send_text(message_json)
                        except Exception as e:
                            # Mark for disconnection
                            disconnected_clients.append(client_id)
                        break

            # Clean up disconnected clients
            for client_id in disconnected_clients:
                if client_id in self.active_connections:
                    try:
                        await self.active_connections[client_id].close()
                    except Exception:
                        pass
                    del self.active_connections[client_id]
                    del self.subscriptions[client_id]
                    del self.client_envelopes[client_id]

    async def send_error(self, client_id: str, error_reason: str):
        """Send error message to client."""
        message = TelemetryMessage(
            message_type="error",
            error_reason=error_reason,
            timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
        )
        try:
            websocket = self.active_connections.get(client_id)
            if websocket:
                await websocket.send_text(json.dumps(message.to_dict(), sort_keys=True))
        except Exception:
            pass


# Global manager
manager = ConnectionManager()


@router.websocket("/ws")
async def websocket_telemetry(
    websocket: WebSocket,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """WebSocket endpoint for live telemetry streaming.

    Client can subscribe with:
    ```json
    {
        "action": "subscribe",
        "subscription_id": "sub_1",
        "subscription_type": "all_events",
        "node_ids": ["node_0"],
        "subsystems": ["routing"],
        "metric_types": ["node_latency_sample"],
        "min_severity": "info"
    }
    ```
    """
    client_id = f"{envelope.user_id}_{datetime.now(timezone.utc).timestamp()}"

    try:
        # Verify read permission
        enforce_permission(envelope, "mesh:telemetry:read")

        await manager.connect(client_id, websocket, envelope)

        while True:
            # Receive message from client
            data = await websocket.receive_text()
            try:
                message = json.loads(data)
                action = message.get("action")

                if action == "subscribe":
                    # Create subscription
                    sub_type = message.get("subscription_type", "all_events")
                    subscription = Subscription(
                        subscription_id=message.get("subscription_id", f"sub_{client_id}"),
                        subscription_type=SubscriptionType(sub_type),
                        node_ids=message.get("node_ids"),
                        subsystems=message.get("subsystems"),
                        metric_types=message.get("metric_types"),
                    )
                    await manager.add_subscription(client_id, subscription)

                    # Send ack
                    ack_msg = TelemetryMessage(
                        message_type="subscription_ack",
                        timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
                    )
                    await websocket.send_text(json.dumps(ack_msg.to_dict(), sort_keys=True))

                elif action == "ping":
                    # Echo ping
                    await websocket.send_text(
                        json.dumps(
                            {
                                "message_type": "pong",
                                "timestamp_utc": datetime.now(timezone.utc).isoformat() + "Z",
                            },
                            sort_keys=True,
                        )
                    )

            except Exception as e:
                await manager.send_error(client_id, f"Invalid message: {str(e)}")

    except WebSocketDisconnect:
        await manager.disconnect(client_id)
    except Exception as e:
        await manager.disconnect(client_id)
        raise


async def broadcast_telemetry_event(event: LiveTelemetryEvent):
    """Public API to broadcast telemetry event to all subscribers."""
    await manager.broadcast_event(event)


def get_connection_manager() -> ConnectionManager:
    """Get global connection manager."""
    return manager
