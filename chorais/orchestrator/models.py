"""
Canonical Scena orchestrator runtime data models (X.4.8.0).

These immutable typed models are the shared contracts for orchestrator
execution planning, stage transitions, governance decisions, and audit logs.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from functools import total_ordering
from types import MappingProxyType
from typing import Any, Literal, Mapping

OrchestratorSource = Literal["user", "system", "memory", "ingress", "provider"]
CanonicalOrchestratorStageType = Literal[
    "ingress",
    "safety",
    "governor",
    "provider",
    "memory",
    "persona",
    "cluster",
    "finalize",
]
OrchestratorStageType = str
OrchestratorErrorType = Literal[
    "ingress",
    "safety",
    "governor",
    "provider",
    "memory",
    "persona",
    "cluster",
    "unknown",
]

_ALLOWED_SOURCES: frozenset[str] = frozenset(
    {"user", "system", "memory", "ingress", "provider"}
)
_ALLOWED_STAGE_TYPES: frozenset[str] = frozenset(
    {
        "ingress",
        "safety",
        "governor",
        "provider",
        "memory",
        "persona",
        "cluster",
        "finalize",
    }
)
_ALLOWED_ERROR_TYPES: frozenset[str] = frozenset(
    {"ingress", "safety", "governor", "provider", "memory", "persona", "cluster", "unknown"}
)


class OrchestratorRuntimeError(RuntimeError):
    """Base runtime error for orchestrator model and graph failures."""

    def __init__(
        self,
        message: str,
        *,
        scena_name: str | None = None,
        stage_name: str | None = None,
        context_metadata: Mapping[str, Any] | None = None,
    ) -> None:
        self.scena_name = scena_name
        self.stage_name = stage_name
        self.context_metadata = (
            MappingProxyType(dict(context_metadata))
            if context_metadata is not None
            else MappingProxyType({})
        )
        detail = (
            f"scena={scena_name!r}, stage={stage_name!r}, "
            f"metadata={dict(self.context_metadata)!r}"
        )
        super().__init__(f"{message} ({detail})")


class OrchestratorStageError(OrchestratorRuntimeError):
    """Raised for malformed stage models or invalid stage results."""


class OrchestratorTransitionError(OrchestratorRuntimeError):
    """Raised for invalid execution graph transitions."""


class TransitionGovernanceError(OrchestratorRuntimeError):
    """Raised when a persona or cluster transition is blocked by governance (X.8.8.4)."""

    def __init__(
        self,
        message: str,
        *,
        code: str,
        transition_type: str,
        target: str,
        governance_details: dict[str, Any] | None = None,
        scena_name: str | None = None,
    ) -> None:
        self.code = code
        self.transition_type = transition_type
        self.target = target
        self.governance_details: dict[str, Any] = governance_details or {}
        super().__init__(
            message,
            scena_name=scena_name,
            context_metadata={
                "code": code,
                "transition_type": transition_type,
                "target": target,
            },
        )


class OrchestratorGraphError(OrchestratorRuntimeError):
    """Raised for invalid execution graph definitions and cycle rules."""


class OrchestratorExecutionError(OrchestratorRuntimeError):
    """Raised for invalid final orchestration decisions/execution outcomes."""


@dataclass(frozen=True)
class OrchestratorSignal:
    """Raw orchestrator input signal."""

    text: str
    source: OrchestratorSource
    metadata: Mapping[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not isinstance(self.text, str) or not self.text:
            raise OrchestratorExecutionError("OrchestratorSignal.text must be a non-empty string")
        if self.source not in _ALLOWED_SOURCES:
            raise OrchestratorExecutionError(
                f"OrchestratorSignal.source must be one of {sorted(_ALLOWED_SOURCES)!r}, got {self.source!r}"
            )
        if not isinstance(self.timestamp, datetime):
            raise OrchestratorExecutionError(
                "OrchestratorSignal.timestamp must be a datetime instance"
            )
        if isinstance(self.metadata, dict):
            _ensure_serializable(self.metadata, field_name="metadata")
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def to_dict(self) -> dict[str, Any]:
        return {
            "text": self.text,
            "source": self.source,
            "metadata": dict(self.metadata),
            "timestamp": self.timestamp.isoformat(),
        }


@total_ordering
@dataclass(frozen=True)
class OrchestratorStage:
    """One stage in deterministic scena orchestration."""

    name: str
    stage_type: OrchestratorStageType
    metadata: Mapping[str, Any] = field(default_factory=dict)
    order: int = 0

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name:
            raise OrchestratorStageError("OrchestratorStage.name must be a non-empty string")
        if not isinstance(self.stage_type, str) or not self.stage_type:
            raise OrchestratorStageError(
                "OrchestratorStage.stage_type must be a non-empty string",
                stage_name=self.name,
            )
        if not isinstance(self.order, int) or self.order < 0:
            raise OrchestratorStageError(
                "OrchestratorStage.order must be a non-negative integer",
                stage_name=self.name,
            )
        if isinstance(self.metadata, dict):
            _ensure_serializable(self.metadata, field_name="metadata")
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, OrchestratorStage):
            return NotImplemented
        if self.order != other.order:
            return self.order < other.order
        if self.name != other.name:
            return self.name < other.name
        return self.stage_type < other.stage_type

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "stage_type": self.stage_type,
            "metadata": dict(self.metadata),
            "order": self.order,
        }


@dataclass(frozen=True)
class OrchestratorError:
    """Structured orchestrator-level stage/error payload."""

    error_type: OrchestratorErrorType
    message: str
    stage: str | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if self.error_type not in _ALLOWED_ERROR_TYPES:
            raise OrchestratorExecutionError(
                f"OrchestratorError.error_type must be one of {sorted(_ALLOWED_ERROR_TYPES)!r}, got {self.error_type!r}",
                stage_name=self.stage,
            )
        if not isinstance(self.message, str) or not self.message:
            raise OrchestratorExecutionError(
                "OrchestratorError.message must be a non-empty string",
                stage_name=self.stage,
            )
        if self.stage is not None and (not isinstance(self.stage, str) or not self.stage):
            raise OrchestratorExecutionError(
                "OrchestratorError.stage must be None or a non-empty string"
            )
        if not isinstance(self.timestamp, datetime):
            raise OrchestratorExecutionError(
                "OrchestratorError.timestamp must be a datetime instance",
                stage_name=self.stage,
            )
        if isinstance(self.metadata, dict):
            _ensure_serializable(self.metadata, field_name="metadata")
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def to_dict(self) -> dict[str, Any]:
        return {
            "error_type": self.error_type,
            "message": self.message,
            "stage": self.stage,
            "metadata": dict(self.metadata),
            "timestamp": self.timestamp.isoformat(),
        }


@dataclass(frozen=True)
class OrchestratorStageResult:
    """Output snapshot for one orchestrator stage execution."""

    stage: OrchestratorStage
    is_success: bool
    output: Any | None = None
    errors: tuple[OrchestratorError, ...] = field(default_factory=tuple)
    metadata: Mapping[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not isinstance(self.stage, OrchestratorStage):
            raise OrchestratorStageError("OrchestratorStageResult.stage must be OrchestratorStage")
        if not isinstance(self.is_success, bool):
            raise OrchestratorStageError(
                "OrchestratorStageResult.is_success must be bool",
                stage_name=self.stage.name,
            )
        if isinstance(self.errors, list):
            object.__setattr__(self, "errors", tuple(self.errors))
        if not all(isinstance(e, OrchestratorError) for e in self.errors):
            raise OrchestratorStageError(
                "OrchestratorStageResult.errors must contain OrchestratorError items",
                stage_name=self.stage.name,
            )
        if not isinstance(self.timestamp, datetime):
            raise OrchestratorStageError(
                "OrchestratorStageResult.timestamp must be datetime",
                stage_name=self.stage.name,
            )
        if isinstance(self.metadata, dict):
            _ensure_serializable(self.metadata, field_name="metadata")
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage": self.stage.to_dict(),
            "is_success": self.is_success,
            "output": _to_serializable(self.output),
            "errors": [e.to_dict() for e in self.errors],
            "metadata": dict(self.metadata),
            "timestamp": self.timestamp.isoformat(),
        }


@dataclass(frozen=True)
class OrchestratorDecision:
    """Final deterministic decision for one orchestrator run."""

    is_allowed: bool
    final_output: str | None = None
    stage_results: tuple[OrchestratorStageResult, ...] = field(default_factory=tuple)
    persona_transition: str | None = None
    cluster_transition: str | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not isinstance(self.is_allowed, bool):
            raise OrchestratorExecutionError("OrchestratorDecision.is_allowed must be bool")
        if self.final_output is not None and not isinstance(self.final_output, str):
            raise OrchestratorExecutionError(
                "OrchestratorDecision.final_output must be None or string"
            )
        if isinstance(self.stage_results, list):
            object.__setattr__(self, "stage_results", tuple(self.stage_results))
        if not all(isinstance(r, OrchestratorStageResult) for r in self.stage_results):
            raise OrchestratorExecutionError(
                "OrchestratorDecision.stage_results must contain OrchestratorStageResult"
            )
        # Stable order by stage.order then stage.name.
        ordered = tuple(sorted(self.stage_results, key=lambda r: (r.stage.order, r.stage.name)))
        object.__setattr__(self, "stage_results", ordered)

        if self.persona_transition is not None and (
            not isinstance(self.persona_transition, str) or not self.persona_transition
        ):
            raise OrchestratorExecutionError(
                "OrchestratorDecision.persona_transition must be None or non-empty string"
            )
        if self.cluster_transition is not None and (
            not isinstance(self.cluster_transition, str) or not self.cluster_transition
        ):
            raise OrchestratorExecutionError(
                "OrchestratorDecision.cluster_transition must be None or non-empty string"
            )
        if not isinstance(self.timestamp, datetime):
            raise OrchestratorExecutionError(
                "OrchestratorDecision.timestamp must be datetime"
            )
        if isinstance(self.metadata, dict):
            _ensure_serializable(self.metadata, field_name="metadata")
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def to_dict(self) -> dict[str, Any]:
        return {
            "is_allowed": self.is_allowed,
            "final_output": self.final_output,
            "stage_results": [r.to_dict() for r in self.stage_results],
            "persona_transition": self.persona_transition,
            "cluster_transition": self.cluster_transition,
            "metadata": dict(self.metadata),
            "timestamp": self.timestamp.isoformat(),
        }


@dataclass(frozen=True)
class ExecutionGraph:
    """Deterministic scena execution plan with validated transitions."""

    stages: tuple[OrchestratorStage, ...]
    transitions: Mapping[str, tuple[str, ...]]
    entrypoint: str
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if isinstance(self.stages, list):
            object.__setattr__(self, "stages", tuple(self.stages))
        if not self.stages:
            raise OrchestratorGraphError("ExecutionGraph.stages must not be empty")
        if not all(isinstance(s, OrchestratorStage) for s in self.stages):
            raise OrchestratorGraphError(
                "ExecutionGraph.stages must contain OrchestratorStage entries"
            )

        stage_by_name: dict[str, OrchestratorStage] = {}
        for stage in self.stages:
            if stage.name in stage_by_name:
                raise OrchestratorGraphError(
                    "ExecutionGraph stage names must be unique",
                    stage_name=stage.name,
                )
            stage_by_name[stage.name] = stage

        if not isinstance(self.entrypoint, str) or not self.entrypoint:
            raise OrchestratorGraphError("ExecutionGraph.entrypoint must be non-empty string")
        if self.entrypoint not in stage_by_name:
            raise OrchestratorGraphError(
                "ExecutionGraph.entrypoint must reference an existing stage",
                stage_name=self.entrypoint,
            )

        normalized_transitions = self._normalize_transitions(self.transitions)
        for from_stage, to_stages in normalized_transitions.items():
            if from_stage not in stage_by_name:
                raise OrchestratorTransitionError(
                    "ExecutionGraph transitions contain unknown source stage",
                    stage_name=from_stage,
                )
            for target in to_stages:
                if target not in stage_by_name:
                    raise OrchestratorTransitionError(
                        "ExecutionGraph transitions contain unknown target stage",
                        stage_name=from_stage,
                        context_metadata={"target": target},
                    )

        object.__setattr__(self, "transitions", MappingProxyType(normalized_transitions))

        self._validate_cycles(stage_by_name, normalized_transitions)

        # Deterministic stage ordering for traversal/planning.
        ordered = tuple(sorted(self.stages))
        object.__setattr__(self, "stages", ordered)

        if isinstance(self.metadata, dict):
            _ensure_serializable(self.metadata, field_name="metadata")
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def _normalize_transitions(
        self, transitions: Mapping[str, Any]
    ) -> dict[str, tuple[str, ...]]:
        if not isinstance(transitions, Mapping):
            raise OrchestratorTransitionError("ExecutionGraph.transitions must be a mapping")

        normalized: dict[str, tuple[str, ...]] = {}
        for key, value in transitions.items():
            if not isinstance(key, str) or not key:
                raise OrchestratorTransitionError(
                    "ExecutionGraph transition keys must be non-empty strings"
                )
            if isinstance(value, list):
                value = tuple(value)
            if not isinstance(value, tuple):
                raise OrchestratorTransitionError(
                    "ExecutionGraph transition values must be lists/tuples of stage names",
                    stage_name=key,
                )
            if not all(isinstance(item, str) and item for item in value):
                raise OrchestratorTransitionError(
                    "ExecutionGraph transition targets must be non-empty strings",
                    stage_name=key,
                )
            normalized[key] = tuple(value)

        return normalized

    def _validate_cycles(
        self,
        stage_by_name: Mapping[str, OrchestratorStage],
        transitions: Mapping[str, tuple[str, ...]],
    ) -> None:
        visiting: set[str] = set()
        visited: set[str] = set()

        def dfs(node: str, stack: list[str]) -> None:
            if node in visiting:
                cycle = stack[stack.index(node) :]
                non_loop_capable = [
                    name
                    for name in cycle
                    if not bool(stage_by_name[name].metadata.get("loop_capable", False))
                ]
                if non_loop_capable:
                    raise OrchestratorGraphError(
                        "ExecutionGraph contains non-loop-capable cycle",
                        stage_name=node,
                        context_metadata={"cycle": cycle},
                    )
                return
            if node in visited:
                return

            visiting.add(node)
            stack.append(node)
            for nxt in transitions.get(node, ()): 
                dfs(nxt, stack)
            stack.pop()
            visiting.remove(node)
            visited.add(node)

        dfs(self.entrypoint, [])

    def to_dict(self) -> dict[str, Any]:
        return {
            "stages": [s.to_dict() for s in self.stages],
            "transitions": {k: list(v) for k, v in self.transitions.items()},
            "entrypoint": self.entrypoint,
            "metadata": dict(self.metadata),
        }


@dataclass(frozen=True)
class ExecutionGraphCursor:
    """Serializable deterministic cursor for current graph execution position."""

    current_stage: OrchestratorStage
    visited: tuple[str, ...] = field(default_factory=tuple)
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.current_stage, OrchestratorStage):
            raise OrchestratorTransitionError(
                "ExecutionGraphCursor.current_stage must be OrchestratorStage"
            )
        if isinstance(self.visited, list):
            object.__setattr__(self, "visited", tuple(self.visited))
        if not all(isinstance(stage, str) and stage for stage in self.visited):
            raise OrchestratorTransitionError(
                "ExecutionGraphCursor.visited must contain non-empty stage names",
                stage_name=self.current_stage.name,
            )
        if isinstance(self.metadata, dict):
            _ensure_serializable(self.metadata, field_name="metadata")
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def to_dict(self) -> dict[str, Any]:
        return {
            "current_stage": self.current_stage.to_dict(),
            "visited": list(self.visited),
            "metadata": dict(self.metadata),
        }


def _ensure_serializable(value: Any, *, field_name: str) -> None:
    if value is None or isinstance(value, (str, int, float, bool)):
        return
    if isinstance(value, Mapping):
        for k, v in value.items():
            if not isinstance(k, str):
                raise OrchestratorExecutionError(
                    f"{field_name} must use string keys",
                    context_metadata={"invalid_key_type": type(k).__name__},
                )
            _ensure_serializable(v, field_name=field_name)
        return
    if isinstance(value, (list, tuple)):
        for item in value:
            _ensure_serializable(item, field_name=field_name)
        return
    if hasattr(value, "to_dict") and callable(value.to_dict):
        _ensure_serializable(value.to_dict(), field_name=field_name)
        return
    raise OrchestratorExecutionError(
        f"{field_name} contains unsupported value type: {type(value).__name__}"
    )


def _to_serializable(value: Any) -> Any:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, Mapping):
        return {str(k): _to_serializable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_to_serializable(item) for item in value]
    if hasattr(value, "to_dict") and callable(value.to_dict):
        return _to_serializable(value.to_dict())
    return str(value)


__all__ = [
    "CanonicalOrchestratorStageType",
    "ExecutionGraph",
    "ExecutionGraphCursor",
    "OrchestratorDecision",
    "OrchestratorError",
    "OrchestratorErrorType",
    "OrchestratorExecutionError",
    "OrchestratorGraphError",
    "OrchestratorRuntimeError",
    "OrchestratorSignal",
    "OrchestratorSource",
    "OrchestratorStage",
    "OrchestratorStageError",
    "OrchestratorStageResult",
    "OrchestratorStageType",
    "OrchestratorTransitionError",
    "TransitionGovernanceError",
]
