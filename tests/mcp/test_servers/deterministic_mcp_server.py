"""
Deterministic MCP Test Server (HITL-3 Batch D+1)

A minimal MCP-compatible server with deterministic behavior for testing
MCP error mapping and replay validation.

Exposed Functionality:
- /invoke - MCP tool invocation endpoint
- /health - Health check endpoint
- /metadata - Server metadata endpoint

Deterministic Behavior:
- number input → number * number
- string input → "Hello, <string>!"
- dict input → sorted keys (deterministic)
- null input → "null"
- invalid input → normalized error with deterministic trace_hash
"""

import json
import logging
from typing import Any, Dict, Optional
from dataclasses import dataclass, asdict
from enum import Enum

logger = logging.getLogger(__name__)


class ErrorCode(str, Enum):
    """Deterministic error codes for test server."""
    INVALID_INPUT = "invalid_input"
    MISSING_TOOL = "tool_not_found"
    SERVER_ERROR = "execution_failed"


@dataclass(frozen=True)
class DeterministicMCPResponse:
    """Response from deterministic MCP server with normalized error structure."""
    status: str  # "success" or "error"
    result: Optional[Any] = None
    error: Optional[Dict[str, Any]] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to deterministic dict with sorted keys."""
        def _sort_keys(obj: Any) -> Any:
            if isinstance(obj, dict):
                return {k: _sort_keys(obj[k]) for k in sorted(obj.keys(), key=str)}
            if isinstance(obj, (list, tuple)):
                return [_sort_keys(item) for item in obj]
            return obj
        
        result_dict = {
            "status": self.status,
        }
        if self.result is not None:
            result_dict["result"] = _sort_keys(self.result)
        if self.error is not None:
            result_dict["error"] = _sort_keys(self.error)
        
        return _sort_keys(result_dict)
    
    def to_json(self) -> str:
        """Convert to deterministic JSON."""
        return json.dumps(self.to_dict(), sort_keys=True, separators=(",", ":"), ensure_ascii=True)


class DeterministicMCPServer:
    """Minimal MCP-compatible server with deterministic behavior."""
    
    def __init__(self, provider_id: str = "test-provider", model_id: str = "test-model"):
        self.provider_id = provider_id
        self.model_id = model_id
        self.call_count = 0
    
    def health(self) -> Dict[str, Any]:
        """Health check endpoint."""
        return {
            "status": "healthy",
            "provider_id": self.provider_id,
            "model_id": self.model_id,
        }
    
    def metadata(self) -> Dict[str, Any]:
        """Server metadata endpoint."""
        return {
            "provider_id": self.provider_id,
            "model_id": self.model_id,
            "version": "1.0.0",
            "capabilities": {
                "number_square": "Square a number",
                "string_greeting": "Return greeting with string",
                "dict_keys": "Return sorted keys of dict",
                "null_handler": "Handle null input",
            },
        }
    
    def invoke(self, tool_name: str, input_data: Any) -> DeterministicMCPResponse:
        """
        Invoke a tool with deterministic behavior.
        
        Args:
            tool_name: Name of the tool to invoke
            input_data: Input data for the tool
        
        Returns:
            DeterministicMCPResponse with normalized error structure
        """
        self.call_count += 1
        
        # Validate tool exists
        if tool_name not in ["number_square", "string_greeting", "dict_keys", "null_handler"]:
            return DeterministicMCPResponse(
                status="error",
                error=self._build_error(
                    code=ErrorCode.MISSING_TOOL,
                    message=f"Tool '{tool_name}' not found",
                    details={"tool_name": tool_name},
                ),
            )
        
        # Route to tool handler
        try:
            if tool_name == "number_square":
                return self._handle_number_square(input_data)
            elif tool_name == "string_greeting":
                return self._handle_string_greeting(input_data)
            elif tool_name == "dict_keys":
                return self._handle_dict_keys(input_data)
            elif tool_name == "null_handler":
                return self._handle_null(input_data)
        except Exception as exc:
            logger.error(f"[DeterministicMCPServer] Tool invocation error: {exc}")
            return DeterministicMCPResponse(
                status="error",
                error=self._build_error(
                    code=ErrorCode.SERVER_ERROR,
                    message=f"Tool execution failed: {str(exc)}",
                    details={"tool_name": tool_name, "exception_type": type(exc).__name__},
                ),
            )
    
    def _handle_number_square(self, input_data: Any) -> DeterministicMCPResponse:
        """Handle number_square tool: number -> number^2."""
        if input_data is None:
            return DeterministicMCPResponse(
                status="error",
                error=self._build_error(
                    code=ErrorCode.INVALID_INPUT,
                    message="Expected a number, got null",
                    details={"tool": "number_square", "expected": "number", "received": "null"},
                ),
            )
        
        if not isinstance(input_data, (int, float)):
            return DeterministicMCPResponse(
                status="error",
                error=self._build_error(
                    code=ErrorCode.INVALID_INPUT,
                    message=f"Expected a number, got {type(input_data).__name__}",
                    details={"tool": "number_square", "expected": "number", "received_type": type(input_data).__name__},
                ),
            )
        
        result = input_data * input_data
        return DeterministicMCPResponse(
            status="success",
            result={
                "input": input_data,
                "output": result,
                "operation": "square",
            },
        )
    
    def _handle_string_greeting(self, input_data: Any) -> DeterministicMCPResponse:
        """Handle string_greeting tool: string -> 'Hello, <string>!'."""
        if input_data is None:
            return DeterministicMCPResponse(
                status="error",
                error=self._build_error(
                    code=ErrorCode.INVALID_INPUT,
                    message="Expected a string, got null",
                    details={"tool": "string_greeting", "expected": "string", "received": "null"},
                ),
            )
        
        if not isinstance(input_data, str):
            return DeterministicMCPResponse(
                status="error",
                error=self._build_error(
                    code=ErrorCode.INVALID_INPUT,
                    message=f"Expected a string, got {type(input_data).__name__}",
                    details={"tool": "string_greeting", "expected": "string", "received_type": type(input_data).__name__},
                ),
            )
        
        greeting = f"Hello, {input_data}!"
        return DeterministicMCPResponse(
            status="success",
            result={
                "input": input_data,
                "output": greeting,
                "operation": "greeting",
            },
        )
    
    def _handle_dict_keys(self, input_data: Any) -> DeterministicMCPResponse:
        """Handle dict_keys tool: dict -> sorted keys."""
        if input_data is None:
            return DeterministicMCPResponse(
                status="error",
                error=self._build_error(
                    code=ErrorCode.INVALID_INPUT,
                    message="Expected a dict, got null",
                    details={"tool": "dict_keys", "expected": "dict", "received": "null"},
                ),
            )
        
        if not isinstance(input_data, dict):
            return DeterministicMCPResponse(
                status="error",
                error=self._build_error(
                    code=ErrorCode.INVALID_INPUT,
                    message=f"Expected a dict, got {type(input_data).__name__}",
                    details={"tool": "dict_keys", "expected": "dict", "received_type": type(input_data).__name__},
                ),
            )
        
        sorted_keys = sorted(input_data.keys(), key=str)
        return DeterministicMCPResponse(
            status="success",
            result={
                "input": input_data,
                "keys": sorted_keys,
                "key_count": len(sorted_keys),
                "operation": "extract_sorted_keys",
            },
        )
    
    def _handle_null(self, input_data: Any) -> DeterministicMCPResponse:
        """Handle null_handler tool: any -> 'null'."""
        return DeterministicMCPResponse(
            status="success",
            result={
                "input": input_data,
                "output": "null",
                "operation": "null_handler",
            },
        )
    
    def _build_error(self, code: ErrorCode, message: str, details: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Build a normalized error response with deterministic structure.
        
        Args:
            code: Error code
            message: Human-readable message
            details: Additional error details
        
        Returns:
            Normalized error dict with all required fields
        """
        error_dict = {
            "code": str(code.value),
            "message": message,
            "provider_id": self.provider_id,
            "model_id": self.model_id,
            "stage_id": "tool_invocation",
            "tool_id": "deterministic_mcp_server",
            "severity": "error",
        }
        
        if details:
            # Sort details keys
            sorted_details = {k: details[k] for k in sorted(details.keys(), key=str)}
            error_dict["details"] = sorted_details
        
        return error_dict


__all__ = [
    "DeterministicMCPServer",
    "DeterministicMCPResponse",
    "ErrorCode",
]
