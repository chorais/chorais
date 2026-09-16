"""
Web API Error Formatter (HITL-3 Batch E)

Normalizes all Web API errors to canonical MCP error format with proper HTTP status codes.
Ensures consistent error handling across all REST endpoints.

Key guarantees:
- All API errors converted to canonical MCP structure
- Proper HTTP status codes (400, 500, 502, 503)
- Deterministic JSON response body with sorted keys
- Consistent error codes across all surfaces
"""

from __future__ import annotations

from typing import Any

from fastapi import HTTPException

from chorais.runtime.mcp.unified_error_mapping import (
    normalize_mcp_error,
    UnifiedMCPError,
)


def normalize_api_error(
    error: Exception | dict[str, Any] | str,
    *,
    stage_id: str = "web.api",
    tool_id: str = "sutarti_api",
    context: dict[str, Any] | None = None,
) -> UnifiedMCPError:
    """
    Normalize any Web API error to UnifiedMCPError.
    
    Args:
        error: Exception, dict, or string to normalize
        stage_id: Runtime stage (default: "web.api")
        tool_id: Tool identifier (default: "sutarti_api")
        context: Additional context to preserve
    
    Returns:
        UnifiedMCPError with all fields normalized and deterministic
    """
    return normalize_mcp_error(
        error,
        provider_id="web.api",
        model_id="sutarti",
        stage_id=stage_id,  # type: ignore
        tool_id=tool_id,
    )


def error_to_http_status_code(error: UnifiedMCPError) -> int:
    """
    Map canonical error code to appropriate HTTP status code.
    
    Args:
        error: UnifiedMCPError to map
    
    Returns:
        HTTP status code (400, 502, 503, 500, etc.)
    
    Examples:
        >>> err = normalize_api_error(ValueError("invalid input"))
        >>> print(error_to_http_status_code(err))  # 400
    """
    error_code = error.error_code.lower()
    
    # Schema/validation errors → 400 Bad Request
    if any(x in error_code for x in ["schema", "invalid_arguments", "invalid_envelope"]):
        return 400
    
    # Provider/connectivity errors → 502/503
    if any(x in error_code for x in ["provider", "unreachable", "connection"]):
        # 502 Bad Gateway if provider error, 503 Service Unavailable if timeout
        if "timeout" in error_code:
            return 503
        return 502
    
    # Binding errors → 400/404
    if "binding" in error_code:
        if "not_found" in error_code:
            return 404
        return 400
    
    # All other errors → 500 Internal Server Error
    return 500


def format_api_error_response(
    error: UnifiedMCPError,
    *,
    status_code: int | None = None,
) -> tuple[dict[str, Any], int]:
    """
    Format canonical MCP error as HTTP response (dict + status code).
    
    Args:
        error: UnifiedMCPError to format
        status_code: HTTP status code (auto-determined if None)
    
    Returns:
        Tuple of (response dict, HTTP status code)
    
    Examples:
        >>> err = normalize_api_error(ValueError("test"))
        >>> response, status = format_api_error_response(err)
        >>> print(status)  # 400 or 500 depending on error type
    """
    if status_code is None:
        status_code = error_to_http_status_code(error)
    
    error_dict = error.to_canonical_dict()
    
    # Wrap in standard API response format
    response = {
        "status": "error",
        "error": error_dict,
    }
    
    return response, status_code


def raise_api_error(
    error: Exception | dict[str, Any] | str,
    *,
    stage_id: str = "web.api",
    context: dict[str, Any] | None = None,
    status_code: int | None = None,
) -> None:
    """
    Normalize error and raise HTTPException with canonical JSON response.
    
    Args:
        error: Exception, dict, or string to normalize
        stage_id: Runtime stage
        context: Additional context
        status_code: HTTP status code (auto-determined if None)
    
    Raises:
        HTTPException with canonical JSON error response
    
    Examples:
        >>> try:
        ...     raise_api_error(
        ...         ValueError("invalid payload"),
        ...         stage_id="web.api.execute"
        ...     )
        ... except HTTPException as e:
        ...     print(e.status_code)  # 400
    """
    normalized = normalize_api_error(error, stage_id=stage_id, context=context or {})
    response, http_status = format_api_error_response(normalized, status_code=status_code)
    
    # Raise HTTPException with canonical JSON in detail
    raise HTTPException(
        status_code=http_status,
        detail=response,
    )


__all__ = [
    "normalize_api_error",
    "error_to_http_status_code",
    "format_api_error_response",
    "raise_api_error",
]
