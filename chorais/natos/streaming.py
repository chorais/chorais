"""Streaming Support — JSON-Lines Streaming Envelopes for Real-Time Output.

This module provides:
- Deterministic event streaming with sequence numbers
- JSON-Lines format (one envelope per line)
- Deterministic timestamps (UTC ISO-8601)
- Event ordering and deduplication
"""

from typing import Dict, Any, Optional, List
from dataclasses import dataclass
from datetime import datetime, timezone
import json


@dataclass
class StreamingEvent:
    """A single streaming event in JSON-Lines format."""
    sequence_number: int
    event_type: str
    event_data: Dict[str, Any]
    timestamp: str  # ISO-8601 UTC
    execution_id: str
    
    def to_json_line(self) -> str:
        """Serialize to JSON line (no newline included)."""
        data = {
            "sequence_number": self.sequence_number,
            "event_type": self.event_type,
            "event_data": self._sort_dict(self.event_data),
            "timestamp": self.timestamp,
            "execution_id": self.execution_id,
        }
        return json.dumps(data, sort_keys=True, separators=(",", ":"))
    
    @staticmethod
    def _sort_dict(d: Dict[str, Any]) -> Dict[str, Any]:
        """Recursively sort dict keys."""
        if isinstance(d, dict):
            return {k: StreamingEvent._sort_dict(v) for k, v in sorted(d.items())}
        elif isinstance(d, list):
            return [StreamingEvent._sort_dict(item) for item in d]
        else:
            return d


class StreamingBuffer:
    """Buffer for collecting streaming events with deterministic ordering."""
    
    def __init__(self, execution_id: str, initial_sequence: int = 0):
        """Initialize streaming buffer.
        
        Args:
            execution_id: Execution context ID
            initial_sequence: Starting sequence number (default 0)
        """
        self.execution_id = execution_id
        self.sequence_counter = initial_sequence
        self.events: List[StreamingEvent] = []
        self.seen_events: set = set()  # For deduplication
    
    def add_event(
        self,
        event_type: str,
        event_data: Dict[str, Any],
        timestamp: Optional[str] = None,
    ) -> StreamingEvent:
        """Add event to buffer.
        
        Args:
            event_type: Type of event (e.g., "workflow.step_complete")
            event_data: Event payload
            timestamp: Optional ISO-8601 timestamp (auto-generated if None)
            
        Returns:
            Created StreamingEvent
        """
        if timestamp is None:
            timestamp = datetime.now(timezone.utc).isoformat()
        
        event = StreamingEvent(
            sequence_number=self.sequence_counter,
            event_type=event_type,
            event_data=event_data,
            timestamp=timestamp,
            execution_id=self.execution_id,
        )
        
        # Deduplicate by JSON-line (prevents exact duplicates)
        json_line = event.to_json_line()
        if json_line not in self.seen_events:
            self.events.append(event)
            self.seen_events.add(json_line)
            self.sequence_counter += 1
        
        return event
    
    def to_json_lines(self) -> str:
        """Serialize buffer to JSON-Lines format (one event per line)."""
        lines = [event.to_json_line() for event in self.events]
        return "\n".join(lines)
    
    def clear(self):
        """Clear buffer and reset sequence counter."""
        self.events.clear()
        self.seen_events.clear()
        self.sequence_counter = 0


class StreamingFormatter:
    """Format streaming events for output.
    
    Ensures deterministic, consistent output regardless of terminal capabilities.
    """
    
    @staticmethod
    def format_event(event: StreamingEvent, include_metadata: bool = True) -> str:
        """Format single event for display.
        
        Args:
            event: Event to format
            include_metadata: Include sequence number and timestamp
            
        Returns:
            Formatted event string
        """
        if include_metadata:
            return (
                f"[{event.sequence_number:04d}] {event.event_type} "
                f"({event.timestamp})\n"
                f"  {json.dumps(event.event_data, indent=2)}"
            )
        else:
            return f"{event.event_type}: {json.dumps(event.event_data)}"
    
    @staticmethod
    def format_events(events: List[StreamingEvent], include_metadata: bool = True) -> str:
        """Format multiple events for display.
        
        Args:
            events: Events to format
            include_metadata: Include sequence and timestamp
            
        Returns:
            Formatted events string
        """
        formatted = [StreamingFormatter.format_event(e, include_metadata) for e in events]
        return "\n".join(formatted)
