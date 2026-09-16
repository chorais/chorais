"""
WebSocket Error Formatter (HITL-3 Batch E)

Normalizes all WebSocket errors to canonical MCP error frame format.
Ensures consistent error messaging across all WebSocket connections.

Key guarantees:
- All WebSocket errors converted to canonical MCP structure
- Deterministic JSON error frames
- Proper error frame format for client consumption
- Consistent error codes across all surfaces
"""

from __future__ import annotations

import json
from typing import Any

from chorais.runtime.mcp.unified_error_mapping import (
    normalize_mcp_error,
    UnifiedMCPError,
)


def normalize_ws_error(
    error: Exception | dict[str, Any] | str,
    *,
    stage_id: str = "web.ws",
    tool_id: str = "sutarti_ws",
    context: dict[str, Any] | None = None,
) -> UnifiedMCPError:
    """
    Normalize any WebSocket error to UnifiedMCPError.
    
    Args:
        error: Exception, dict, or string to normalize
        stage_id: Runtime stage (default: "web.ws")
        tool_id: Tool identifier (default: "sutarti_ws")
        context: Additional context to preserve
    
    Returns:
        UnifiedMCPError with all fields normalized and deterministic
    """
    return normalize_mcp_error(
        error,
        provider_id="web.ws",
        model_id="sutarti",
        stage_id=stage_id,  # type: ignore
        tool_id=tool_id,
    )


def format_ws_error_frame(error: UnifiedMCPError) -> dict[str, Any]:
    """
    Format canonical MCP error as WebSocket error frame.
    
    Args:
        error: UnifiedMCPError to format
    
    Returns:
        Dictionary suitable for sending as JSON frame to WebSocket client
    
    Examples:
        >>> err = normalize_ws_error(ValueError("test"))
        >>> frame = format_ws_error_frame(err)
        >>> print(frame["type"])  # "error"
        >>> print(frame["error"]["error_code"])  # canonical code
    """
    error_dict = error.to_canonical_dict()
    
    return {
        "type": "error",
        "error": error_dict,
    }


def format_ws_error_json(error: UnifiedMCPError) -> str:
    """
    Format canonical MCP error as deterministic JSON for WebSocket transmission.
    
    Args:
        error: UnifiedMCPError to format
    
    Returns:
        Deterministic JSON string with sorted keys
    
    Examples:
        >>> err = normalize_ws_error(ValueError("test"))
        >>> json_str = format_ws_error_json(err)
        >>> print(json_str)  # Valid JSON
    """
    frame = format_ws_error_frame(error)
    return json.dumps(frame, sort_keys=True, separators=(",", ":"))


def create_ws_error_message(
    error: Exception | dict[str, Any] | str,
    *,
    stage_id: str = "web.ws",
    context: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """
    Convert any WebSocket error to canonical error frame (one-shot).
    
    Args:
        error: Exception, dict, or string to normalize and format
        stage_id: Runtime stage
        context: Additional context to preserve
    
    Returns:
        Error frame dictionary ready to send to client
    
    Examples:
        >>> frame = create_ws_error_message(
        ...     ValueError("connection failed"),
        ...     stage_id="web.ws.presence"
        ... )
        >>> await websocket.send_json(frame)
    """
    normalized = normalize_ws_error(error, stage_id=stage_id, context=context or {})
    return format_ws_error_frame(normalized)


__all__ = [
    "normalize_ws_error",
    "format_ws_error_frame",
    "format_ws_error_json",
    "create_ws_error_message",
]
