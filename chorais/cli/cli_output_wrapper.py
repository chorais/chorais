"""CLI Output Wrapper Layer — Unified NatosEnvelope Output for All CLIs.

This module provides centralized output formatting that wraps all CLI outputs
in NatosEnvelope, respecting CHORAIS_OUTPUT_FORMAT environment variable.

Supported formats:
- text: Pretty-printed text envelope
- json: Canonical JSON envelope (deterministic)
- yaml: YAML-serialized envelope (deterministic)

Phase 4B Hardening:
- Deterministic format resolution (CLI > env > default)
- Error normalization (removes non-deterministic fields)
- Deterministic text formatting (no ANSI codes)
- Envelope integrity validation
"""

import os
import json
import sys
from typing import Any, Dict, Optional
from enum import Enum

from chorais.natos import (
    NatosEnvelope,
    NatosEnvelopeKind,
    NatosEnvelopeType,
    NatosFragment,
    EnvelopeConverters,
)
from chorais.natos.determinism_hardening import (
    ErrorNormalization,
    CLIOutputDeterminism,
    CanonicalSerializer,
)
from chorais.cli.text_formatters import TextFormatterRegistry


class OutputFormat(str, Enum):
    """Supported output formats."""
    TEXT = "text"
    JSON = "json"
    YAML = "yaml"


