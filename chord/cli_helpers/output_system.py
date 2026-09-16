"""Unified output formatting system for all Chorais CLIs.

Supports environment variable CHORAIS_OUTPUT_FORMAT and CLI flags:
- text (default): Human-readable text with optional colors
- json: Machine-readable JSON (deterministic)
- yaml: Machine-readable YAML (deterministic)

The CLI flag --output takes precedence over the environment variable.
"""

from __future__ import annotations

import json
import os
import sys
from enum import Enum
from typing import Any, TextIO

try:
    import yaml
    HAS_YAML = True
except ImportError:
    HAS_YAML = False


class OutputFormat(Enum):
    """Supported output formats for CLI output."""

    TEXT = "text"
    JSON = "json"
    YAML = "yaml"

    @classmethod
    def from_string(cls, value: str) -> OutputFormat:
        """Parse a string into an OutputFormat."""
        value_lower = value.lower().strip()
        for fmt in cls:
            if fmt.value == value_lower:
                return fmt
        raise ValueError(f"Unsupported output format: {value}. Supported: text, json, yaml")

    @classmethod
    def get_default(cls) -> OutputFormat:
        """Get the default output format based on environment or defaults to TEXT."""
        env_value = os.environ.get("CHORAIS_OUTPUT_FORMAT", "").strip()
        if env_value:
            try:
                return cls.from_string(env_value)
            except ValueError:
                # Fall back to TEXT if env var is invalid
                return cls.TEXT
        return cls.TEXT


