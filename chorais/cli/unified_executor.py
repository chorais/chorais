"""Unified CLI Executor for Phase 8B.10 — Complete Envelope Integration.

Provides:
- Unified command execution for all CLI binaries
- Complete NatosEnvelopeV2 wrapping for all outputs
- System metadata capture
- Governance metadata propagation
- Fragment version tracking
- Abyss reference collection
- Colorization support
"""

import sys
from typing import Any, Dict, Callable, Optional
import argparse
from uuid import uuid4
import json

from chorais.natos.natos_envelope_v2 import (
    get_natos_envelope_v2, NatosEnvelopeV2, NatosEnvelopeType
)
from chorais.cli.envelope_formatter import format_envelope


class CLIExecutor:
    """Unified executor for CLI commands with complete envelope wrapping."""
    
    def __init__(
        self,
        cli_name: str,
        envelope_version: int = 2,
        output_format: str = "json",
        use_color: bool = True,
    ):
        """Initialize executor.
        
        Args:
            cli_name: Name of CLI (chorais, chord, sutarti, cognition)
            envelope_version: Envelope version (1 or 2)
            output_format: Output format (json, yaml, text)
            use_color: Whether to use ANSI colors
        """
        self.cli_name = cli_name
        self.envelope_version = envelope_version
        self.output_format = output_format
        self.use_color = use_color
    
    def execute_command(
        self,
        handler: Callable,
        args: argparse.Namespace,
        envelope_type: NatosEnvelopeType = NatosEnvelopeType.RUNTIME_SUCCESS,
        abyss_refs: Optional[list] = None,
        llm_providers: Optional[list] = None,
    ) -> None:
        """Execute command with complete envelope wrapping.
        
        Args:
            handler: Command handler function (returns dict or result)
            args: Parsed arguments
            envelope_type: Type of envelope to create
            abyss_refs: List of Abyss references to include
            llm_providers: List of LLM provider tuples (provider, model)
        """
        execution_id = getattr(args, 'execution_id', str(uuid4()))
        namespace = getattr(args, 'namespace', 'default')
        
        try:
            # Execute handler
            result = handler(args)
            
            # Create envelope
            envelope = self._create_envelope(
                execution_id=execution_id,
                namespace=namespace,
                envelope_type=envelope_type,
                runtime_result=result,
            )
            
            # Add Abyss references
            if abyss_refs:
                for ref in abyss_refs:
                    envelope.add_abyss_ref(ref)
            
            # Add LLM providers
            if llm_providers:
                for provider, model in llm_providers:
                    envelope.add_llm_provider(provider, model)
            
            # Determine governance status from result
            status = result.get("status", "unknown") if isinstance(result, dict) else "success"
            
            if status == "success":
                envelope.set_governance("pass", "none", "ok")
            elif status == "error":
                envelope.set_governance("fail", "none", "ok")
            else:
                envelope.set_governance("warning", "none", "degraded")
            
            # Output envelope
            self._output_envelope(envelope)
        
        except Exception as e:
            # Create error envelope
            envelope = self._create_envelope(
                execution_id=execution_id,
                namespace=namespace,
                envelope_type=NatosEnvelopeType.RUNTIME_ERROR,
                runtime_result={"error": str(e)},
            )
            
            envelope.set_governance("fail", "none", "ok")
            
            self._output_envelope(envelope)
            sys.exit(1)
    
    def _create_envelope(
        self,
        execution_id: str,
        namespace: str,
        envelope_type: NatosEnvelopeType,
        runtime_result: Any,
    ) -> NatosEnvelopeV2:
        """Create a complete NatosEnvelopeV2.
        
        Args:
            execution_id: Execution ID
            namespace: Namespace
            envelope_type: Envelope type
            runtime_result: Runtime result to include
            
        Returns:
            Complete NatosEnvelopeV2
        """
        envelope = get_natos_envelope_v2(
            execution_id=execution_id,
            namespace=namespace,
            envelope_type=envelope_type,
        )
        
        envelope.runtime_result = runtime_result
        envelope.engine_id = f"{self.cli_name}-runtime"
        
        # Set metadata
        envelope.metadata["engine_id"] = envelope.engine_id
        envelope.metadata["runtime"] = f"{self.cli_name}-runtime"
        envelope.metadata["cli_name"] = self.cli_name
        envelope.metadata["cli_version"] = self._get_cli_version()
        
        return envelope
    
    @staticmethod
    def _get_cli_version() -> str:
        """Get CLI version from environment."""
        import os
        return os.environ.get("CHORAIS_VERSION", "8B.10")
    
    def _output_envelope(self, envelope: NatosEnvelopeV2) -> None:
        """Output envelope in appropriate format.
        
        Args:
            envelope: Envelope to output
        """
        output = format_envelope(
            envelope.to_dict(),
            output_format=self.output_format,
            use_color=self.use_color,
        )
        
        print(output)


# ============================================================================
# CLI INTEGRATION HELPERS
# ============================================================================

def wrap_command_output(
    cli_name: str,
    result: Any,
    execution_id: str,
    namespace: str = "default",
    envelope_type: NatosEnvelopeType = NatosEnvelopeType.RUNTIME_SUCCESS,
    output_format: str = "json",
    use_color: bool = True,
) -> None:
    """Wrap command output in complete envelope and print.
    
    Args:
        cli_name: CLI name
        result: Result to wrap
        execution_id: Execution ID
        namespace: Namespace
        envelope_type: Envelope type
        output_format: Output format
        use_color: Whether to use colors
    """
    envelope = get_natos_envelope_v2(
        execution_id=execution_id,
        namespace=namespace,
        envelope_type=envelope_type,
    )
    
    envelope.runtime_result = result
    envelope.engine_id = f"{cli_name}-runtime"
    envelope.metadata["engine_id"] = envelope.engine_id
    
    output = format_envelope(
        envelope.to_dict(),
        output_format=output_format,
        use_color=use_color,
    )
    
    print(output)


def create_execution_id() -> str:
    """Create a new execution ID.
    
    Returns:
        Unique execution ID
    """
    return str(uuid4())


def get_namespace_from_args(args: argparse.Namespace, default: str = "default") -> str:
    """Extract namespace from args.
    
    Args:
        args: Parsed arguments
        default: Default namespace
        
    Returns:
        Namespace string
    """
    return getattr(args, 'namespace', default)


def get_envelope_version_from_args(args: argparse.Namespace, default: int = 2) -> int:
    """Extract envelope version from args.
    
    Args:
        args: Parsed arguments
        default: Default version
        
    Returns:
        Envelope version
    """
    version = getattr(args, 'envelope_version', default)
    if version not in [1, 2]:
        return default
    return version


def get_output_format_from_args(args: argparse.Namespace, default: str = "json") -> str:
    """Extract output format from args.
    
    Args:
        args: Parsed arguments
        default: Default format
        
    Returns:
        Output format (json, yaml, or text)
    """
    fmt = getattr(args, 'output_format', default)
    if fmt not in ["json", "yaml", "text"]:
        return default
    return fmt


def should_use_color(args: argparse.Namespace) -> bool:
    """Determine if colors should be used.
    
    Args:
        args: Parsed arguments
        
    Returns:
        True if colors should be used
    """
    no_color = getattr(args, 'no_color', False)
    return not no_color
