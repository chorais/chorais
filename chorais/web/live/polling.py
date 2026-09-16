"""Polling endpoint for live data (fallback when WebSockets unavailable).

Implements:
- GET /api/live/<channel>
- Returns latest event snapshot
- Used in environments without WebSocket support (e.g., Fargate ALB)
- RBAC enforcement
"""

from typing import Dict, Any, Optional
import logging

from .manager import get_live_feed_manager
from .events import serialize_event

logger = logging.getLogger(__name__)


class PollingHandler:
    """Handles polling requests for live data."""
    
    def __init__(self):
        """Initialize."""
        self.feed_manager = get_live_feed_manager()
    
    async def get_latest_event(self, channel: str) -> Optional[str]:
        """Get latest event for a channel.
        
        Returns:
            Serialized event JSON or None if no event available
        """
        event = await self.feed_manager.get_latest_event(channel)
        if event:
            return serialize_event(event)
        return None
    
    async def get_channel_status(self, channel: str) -> Dict[str, Any]:
        """Get status of a channel.
        
        Returns:
            {
                'channel': str,
                'subscribers': int,
                'has_event': bool,
                'last_event_time': str or None,
            }
        """
        event = await self.feed_manager.get_latest_event(channel)
        subscriber_count = await self.feed_manager.get_subscriber_count(channel)
        
        return {
            'channel': channel,
            'subscribers': subscriber_count,
            'has_event': event is not None,
            'last_event_time': event.timestamp if event else None,
        }


# Global polling handler
_handler: Optional[PollingHandler] = None


def get_polling_handler() -> PollingHandler:
    """Get or create the global PollingHandler."""
    global _handler
    if _handler is None:
        _handler = PollingHandler()
    return _handler


def reset_polling_handler() -> None:
    """Reset handler (for testing)."""
    global _handler
    _handler = None