class UnifiedOutputFormatter:
    """Unified output formatter for all Chorais CLIs.
    
    Supports text, JSON, and YAML output modes.
    Handles colorization for text mode based on --no-color flag.
    """

    def __init__(
        self,
        *,
        output_format: OutputFormat | str | None = None,
        no_color: bool = False,
        stream: TextIO | None = None,
    ) -> None:
        """Initialize the formatter.
        
        Args:
            output_format: OutputFormat enum or string ("text", "json", "yaml").
                          If None, uses CHORAIS_OUTPUT_FORMAT env var or defaults to TEXT.
            no_color: Disable ANSI color output for text mode.
            stream: Output stream (default: sys.stdout).
        """
        if isinstance(output_format, str):
            self.format = OutputFormat.from_string(output_format)
        elif isinstance(output_format, OutputFormat):
            self.format = output_format
        elif output_format is None:
            self.format = OutputFormat.get_default()
        else:
            raise TypeError(f"output_format must be OutputFormat, str, or None, got {type(output_format)}")

        self.no_color = no_color
        self.stream = stream or sys.stdout

    def _style_text(self, text: str, *styles: str) -> str:
        """Apply ANSI styles unless no-color mode is enabled."""
        if self.no_color or not styles:
            return text

        _ANSI = {
            "reset": "\033[0m",
            "bold": "\033[1m",
            "blue": "\033[34m",
            "green": "\033[32m",
            "yellow": "\033[33m",
            "red": "\033[31m",
            "cyan": "\033[36m",
        }

        prefix = "".join(_ANSI[name] for name in styles if name in _ANSI)
        return f"{prefix}{text}{_ANSI['reset']}"

    def _format_line(self, prefix: str, message: str, *styles: str) -> str:
        """Format a prefixed line of output."""
        formatted = f"[{prefix}] {message}"
        if self.format == OutputFormat.TEXT and not self.no_color:
            return self._style_text(formatted, *styles)
        return formatted

    def output(self, payload: Any) -> None:
        """Output payload in the configured format."""
        if self.format == OutputFormat.JSON:
            self._output_json(payload)
        elif self.format == OutputFormat.YAML:
            self._output_yaml(payload)
        else:  # TEXT
            self._output_text(payload)

    def _output_json(self, payload: Any) -> None:
        """Output as deterministic JSON."""
        if isinstance(payload, dict):
            json_str = json.dumps(payload, sort_keys=True, indent=2)
        elif isinstance(payload, str):
            json_str = json.dumps(payload, indent=2)
        else:
            json_str = json.dumps(payload, indent=2, default=str)
        print(json_str, file=self.stream)

    def _output_yaml(self, payload: Any) -> None:
        """Output as deterministic YAML."""
        if not HAS_YAML:
            raise RuntimeError("YAML output format requires PyYAML to be installed")

        # Use safe_dump for deterministic output
        yaml_str = yaml.dump(
            payload,
            default_flow_style=False,
            sort_keys=True,
            allow_unicode=True,
        )
        print(yaml_str, file=self.stream, end="")

    def _output_text(self, payload: Any) -> None:
        """Output as human-readable text."""
        if isinstance(payload, dict):
            # Pretty-print with indentation
            for key, value in sorted(payload.items()):
                if isinstance(value, (dict, list)):
                    print(f"{key}:", file=self.stream)
                    self._print_indented(value, indent=2)
                else:
                    print(f"{key}: {value}", file=self.stream)
        elif isinstance(payload, list):
            self._print_indented(payload, indent=0)
        else:
            print(str(payload), file=self.stream)

    def _print_indented(self, obj: Any, indent: int = 0) -> None:
        """Pretty-print an object with indentation."""
        indent_str = " " * indent
        if isinstance(obj, dict):
            for key, value in sorted(obj.items()):
                if isinstance(value, (dict, list)):
                    print(f"{indent_str}{key}:", file=self.stream)
                    self._print_indented(value, indent=indent + 2)
                else:
                    print(f"{indent_str}{key}: {value}", file=self.stream)
        elif isinstance(obj, list):
            for item in obj:
                if isinstance(item, (dict, list)):
                    self._print_indented(item, indent=indent)
                else:
                    print(f"{indent_str}- {item}", file=self.stream)
        else:
            print(f"{indent_str}{obj}", file=self.stream)

    # Convenience methods for common CLI messages

    def line(self, prefix: str, message: str, *styles: str) -> None:
        """Print a prefixed line (text mode only)."""
        if self.format == OutputFormat.TEXT:
            print(self._format_line(prefix, message, *styles), file=self.stream)

    def stage(self, message: str) -> None:
        """Print a stage message (text mode only)."""
        self.line("stage", message, "bold", "cyan")

    def info(self, message: str) -> None:
        """Print an info message (text mode only)."""
        self.line("info", message, "blue")

    def success(self, message: str) -> None:
        """Print a success message (text mode only)."""
        self.line("ok", message, "green")

    def warn(self, message: str) -> None:
        """Print a warning message (text mode only)."""
        self.line("warn", message, "yellow")

    def error(self, message: str) -> None:
        """Print an error message (text mode only)."""
        self.line("error", message, "red", "bold")

    def json(self, payload: dict[str, Any]) -> None:
        """Output JSON payload in configured format."""
        self.output(payload)

    def diagnostics(self, diagnostics: dict[str, Any]) -> None:
        """Output diagnostics in configured format.
        
        In text mode, pretty-prints with colors.
        In JSON/YAML mode, uses standard output format.
        """
        if self.format == OutputFormat.TEXT:
            # Pretty-print diagnostics with colors
            if "errors" in diagnostics and diagnostics["errors"]:
                print(self._style_text("[errors]", "red", "bold"), file=self.stream)
                for error in diagnostics["errors"]:
                    print(f"  {error}", file=self.stream)
            if "warnings" in diagnostics and diagnostics["warnings"]:
                print(self._style_text("[warnings]", "yellow"), file=self.stream)
                for warning in diagnostics["warnings"]:
                    print(f"  {warning}", file=self.stream)
            if "info" in diagnostics and diagnostics["info"]:
                print(self._style_text("[info]", "blue"), file=self.stream)
                for item in diagnostics["info"]:
                    print(f"  {item}", file=self.stream)
        else:
            self.output(diagnostics)
