"""
Structured output formats for user_runtime.

Supports JSON, YAML, quiet, verbose, and debug output modes.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Literal, Optional
from enum import Enum


class OutputFormat(str, Enum):
    """Output format types."""
    
    JSON = "json"
    YAML = "yaml"
    QUIET = "quiet"
    VERBOSE = "verbose"
    DEBUG = "debug"
    TABLE = "table"


@dataclass(frozen=True, slots=True)
class StructuredOutput:
    """Structured output with format."""
    
    data: dict[str, Any]
    """Output data (JSON serializable)."""
    
    format: OutputFormat = OutputFormat.JSON
    """Output format."""
    
    def to_json_string(self) -> str:
        """Convert to JSON string."""
        return json.dumps(self.data, indent=2, sort_keys=True)
    
    def to_yaml_string(self) -> str:
        """Convert to YAML string (basic)."""
        try:
            import yaml
            return yaml.dump(self.data, default_flow_style=False)
        except ImportError:
            # Fallback to JSON if YAML not available
            return self.to_json_string()
    
    def to_quiet_string(self) -> str:
        """Convert to quiet format (minimal output)."""
        if "status" in self.data:
            status = self.data["status"]
            return f"{status.upper()}"
        return "OK"
    
    def to_verbose_string(self) -> str:
        """Convert to verbose format (expanded)."""
        lines = []
        
        def format_value(key: str, value: Any, indent: int = 0) -> None:
            prefix = "  " * indent
            if isinstance(value, dict):
                lines.append(f"{prefix}{key}:")
                for k, v in value.items():
                    format_value(k, v, indent + 1)
            elif isinstance(value, list):
                lines.append(f"{prefix}{key}:")
                for item in value:
                    if isinstance(item, dict):
                        format_value("", item, indent + 1)
                    else:
                        lines.append(f"{prefix}  - {item}")
            else:
                lines.append(f"{prefix}{key}: {value}")
        
        for key, value in self.data.items():
            format_value(key, value)
        
        return "\n".join(lines)
    
    def to_debug_string(self) -> str:
        """Convert to debug format (full details)."""
        return self.to_json_string()
    
    def render(self) -> str:
        """Render output according to format type."""
        if self.format == OutputFormat.JSON:
            return self.to_json_string()
        elif self.format == OutputFormat.YAML:
            return self.to_yaml_string()
        elif self.format == OutputFormat.QUIET:
            return self.to_quiet_string()
        elif self.format == OutputFormat.VERBOSE:
            return self.to_verbose_string()
        elif self.format == OutputFormat.DEBUG:
            return self.to_debug_string()
        else:
            return self.to_json_string()


class StructuredOutputGenerator:
    """Generate structured output."""
    
    def __init__(self, format: OutputFormat = OutputFormat.JSON):
        """Initialize generator."""
        self.format = format
    
    def create_output(self, data: dict[str, Any]) -> StructuredOutput:
        """Create structured output."""
        return StructuredOutput(format=self.format, data=data)
    
    def create_execution_output(
        self,
        status: str,
        chord_path: str,
        execution_target: str,
        duration_ms: float,
        result: Optional[dict[str, Any]] = None,
        error_message: Optional[str] = None,
    ) -> StructuredOutput:
        """Create execution output."""
        data = {
            "status": status,
            "chord_path": chord_path,
            "execution_target": execution_target,
            "duration_ms": duration_ms,
        }
        
        if result:
            data["result"] = result
        
        if error_message:
            data["error"] = error_message
        
        return self.create_output(data)
    
    def create_validation_output(
        self,
        is_valid: bool,
        chord_path: str,
        error_count: int,
        warning_count: int,
        issues: Optional[list[dict[str, Any]]] = None,
    ) -> StructuredOutput:
        """Create validation output."""
        data = {
            "valid": is_valid,
            "chord_path": chord_path,
            "error_count": error_count,
            "warning_count": warning_count,
        }
        
        if issues:
            data["issues"] = issues
        
        return self.create_output(data)
