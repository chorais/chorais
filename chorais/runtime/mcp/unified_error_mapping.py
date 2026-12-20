"""
Unified MCP Error Mapping Layer (HITL-3 Batch D)

Normalizes all MCP tool errors into deterministic JSON with consistent field structure
across all runtime contexts (chorais run, sutarti exec, cognition cli, scena execution).

Key guarantees:
- All MCP errors normalized to deterministic JSON
- Include fields: error_code, error_type, provider_id, model_id, stage_id, tool_id, message, trace_hash
- Consistent propagation through all runtimes
- No raw Python exceptions leak to user-facing surfaces
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, asdict
from typing import Any, Literal, Mapping, Optional


ErrorSeverity = Literal["info", "warning", "error", "critical"]
ErrorType = Literal["schema_error", "binding_error", "provider_error", "execution_error", "validation_error"]
RuntimeStage = Literal["intake", "persona_gate", "routing", "planning", "execution", "accumulation", "sealing", "recovery"]


def _canonical_json(value: Any) -> str:
    """Convert to canonical deterministic JSON."""
    def _to_canonical(v: Any) -> Any:
        if isinstance(v, Mapping):
            return {str(k): _to_canonical(v[k]) for k in sorted(v.keys(), key=str)}
        if isinstance(v, (list, tuple)):
            return [_to_canonical(item) for item in v]
        return v
    
    return json.dumps(_to_canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _compute_trace_hash(data: Mapping[str, Any]) -> str:
    """Compute deterministic hash of error data for replay determinism verification."""
    canonical_str = _canonical_json(data)
    return hashlib.sha256(canonical_str.encode("utf-8")).hexdigest()[:16]


class MCPErrorCodeMapping:
    """Maps MCP error codes to normalized canonical codes and error types."""
    
    # Error code mappings: raw_code -> (canonical_code, error_type)
    MAPPINGS = {
        # Schema errors
        "invalid_envelope": ("runtime.schema.invalid_envelope", "schema_error"),
        "malformed_envelope": ("runtime.schema.invalid_envelope", "schema_error"),
        "invalid_arguments": ("runtime.schema.invalid_arguments", "schema_error"),
        "schema_error": ("runtime.schema.invalid_arguments", "schema_error"),
        
        # Binding errors
        "tool_not_found": ("runtime.binding.capability_mismatch", "binding_error"),
        "capability_mismatch": ("runtime.binding.capability_mismatch", "binding_error"),
        "provider_not_found": ("runtime.binding.provider_not_found", "binding_error"),
        "provider_disabled": ("runtime.binding.provider_disabled", "binding_error"),
        
        # Provider errors
        "server_unreachable": ("runtime.provider.unreachable", "provider_error"),
        "connection_error": ("runtime.provider.unreachable", "provider_error"),
        "timeout": ("runtime.provider.unreachable", "provider_error"),
        "provider_error": ("runtime.provider.unreachable", "provider_error"),
        
        # Replay errors
        "replay_malformed": ("runtime.replay.malformed_metadata", "execution_error"),
        "replay_metadata_missing": ("runtime.replay.malformed_metadata", "execution_error"),
        
        # Execution errors
        "execution_failed": ("runtime.execution.invocation_failed", "execution_error"),
        "invocation_failed": ("runtime.execution.invocation_failed", "execution_error"),
        "tool_execution_error": ("runtime.execution.invocation_failed", "execution_error"),
    }
    
    @classmethod
    def map_error_code(cls, raw_code: str) -> tuple[str, str]:
        """Map raw MCP error code to (canonical_code, error_type)."""
        normalized = str(raw_code or "").strip().lower()
        return cls.MAPPINGS.get(normalized, ("runtime.execution.invocation_failed", "execution_error"))


@dataclass(frozen=True, slots=True)
class UnifiedMCPError:
    """
    Unified MCP error structure ensuring deterministic JSON representation across all runtimes.
    
    Fields:
    - error_code: Canonical error code (e.g., "runtime.provider.unreachable")
    - error_type: Error classification (schema_error, binding_error, provider_error, execution_error)
    - message: Human-readable error message
    - severity: Error severity level (info, warning, error, critical)
    - provider_id: MCP provider identifier (required)
    - model_id: Model or tool identifier (required)
    - stage_id: Runtime stage where error occurred (required)
    - tool_id: Tool that was being invoked (required)
    - trace_hash: Deterministic hash of error data (for replay verification)
    - metadata: Additional context (sorted keys guaranteed)
    """
    
    error_code: str
    error_type: ErrorType
    message: str
    severity: ErrorSeverity
    provider_id: str
    model_id: str
    stage_id: RuntimeStage
    tool_id: str
    trace_hash: str
    metadata: dict[str, Any]
    # WS-7 W7-M2 (commission §10): raw diagnostic identity preservation.
    # The originating MCP raw error code is carried additively alongside the
    # canonical classification; ``None`` records explicit absence. The field
    # is deliberately excluded from ``trace_data`` so the deterministic
    # trace-hash contract is unchanged.
    raw_error_code: Optional[str] = None
    
    def to_canonical_dict(self) -> dict[str, Any]:
        """Convert to canonical deterministic dictionary with sorted keys."""
        def _sort_keys(obj: Any) -> Any:
            if isinstance(obj, dict):
                return {k: _sort_keys(obj[k]) for k in sorted(obj.keys(), key=str)}
            if isinstance(obj, (list, tuple)):
                return [_sort_keys(item) for item in obj]
            return obj
        
        base_dict = {
            "error_code": self.error_code,
            "error_type": self.error_type,
            "message": self.message,
            "severity": self.severity,
            "provider_id": self.provider_id,
            "model_id": self.model_id,
            "stage_id": self.stage_id,
            "tool_id": self.tool_id,
            "trace_hash": self.trace_hash,
            "metadata": _sort_keys(self.metadata),
            "raw_error_code": self.raw_error_code,
        }
        return _sort_keys(base_dict)
    
    def to_json(self) -> str:
        """Convert to canonical deterministic JSON."""
        return _canonical_json(self.to_canonical_dict())
    
    def __str__(self) -> str:
        """String representation for logging."""
        return f"MCPError({self.error_code}, {self.message}, stage={self.stage_id}, tool={self.tool_id})"


class UnifiedMCPErrorBuilder:
    """Factory for creating UnifiedMCPError instances with consistent structure."""
    
    @staticmethod
    def build(
        *,
        raw_error_code: str,
        message: str,
        provider_id: str,
        model_id: str,
        stage_id: RuntimeStage,
        tool_id: str,
        severity: ErrorSeverity = "error",
        metadata: Optional[dict[str, Any]] = None,
    ) -> UnifiedMCPError:
        """
        Build a UnifiedMCPError from raw error components.
        
        Args:
            raw_error_code: MCP error code (will be normalized)
            message: Human-readable error message
            provider_id: MCP provider identifier
            model_id: Model or tool identifier
            stage_id: Runtime stage where error occurred
            tool_id: Tool being invoked
            severity: Error severity (default: "error")
            metadata: Additional context (will be sorted)
        
        Returns:
            UnifiedMCPError with all fields normalized and deterministic
        """
        # Normalize error code
        canonical_code, error_type = MCPErrorCodeMapping.map_error_code(raw_error_code)

        # WS-7 W7-M2 (commission §10): preserve the originating raw error
        # identity additively. A missing/empty raw code records explicit
        # absence (None). The raw code is deliberately NOT added to
        # ``trace_data``: the deterministic trace-hash contract and all
        # existing digest values remain unchanged.
        raw_identity: Optional[str] = None
        if raw_error_code is not None:
            raw_identity = str(raw_error_code).strip().lower() or None
        
        # Ensure metadata has sorted keys
        normalized_metadata = {}
        if metadata:
            for k in sorted(metadata.keys(), key=str):
                normalized_metadata[k] = metadata[k]
        
        # Build trace data for hash
        trace_data = {
            "error_code": canonical_code,
            "error_type": error_type,
            "message": message,
            "provider_id": provider_id,
            "model_id": model_id,
            "stage_id": stage_id,
            "tool_id": tool_id,
            "metadata": normalized_metadata,
        }
        
        trace_hash = _compute_trace_hash(trace_data)
        
        return UnifiedMCPError(
            error_code=canonical_code,
            error_type=error_type,
            message=message,
            severity=severity,
            provider_id=provider_id,
            model_id=model_id,
            stage_id=stage_id,
            tool_id=tool_id,
            trace_hash=trace_hash,
            metadata=normalized_metadata,
            raw_error_code=raw_identity,
        )
    
    @staticmethod
    def from_exception(
        *,
        exception: Exception,
        provider_id: str,
        model_id: str,
        stage_id: RuntimeStage,
        tool_id: str,
    ) -> UnifiedMCPError:
        """Build UnifiedMCPError from a Python exception."""
        # WS-7 W7-M2: no fabricated raw identity — an exception without an
        # ``error_code`` attribute records explicit raw absence. The canonical
        # mapping outcome is unchanged (the raw default maps to the same
        # canonical tuple as the mapping default).
        raw_code = getattr(exception, "error_code", None)
        message = str(exception)
        
        return UnifiedMCPErrorBuilder.build(
            raw_error_code=raw_code,
            message=message,
            provider_id=provider_id,
            model_id=model_id,
            stage_id=stage_id,
            tool_id=tool_id,
            severity="error",
            metadata={"exception_type": type(exception).__name__},
        )


def normalize_mcp_error(
    error: Any,
    *,
    provider_id: str,
    model_id: str,
    stage_id: RuntimeStage,
    tool_id: str,
) -> UnifiedMCPError:
    """
    Normalize any MCP error (dict, exception, string) to UnifiedMCPError.
    
    This is the main entry point for error normalization across all runtimes.
    """
    if isinstance(error, UnifiedMCPError):
        return error
    
    if isinstance(error, Exception):
        return UnifiedMCPErrorBuilder.from_exception(
            exception=error,
            provider_id=provider_id,
            model_id=model_id,
            stage_id=stage_id,
            tool_id=tool_id,
        )
    
    if isinstance(error, dict):
        return UnifiedMCPErrorBuilder.build(
            raw_error_code=error.get("error_code"),
            message=error.get("message", "Unknown error"),
            provider_id=provider_id,
            model_id=model_id,
            stage_id=stage_id,
            tool_id=tool_id,
            severity=error.get("severity", "error"),
            metadata=error.get("metadata", {}),
        )
    
    # Fall back to string representation
    return UnifiedMCPErrorBuilder.build(
        raw_error_code="execution_failed",
        message=str(error),
        provider_id=provider_id,
        model_id=model_id,
        stage_id=stage_id,
        tool_id=tool_id,
    )


__all__ = [
    "UnifiedMCPError",
    "UnifiedMCPErrorBuilder",
    "MCPErrorCodeMapping",
    "normalize_mcp_error",
    "ErrorSeverity",
    "ErrorType",
    "RuntimeStage",
]
