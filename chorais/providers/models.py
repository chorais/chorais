"""
Canonical provider runtime data models (X.4.6.0).

These immutable typed models are the shared contracts for provider execution,
provider backends, scena policy wiring, and governance/audit propagation.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Any, Literal, Mapping

from chorais.registry_errors import ProviderRegistryError

ProviderSource = Literal[
    "user",
    "system",
    "memory",
    "ingress",
    "provider",
    "tool",
    "event",
]
ProviderErrorType = Literal[
    "rate_limit",
    "timeout",
    "invalid_request",
    "backend_error",
    "unknown",
]
ProviderBackoffStrategy = Literal["none", "linear", "exponential"]

_ALLOWED_SOURCES: frozenset[str] = frozenset(
    {"user", "system", "memory", "ingress", "provider", "tool", "event"}
)
_ALLOWED_ERROR_TYPES: frozenset[str] = frozenset(
    {"rate_limit", "timeout", "invalid_request", "backend_error", "unknown"}
)
_ALLOWED_BACKOFF: frozenset[str] = frozenset({"none", "linear", "exponential"})


class _ProviderModelError(ProviderRegistryError):
    """Base helper for provider model errors with contextual metadata."""

    def __init__(
        self,
        message: str,
        *,
        provider_name: str | None = None,
        scena_name: str | None = None,
        context_metadata: Mapping[str, Any] | None = None,
    ) -> None:
        self.provider_name = provider_name
        self.scena_name = scena_name
        self.context_metadata = (
            MappingProxyType(dict(context_metadata))
            if context_metadata is not None
            else MappingProxyType({})
        )
        detail = (
            f"provider={provider_name!r}, scena={scena_name!r}, "
            f"metadata={dict(self.context_metadata)!r}"
        )
        super().__init__(f"{message} ({detail})")


class ProviderSignalError(_ProviderModelError):
    """Raised for invalid or malformed ProviderSignal values."""


class ProviderRequestError(_ProviderModelError):
    """Raised for invalid or malformed ProviderRequest values."""


class ProviderResponseError(_ProviderModelError):
    """Raised for invalid or malformed ProviderResponse values."""


class ProviderExecutionError(_ProviderModelError):
    """Raised for structured provider execution/runtime failures."""


@dataclass(frozen=True)
class ProviderSignal:
    """Raw input signal sent to a provider backend."""

    text: str
    metadata: Mapping[str, Any] = field(default_factory=dict)
    source: ProviderSource = "user"
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not isinstance(self.text, str) or not self.text:
            raise ProviderSignalError("ProviderSignal.text must be a non-empty string")
        if self.source not in _ALLOWED_SOURCES:
            raise ProviderSignalError(
                f"ProviderSignal.source must be one of {sorted(_ALLOWED_SOURCES)!r}, got {self.source!r}"
            )
        if not isinstance(self.timestamp, datetime):
            raise ProviderSignalError("ProviderSignal.timestamp must be a datetime instance")
        if isinstance(self.metadata, dict):
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def to_dict(self) -> dict[str, Any]:
        return {
            "text": self.text,
            "metadata": dict(self.metadata),
            "source": self.source,
            "timestamp": self.timestamp.isoformat(),
        }


@dataclass(frozen=True)
class ProviderRequest:
    """Canonical runtime provider request payload."""

    provider_name: str
    model_name: str | None
    signal: ProviderSignal
    parameters: Mapping[str, Any] = field(default_factory=dict)
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.provider_name, str) or not self.provider_name:
            raise ProviderRequestError(
                "ProviderRequest.provider_name must be a non-empty string"
            )
        if self.model_name is not None and (
            not isinstance(self.model_name, str) or not self.model_name
        ):
            raise ProviderRequestError(
                "ProviderRequest.model_name must be None or non-empty string"
            )
        if not isinstance(self.signal, ProviderSignal):
            raise ProviderRequestError("ProviderRequest.signal must be a ProviderSignal")
        if isinstance(self.parameters, dict):
            object.__setattr__(self, "parameters", MappingProxyType(dict(self.parameters)))
        if isinstance(self.metadata, dict):
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    # Compatibility properties used by legacy runtime paths/tests.
    @property
    def model(self) -> str:
        return self.model_name or ""

    @property
    def prompt(self) -> str:
        return self.signal.text

    @property
    def temperature(self) -> float:
        try:
            return float(self.parameters.get("temperature", 0.0))
        except (TypeError, ValueError):
            return 0.0

    @property
    def max_tokens(self) -> int:
        try:
            return int(self.parameters.get("max_tokens", 512))
        except (TypeError, ValueError):
            return 512

    def to_dict(self) -> dict[str, Any]:
        return {
            "provider_name": self.provider_name,
            "model_name": self.model_name,
            "signal": self.signal.to_dict(),
            "parameters": dict(self.parameters),
            "metadata": dict(self.metadata),
        }


@dataclass(frozen=True)
class ProviderResponse:
    """Canonical provider backend response payload."""

    provider_name: str
    model_name: str | None
    output_text: str
    raw_output: Mapping[str, Any] = field(default_factory=dict)
    latency_ms: float = 0.0
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.provider_name, str) or not self.provider_name:
            raise ProviderResponseError(
                "ProviderResponse.provider_name must be a non-empty string"
            )
        if self.model_name is not None and (
            not isinstance(self.model_name, str) or not self.model_name
        ):
            raise ProviderResponseError(
                "ProviderResponse.model_name must be None or non-empty string"
            )
        if not isinstance(self.output_text, str):
            raise ProviderResponseError("ProviderResponse.output_text must be a string")
        if not isinstance(self.latency_ms, (int, float)) or float(self.latency_ms) < 0.0:
            raise ProviderResponseError(
                "ProviderResponse.latency_ms must be a non-negative number"
            )
        object.__setattr__(self, "latency_ms", float(self.latency_ms))
        if isinstance(self.raw_output, dict):
            _ensure_serializable(self.raw_output, field_name="raw_output")
            object.__setattr__(self, "raw_output", MappingProxyType(dict(self.raw_output)))
        if isinstance(self.metadata, dict):
            _ensure_serializable(self.metadata, field_name="metadata")
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    # Compatibility properties used by legacy runtime paths/tests.
    @property
    def output(self) -> str:
        return self.output_text

    @property
    def raw(self) -> dict[str, Any]:
        return dict(self.raw_output)

    @property
    def provider_metadata(self) -> dict[str, Any]:
        return dict(self.metadata)

    def to_dict(self) -> dict[str, Any]:
        return {
            "provider_name": self.provider_name,
            "model_name": self.model_name,
            "output_text": self.output_text,
            "raw_output": dict(self.raw_output),
            "latency_ms": self.latency_ms,
            "metadata": dict(self.metadata),
        }


@dataclass(frozen=True)
class ProviderErrorModel:
    """Structured provider error payload for deterministic governance logs."""

    provider_name: str
    model_name: str | None
    error_type: ProviderErrorType
    message: str
    metadata: Mapping[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not isinstance(self.provider_name, str) or not self.provider_name:
            raise ProviderExecutionError(
                "ProviderErrorModel.provider_name must be a non-empty string"
            )
        if self.model_name is not None and (
            not isinstance(self.model_name, str) or not self.model_name
        ):
            raise ProviderExecutionError(
                "ProviderErrorModel.model_name must be None or non-empty string"
            )
        if self.error_type not in _ALLOWED_ERROR_TYPES:
            raise ProviderExecutionError(
                f"ProviderErrorModel.error_type must be one of {sorted(_ALLOWED_ERROR_TYPES)!r}, got {self.error_type!r}"
            )
        if not isinstance(self.message, str) or not self.message:
            raise ProviderExecutionError(
                "ProviderErrorModel.message must be a non-empty string"
            )
        if not isinstance(self.timestamp, datetime):
            raise ProviderExecutionError(
                "ProviderErrorModel.timestamp must be a datetime instance"
            )
        if isinstance(self.metadata, dict):
            _ensure_serializable(self.metadata, field_name="metadata")
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def to_dict(self) -> dict[str, Any]:
        return {
            "provider_name": self.provider_name,
            "model_name": self.model_name,
            "error_type": self.error_type,
            "message": self.message,
            "metadata": dict(self.metadata),
            "timestamp": self.timestamp.isoformat(),
        }


@dataclass(frozen=True)
class ProviderBackendCapabilities:
    """Backend-declared provider capability metadata."""

    supports_streaming: bool = False
    supports_batch: bool = False
    supported_models: tuple[str, ...] = field(default_factory=tuple)
    metadata: Mapping[str, Any] = field(default_factory=dict)

    # Compatibility fields retained while older provider tests/runtime paths migrate.
    supports_tools: bool = False
    supports_vision: bool = False

    def __post_init__(self) -> None:
        if isinstance(self.supported_models, list):
            object.__setattr__(self, "supported_models", tuple(self.supported_models))
        if not isinstance(self.supported_models, tuple) or not all(
            isinstance(item, str) and item for item in self.supported_models
        ):
            raise ProviderRequestError(
                "ProviderBackendCapabilities.supported_models must be strings"
            )
        if isinstance(self.metadata, dict):
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def to_dict(self) -> dict[str, Any]:
        return {
            "supports_streaming": self.supports_streaming,
            "supports_batch": self.supports_batch,
            "supported_models": list(self.supported_models),
            "metadata": dict(self.metadata),
            "supports_tools": self.supports_tools,
            "supports_vision": self.supports_vision,
        }


@dataclass(frozen=True)
class ProviderRetryPolicy:
    """Scena-level retry policy for provider invocation."""

    max_retries: int = 0
    retry_on: tuple[str, ...] = field(default_factory=tuple)
    backoff_strategy: ProviderBackoffStrategy = "none"
    backoff_ms: int = 0

    def __post_init__(self) -> None:
        if not isinstance(self.max_retries, int) or self.max_retries < 0:
            raise ProviderRequestError(
                "ProviderRetryPolicy.max_retries must be a non-negative integer"
            )
        if isinstance(self.retry_on, list):
            object.__setattr__(self, "retry_on", tuple(self.retry_on))
        if not isinstance(self.retry_on, tuple) or not all(
            isinstance(item, str) and item for item in self.retry_on
        ):
            raise ProviderRequestError(
                "ProviderRetryPolicy.retry_on must contain non-empty strings"
            )
        if self.backoff_strategy not in _ALLOWED_BACKOFF:
            raise ProviderRequestError(
                f"ProviderRetryPolicy.backoff_strategy must be one of {sorted(_ALLOWED_BACKOFF)!r}, got {self.backoff_strategy!r}"
            )
        if not isinstance(self.backoff_ms, int) or self.backoff_ms < 0:
            raise ProviderRequestError(
                "ProviderRetryPolicy.backoff_ms must be a non-negative integer"
            )

    def to_dict(self) -> dict[str, Any]:
        return {
            "max_retries": self.max_retries,
            "retry_on": list(self.retry_on),
            "backoff_strategy": self.backoff_strategy,
            "backoff_ms": self.backoff_ms,
        }


@dataclass(frozen=True)
class ProviderFallbackPolicy:
    """Scena-level fallback provider/model policy."""

    fallback_providers: tuple[str, ...] = field(default_factory=tuple)
    fallback_models: tuple[str, ...] | None = None
    conditions: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if isinstance(self.fallback_providers, list):
            object.__setattr__(
                self, "fallback_providers", tuple(self.fallback_providers)
            )
        if not isinstance(self.fallback_providers, tuple) or not all(
            isinstance(item, str) and item for item in self.fallback_providers
        ):
            raise ProviderRequestError(
                "ProviderFallbackPolicy.fallback_providers must contain non-empty strings"
            )
        if isinstance(self.fallback_models, list):
            object.__setattr__(self, "fallback_models", tuple(self.fallback_models))
        if self.fallback_models is not None and (
            not isinstance(self.fallback_models, tuple)
            or not all(isinstance(item, str) and item for item in self.fallback_models)
        ):
            raise ProviderRequestError(
                "ProviderFallbackPolicy.fallback_models must be None or non-empty strings"
            )
        if isinstance(self.conditions, dict):
            object.__setattr__(self, "conditions", MappingProxyType(dict(self.conditions)))

    def to_dict(self) -> dict[str, Any]:
        return {
            "fallback_providers": list(self.fallback_providers),
            "fallback_models": list(self.fallback_models)
            if self.fallback_models is not None
            else None,
            "conditions": dict(self.conditions),
        }


def _ensure_serializable(value: Any, *, field_name: str) -> None:
    if value is None or isinstance(value, (str, int, float, bool)):
        return
    if isinstance(value, dict):
        for k, v in value.items():
            if not isinstance(k, str):
                raise ProviderResponseError(
                    f"ProviderResponse.{field_name} must use string keys"
                )
            _ensure_serializable(v, field_name=field_name)
        return
    if isinstance(value, list):
        for item in value:
            _ensure_serializable(item, field_name=field_name)
        return
    raise ProviderResponseError(
        f"ProviderResponse.{field_name} contains unsupported value type: {type(value).__name__}"
    )


__all__ = [
    "ProviderBackendCapabilities",
    "ProviderBackoffStrategy",
    "ProviderErrorModel",
    "ProviderErrorType",
    "ProviderExecutionError",
    "ProviderFallbackPolicy",
    "ProviderRequest",
    "ProviderRequestError",
    "ProviderResponse",
    "ProviderResponseError",
    "ProviderRetryPolicy",
    "ProviderSignal",
    "ProviderSignalError",
    "ProviderSource",
]
