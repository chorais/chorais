"""
Execution Engine types and data structures.

This module defines types used by execution engines and the execution pipeline.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any
from uuid import uuid4

from chord.ir.types import ValueIR


@dataclass(slots=True)
class Event:
    """
    Represents an event that occurred during execution.

    Attributes:
        type: Event type (e.g., 'node_executed', 'route_selected', 'error_occurred').
        timestamp: When the event occurred.
        node: Node involved in the event (optional).
        data: Event-specific data.
    """

    type: str
    timestamp: datetime
    node: str | None = None
    data: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class ExecutionLogEntry:
    """
    Represents a log entry produced during execution.

    Attributes:
        level: Log level ('DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL').
        timestamp: When the log entry was created.
        message: Log message.
        source: Source of the log (e.g., node name, engine component).
        metadata: Additional metadata for the log entry.
    """

    level: str  # 'DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'
    timestamp: datetime
    message: str
    source: str | None = None
    category: str | None = None
    action: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        """Serialize the log entry into a structured dict."""
        return {
            "level": self.level,
            "timestamp": self.timestamp.isoformat(),
            "message": self.message,
            "source": self.source,
            "category": self.category,
            "action": self.action,
            "metadata": dict(self.metadata),
        }


@dataclass(slots=True)
class ExecutionContext:
    """
    Runtime state container for assembly execution.

    ExecutionContext tracks all mutable state that changes during execution,
    including node outputs, errors, memory, signals, events, and logs.

    Attributes:
        execution_id: Unique identifier for this execution (UUID4).
        trace_id: Trace ID for distributed tracing (cloud logging correlation).
        node_outputs: Outputs from executed nodes (node_name -> output).
        node_errors: Errors from executed nodes (node_name -> exception).
        memory: Global execution memory (accessible to all nodes).
        signals: Signal state (signal_name -> signal_value).
        events: List of events that occurred during execution.
        logs: List of execution log entries.
        metadata: Execution metadata (timing, counts, etc.).
        start_time: When execution started.
        end_time: When execution ended (None if still executing).
    """

    execution_id: str = field(default_factory=lambda: str(uuid4()))
    trace_id: str = field(default_factory=lambda: str(uuid4()))
    node_outputs: dict[str, Any] = field(default_factory=dict)
    node_errors: dict[str, Exception] = field(default_factory=dict)
    memory: dict[str, Any] = field(default_factory=dict)
    signals: dict[str, Any] = field(default_factory=dict)
    events: list[Event] = field(default_factory=list)
    logs: list[ExecutionLogEntry] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)
    start_time: datetime | None = None
    end_time: datetime | None = None

    def record_node_output(self, node_name: str, output: Any) -> None:
        """Record output from a successful node execution."""
        self.node_outputs[node_name] = output

    def record_node_error(self, node_name: str, error: Exception) -> None:
        """Record an error from a failed node execution."""
        self.node_errors[node_name] = error

    def get_node_output(self, node_name: str) -> Any:
        """Retrieve output from a node (raises KeyError if not found)."""
        return self.node_outputs[node_name]

    def get_node_error(self, node_name: str) -> Exception | None:
        """Retrieve error from a node (returns None if not found)."""
        return self.node_errors.get(node_name)

    def has_node_output(self, node_name: str) -> bool:
        """Check if a node has an output recorded."""
        return node_name in self.node_outputs

    def has_node_error(self, node_name: str) -> bool:
        """Check if a node has an error recorded."""
        return node_name in self.node_errors

    def set_memory(self, key: str, value: Any) -> None:
        """Set a value in execution memory."""
        self.memory[key] = value

    def get_memory(self, key: str, default: Any = None) -> Any:
        """Get a value from execution memory."""
        return self.memory.get(key, default)

    def set_signal(self, signal_name: str, value: Any) -> None:
        """Set a signal value."""
        self.signals[signal_name] = value

    def get_signal(self, signal_name: str, default: Any = None) -> Any:
        """Get a signal value."""
        return self.signals.get(signal_name, default)

    def record_event(self, event: Event) -> None:
        """Record an execution event."""
        self.events.append(event)

    def add_log(self, log_entry: ExecutionLogEntry) -> None:
        """Add a log entry."""
        self.logs.append(log_entry)

    def log(
        self,
        level: str,
        message: str,
        source: str | None = None,
        category: str | None = None,
        action: str | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        """Create and append a structured execution log entry.
        
        Automatically injects execution_id and trace_id into metadata
        for cloud logging correlation.
        """
        merged_metadata = metadata or {}
        merged_metadata["execution_id"] = self.execution_id
        merged_metadata["trace_id"] = self.trace_id
        
        self.add_log(
            ExecutionLogEntry(
                level=level,
                timestamp=datetime.now(),
                message=message,
                source=source,
                category=category,
                action=action,
                metadata=merged_metadata,
            )
        )

    def is_executing(self) -> bool:
        """Check if execution is still in progress."""
        return self.start_time is not None and self.end_time is None

    def mark_complete(self, end_time: datetime | None = None) -> None:
        """Mark execution as complete."""
        self.end_time = end_time or datetime.now()

    def get_execution_duration(self) -> float | None:
        """Get execution duration in seconds (None if still executing)."""
        if self.start_time is None or self.end_time is None:
            return None
        return (self.end_time - self.start_time).total_seconds()


@dataclass(slots=True)
class ExecutionResult:
    """
    Result of a complete execution run.

    Defines the output contract for execution engines. Contains all the data
    produced by a single execution run: outputs, memory state, structured logs,
    execution metadata, and final signal state.

    Attributes:
        outputs: Final assembly outputs (dict[str, Any] - resolved ValueIR objects).
        memory: Final execution memory state (global memory accessible to all nodes).
        logs: Structured execution log entries (list of ExecutionLogEntry objects).
        metadata: Execution metadata (execution_id, trace_id, duration, node counts, status, etc.).
        signals: Final signal state (signal_name -> signal_value).
    """

    outputs: dict[str, Any]
    memory: dict[str, Any] = field(default_factory=dict)
    logs: list[ExecutionLogEntry] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)
    signals: dict[str, Any] = field(default_factory=dict)

    @property
    def status(self) -> str:
        """
        Execution status ('success', 'failure', 'error').
        
        Extracted from metadata for backward compatibility. Set via metadata['status'].
        """
        return self.metadata.get("status", "unknown")

    def is_success(self) -> bool:
        """Returns True if execution succeeded."""
        return self.status == "success"

    def is_failure(self) -> bool:
        """Returns True if execution failed (errors occurred)."""
        return self.status == "failure"

    def is_error(self) -> bool:
        """Returns True if execution encountered an error."""
        return self.status == "error"


__all__ = [
    "Event",
    "ExecutionContext",
    "ExecutionLogEntry",
    "ExecutionResult",
]
