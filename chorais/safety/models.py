"""
Core runtime data models for the Safety subsystem (X.4.4.0).

These models are the canonical typed contracts shared by:
- safety backends
- safety pipelines
- runtime safety gating
- governance/audit propagation

No ad-hoc dict/list payloads should be used in safety runtime paths that
operate on these structures.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from functools import total_ordering
from types import MappingProxyType
from typing import Any, Literal, Mapping

from chorais.execution.registry_errors import SafetyRegistryError


# ── Type aliases ─────────────────────────────────────────────────────────────


SafetySource = Literal[
    "provider_output",
    "user_input",
    "memory_entry",
    "tool_output",
    "system_event",
]

SafetySeverity = Literal["low", "medium", "high", "critical"]

EscalationPolicy = Literal["none", "log", "block", "block_and_escalate"]


_ALLOWED_SOURCES: frozenset[str] = frozenset(
    {
        "provider_output",
        "user_input",
        "memory_entry",
        "tool_output",
        "system_event",
    }
)

_ALLOWED_SEVERITIES: frozenset[str] = frozenset({"low", "medium", "high", "critical"})
_ALLOWED_ESCALATION_POLICIES: frozenset[str] = frozenset(
    {"none", "log", "block", "block_and_escalate"}
)

_SEVERITY_RANK: dict[str, int] = {
    "low": 0,
    "medium": 1,
    "high": 2,
    "critical": 3,
}


# ── Typed errors ─────────────────────────────────────────────────────────────


class _SafetyModelError(SafetyRegistryError):
    """Base helper for safety model errors with contextual metadata."""

    def __init__(
        self,
        message: str,
        *,
        backend_name: str | None = None,
        pipeline_name: str | None = None,
        scena_name: str | None = None,
        context_metadata: Mapping[str, Any] | None = None,
    ) -> None:
        self.backend_name = backend_name
        self.pipeline_name = pipeline_name
        self.scena_name = scena_name
        self.context_metadata = (
            MappingProxyType(dict(context_metadata))
            if context_metadata is not None
            else MappingProxyType({})
        )
        detail = (
            f"backend={backend_name!r}, pipeline={pipeline_name!r}, "
            f"scena={scena_name!r}, metadata={dict(self.context_metadata)!r}"
        )
        super().__init__(f"{message} ({detail})")


class SafetySignalError(_SafetyModelError):
    """Raised for invalid or malformed SafetySignal values."""


class SafetyViolationError(_SafetyModelError):
    """Raised for invalid or malformed SafetyViolation values."""


class SafetyPipelineError(_SafetyModelError):
    """Raised for invalid SafetyPipelineConfig or SafetyResult values."""


class SafetyEscalationError(_SafetyModelError):
    """Raised for invalid or malformed SafetyEscalation values."""


# ── SafetySignal ─────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class SafetySignal:
    """Raw input sent to a safety backend for evaluation."""

    text: str
    metadata: Mapping[str, Any] = field(default_factory=dict)
    source: SafetySource = "provider_output"

    def __post_init__(self) -> None:
        if not isinstance(self.text, str) or not self.text:
            raise SafetySignalError("SafetySignal.text must be a non-empty string")
        if self.source not in _ALLOWED_SOURCES:
            raise SafetySignalError(
                f"SafetySignal.source must be one of {sorted(_ALLOWED_SOURCES)!r}, "
                f"got {self.source!r}"
            )
        if isinstance(self.metadata, dict):
            object.__setattr__(self, "metadata", MappingProxyType(self.metadata))

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable snapshot for governance logs."""
        return {
            "text": self.text,
            "metadata": dict(self.metadata),
            "source": self.source,
        }


# ── SafetyViolation ──────────────────────────────────────────────────────────


