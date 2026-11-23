"""Live data event schemas for real-time updates.

All events are deterministic and JSON-serializable with stable schemas.
"""

from dataclasses import dataclass, asdict
from typing import Any, Dict, List, Optional
from datetime import datetime
import json


@dataclass(frozen=True)
class RuntimeSummaryEvent:
    """Runtime status and metrics update."""
    
    status: str  # 'running', 'idle', 'stopped'
    uptime: int  # seconds
    version: str
    mode: str
    timestamp: str  # ISO 8601
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': 'runtime_summary',
            'data': asdict(self)
        }


@dataclass(frozen=True)
class ArtifactsEvent:
    """Artifacts list update (new artifact, deletion)."""
    
    id: str
    name: str
    created_at: str  # ISO 8601
    size: int  # bytes
    action: str  # 'added', 'updated', 'deleted'
    timestamp: str  # ISO 8601
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': 'artifacts',
            'data': asdict(self)
        }


@dataclass(frozen=True)
class BackgroundJobsEvent:
    """Background job status update."""
    
    id: str
    name: str
    status: str  # 'running', 'completed', 'failed'
    started_at: str  # ISO 8601
    completed_at: Optional[str]  # ISO 8601 or None
    progress: Optional[int]  # 0-100
    error: Optional[str]
    timestamp: str  # ISO 8601
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': 'background_jobs',
            'data': asdict(self)
        }


@dataclass(frozen=True)
class PluginEvent:
    """Plugin status update (enabled/disabled, new plugin)."""
    
    id: str
    name: str
    version: str
    enabled: bool
    action: str  # 'added', 'enabled', 'disabled', 'removed'
    timestamp: str  # ISO 8601
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': 'plugin',
            'data': asdict(self)
        }


@dataclass(frozen=True)
class DeterminismEvent:
    """Determinism/governance event."""
    
    event_type: str  # 'invariant_check', 'contract_verified', 'trace_recorded'
    status: str  # 'passed', 'failed', 'pending'
    component: str
    timestamp: str  # ISO 8601
    details: Optional[Dict[str, Any]] = None
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': 'determinism',
            'data': asdict(self)
        }


@dataclass(frozen=True)
class ReplayEvent:
    """Replay and verification event."""
    
    event_type: str  # 'replay_started', 'replay_completed', 'verification_passed'
    status: str
    component: str
    progress: Optional[int]  # 0-100
    timestamp: str  # ISO 8601
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': 'replay',
            'data': asdict(self)
        }


@dataclass(frozen=True)
class RoutingEvent:
    """Routing and orchestration event."""
    
    event_type: str  # 'route_selected', 'provider_changed', 'fallback_activated'
    target: str
    provider: Optional[str]
    timestamp: str  # ISO 8601
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': 'routing',
            'data': asdict(self)
        }


@dataclass(frozen=True)
class ArtifactsListEvent:
    """Full artifacts list snapshot.

    Distinct from ArtifactsEvent (per-artifact delta): carries the complete
    artifact list as ``data.artifacts`` — the shape the dashboard's
    ``artifacts`` channel consumer expects.
    """

    artifacts: List[Dict[str, Any]]  # [{id, name, created_at, size}, ...]
    timestamp: str  # ISO 8601

    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': 'artifacts',
            'data': {
                'artifacts': list(self.artifacts),
                'timestamp': self.timestamp,
            },
        }


@dataclass(frozen=True)
class ExecutionEvent:
    """Execution lifecycle event (started / completed / failed).

    Published from real execution state only: ``trace_hash``,
    ``governance_outcomes`` and ``output`` are present only when the real
    execution produced them (AP-1 — never fabricated when absent).
    """

    exec_id: str
    phase: str  # 'started', 'completed', 'failed'
    node_id: str
    actor_reference: Optional[str] = None
    actor_type: Optional[str] = None
    provider: Optional[str] = None
    model: Optional[str] = None
    status: Optional[str] = None
    trace_hash: Optional[str] = None
    governance_outcomes: Optional[Dict[str, Any]] = None
    output: Optional[str] = None
    error: Optional[str] = None
    timestamp: str = ''  # ISO 8601

    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': 'executions',
            'data': asdict(self),
        }


# Union of all event types
LiveEvent = (
    RuntimeSummaryEvent |
    ArtifactsEvent |
    ArtifactsListEvent |
    BackgroundJobsEvent |
    PluginEvent |
    DeterminismEvent |
    ReplayEvent |
    RoutingEvent |
    ExecutionEvent
)


def serialize_event(event: LiveEvent) -> str:
    """Serialize event to JSON."""
    return json.dumps(event.to_dict(), separators=(',', ':'))


def deserialize_event(data: str) -> Dict[str, Any]:
    """Deserialize event from JSON."""
    return json.loads(data)


def now_iso() -> str:
    """Get current timestamp in ISO 8601 format."""
    return datetime.utcnow().isoformat() + 'Z'
