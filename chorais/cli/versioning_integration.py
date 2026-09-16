"""Phase 8B.6: CLI Versioning Integration Layer

Provides:
- Global versioning flags (--envelope-version, --namespace, --no-color)
- Version context initialization for all CLI commands
- Automatic NatosEnvelope output wrapping
- Deterministic output formatting
"""

import argparse
import os
import sys
from typing import Optional, Dict, Any, Callable
from uuid import uuid4

from chorais.cli.versioning import CLIVersionContext
from chorais.cli.cli_output_wrapper import CLIOutputWrapper, OutputFormat


class CLIVersioningIntegration:
    """Adds versioning support to CLI parsers."""

    @staticmethod
    def add_global_flags(parser: argparse.ArgumentParser) -> None:
        """Add global versioning and output flags to parser.
        
        Args:
            parser: ArgumentParser to modify
        """
        # Envelope version flag
        parser.add_argument(
            "--envelope-version",
            type=int,
            default=1,
            choices=[1, 2],
            metavar="<int>",
            help="Envelope version: 1 (default, backward compatible) or 2 (namespace-aware)",
        )
        
        # Namespace flag
        parser.add_argument(
            "--namespace",
            type=str,
            default=None,
            metavar="<str>",
            help="Abyss namespace for versioned storage (default: exec/<execution_id>; required for v2)",
        )
        
        # Output format flag
        parser.add_argument(
            "--output-format",
            type=str,
            choices=["text", "json", "yaml"],
            default=None,
            metavar="<str>",
            help="Output format: text, json, or yaml (default: text)",
        )
        
        # Color control flag
        parser.add_argument(
            "--no-color",
            action="store_true",
            help="Disable ANSI color output",
        )

    @staticmethod
    def create_version_context(args: argparse.Namespace) -> CLIVersionContext:
        """Create version context from parsed arguments.
        
        Args:
            args: Parsed command-line arguments
            
        Returns:
            CLIVersionContext with version/namespace/execution_id
        """
        return CLIVersionContext(
            envelope_version=getattr(args, 'envelope_version', 1),
            namespace=getattr(args, 'namespace', None),
            execution_id=str(uuid4()),
        )

    @staticmethod
    def create_output_wrapper(args: argparse.Namespace, cli_name: str) -> CLIOutputWrapper:
        """Create output wrapper from parsed arguments.
        
        Args:
            args: Parsed command-line arguments
            cli_name: Name of the CLI (chorais, chord, sutarti, cognition)
            
        Returns:
            CLIOutputWrapper with appropriate format
        """
        # Resolve output format with precedence:
        # 1. --output-format flag
        # 2. CHORAIS_OUTPUT_FORMAT env var
        # 3. Default (text)
        output_format = getattr(args, 'output_format', None)
        
        return CLIOutputWrapper(
            cli_name=cli_name,
            output_format=output_format,
        )

    @staticmethod
    def apply_color_settings(args: argparse.Namespace) -> None:
        """Apply color settings globally.
        
        Args:
            args: Parsed command-line arguments
        """
        if getattr(args, 'no_color', False):
            os.environ['NO_COLOR'] = '1'
            os.environ['CHORAIS_NO_COLOR'] = '1'


class CLIVersionedCommand:
    """Wrapper for versioned CLI command execution.
    
    Provides:
    - Automatic version context creation
    - Deterministic output formatting
    - Error handling with envelope wrapping
    """

    def __init__(
        self,
        cli_name: str,
        version_context: CLIVersionContext,
        output_wrapper: CLIOutputWrapper,
    ):
        """Initialize versioned command executor.
        
        Args:
            cli_name: Name of CLI
            version_context: Version context with namespace/version
            output_wrapper: Output formatter
        """
        self.cli_name = cli_name
        self.version_context = version_context
        self.output_wrapper = output_wrapper

    def execute(
        self,
        command_fn: Callable,
        *args,
        **kwargs,
    ) -> str:
        """Execute a command with versioning and error handling.
        
        Args:
            command_fn: Command function to execute
            *args: Arguments to pass to command
            **kwargs: Keyword arguments to pass to command
            
        Returns:
            Formatted output string (NatosEnvelope)
        """
        try:
            # Pass version context to command
            kwargs['version_context'] = self.version_context
            
            # Execute command
            result = command_fn(*args, **kwargs)
            
            # Format output as NatosEnvelope
            if isinstance(result, dict):
                return self.output_wrapper.output_success(
                    data=result,
                    execution_id=self.version_context.execution_id,
                )
            else:
                return self.output_wrapper.output_text(
                    text=str(result),
                    execution_id=self.version_context.execution_id,
                )
        except Exception as e:
            # Format error as NatosEnvelope
            return self.output_wrapper.output_error(
                error_type=type(e).__name__,
                error_message=str(e),
                execution_id=self.version_context.execution_id,
            )
