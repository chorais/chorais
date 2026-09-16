"""
Persona Error Mapper (HITL-3 Batch E)

Maps persona-specific error codes to canonical MCP error codes.
Ensures persona execution errors are visible as canonical MCP errors across all surfaces.

Key guarantees:
- All PersonaExecutionError codes mapped to MCP canonical codes
- Persona-specific context preserved in metadata
- Deterministic JSON output
- Consistent error codes across surfaces
"""

from __future__ import annotations

from typing import Any

from chorais.runtime.mcp.unified_error_mapping import (
    UnifiedMCPError,
    UnifiedMCPErrorBuilder,
)


# Mapping from Persona error codes to canonical MCP codes
PERSONA_TO_MCP_CODE_MAPPING = {
    # Delegation errors
    "E-SUT-DELEGATION-PERSONA": "runtime.execution.invocation_failed",
    
    # Memory operation errors
    "E-SUT-PER-EXEC-MEMORY": "runtime.execution.invocation_failed",
    
    # Cluster routing errors
    "E-SUT-PER-EXEC-CLUSTER": "runtime.provider.unreachable",
    
    # IR validation errors
    "E-SUT-PER-EXEC-IR": "runtime.schema.invalid_envelope",
    
    # Scena execution errors
    "E-SUT-PER-EXEC-SCENA": "runtime.execution.invocation_failed",
    
    # General persona errors
    "E-SUT-PERSONA-EXEC": "runtime.execution.invocation_failed",
}


def map_persona_error_code(persona_code: str) -> str:
    """
    Map persona error code to canonical MCP error code.
    
    Args:
        persona_code: Persona-specific error code
    
    Returns:
        Canonical MCP error code
    
    Examples:
        >>> print(map_persona_error_code("E-SUT-DELEGATION-PERSONA"))
        runtime.execution.invocation_failed
    """
    return PERSONA_TO_MCP_CODE_MAPPING.get(
        persona_code,
        "runtime.execution.invocation_failed"  # Default fallback
    )


def persona_error_to_unified(
    *,
    persona_code: str,
    message: str,
    persona_id: str | None = None,
    scena_id: str | None = None,
    workspace: str | None = None,
    details: dict[str, Any] | None = None,
) -> UnifiedMCPError:
    """
    Convert persona error to UnifiedMCPError with canonical code.
    
    Args:
        persona_code: Persona-specific error code
        message: Human-readable error message
        persona_id: Persona ID for context
        scena_id: Scena ID for context
        workspace: Workspace for context
        details: Additional error details
    
    Returns:
        UnifiedMCPError with mapped canonical code
    
    Examples:
        >>> err = persona_error_to_unified(
        ...     persona_code="E-SUT-DELEGATION-PERSONA",
        ...     message="strict delegation requires chorais execution engine",
        ...     persona_id="persona-123"
        ... )
        >>> print(err.error_code)  # runtime.execution.invocation_failed
        >>> print(err.metadata["persona_id"])  # persona-123
    """
    canonical_code = map_persona_error_code(persona_code)
    
    # Build metadata preserving persona context
    metadata = details or {}
    metadata["persona_error_code"] = persona_code
    if persona_id:
        metadata["persona_id"] = persona_id
    if scena_id:
        metadata["scena_id"] = scena_id
    if workspace:
        metadata["workspace"] = workspace
    
    return UnifiedMCPErrorBuilder.build(
        raw_error_code=canonical_code,
        message=message,
        provider_id="persona",
        model_id="sutarti",
        stage_id="execution",  # type: ignore
        tool_id="persona_executor",
        severity="error",
        metadata=metadata,
    )


def normalize_persona_exception(
    exception: Exception,
) -> UnifiedMCPError | None:
    """
    Normalize a Persona error exception to UnifiedMCPError if applicable.
    
    Args:
        exception: Exception to normalize
    
    Returns:
        UnifiedMCPError if exception is a PersonaExecutionError, None otherwise
    
    Examples:
        >>> try:
        ...     raise PersonaExecutionError("E-SUT-DELEGATION-PERSONA", "failed")
        ... except Exception as e:
        ...     err = normalize_persona_exception(e)
        ...     if err:
        ...         print(err.error_code)  # canonical code
    """
    # Check if exception has persona error structure
    exc_type_name = type(exception).__name__
    if exc_type_name not in {"PersonaExecutionError", "PersonaError"}:
        return None
    
    # Extract persona error fields
    envelope = getattr(exception, "envelope", None)
    if not envelope:
        return None
    
    persona_code = getattr(envelope, "code", None)
    if not persona_code:
        return None
    
    message = getattr(envelope, "message", str(exception))
    details = getattr(envelope, "details", {})
    
    # Extract context from details
    persona_id = details.get("persona_id")
    scena_id = details.get("scena_id")
    workspace = details.get("workspace")
    
    return persona_error_to_unified(
        persona_code=persona_code,
        message=message,
        persona_id=persona_id,
        scena_id=scena_id,
        workspace=workspace,
        details=details,
    )


__all__ = [
    "map_persona_error_code",
    "persona_error_to_unified",
    "normalize_persona_exception",
    "PERSONA_TO_MCP_CODE_MAPPING",
]
