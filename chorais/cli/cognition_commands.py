"""Cognition CLI Commands — Phase 8B.10.

Implements:
- chorais cognition run <file>
- chorais cognition explain <file>
- chorais cognition inspect <file>
- cognition run <file>
- cognition explain <file>
- cognition inspect <file>
"""

import argparse
import sys
from typing import Dict, Any
from pathlib import Path

from cognition.execution_integration import get_cognition_registry
from chorais.natos.natos_envelope_v2 import (
    get_natos_envelope_v2, NatosEnvelopeType
)
from chorais.cli.envelope_formatter import format_envelope


# ============================================================================
# COGNITION COMMAND HANDLERS
# ============================================================================

def handle_cognition_run(args: argparse.Namespace) -> Dict[str, Any]:
    """Handle: cognition run <file> or chorais cognition run <file>
    
    Runs cognition semantic pipeline on input file.
    """
    file_path = Path(args.file)
    
    if not file_path.exists():
        return {
            "status": "error",
            "message": f"File not found: {file_path}",
        }
    
    try:
        # Read file
        with open(file_path, "r") as f:
            content = f.read()
        
        # Run cognition pipeline
        registry = get_cognition_registry()
        handler = registry.get_handler("trace")
        
        if not handler:
            return {
                "status": "error",
                "message": "Cognition trace handler not found",
            }
        
        result = handler.handle(
            trace_data={"content": content, "file": str(file_path)},
            envelope_version=args.envelope_version,
            namespace=args.namespace or "default",
            execution_id=args.execution_id,
        )
        
        return {
            "status": "success",
            "file": str(file_path),
            "cognition_result": result,
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
        }


def handle_cognition_explain(args: argparse.Namespace) -> Dict[str, Any]:
    """Handle: cognition explain <file> or chorais cognition explain <file>
    
    Explains semantic meaning of code/spec in file.
    """
    file_path = Path(args.file)
    
    if not file_path.exists():
        return {
            "status": "error",
            "message": f"File not found: {file_path}",
        }
    
    try:
        # Read file
        with open(file_path, "r") as f:
            content = f.read()
        
        # Run cognition pipeline for explanation
        from cognition.execution_integration import CognitionSemanticPipeline
        
        pipeline = CognitionSemanticPipeline()
        pipeline.initialize(
            envelope_version=args.envelope_version,
            execution_id=args.execution_id,
            namespace=args.namespace or "default",
            cli_source="cognition.explain",
        )
        
        result = pipeline.execute({
            "content": content,
            "file": str(file_path),
            "operation": "explain",
        })
        
        return {
            "status": "success",
            "file": str(file_path),
            "explanation": result,
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
        }


def handle_cognition_inspect(args: argparse.Namespace) -> Dict[str, Any]:
    """Handle: cognition inspect <file> or chorais cognition inspect <file>
    
    Inspects code/spec structure and semantics.
    """
    file_path = Path(args.file)
    
    if not file_path.exists():
        return {
            "status": "error",
            "message": f"File not found: {file_path}",
        }
    
    try:
        # Read file
        with open(file_path, "r") as f:
            content = f.read()
        
        # Run cognition inspection
        from cognition.execution_integration import CognitionSemanticPipeline
        
        pipeline = CognitionSemanticPipeline()
        pipeline.initialize(
            envelope_version=args.envelope_version,
            execution_id=args.execution_id,
            namespace=args.namespace or "default",
            cli_source="cognition.inspect",
        )
        
        result = pipeline.execute({
            "content": content,
            "file": str(file_path),
            "operation": "inspect",
        })
        
        return {
            "status": "success",
            "file": str(file_path),
            "inspection": result,
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
        }


# ============================================================================
# SUBCOMMAND SETUP
# ============================================================================

def setup_cognition_commands(parent_parser: argparse.ArgumentParser) -> None:
    """Setup cognition subcommands for chorais.
    
    Args:
        parent_parser: Parent ArgumentParser (chorais)
    """
    # Create cognition subparser
    cognition_parser = parent_parser.add_parser(
        "cognition",
        help="Cognition semantic analysis operations",
    )
    
    cognition_subparsers = cognition_parser.add_subparsers(dest="cognition_command")
    
    # cognition run <file>
    run_parser = cognition_subparsers.add_parser(
        "run",
        help="Run cognition semantic pipeline on file",
    )
    run_parser.add_argument("file", help="File to analyze")
    run_parser.set_defaults(handler=handle_cognition_run)
    
    # cognition explain <file>
    explain_parser = cognition_subparsers.add_parser(
        "explain",
        help="Explain semantic meaning of file",
    )
    explain_parser.add_argument("file", help="File to explain")
    explain_parser.set_defaults(handler=handle_cognition_explain)
    
    # cognition inspect <file>
    inspect_parser = cognition_subparsers.add_parser(
        "inspect",
        help="Inspect code structure and semantics",
    )
    inspect_parser.add_argument("file", help="File to inspect")
    inspect_parser.set_defaults(handler=handle_cognition_inspect)


def setup_cognition_standalone_commands(parent_parser: argparse.ArgumentParser) -> None:
    """Setup cognition standalone commands for cognition CLI.
    
    Args:
        parent_parser: Parent ArgumentParser (cognition)
    """
    subparsers = parent_parser.add_subparsers(dest="command")
    
    # cognition run <file>
    run_parser = subparsers.add_parser(
        "run",
        help="Run cognition semantic pipeline on file",
    )
    run_parser.add_argument("file", help="File to analyze")
    run_parser.set_defaults(handler=handle_cognition_run)
    
    # cognition explain <file>
    explain_parser = subparsers.add_parser(
        "explain",
        help="Explain semantic meaning of file",
    )
    explain_parser.add_argument("file", help="File to explain")
    explain_parser.set_defaults(handler=handle_cognition_explain)
    
    # cognition inspect <file>
    inspect_parser = subparsers.add_parser(
        "inspect",
        help="Inspect code structure and semantics",
    )
    inspect_parser.add_argument("file", help="File to inspect")
    inspect_parser.set_defaults(handler=handle_cognition_inspect)


# ============================================================================
# COMMAND EXECUTION
# ============================================================================

def execute_cognition_command(
    args: argparse.Namespace,
    cli_name: str,
    envelope_version: int = 2,
    output_format: str = "json",
    use_color: bool = True,
) -> None:
    """Execute cognition command and output envelope.
    
    Args:
        args: Parsed arguments
        cli_name: CLI name (chorais, cognition)
        envelope_version: Envelope version (1 or 2)
        output_format: Output format (json, yaml, text)
        use_color: Whether to use ANSI colors
    """
    if not hasattr(args, 'handler'):
        print("Error: No cognition command specified", file=sys.stderr)
        sys.exit(1)
    
    # Execute handler
    result = args.handler(args)
    
    # Create envelope
    envelope = get_natos_envelope_v2(
        execution_id=args.execution_id,
        namespace=args.namespace or "default",
        envelope_type=NatosEnvelopeType.LANGUAGE_EXPLAIN,
    )
    
    envelope.runtime_result = result
    envelope.source_file = __file__
    
    # Set governance
    if result.get("status") == "success":
        envelope.set_governance("pass", "none", "ok")
    else:
        envelope.set_governance("fail", "none", "ok")
    
    # Format and output
    output = format_envelope(
        envelope.to_dict(),
        output_format=output_format,
        use_color=use_color,
    )
    
    print(output)
