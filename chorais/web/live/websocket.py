"""WebSocket endpoint for live data streaming.

Implements:
- WebSocket connection handling
- Subscription negotiation
- Heartbeat/ping mechanism
- Graceful disconnect
- RBAC enforcement
"""

import asyncio
import json
import logging
from typing import Optional

from fastapi import WebSocket, WebSocketDisconnect, status
from starlette.authentication import UnauthenticatedUser

from chorais.web.rbac import permissions_for_role_strings
from chorais.web.rbac.vocabulary import resolve_permission
from chorais.web.auth.sessions import SessionStore, Session
from .manager import get_live_feed_manager
from .events import deserialize_event

logger = logging.getLogger(__name__)

HEARTBEAT_INTERVAL = 30  # seconds


class WebSocketLiveManager:
    """Manages WebSocket connections for live data."""
    
    def __init__(self):
        """Initialize."""
        self.connections: dict = {}  # client_id -> WebSocket
        self.feed_manager = get_live_feed_manager()
    
    async def handle_connection(
        self,
        websocket: WebSocket,
        client_id: str,
        session: Optional[Session] = None,
    ) -> None:
        """Handle a WebSocket connection.
        
        Args:
            websocket: WebSocket connection
            client_id: Unique client identifier
            session: Optional session for auth
        """
        await websocket.accept()
        self.connections[client_id] = websocket
        await self.feed_manager.register_client(client_id)
        logger.info(f"WebSocket connected: {client_id}")
        
        try:
            # Register broadcast callback
            async def broadcast_to_client(client_ids: set, message: str):
                if client_id in client_ids and client_id in self.connections:
                    try:
                        await self.connections[client_id].send_text(message)
                    except Exception as err:
                        logger.error(f"Failed to send to {client_id}: {err}")
            
            # Start heartbeat task
            heartbeat_task = asyncio.create_task(self._heartbeat(websocket, client_id))
            
            try:
                while True:
                    # Receive subscription message
                    data = await websocket.receive_text()
                    message = json.loads(data)
                    
                    await self._handle_message(
                        client_id, message, session, broadcast_to_client
                    )
            finally:
                heartbeat_task.cancel()
                
        except WebSocketDisconnect:
            logger.info(f"WebSocket disconnected: {client_id}")
        except Exception as err:
            logger.error(f"WebSocket error ({client_id}): {err}")
        finally:
            await self.feed_manager.unregister_client(client_id)
            if client_id in self.connections:
                del self.connections[client_id]
    
    async def _handle_message(
        self,
        client_id: str,
        message: dict,
        session: Optional[Session],
        broadcast_callback,
    ) -> None:
        """Handle incoming WebSocket message."""
        action = message.get('action')
        channel = message.get('channel')
        
        if not action or not channel:
            logger.warning(f"Invalid message format from {client_id}")
            return
        
        # Validate RBAC
        if session and not self._check_permission(channel, session.roles):
            logger.warning(f"Unauthorized subscription: {client_id} -> {channel}")
            await self._send_error(
                self.connections[client_id],
                "Unauthorized"
            )
            return
        
        if action == 'subscribe':
            await self.feed_manager.subscribe(client_id, channel)
            await self.feed_manager.register_broadcast_callback(channel, broadcast_callback)
            logger.debug(f"Client {client_id} subscribed to {channel}")
        
        elif action == 'unsubscribe':
            await self.feed_manager.unsubscribe(client_id, channel)
            logger.debug(f"Client {client_id} unsubscribed from {channel}")
        
        else:
            logger.warning(f"Unknown action: {action}")
    
    # WS-3 (CAND-0146 P3, unified authorisation layer): channel requirements
    # are expressed in the dot vocabulary and resolved to the canonical
    # Permission enum through the ONE vocabulary map; enforcement is the ONE
    # role model (chorais.web.rbac), not the legacy per-surface matrix. The
    # check runs on the operator origin, so its authority MUST be the unified
    # layer (WS3-AC-1).
    LIVE_CHANNEL_PERMISSIONS: dict[str, str] = {
        'runtime_summary': 'runtime.read',
        'artifacts': 'runtime.read',
        # The sutarti origin's real execution-event channel (SutartiLiveBridge
        # publishes started/failed/completed there). Execution state is runtime
        # state -> READ, consistent with the published HTTP counterpart
        # GET /api/live/{channel} in sutarti.web.authorisation.ROUTE_PERMISSIONS.
        'executions': 'runtime.read',
        'background_jobs': 'background.read',
        'plugins': 'plugins.read',
        'determinism': 'governance.read',
        'replay': 'governance.read',
        'routing': 'routing.read',
    }

    def _check_permission(self, channel: str, user_roles: list) -> bool:
        """Check if the session's resolved roles grant the channel permission
        under the unified role model. Deny-by-default: unknown channel or
        unresolvable requirement grants nothing."""
        alias = self.LIVE_CHANNEL_PERMISSIONS.get(channel)
        if alias is None:
            logger.warning(f"Unknown channel: {channel}")
            return False
        required = resolve_permission(alias)
        if required is None:
            logger.warning(f"Channel requirement not resolvable: {channel} -> {alias}")
            return False
        return required in permissions_for_role_strings(user_roles)
    
    async def _heartbeat(self, websocket: WebSocket, client_id: str) -> None:
        """Send heartbeat ping every 30 seconds."""
        try:
            while True:
                await asyncio.sleep(HEARTBEAT_INTERVAL)
                try:
                    await websocket.send_json({'type': 'ping'})
                except Exception as err:
                    logger.debug(f"Heartbeat failed for {client_id}: {err}")
                    break
        except asyncio.CancelledError:
            pass
    
    async def _send_error(self, websocket: WebSocket, message: str) -> None:
        """Send error message to client."""
        try:
            await websocket.send_json({'type': 'error', 'message': message})
        except Exception as err:
            logger.error(f"Failed to send error: {err}")


# Global WebSocket manager
_ws_manager: Optional[WebSocketLiveManager] = None


def get_websocket_live_manager() -> WebSocketLiveManager:
    """Get or create the global WebSocketLiveManager."""
    global _ws_manager
    if _ws_manager is None:
        _ws_manager = WebSocketLiveManager()
    return _ws_manager


def reset_websocket_manager() -> None:
    """Reset manager (for testing)."""
    global _ws_manager
    _ws_manager = None
