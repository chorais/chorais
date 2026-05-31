from __future__ import annotations

import json
from typing import Any


def context_snapshot_from_context(context: Any) -> dict[str, Any]:
    """Capture a stable, JSON-friendly context snapshot for diagnostics."""
    if isinstance(context, dict):
        metadata = context.get("metadata") if isinstance(context.get("metadata"), dict) else {}
        logs = context.get("logs") if isinstance(context.get("logs"), list) else []
        return {
            "persona_id": metadata.get("persona_id") or context.get("persona_id"),
            "cluster_id": metadata.get("cluster_id") or context.get("cluster_id"),
            "assembly_id": metadata.get("assembly_id") or context.get("assembly_id"),
            "provider_info": context.get("provider_info") if isinstance(context.get("provider_info"), dict) else {},
            "metadata": metadata,
            "logs": list(logs),
        }

    metadata = getattr(context, "metadata", None)
    if not isinstance(metadata, dict):
        metadata = {}

    logs = getattr(context, "logs", None)
    if not isinstance(logs, list):
        logs = []

    provider_info = getattr(context, "provider_info", None)
    if not isinstance(provider_info, dict):
        provider_info = {}

    persona_id = getattr(context, "persona_id", None)
    cluster_id = getattr(context, "cluster_id", None)
    assembly_id = getattr(context, "assembly_id", None)

    if not persona_id and isinstance(metadata.get("persona"), dict):
        persona = metadata.get("persona", {})
        name = persona.get("name")
        version = persona.get("version")
        if isinstance(name, str) and isinstance(version, str):
            persona_id = f"{name}@{version}"

    if not cluster_id and isinstance(metadata.get("cluster"), dict):
        cluster = metadata.get("cluster", {})
        name = cluster.get("name")
        version = cluster.get("version")
        if isinstance(name, str) and isinstance(version, str):
            cluster_id = f"{name}@{version}"

    if not assembly_id and isinstance(metadata.get("assembly"), dict):
        assembly = metadata.get("assembly", {})
        name = assembly.get("name")
        version = assembly.get("version")
        if isinstance(name, str) and isinstance(version, str):
            assembly_id = f"{name}@{version}"

    return {
        "persona_id": persona_id,
        "cluster_id": cluster_id,
        "assembly_id": assembly_id,
        "provider_info": provider_info,
        "metadata": metadata,
        "logs": list(logs),
    }


