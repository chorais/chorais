"""Live data manager for WebSocket connections and event broadcasting.

Manages:
- WebSocket client connections
- Channel subscriptions
- Event broadcasting
- Event throttling (max 10 Hz)
- Heartbeat/ping mechanism
"""

import asyncio
import time
from typing import Dict, Set, Callable, Optional, List
from collections import defaultdict
from datetime import datetime
import logging

from .events import LiveEvent, serialize_event

logger = logging.getLogger(__name__)

# Maximum event frequency: 10 events per second (100ms throttle)
THROTTLE_INTERVAL = 0.1  # seconds
HEARTBEAT_INTERVAL = 30  # seconds


class LiveFeedManager:
    """Manages live data streams and WebSocket connections."""
    
    def __init__(self):
        """Initialize the manager."""
        self.clients: Set[str] = set()  # Connected WebSocket client IDs
        self.subscriptions: Dict[str, Set[str]] = defaultdict(set)  # channel -> client IDs
        self.event_queue: Dict[str, List[LiveEvent]] = defaultdict(list)  # channel -> events
        self.last_events: Dict[str, LiveEvent] = {}  # channel -> last broadcast (retained for polling)
        self.last_broadcast_time: Dict[str, float] = defaultdict(float)  # channel -> last send time
        self.broadcast_callbacks: Dict[str, List[Callable]] = defaultdict(list)  # channel -> callbacks
        self.lock = asyncio.Lock()
    
    async def register_client(self, client_id: str) -> None:
        """Register a new WebSocket client."""
        async with self.lock:
            self.clients.add(client_id)
            logger.debug(f"Client registered: {client_id}")
    
    async def unregister_client(self, client_id: str) -> None:
        """Unregister a disconnected WebSocket client."""
        async with self.lock:
            self.clients.discard(client_id)
            # Remove from all subscriptions
            for channel_subs in self.subscriptions.values():
                channel_subs.discard(client_id)
            logger.debug(f"Client unregistered: {client_id}")
    
    async def subscribe(self, client_id: str, channel: str) -> None:
        """Subscribe a client to a channel."""
        async with self.lock:
            self.subscriptions[channel].add(client_id)
            logger.debug(f"Client {client_id} subscribed to {channel}")
    
    async def unsubscribe(self, client_id: str, channel: str) -> None:
        """Unsubscribe a client from a channel."""
        async with self.lock:
            self.subscriptions[channel].discard(client_id)
            logger.debug(f"Client {client_id} unsubscribed from {channel}")
    
    async def broadcast_event(self, channel: str, event: LiveEvent) -> None:
        """Broadcast an event to all subscribers of a channel.
        
        Applies throttling (max 10 Hz) and coalesces bursts.
        """
        async with self.lock:
            # Enqueue event
            self.event_queue[channel].append(event)
            
            # Retain the latest event per channel so polling consumers
            # can retrieve it even after the queue is coalesced
            self.last_events[channel] = event
            
            # Check throttle
            now = time.time()
            time_since_last = now - self.last_broadcast_time[channel]
            
            # Throttle: only broadcast if enough time has passed
            if time_since_last < THROTTLE_INTERVAL:
                logger.debug(f"Throttling {channel}: {time_since_last:.3f}s < {THROTTLE_INTERVAL}s")
                return
            
            # Take latest event from queue (coalesce bursts)
            if not self.event_queue[channel]:
                return
            
            latest_event = self.event_queue[channel][-1]
            self.event_queue[channel].clear()
            self.last_broadcast_time[channel] = now
        
        # Broadcast to subscribers (outside lock)
        subscriber_ids = self.subscriptions.get(channel, set()).copy()
        if subscriber_ids:
            serialized = serialize_event(latest_event)
            for callback in self.broadcast_callbacks.get(channel, []):
                try:
                    await callback(subscriber_ids, serialized)
                except Exception as err:
                    logger.error(f"Broadcast callback failed: {err}")
    
    async def register_broadcast_callback(
        self, channel: str, callback: Callable[[Set[str], str], None]
    ) -> None:
        """Register a callback for broadcasting events.
        
        Callback signature: async callback(client_ids: Set[str], message: str)
        """
        async with self.lock:
            self.broadcast_callbacks[channel].append(callback)
    
    async def get_latest_event(self, channel: str) -> Optional[LiveEvent]:
        """Get the latest event for a channel (for polling).
        
        Returns the retained last-event snapshot for the channel so the
        most recent broadcast is always retrievable, independent of
        queue coalescing/throttling state.
        """
        async with self.lock:
            return self.last_events.get(channel)
    
    async def get_subscriber_count(self, channel: str) -> int:
        """Get number of subscribers to a channel."""
        async with self.lock:
            return len(self.subscriptions.get(channel, set()))
    
    async def get_stats(self) -> Dict:
        """Get manager statistics."""
        async with self.lock:
            return {
                'connected_clients': len(self.clients),
                'channels': len(self.subscriptions),
                'subscriptions': {ch: len(subs) for ch, subs in self.subscriptions.items()},
            }


# Global manager instance
_manager: Optional[LiveFeedManager] = None


def get_live_feed_manager() -> LiveFeedManager:
    """Get or create the global LiveFeedManager."""
    global _manager
    if _manager is None:
        _manager = LiveFeedManager()
    return _manager


def reset_manager() -> None:
    """Reset manager (for testing)."""
    global _manager
    _manager = None
