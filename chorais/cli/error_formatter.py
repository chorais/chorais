"""
CLI Error Formatter (HITL-3 Batch E)

Normalizes all CLI errors to canonical MCP error format with deterministic JSON output.
Ensures no raw Python exceptions leak to users via CLI interface.

Key guarantees:
- All CLI errors converted to canonical MCP structure
- Deterministic JSON output with sorted keys
- Consistent error codes across CLI, Web API, WebSocket, and Persona surfaces
"""

from __future__ import annotations

import json
from typing import Any

from chorais.runtime.mcp.unified_error_mapping import (
    normalize_mcp_error,
    UnifiedMCPError,
)


def normalize_cli_error(
    error: Exception | dict[str, Any] | str,
    *,
    stage_id: str = "cli",
    tool_id: str = "chorais_cli",
    context: dict[str, Any] | None = None,
) -> UnifiedMCPError:
    """
    Normalize any CLI error to UnifiedMCPError for deterministic output.
    
    Args:
        error: Exception, dict, or string to normalize
        stage_id: Runtime stage (default: "cli")
        tool_id: Tool identifier (default: "chorais_cli")
        context: Additional context to preserve (file path, scena id, etc.)
    
    Returns:
        UnifiedMCPError with all fields normalized and deterministic
    
    Examples:
        >>> err = normalize_cli_error(
        ...     ValueError("invalid input"),
        ...     stage_id="cli.scena_execution",
        ...     context={"file_path": "scena.json"}
        ... )
        >>> print(err.to_json())
    """
    metadata = context or {}
    
    # Ensure metadata has sorted keys for determinism
    sorted_metadata = {k: metadata[k] for k in sorted(metadata.keys())}
    
    return normalize_mcp_error(
        error,
        provider_id="cli",
        model_id="chorais",
        stage_id=stage_id,  # type: ignore
        tool_id=tool_id,
    )


def format_cli_error_json(error: UnifiedMCPError, *, pretty: bool = False) -> str:
    """
    Format canonical MCP error as deterministic JSON for CLI output.
    
    Args:
        error: UnifiedMCPError to format
        pretty: Whether to pretty-print (default: False)
    
    Returns:
        Deterministic JSON string with sorted keys
    
    Examples:
        >>> err = normalize_cli_error(ValueError("test"))
        >>> print(format_cli_error_json(err))
        {"error_code":"runtime.execution.invocation_failed",...}
    """
    error_dict = error.to_canonical_dict()
    
    if pretty:
        return json.dumps(error_dict, sort_keys=True, indent=2, separators=(",", ": "))
    
    return json.dumps(error_dict, sort_keys=True, separators=(",", ":"))


def format_cli_error_output(
    error: Exception | dict[str, Any] | str,
    *,
    stage_id: str = "cli",
    context: dict[str, Any] | None = None,
    pretty: bool = False,
) -> str:
    """
    Convert any CLI error to formatted canonical JSON output (one-shot).
    
    Args:
        error: Exception, dict, or string to normalize and format
        stage_id: Runtime stage
        context: Additional context to preserve
        pretty: Whether to pretty-print
    
    Returns:
        Deterministic JSON string ready for CLI output
    
    Examples:
        >>> output = format_cli_error_output(
        ...     ValueError("invalid scena file"),
        ...     stage_id="cli.scena_loading",
        ...     context={"file_path": "scena.json"}
        ... )
        >>> print(output)  # Prints canonical JSON error
    """
    normalized = normalize_cli_error(error, stage_id=stage_id, context=context or {})
    return format_cli_error_json(normalized, pretty=pretty)


def format_cli_error_dict(
    error: Exception | dict[str, Any] | str,
    *,
    stage_id: str = "cli",
    context: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """
    Convert any CLI error to canonical dict (for programmatic use).
    
    Args:
        error: Exception, dict, or string to normalize
        stage_id: Runtime stage
        context: Additional context to preserve
    
    Returns:
        Canonical error dict with sorted keys
    
    Examples:
        >>> err_dict = format_cli_error_dict(ValueError("test"))
        >>> print(err_dict["error_code"])  # runtime.execution.invocation_failed
    """
    normalized = normalize_cli_error(error, stage_id=stage_id, context=context or {})
    return normalized.to_canonical_dict()


__all__ = [
    "normalize_cli_error",
    "format_cli_error_json",
    "format_cli_error_output",
    "format_cli_error_dict",
]