class RuntimeErrorBase(Exception):
    """Base typed runtime error with context and causal chaining metadata."""

    def __init__(
        self,
        message: str,
        *,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        self.message = message
        self.context_snapshot = context_snapshot or {}
        self.underlying = underlying
        super().__init__(message)


def _json_safe(value: Any) -> Any:
    try:
        return json.loads(json.dumps(value, sort_keys=True, separators=(",", ":")))
    except Exception:
        return {"value": str(value)}


class TypedRuntimeError(RuntimeErrorBase):
    """Canonical JSON-serializable runtime error contract for Beta surfaces."""

    def __init__(
        self,
        *,
        error_code: str,
        error_type: str,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        self.error_code = str(error_code)
        self.error_type = str(error_type)
        self.details = _json_safe(details or {})
        super().__init__(
            message,
            context_snapshot=_json_safe(context_snapshot or {}),
            underlying=underlying,
        )

    def to_payload(self) -> dict[str, Any]:
        payload = {
            "error_code": self.error_code,
            "error_type": self.error_type,
            "message": self.message,
        }
        if self.details:
            payload["details"] = dict(self.details)
        return payload


class GovernanceBlockedError(TypedRuntimeError):
    """Raised when governance/evaluator envelope blocks execution."""

    def __init__(
        self,
        message: str,
        *,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="runtime.governance.blocked",
            error_type="GovernanceBlockedError",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class TypedScenaNormalizationError(TypedRuntimeError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None, underlying: Exception | None = None) -> None:
        super().__init__(
            error_code="runtime.scena.normalization_failed",
            error_type="TypedScenaNormalizationError",
            message=message,
            details=details,
            underlying=underlying,
        )


class TypedProviderError(TypedRuntimeError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None, underlying: Exception | None = None) -> None:
        super().__init__(
            error_code="runtime.provider.failed",
            error_type="TypedProviderError",
            message=message,
            details=details,
            underlying=underlying,
        )


class TypedMemoryError(TypedRuntimeError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None, underlying: Exception | None = None) -> None:
        super().__init__(
            error_code="runtime.memory.failed",
            error_type="TypedMemoryError",
            message=message,
            details=details,
            underlying=underlying,
        )


class TypedMemoryReadError(TypedRuntimeError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None, underlying: Exception | None = None) -> None:
        super().__init__(
            error_code="runtime.memory.read_failed",
            error_type="TypedMemoryReadError",
            message=message,
            details=details,
            underlying=underlying,
        )


class TypedMemoryWriteError(TypedRuntimeError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None, underlying: Exception | None = None) -> None:
        super().__init__(
            error_code="runtime.memory.write_failed",
            error_type="TypedMemoryWriteError",
            message=message,
            details=details,
            underlying=underlying,
        )


class TypedVectorIndexError(TypedRuntimeError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None, underlying: Exception | None = None) -> None:
        super().__init__(
            error_code="runtime.memory.vector_index_failed",
            error_type="TypedVectorIndexError",
            message=message,
            details=details,
            underlying=underlying,
        )


class TypedMemoryMissingKeyError(TypedRuntimeError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None, underlying: Exception | None = None) -> None:
        super().__init__(
            error_code="runtime.memory.missing_key",
            error_type="TypedMemoryMissingKeyError",
            message=message,
            details=details,
            underlying=underlying,
        )


class TypedPipeError(TypedRuntimeError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None, underlying: Exception | None = None) -> None:
        super().__init__(
            error_code="runtime.pipe.failed",
            error_type="TypedPipeError",
            message=message,
            details=details,
            underlying=underlying,
        )


class TypedToolError(TypedRuntimeError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None, underlying: Exception | None = None) -> None:
        super().__init__(
            error_code="runtime.tool.failed",
            error_type="TypedToolError",
            message=message,
            details=details,
            underlying=underlying,
        )


class TypedScenaExecutionError(TypedRuntimeError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None, underlying: Exception | None = None) -> None:
        super().__init__(
            error_code="runtime.scena.execution_failed",
            error_type="TypedScenaExecutionError",
            message=message,
            details=details,
            underlying=underlying,
        )


class TypedSnapshotAuthorityError(TypedRuntimeError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None, underlying: Exception | None = None) -> None:
        super().__init__(
            error_code="runtime.snapshot.authority_failed",
            error_type="TypedSnapshotAuthorityError",
            message=message,
            details=details,
            underlying=underlying,
        )


class TypedSnapshotMissingError(TypedRuntimeError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None, underlying: Exception | None = None) -> None:
        super().__init__(
            error_code="runtime.snapshot.missing",
            error_type="TypedSnapshotMissingError",
            message=message,
            details=details,
            underlying=underlying,
        )


class TypedSnapshotIntegrityError(TypedRuntimeError):
    def __init__(self, message: str, *, details: dict[str, Any] | None = None, underlying: Exception | None = None) -> None:
        super().__init__(
            error_code="runtime.snapshot.integrity_failed",
            error_type="TypedSnapshotIntegrityError",
            message=message,
            details=details,
            underlying=underlying,
        )


def coerce_typed_runtime_error(
    error: Exception,
    *,
    default_error_code: str,
    default_error_type: str,
    details: dict[str, Any] | None = None,
) -> TypedRuntimeError:
    if isinstance(error, TypedRuntimeError):
        return error
    return TypedRuntimeError(
        error_code=default_error_code,
        error_type=default_error_type,
        message=str(error),
        details=details,
        underlying=error,
    )


def typed_error_payload(
    error: Exception,
    *,
    default_error_code: str,
    default_error_type: str,
    details: dict[str, Any] | None = None,
) -> dict[str, Any]:
    return coerce_typed_runtime_error(
        error,
        default_error_code=default_error_code,
        default_error_type=default_error_type,
        details=details,
    ).to_payload()


class PersonaExecutionError(RuntimeErrorBase):
    """Base error for persona execution failures."""


class PersonaSafetyError(PersonaExecutionError):
    """Raised when safety checks reject input or output."""

    def __init__(
        self,
        stage: str,
        violations: list[str],
        *,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        self.stage = stage
        self.violations = violations
        super().__init__(
            f"Persona safety check failed during {stage}: {', '.join(violations)}",
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class PersonaProviderError(PersonaExecutionError):
    """Raised when provider selection or invocation fails."""

    def __init__(
        self,
        provider: str,
        model: str,
        reason: str,
        *,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        self.provider = provider
        self.model = model
        super().__init__(
            f"Persona provider error ({provider}/{model}): {reason}",
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class ProviderRuntimeError(RuntimeErrorBase):
    """Base error for provider-runtime orchestration failures."""

    def __init__(
        self,
        message: str,
        *,
        error_code: str = "runtime.provider.failed",
        error_type: str = "ProviderRuntimeError",
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        self.error_code = str(error_code)
        self.error_type = str(error_type)
        self.details = _json_safe(details or {})
        super().__init__(
            message,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class ProviderSelectionRuntimeError(ProviderRuntimeError):
    """Raised when deterministic provider selection fails."""

    def __init__(
        self,
        message: str,
        *,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            error_code="runtime.provider.selection_failed",
            error_type="ProviderSelectionRuntimeError",
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class ProviderInvocationRuntimeError(ProviderRuntimeError):
    """Raised when provider invocation fails during runtime orchestration."""

    def __init__(
        self,
        message: str,
        *,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            error_code="runtime.provider.failed",
            error_type="ProviderInvocationRuntimeError",
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class ProviderFallbackRuntimeError(ProviderRuntimeError):
    """Raised when provider fallback progression fails."""

    def __init__(
        self,
        message: str,
        *,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            error_code="runtime.provider.fallback_failed",
            error_type="ProviderFallbackRuntimeError",
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class ProviderTokenLimitRuntimeError(ProviderRuntimeError):
    """Raised when scena or provider token ceilings are exceeded."""

    def __init__(
        self,
        message: str,
        *,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            error_code="runtime.provider.token_limit_exceeded",
            error_type="ProviderTokenLimitRuntimeError",
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class ProviderMalformedResponseRuntimeError(ProviderRuntimeError):
    """Raised when a provider returns a malformed response payload."""

    def __init__(
        self,
        message: str,
        *,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            error_code="runtime.provider.malformed_response",
            error_type="ProviderMalformedResponseRuntimeError",
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class PersonaMemoryError(PersonaExecutionError):
    """Raised when memory retrieval or writeback fails."""

    def __init__(
        self,
        operation: str,
        reason: str,
        *,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        self.operation = operation
        super().__init__(
            f"Persona memory {operation} failed: {reason}",
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class ClusterExecutionError(RuntimeErrorBase):
    """Base error for cluster execution failures."""


class ClusterRoutingError(ClusterExecutionError):
    """Raised when cluster routing cannot resolve persona targets."""


class ClusterArbitrationError(ClusterExecutionError):
    """Raised when arbitration cannot produce a selected output."""


class AssemblyExecutionError(RuntimeErrorBase):
    """Base error for assembly execution failures."""


class AssemblyGraphError(AssemblyExecutionError):
    """Raised when the assembly graph is invalid (cycles, missing nodes, bad edges)."""


class AssemblyNodeError(AssemblyExecutionError):
    """Raised when an individual node fails during execution."""

    def __init__(
        self,
        node_id: str,
        reason: str,
        cause: Exception | None = None,
        *,
        context_snapshot: dict[str, Any] | None = None,
    ) -> None:
        self.node_id = node_id
        self.cause = cause
        super().__init__(
            f"Node '{node_id}' execution failed: {reason}",
            context_snapshot=context_snapshot,
            underlying=cause,
        )


class AssemblyDataPropagationError(AssemblyExecutionError):
    """Raised when data cannot be propagated between nodes."""

    def __init__(
        self,
        source: str,
        target: str,
        reason: str,
        *,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        self.source = source
        self.target = target
        super().__init__(
            f"Data propagation from '{source}' to '{target}' failed: {reason}",
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class ExecutionEngineError(RuntimeErrorBase):
    """Base engine-level error that wraps lower-level runtime failures."""

    def __init__(
        self,
        target: str,
        reason: str,
        *,
        cause: Exception | None = None,
        metadata: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
    ) -> None:
        self.target = target
        self.cause = cause
        self.metadata = metadata or {}
        super().__init__(
            f"ExecutionEngine {target} error: {reason}",
            context_snapshot=context_snapshot,
            underlying=cause,
        )


class ExecutionEngineDispatchError(ExecutionEngineError):
    """Raised when the engine cannot dispatch to the requested executor."""


class ExecutionEngineContextError(ExecutionEngineError):
    """Raised when context creation fails."""


__all__ = [
    "GovernanceBlockedError",
    "TypedMemoryError",
    "TypedMemoryMissingKeyError",
    "TypedMemoryReadError",
    "TypedMemoryWriteError",
    "TypedPipeError",
    "TypedProviderError",
    "TypedRuntimeError",
    "TypedVectorIndexError",
    "TypedSnapshotAuthorityError",
    "TypedSnapshotIntegrityError",
    "TypedSnapshotMissingError",
    "TypedScenaExecutionError",
    "TypedScenaNormalizationError",
    "TypedToolError",
    "AssemblyDataPropagationError",
    "AssemblyExecutionError",
    "AssemblyGraphError",
    "AssemblyNodeError",
    "ClusterArbitrationError",
    "ClusterExecutionError",
    "ClusterRoutingError",
    "ExecutionEngineContextError",
    "ExecutionEngineDispatchError",
    "ExecutionEngineError",
    "PersonaExecutionError",
    "PersonaMemoryError",
    "PersonaProviderError",
    "PersonaSafetyError",
    "RuntimeErrorBase",
    "coerce_typed_runtime_error",
    "context_snapshot_from_context",
    "typed_error_payload",
]
