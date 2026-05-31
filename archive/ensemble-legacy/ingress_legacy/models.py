"""
Core runtime data models for the Ingress subsystem (X.4.5.0).

These models are the canonical typed contracts shared by:
- ingress backends
- routing pipelines
- scena ingress policy evaluation
- governance/audit propagation

No ad-hoc dict/list payloads should be used in ingress runtime paths that
operate on these structures.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from functools import total_ordering
from types import MappingProxyType
from typing import Any, Literal, Mapping

from chorais.execution.registry_errors import IngressRegistryError


IngressSource = Literal["user", "system", "provider", "memory", "tool", "event"]
IngressEscalationPolicy = Literal["none", "log", "block", "block_and_escalate"]

_ALLOWED_SOURCES: frozenset[str] = frozenset(
    {"user", "system", "provider", "memory", "tool", "event"}
)
_ALLOWED_ESCALATION_POLICIES: frozenset[str] = frozenset(
    {"none", "log", "block", "block_and_escalate"}
)


class _IngressModelError(IngressRegistryError):
    """Base helper for ingress model errors with contextual metadata."""

    def __init__(
        self,
        message: str,
        *,
        backend_name: str | None = None,
        scena_name: str | None = None,
        context_metadata: Mapping[str, Any] | None = None,
    ) -> None:
        self.backend_name = backend_name
        self.scena_name = scena_name
        self.context_metadata = (
            MappingProxyType(dict(context_metadata))
            if context_metadata is not None
            else MappingProxyType({})
        )
        detail = (
            f"backend={backend_name!r}, scena={scena_name!r}, "
            f"metadata={dict(self.context_metadata)!r}"
        )
        super().__init__(f"{message} ({detail})")


class IngressSignalError(_IngressModelError):
    """Raised for invalid or malformed IngressSignal values."""


class IngressRouteError(_IngressModelError):
    """Raised for invalid or malformed IngressRoute values."""


class IngressPolicyError(_IngressModelError):
    """Raised for invalid IngressPolicy or IngressDecision values."""


class IngressEscalationError(_IngressModelError):
    """Raised for invalid or malformed IngressEscalation values."""


@dataclass(frozen=True)
class IngressSignal:
    """Raw input sent to ingress routing for route evaluation."""

    text: str
    metadata: Mapping[str, Any] = field(default_factory=dict)
    source: IngressSource = "user"
    timestamp: datetime = field(default_factory=datetime.utcnow)

    def __post_init__(self) -> None:
        if not isinstance(self.text, str) or not self.text:
            raise IngressSignalError("IngressSignal.text must be a non-empty string")
        if self.source not in _ALLOWED_SOURCES:
            raise IngressSignalError(
                f"IngressSignal.source must be one of {sorted(_ALLOWED_SOURCES)!r}, "
                f"got {self.source!r}"
            )
        if not isinstance(self.timestamp, datetime):
            raise IngressSignalError(
                "IngressSignal.timestamp must be a datetime instance"
            )
        if isinstance(self.metadata, dict):
            object.__setattr__(self, "metadata", MappingProxyType(self.metadata))

    def to_dict(self) -> dict[str, Any]:
        return {
            "text": self.text,
            "metadata": dict(self.metadata),
            "source": self.source,
            "timestamp": self.timestamp.isoformat(),
        }


@total_ordering
@dataclass(frozen=True)
class IngressRoute:
    """
    One candidate route produced by ingress backend or scena rule.

    Sorting order is deterministic:
    - higher confidence first
    - then target_persona, target_cluster, target_provider lexicographically
    """

    target_persona: str | None = None
    target_cluster: str | None = None
    target_provider: str | None = None
    confidence: float = 0.0
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.confidence, (int, float)):
            raise IngressRouteError("IngressRoute.confidence must be a number")
        conf = float(self.confidence)
        if conf < 0.0 or conf > 1.0:
            raise IngressRouteError(
                "IngressRoute.confidence must be between 0.0 and 1.0 inclusive"
            )
        object.__setattr__(self, "confidence", conf)

        for field_name, value in (
            ("target_persona", self.target_persona),
            ("target_cluster", self.target_cluster),
            ("target_provider", self.target_provider),
        ):
            if value is not None and (not isinstance(value, str) or not value):
                raise IngressRouteError(
                    f"IngressRoute.{field_name} must be None or a non-empty string"
                )
        if isinstance(self.metadata, dict):
            object.__setattr__(self, "metadata", MappingProxyType(self.metadata))

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, IngressRoute):
            return NotImplemented
        if self.confidence != other.confidence:
            return self.confidence > other.confidence
        return (
            self.target_persona or "",
            self.target_cluster or "",
            self.target_provider or "",
        ) < (
            other.target_persona or "",
            other.target_cluster or "",
            other.target_provider or "",
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "target_persona": self.target_persona,
            "target_cluster": self.target_cluster,
            "target_provider": self.target_provider,
            "confidence": self.confidence,
            "metadata": dict(self.metadata),
        }


@dataclass(frozen=True)
class IngressPolicy:
    """Immutable scena-level ingress routing configuration."""

    policy_name: str
    allowed_personas: tuple[str, ...] | None = None
    allowed_clusters: tuple[str, ...] | None = None
    allowed_providers: tuple[str, ...] | None = None
    deny_patterns: Mapping[str, Any] = field(default_factory=dict)
    fallback_route: IngressRoute | None = None
    escalation_policy: IngressEscalationPolicy = "log"

    def __post_init__(self) -> None:
        if not isinstance(self.policy_name, str) or not self.policy_name:
            raise IngressPolicyError(
                "IngressPolicy.policy_name must be a non-empty string"
            )

        for field_name in ("allowed_personas", "allowed_clusters", "allowed_providers"):
            value = getattr(self, field_name)
            if isinstance(value, list):
                object.__setattr__(self, field_name, tuple(value))
                value = getattr(self, field_name)
            if value is not None:
                if not isinstance(value, tuple) or not all(
                    isinstance(item, str) and item for item in value
                ):
                    raise IngressPolicyError(
                        f"IngressPolicy.{field_name} must be None or non-empty strings"
                    )

        if self.escalation_policy not in _ALLOWED_ESCALATION_POLICIES:
            raise IngressPolicyError(
                f"IngressPolicy.escalation_policy must be one of "
                f"{sorted(_ALLOWED_ESCALATION_POLICIES)!r}, "
                f"got {self.escalation_policy!r}"
            )
        if self.fallback_route is not None and not isinstance(
            self.fallback_route, IngressRoute
        ):
            raise IngressPolicyError(
                "IngressPolicy.fallback_route must be None or IngressRoute"
            )
        if isinstance(self.deny_patterns, dict):
            object.__setattr__(self, "deny_patterns", MappingProxyType(self.deny_patterns))

    def to_dict(self) -> dict[str, Any]:
        return {
            "policy_name": self.policy_name,
            "allowed_personas": list(self.allowed_personas)
            if self.allowed_personas is not None
            else None,
            "allowed_clusters": list(self.allowed_clusters)
            if self.allowed_clusters is not None
            else None,
            "allowed_providers": list(self.allowed_providers)
            if self.allowed_providers is not None
            else None,
            "deny_patterns": dict(self.deny_patterns),
            "fallback_route": self.fallback_route.to_dict()
            if self.fallback_route is not None
            else None,
            "escalation_policy": self.escalation_policy,
        }


@dataclass(frozen=True)
class IngressDecision:
    """Final ingress routing decision after scena policy enforcement."""

    signal: IngressSignal
    selected_route: IngressRoute
    candidate_routes: tuple[IngressRoute, ...] = field(default_factory=tuple)
    policy_applied: str = ""
    is_allowed: bool = True
    requires_escalation: bool = False
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.signal, IngressSignal):
            raise IngressPolicyError("IngressDecision.signal must be an IngressSignal")
        if not isinstance(self.selected_route, IngressRoute):
            raise IngressPolicyError(
                "IngressDecision.selected_route must be an IngressRoute"
            )
        if isinstance(self.candidate_routes, list):
            object.__setattr__(self, "candidate_routes", tuple(self.candidate_routes))
        if not all(isinstance(route, IngressRoute) for route in self.candidate_routes):
            raise IngressPolicyError(
                "IngressDecision.candidate_routes must contain only IngressRoute items"
            )
        object.__setattr__(self, "candidate_routes", tuple(sorted(self.candidate_routes)))
        if not isinstance(self.policy_applied, str) or not self.policy_applied:
            raise IngressPolicyError(
                "IngressDecision.policy_applied must be a non-empty string"
            )
        if isinstance(self.metadata, dict):
            object.__setattr__(self, "metadata", MappingProxyType(self.metadata))

    def to_dict(self) -> dict[str, Any]:
        return {
            "signal": self.signal.to_dict(),
            "selected_route": self.selected_route.to_dict(),
            "candidate_routes": [r.to_dict() for r in self.candidate_routes],
            "policy_applied": self.policy_applied,
            "is_allowed": self.is_allowed,
            "requires_escalation": self.requires_escalation,
            "metadata": dict(self.metadata),
        }


@dataclass(frozen=True)
class IngressEscalation:
    """Escalation event emitted from ingress routing and gating."""

    route: IngressRoute
    policy: str
    timestamp: datetime
    context_snapshot: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.route, IngressRoute):
            raise IngressEscalationError(
                "IngressEscalation.route must be an IngressRoute"
            )
        if not isinstance(self.policy, str) or not self.policy:
            raise IngressEscalationError(
                "IngressEscalation.policy must be a non-empty string"
            )
        if not isinstance(self.timestamp, datetime):
            raise IngressEscalationError(
                "IngressEscalation.timestamp must be a datetime instance"
            )
        if isinstance(self.context_snapshot, dict):
            object.__setattr__(
                self, "context_snapshot", MappingProxyType(self.context_snapshot)
            )

    def to_dict(self) -> dict[str, Any]:
        return {
            "route": self.route.to_dict(),
            "policy": self.policy,
            "timestamp": self.timestamp.isoformat(),
            "context_snapshot": dict(self.context_snapshot),
        }


@dataclass(frozen=True)
class IngressBackendCapabilities:
    """Backend-declared capability metadata for ingress validation."""

    supports_multi_route: bool = False
    supports_confidence_scores: bool = True
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if isinstance(self.metadata, dict):
            object.__setattr__(self, "metadata", MappingProxyType(self.metadata))

    def to_dict(self) -> dict[str, Any]:
        return {
            "supports_multi_route": self.supports_multi_route,
            "supports_confidence_scores": self.supports_confidence_scores,
            "metadata": dict(self.metadata),
        }


# ── IngressPipelineConfig ─────────────────────────────────────────────────────


@dataclass(frozen=True)
class IngressPipelineConfig:
    """
    Scena-level ingress routing pipeline configuration (X.4.5.2).

    Binds a named routing pipeline to a registered backend and an optional
    scena ingress policy.  The routing runtime resolves the backend via
    ``context.registry.ingress.get(backend_name)`` and applies ``policy``
    (if present) for allow/deny filtering, fallback selection, and escalation.
    """

    pipeline_name: str
    backend_name: str
    policy: IngressPolicy | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.pipeline_name, str) or not self.pipeline_name:
            raise IngressPolicyError(
                "IngressPipelineConfig.pipeline_name must be a non-empty string"
            )
        if not isinstance(self.backend_name, str) or not self.backend_name:
            raise IngressPolicyError(
                "IngressPipelineConfig.backend_name must be a non-empty string"
            )
        if self.policy is not None and not isinstance(self.policy, IngressPolicy):
            raise IngressPolicyError(
                "IngressPipelineConfig.policy must be None or an IngressPolicy"
            )

    def to_dict(self) -> dict[str, Any]:
        return {
            "pipeline_name": self.pipeline_name,
            "backend_name": self.backend_name,
            "policy": self.policy.to_dict() if self.policy is not None else None,
        }


__all__ = [
    "IngressBackendCapabilities",
    "IngressDecision",
    "IngressEscalation",
    "IngressEscalationError",
    "IngressEscalationPolicy",
    "IngressPipelineConfig",
    "IngressPolicy",
    "IngressPolicyError",
    "IngressRoute",
    "IngressRouteError",
    "IngressSignal",
    "IngressSignalError",
    "IngressSource",
]