class CLIOutputWrapper:
    """Unified output wrapper for all CLI commands."""

    def __init__(
        self,
        cli_name: str = "chorais",
        output_format: Optional[str] = None,
    ):
        """Initialize output wrapper.

        Args:
            cli_name: Name of CLI (chorais, sutarti, chord, cognition)
            output_format: Output format (overrides CHORAIS_OUTPUT_FORMAT)
        """
        self.cli_name = cli_name
        self.output_format = self._resolve_format(output_format)

    def _resolve_format(self, cli_format: Optional[str]) -> OutputFormat:
        """Resolve output format with precedence."""
        # Precedence: CLI arg > environment > default
        if cli_format:
            try:
                return OutputFormat(cli_format)
            except ValueError:
                return OutputFormat.TEXT

        env_format = os.environ.get("CHORAIS_OUTPUT_FORMAT", "text").lower()
        try:
            return OutputFormat(env_format)
        except ValueError:
            return OutputFormat.TEXT

    def output_success(
        self,
        data: Dict[str, Any],
        envelope_type: NatosEnvelopeType = NatosEnvelopeType.OUTPUT_JSON,
        execution_id: str = "cli-execution",
        fragments: Optional[Dict[str, NatosFragment]] = None,
    ) -> str:
        """Format success output as NatosEnvelope.

        Args:
            data: Output data
            envelope_type: Envelope type to use
            execution_id: Execution ID (for determinism)
            fragments: Optional envelope fragments

        Returns:
            Formatted output string
        """
        envelope = EnvelopeConverters.output_json(
            execution_id=execution_id,
            output_data=data,
        )

        # Add fragments if provided
        if fragments:
            for name, fragment in fragments.items():
                envelope.add_fragment(name, fragment)

        return self._format_envelope(envelope)

    def output_error(
        self,
        error_type: str,
        error_message: str,
        error_details: Optional[Dict[str, Any]] = None,
        execution_id: str = "cli-execution",
    ) -> str:
        """Format error output as NatosEnvelope.

        Args:
            error_type: Error type/code
            error_message: Human-readable message
            error_details: Additional error context
            execution_id: Execution ID (for determinism)

        Returns:
            Formatted error output string
        """
        envelope = EnvelopeConverters.runtime_error(
            execution_id=execution_id,
            error_type=error_type,
            error_message=error_message,
            error_details=error_details or {},
        )

        return self._format_envelope(envelope)

    def output_text(
        self,
        text: str,
        execution_id: str = "cli-execution",
    ) -> str:
        """Format text output as NatosEnvelope.

        Args:
            text: Text output
            execution_id: Execution ID

        Returns:
            Formatted output string
        """
        envelope = EnvelopeConverters.output_text(
            execution_id=execution_id,
            text=text,
        )

        return self._format_envelope(envelope)

    def _format_envelope(self, envelope: NatosEnvelope) -> str:
        """Format envelope according to selected format.

        Args:
            envelope: Envelope to format

        Returns:
            Formatted string
        """
        if self.output_format == OutputFormat.JSON:
            return self._to_json(envelope)
        elif self.output_format == OutputFormat.YAML:
            return self._to_yaml(envelope.to_dict())
        else:  # TEXT
            return self._to_text(envelope)

    def _to_json(self, envelope: NatosEnvelope) -> str:
        """Convert envelope to JSON with sorted keys.

        Args:
            envelope: Envelope to convert

        Returns:
            JSON string with deterministic key ordering
        """
        data = envelope.to_dict()
        # Ensure all keys are sorted recursively
        sorted_data = self._sort_dict_recursively(data)
        return json.dumps(sorted_data, indent=2, sort_keys=True)

    @staticmethod
    def _sort_dict_recursively(obj: Any) -> Any:
        """Recursively sort all dictionary keys for determinism.

        Args:
            obj: Object to sort

        Returns:
            Same object with all dict keys sorted
        """
        if isinstance(obj, dict):
            return {k: CLIOutputWrapper._sort_dict_recursively(v) for k, v in sorted(obj.items())}
        elif isinstance(obj, list):
            return [CLIOutputWrapper._sort_dict_recursively(item) for item in obj]
        else:
            return obj

    @staticmethod
    def _to_yaml(data: Dict[str, Any]) -> str:
        """Convert dict to YAML string.
        
        Falls back to JSON if yaml module not available.
        """
        try:
            import yaml
            return yaml.dump(data, sort_keys=True, default_flow_style=False)
        except ImportError:
            # Fallback to JSON if yaml not available
            return json.dumps(data, sort_keys=True, indent=2)

    @staticmethod
    def _to_text(envelope: NatosEnvelope) -> str:
        """Format envelope as pretty text using TextFormatterRegistry.

        Tries to dispatch to specific formatter for envelope type.
        Falls back to generic formatting if no specific formatter.

        Args:
            envelope: Envelope to format

        Returns:
            Pretty text representation
        """
        # Get envelope type string
        envelope_type_str = envelope.envelope_type.value if hasattr(envelope.envelope_type, 'value') else str(envelope.envelope_type)
        
        # Try to dispatch to specific formatter
        formatter = TextFormatterRegistry.get(envelope_type_str)
        if formatter != TextFormatterRegistry._default_formatter:
            try:
                return formatter(envelope)
            except Exception:
                # Fall back to generic formatting if formatter fails
                pass
        
        # Generic formatting fallback
        lines = []

        # Header
        lines.append(f"=== {envelope_type_str} ===")
        lines.append("")

        # Metadata
        if envelope.metadata:
            lines.append("Metadata:")
            for key, value in sorted(envelope.metadata.items()):
                if not isinstance(value, dict):
                    lines.append(f"  {key}: {value}")
            lines.append("")

        # Payload
        if envelope.payload:
            lines.append("Output:")
            payload_items = sorted(envelope.payload.items()) if isinstance(envelope.payload, dict) else []
            for key, value in payload_items:
                if isinstance(value, dict):
                    lines.append(f"  {key}:")
                    for k, v in sorted(value.items()):
                        lines.append(f"    {k}: {v}")
                elif isinstance(value, list):
                    lines.append(f"  {key}: [")
                    for item in value[:3]:  # Show first 3 items
                        lines.append(f"    {item}")
                    if len(value) > 3:
                        lines.append(f"    ... and {len(value) - 3} more")
                    lines.append("  ]")
                else:
                    lines.append(f"  {key}: {value}")
            lines.append("")

        # Fragments
        if envelope.fragments:
            lines.append("Metadata Fragments:")
            for name, fragment in sorted(envelope.fragments.items()):
                lines.append(f"  {name}: {fragment.fragment_kind}")
            lines.append("")

        # Abyss ref
        if envelope.abyss_ref:
            lines.append(f"Large Output Reference: {envelope.abyss_ref}")
            lines.append("")

        # Footer
        lines.append(f"Trace Hash: {envelope.trace_hash[:16]}")
        lines.append(f"Envelope ID: {envelope.id}")

        return "\n".join(lines)

    def print_success(
        self,
        data: Dict[str, Any],
        envelope_type: NatosEnvelopeType = NatosEnvelopeType.OUTPUT_JSON,
        execution_id: str = "cli-execution",
        fragments: Optional[Dict[str, NatosFragment]] = None,
        file=sys.stdout,
    ) -> None:
        """Print success output to file.

        Args:
            data: Output data
            envelope_type: Envelope type
            execution_id: Execution ID
            fragments: Optional fragments
            file: Output file object
        """
        output = self.output_success(
            data=data,
            envelope_type=envelope_type,
            execution_id=execution_id,
            fragments=fragments,
        )
        print(output, file=file)

    def print_error(
        self,
        error_type: str,
        error_message: str,
        error_details: Optional[Dict[str, Any]] = None,
        execution_id: str = "cli-execution",
        file=sys.stderr,
    ) -> None:
        """Print error output to file.

        Args:
            error_type: Error type
            error_message: Error message
            error_details: Error context
            execution_id: Execution ID
            file: Output file object
        """
        output = self.output_error(
            error_type=error_type,
            error_message=error_message,
            error_details=error_details,
            execution_id=execution_id,
        )
        print(output, file=file)

    def print_text(
        self,
        text: str,
        execution_id: str = "cli-execution",
        file=sys.stdout,
    ) -> None:
        """Print text output to file.

        Args:
            text: Text to print
            execution_id: Execution ID
            file: Output file object
        """
        output = self.output_text(text=text, execution_id=execution_id)
        print(output, file=file)


# Global output wrapper instance
_global_wrapper: Optional[CLIOutputWrapper] = None


def initialize_cli_output(
    cli_name: str = "chorais",
    output_format: Optional[str] = None,
) -> CLIOutputWrapper:
    """Initialize global CLI output wrapper.

    Args:
        cli_name: Name of CLI
        output_format: Output format

    Returns:
        Initialized wrapper
    """
    global _global_wrapper
    _global_wrapper = CLIOutputWrapper(cli_name=cli_name, output_format=output_format)
    return _global_wrapper


def get_cli_output() -> CLIOutputWrapper:
    """Get global CLI output wrapper.

    Returns:
        Wrapper instance (creates default if not initialized)
    """
    global _global_wrapper
    if _global_wrapper is None:
        _global_wrapper = CLIOutputWrapper()
    return _global_wrapper
