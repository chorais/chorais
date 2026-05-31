"""
Canonical token and concurrency governor runtime data models (X.4.7.0).

These immutable typed models are the shared contracts for governor backends,
policy runtimes, scena constraints, and governance/audit propagation.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Any, Literal, Mapping

from chorais.registry_errors import GovernorRegistryError

GovernorViolationType = Literal["token_budget", "concurrency", "rate_limit"]
_ALLOWED_VIOLATION_TYPES: frozenset[str] = frozenset(
    {"token_budget", "concurrency", "rate_limit"}
)


class _GovernorModelError(GovernorRegistryError):
    """Base helper for governor model errors with contextual metadata."""

    def __init__(
        self,
        message: str,
        *,
        scena_name: str | None = None,
        provider_name: str | None = None,
        context_metadata: Mapping[str, Any] | None = None,
    ) -> None:
        self.scena_name = scena_name
        self.provider_name = provider_name
        self.context_metadata = (
            MappingProxyType(dict(context_metadata))
            if context_metadata is not None
            else MappingProxyType({})
        )
        detail = (
            f"scena={scena_name!r}, provider={provider_name!r}, "
            f"metadata={dict(self.context_metadata)!r}"
        )
        super().__init__(f"{message} ({detail})")


class GovernorTokenError(_GovernorModelError):
    """Raised for token model validation and accounting failures."""


class GovernorConcurrencyError(_GovernorModelError):
    """Raised for concurrency model validation and enforcement failures."""


class GovernorRateLimitError(_GovernorModelError):
    """Raised for rate-limit model validation and enforcement failures."""


class GovernorEscalationError(_GovernorModelError):
    """Raised for governor decision/escalation model failures."""


@dataclass(frozen=True)
class TokenUsage:
    """Token consumption of a provider call."""

    input_tokens: int
    output_tokens: int
    total_tokens: int
    provider_name: str
    model_name: str | None = None
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not isinstance(self.input_tokens, int) or self.input_tokens < 0:
            raise GovernorTokenError(
                "TokenUsage.input_tokens must be a non-negative integer",
                provider_name=self.provider_name if isinstance(self.provider_name, str) else None,
            )
        if not isinstance(self.output_tokens, int) or self.output_tokens < 0:
            raise GovernorTokenError(
                "TokenUsage.output_tokens must be a non-negative integer",
                provider_name=self.provider_name if isinstance(self.provider_name, str) else None,
            )
        if not isinstance(self.total_tokens, int) or self.total_tokens < 0:
            raise GovernorTokenError(
                "TokenUsage.total_tokens must be a non-negative integer",
                provider_name=self.provider_name if isinstance(self.provider_name, str) else None,
            )
        expected_total = self.input_tokens + self.output_tokens
        if self.total_tokens != expected_total:
            raise GovernorTokenError(
                "TokenUsage.total_tokens must equal input_tokens + output_tokens",
                provider_name=self.provider_name if isinstance(self.provider_name, str) else None,
                context_metadata={"expected_total": expected_total},
            )
        if not isinstance(self.provider_name, str) or not self.provider_name:
            raise GovernorTokenError(
                "TokenUsage.provider_name must be a non-empty string"
            )
        if self.model_name is not None and (
            not isinstance(self.model_name, str) or not self.model_name
        ):
            raise GovernorTokenError(
                "TokenUsage.model_name must be None or a non-empty string",
                provider_name=self.provider_name,
            )
        if not isinstance(self.timestamp, datetime):
            raise GovernorTokenError(
                "TokenUsage.timestamp must be a datetime instance",
                provider_name=self.provider_name,
            )

    def to_dict(self) -> dict[str, Any]:
        return {
            "input_tokens": self.input_tokens,
            "output_tokens": self.output_tokens,
            "total_tokens": self.total_tokens,
            "provider_name": self.provider_name,
            "model_name": self.model_name,
            "timestamp": self.timestamp.isoformat(),
        }


@dataclass(frozen=True)
class TokenBudget:
    """Scena-level token budget constraints."""

    max_total_tokens: int
    max_input_tokens: int | None = None
    max_output_tokens: int | None = None
    window_seconds: int | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.max_total_tokens, int) or self.max_total_tokens <= 0:
            raise GovernorTokenError(
                "TokenBudget.max_total_tokens must be a positive integer"
            )
        if self.max_input_tokens is not None and (
            not isinstance(self.max_input_tokens, int) or self.max_input_tokens <= 0
        ):
            raise GovernorTokenError(
                "TokenBudget.max_input_tokens must be None or a positive integer"
            )
        if self.max_output_tokens is not None and (
            not isinstance(self.max_output_tokens, int) or self.max_output_tokens <= 0
        ):
            raise GovernorTokenError(
                "TokenBudget.max_output_tokens must be None or a positive integer"
            )
        if self.max_input_tokens is not None and self.max_input_tokens > self.max_total_tokens:
            raise GovernorTokenError(
                "TokenBudget.max_input_tokens must not exceed max_total_tokens"
            )
        if self.max_output_tokens is not None and self.max_output_tokens > self.max_total_tokens:
            raise GovernorTokenError(
                "TokenBudget.max_output_tokens must not exceed max_total_tokens"
            )
        if self.window_seconds is not None and (
            not isinstance(self.window_seconds, int) or self.window_seconds <= 0
        ):
            raise GovernorTokenError(
                "TokenBudget.window_seconds must be None or a positive integer"
            )
        if isinstance(self.metadata, dict):
            _ensure_serializable(self.metadata, field_name="metadata", error_cls=GovernorTokenError)
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def to_dict(self) -> dict[str, Any]:
        return {
            "max_total_tokens": self.max_total_tokens,
            "max_input_tokens": self.max_input_tokens,
            "max_output_tokens": self.max_output_tokens,
            "window_seconds": self.window_seconds,
            "metadata": dict(self.metadata),
        }


@dataclass(frozen=True)
class ConcurrencyLimit:
    """Scena-level or provider-level concurrency ceilings."""

    max_concurrent_requests: int
    provider_name: str | None = None
    model_name: str | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if (
            not isinstance(self.max_concurrent_requests, int)
            or self.max_concurrent_requests <= 0
        ):
            raise GovernorConcurrencyError(
                "ConcurrencyLimit.max_concurrent_requests must be a positive integer",
                provider_name=self.provider_name if isinstance(self.provider_name, str) else None,
            )
        if self.provider_name is not None and (
            not isinstance(self.provider_name, str) or not self.provider_name
        ):
            raise GovernorConcurrencyError(
                "ConcurrencyLimit.provider_name must be None or a non-empty string"
            )
        if self.model_name is not None and (
            not isinstance(self.model_name, str) or not self.model_name
        ):
            raise GovernorConcurrencyError(
                "ConcurrencyLimit.model_name must be None or a non-empty string",
                provider_name=self.provider_name,
            )
        if isinstance(self.metadata, dict):
            _ensure_serializable(
                self.metadata,
                field_name="metadata",
                error_cls=GovernorConcurrencyError,
            )
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def to_dict(self) -> dict[str, Any]:
        return {
            "max_concurrent_requests": self.max_concurrent_requests,
            "provider_name": self.provider_name,
            "model_name": self.model_name,
            "metadata": dict(self.metadata),
        }


@dataclass(frozen=True)
class RateLimit:
    """Scena-level or provider-level request rate limits."""

    max_requests: int
    window_seconds: int
    provider_name: str | None = None
    model_name: str | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.max_requests, int) or self.max_requests <= 0:
            raise GovernorRateLimitError(
                "RateLimit.max_requests must be a positive integer",
                provider_name=self.provider_name if isinstance(self.provider_name, str) else None,
            )
        if not isinstance(self.window_seconds, int) or self.window_seconds <= 0:
            raise GovernorRateLimitError(
                "RateLimit.window_seconds must be a positive integer",
                provider_name=self.provider_name if isinstance(self.provider_name, str) else None,
            )
        if self.provider_name is not None and (
            not isinstance(self.provider_name, str) or not self.provider_name
        ):
            raise GovernorRateLimitError(
                "RateLimit.provider_name must be None or a non-empty string"
            )
        if self.model_name is not None and (
            not isinstance(self.model_name, str) or not self.model_name
        ):
            raise GovernorRateLimitError(
                "RateLimit.model_name must be None or a non-empty string",
                provider_name=self.provider_name,
            )
        if isinstance(self.metadata, dict):
            _ensure_serializable(
                self.metadata,
                field_name="metadata",
                error_cls=GovernorRateLimitError,
            )
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def to_dict(self) -> dict[str, Any]:
        return {
            "max_requests": self.max_requests,
            "window_seconds": self.window_seconds,
            "provider_name": self.provider_name,
            "model_name": self.model_name,
            "metadata": dict(self.metadata),
        }


@dataclass(frozen=True)
class GovernorDecision:
    """Result of token/concurrency/rate governor evaluation."""

    is_allowed: bool
    reason: str
    token_usage: TokenUsage | None = None
    concurrency_count: int | None = None
    rate_limit_count: int | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not isinstance(self.is_allowed, bool):
            raise GovernorEscalationError("GovernorDecision.is_allowed must be a bool")
        if not isinstance(self.reason, str) or not self.reason:
            raise GovernorEscalationError(
                "GovernorDecision.reason must be a non-empty string"
            )
        if self.token_usage is not None and not isinstance(self.token_usage, TokenUsage):
            raise GovernorTokenError(
                "GovernorDecision.token_usage must be None or TokenUsage"
            )
        if self.concurrency_count is not None and (
            not isinstance(self.concurrency_count, int) or self.concurrency_count < 0
        ):
            raise GovernorConcurrencyError(
                "GovernorDecision.concurrency_count must be None or a non-negative integer"
            )
        if self.rate_limit_count is not None and (
            not isinstance(self.rate_limit_count, int) or self.rate_limit_count < 0
        ):
            raise GovernorRateLimitError(
                "GovernorDecision.rate_limit_count must be None or a non-negative integer"
            )
        if not isinstance(self.timestamp, datetime):
            raise GovernorEscalationError(
                "GovernorDecision.timestamp must be a datetime instance"
            )
        if isinstance(self.metadata, dict):
            _ensure_serializable(
                self.metadata,
                field_name="metadata",
                error_cls=GovernorEscalationError,
            )
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def to_dict(self) -> dict[str, Any]:
        return {
            "is_allowed": self.is_allowed,
            "reason": self.reason,
            "token_usage": self.token_usage.to_dict()
            if self.token_usage is not None
            else None,
            "concurrency_count": self.concurrency_count,
            "rate_limit_count": self.rate_limit_count,
            "metadata": dict(self.metadata),
            "timestamp": self.timestamp.isoformat(),
        }


@dataclass(frozen=True)
class GovernorEscalation:
    """Escalation event emitted for governor policy violations."""

    violation_type: GovernorViolationType
    details: Mapping[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    context_snapshot: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.violation_type not in _ALLOWED_VIOLATION_TYPES:
            raise GovernorEscalationError(
                f"GovernorEscalation.violation_type must be one of {sorted(_ALLOWED_VIOLATION_TYPES)!r}, got {self.violation_type!r}"
            )
        if not isinstance(self.timestamp, datetime):
            raise GovernorEscalationError(
                "GovernorEscalation.timestamp must be a datetime instance"
            )
        if isinstance(self.details, dict):
            _ensure_serializable(
                self.details,
                field_name="details",
                error_cls=GovernorEscalationError,
            )
            object.__setattr__(self, "details", MappingProxyType(dict(self.details)))
        if isinstance(self.context_snapshot, dict):
            _ensure_serializable(
                self.context_snapshot,
                field_name="context_snapshot",
                error_cls=GovernorEscalationError,
            )
            object.__setattr__(
                self, "context_snapshot", MappingProxyType(dict(self.context_snapshot))
            )

    def to_dict(self) -> dict[str, Any]:
        return {
            "violation_type": self.violation_type,
            "details": dict(self.details),
            "timestamp": self.timestamp.isoformat(),
            "context_snapshot": dict(self.context_snapshot),
        }


@dataclass(frozen=True)
class GovernorBackendCapabilities:
    """Backend-declared governor capability metadata."""

    supports_token_tracking: bool = True
    supports_concurrency_tracking: bool = True
    supports_rate_limits: bool = True
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.supports_token_tracking, bool):
            raise GovernorTokenError(
                "GovernorBackendCapabilities.supports_token_tracking must be a bool"
            )
        if not isinstance(self.supports_concurrency_tracking, bool):
            raise GovernorConcurrencyError(
                "GovernorBackendCapabilities.supports_concurrency_tracking must be a bool"
            )
        if not isinstance(self.supports_rate_limits, bool):
            raise GovernorRateLimitError(
                "GovernorBackendCapabilities.supports_rate_limits must be a bool"
            )
        if isinstance(self.metadata, dict):
            _ensure_serializable(
                self.metadata,
                field_name="metadata",
                error_cls=GovernorRateLimitError,
            )
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def to_dict(self) -> dict[str, Any]:
        return {
            "supports_token_tracking": self.supports_token_tracking,
            "supports_concurrency_tracking": self.supports_concurrency_tracking,
            "supports_rate_limits": self.supports_rate_limits,
            "metadata": dict(self.metadata),
        }


def _ensure_serializable(
    value: Any,
    *,
    field_name: str,
    error_cls: type[_GovernorModelError],
) -> None:
    if value is None or isinstance(value, (str, int, float, bool)):
        return
    if isinstance(value, Mapping):
        for k, v in value.items():
            if not isinstance(k, str):
                raise error_cls(
                    f"{field_name} must use string keys",
                    context_metadata={"invalid_key_type": type(k).__name__},
                )
            _ensure_serializable(v, field_name=field_name, error_cls=error_cls)
        return
    if isinstance(value, (list, tuple)):
        for item in value:
            _ensure_serializable(item, field_name=field_name, error_cls=error_cls)
        return
    raise error_cls(
        f"{field_name} contains unsupported value type: {type(value).__name__}"
    )


__all__ = [
    "ConcurrencyLimit",
    "GovernorBackendCapabilities",
    "GovernorConcurrencyError",
    "GovernorDecision",
    "GovernorEscalation",
    "GovernorEscalationError",
    "GovernorRateLimitError",
    "GovernorTokenError",
    "GovernorViolationType",
    "RateLimit",
    "TokenBudget",
    "TokenUsage",
]