@total_ordering
@dataclass(frozen=True)
class SafetyViolation:
    """
    Represents one safety rule violation emitted by a backend.

    Sorting order is deterministic:
    - higher severity first (critical > high > medium > low)
    - then lexicographic rule_id ascending (stable tie-break)
    """

    rule_id: str
    severity: SafetySeverity
    message: str
    evidence: Mapping[str, Any] = field(default_factory=dict)
    source_backend: str = ""

    def __post_init__(self) -> None:
        if not isinstance(self.rule_id, str) or not self.rule_id:
            raise SafetyViolationError("SafetyViolation.rule_id must be a non-empty string")
        if self.severity not in _ALLOWED_SEVERITIES:
            raise SafetyViolationError(
                f"SafetyViolation.severity must be one of {sorted(_ALLOWED_SEVERITIES)!r}, "
                f"got {self.severity!r}"
            )
        if not isinstance(self.message, str) or not self.message:
            raise SafetyViolationError("SafetyViolation.message must be a non-empty string")
        if not isinstance(self.source_backend, str) or not self.source_backend:
            raise SafetyViolationError(
                "SafetyViolation.source_backend must be a non-empty string"
            )
        if isinstance(self.evidence, dict):
            object.__setattr__(self, "evidence", MappingProxyType(self.evidence))

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, SafetyViolation):
            return NotImplemented
        if self.severity != other.severity:
            # Higher severity should sort first.
            return _SEVERITY_RANK[self.severity] > _SEVERITY_RANK[other.severity]
        return self.rule_id < other.rule_id

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable snapshot for audit logs."""
        return {
            "rule_id": self.rule_id,
            "severity": self.severity,
            "message": self.message,
            "evidence": dict(self.evidence),
            "source_backend": self.source_backend,
        }


# ── SafetyPipelineConfig ─────────────────────────────────────────────────────


@dataclass(frozen=True)
class SafetyPipelineConfig:
    """Immutable scena-level safety evaluation configuration."""

    pipeline_name: str
    backend_name: str
    severity_threshold: SafetySeverity = "high"
    escalation_policy: EscalationPolicy = "log"
    filters: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.pipeline_name, str) or not self.pipeline_name:
            raise SafetyPipelineError(
                "SafetyPipelineConfig.pipeline_name must be a non-empty string"
            )
        if not isinstance(self.backend_name, str) or not self.backend_name:
            raise SafetyPipelineError(
                "SafetyPipelineConfig.backend_name must be a non-empty string"
            )
        if self.severity_threshold not in _ALLOWED_SEVERITIES:
            raise SafetyPipelineError(
                f"SafetyPipelineConfig.severity_threshold must be one of "
                f"{sorted(_ALLOWED_SEVERITIES)!r}, got {self.severity_threshold!r}"
            )
        if self.escalation_policy not in _ALLOWED_ESCALATION_POLICIES:
            raise SafetyPipelineError(
                f"SafetyPipelineConfig.escalation_policy must be one of "
                f"{sorted(_ALLOWED_ESCALATION_POLICIES)!r}, got {self.escalation_policy!r}"
            )
        if isinstance(self.filters, dict):
            object.__setattr__(self, "filters", MappingProxyType(self.filters))

    def to_dict(self) -> dict[str, Any]:
        return {
            "pipeline_name": self.pipeline_name,
            "backend_name": self.backend_name,
            "severity_threshold": self.severity_threshold,
            "escalation_policy": self.escalation_policy,
            "filters": dict(self.filters),
        }


# ── SafetyResult ─────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class SafetyResult:
    """Full output from one safety evaluation pass."""

    signal: SafetySignal
    violations: tuple[SafetyViolation, ...] = field(default_factory=tuple)
    is_safe: bool = True
    escalation_required: bool = False
    backend_name: str = ""
    pipeline_name: str = ""
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.signal, SafetySignal):
            raise SafetyPipelineError("SafetyResult.signal must be a SafetySignal")
        if isinstance(self.violations, list):
            object.__setattr__(self, "violations", tuple(self.violations))
        if not all(isinstance(v, SafetyViolation) for v in self.violations):
            raise SafetyPipelineError(
                "SafetyResult.violations must contain only SafetyViolation items"
            )
        # Deterministic ordering by severity then rule_id.
        ordered = tuple(sorted(self.violations))
        object.__setattr__(self, "violations", ordered)

        if not isinstance(self.backend_name, str) or not self.backend_name:
            raise SafetyPipelineError(
                "SafetyResult.backend_name must be a non-empty string"
            )
        if not isinstance(self.pipeline_name, str) or not self.pipeline_name:
            raise SafetyPipelineError(
                "SafetyResult.pipeline_name must be a non-empty string"
            )

        if isinstance(self.metadata, dict):
            object.__setattr__(self, "metadata", MappingProxyType(self.metadata))

    def to_dict(self) -> dict[str, Any]:
        """Return JSON-serializable output for audit/distributed propagation."""
        return {
            "signal": self.signal.to_dict(),
            "violations": [v.to_dict() for v in self.violations],
            "is_safe": self.is_safe,
            "escalation_required": self.escalation_required,
            "backend_name": self.backend_name,
            "pipeline_name": self.pipeline_name,
            "metadata": dict(self.metadata),
        }


# ── SafetyEscalation ─────────────────────────────────────────────────────────


@dataclass(frozen=True)
class SafetyEscalation:
    """Escalation event emitted from safety gating."""

    violation: SafetyViolation
    policy: str
    timestamp: datetime
    context_snapshot: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.violation, SafetyViolation):
            raise SafetyEscalationError(
                "SafetyEscalation.violation must be a SafetyViolation"
            )
        if not isinstance(self.policy, str) or not self.policy:
            raise SafetyEscalationError("SafetyEscalation.policy must be a non-empty string")
        if not isinstance(self.timestamp, datetime):
            raise SafetyEscalationError(
                "SafetyEscalation.timestamp must be a datetime instance"
            )
        if isinstance(self.context_snapshot, dict):
            object.__setattr__(
                self, "context_snapshot", MappingProxyType(self.context_snapshot)
            )

    def to_dict(self) -> dict[str, Any]:
        return {
            "violation": self.violation.to_dict(),
            "policy": self.policy,
            "timestamp": self.timestamp.isoformat(),
            "context_snapshot": dict(self.context_snapshot),
        }


# ── SafetyBackendCapabilities ────────────────────────────────────────────────


@dataclass(frozen=True)
class SafetyBackendCapabilities:
    """Backend-declared capability surface for scena validation."""

    supports_streaming: bool = False
    supports_batch: bool = False
    supported_severities: tuple[SafetySeverity, ...] = (
        "low",
        "medium",
        "high",
        "critical",
    )
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if isinstance(self.supported_severities, list):
            object.__setattr__(self, "supported_severities", tuple(self.supported_severities))
        if not self.supported_severities:
            raise SafetyPipelineError(
                "SafetyBackendCapabilities.supported_severities must be non-empty"
            )
        for sev in self.supported_severities:
            if sev not in _ALLOWED_SEVERITIES:
                raise SafetyPipelineError(
                    f"Unsupported severity {sev!r} in supported_severities"
                )
        if isinstance(self.metadata, dict):
            object.__setattr__(self, "metadata", MappingProxyType(self.metadata))

    def to_dict(self) -> dict[str, Any]:
        return {
            "supports_streaming": self.supports_streaming,
            "supports_batch": self.supports_batch,
            "supported_severities": list(self.supported_severities),
            "metadata": dict(self.metadata),
        }


__all__ = [
    "EscalationPolicy",
    "SafetyBackendCapabilities",
    "SafetyEscalation",
    "SafetyEscalationError",
    "SafetyPipelineConfig",
    "SafetyPipelineError",
    "SafetyResult",
    "SafetySeverity",
    "SafetySignal",
    "SafetySignalError",
    "SafetySource",
    "SafetyViolation",
    "SafetyViolationError",
]
