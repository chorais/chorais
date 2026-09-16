"""
CLI Output Wrapper Usage Examples

This file demonstrates how to integrate CLIOutputWrapper into existing CLI commands.
"""

# ============================================================================
# EXAMPLE 1: Basic Command Output Wrapping
# ============================================================================

"""
In chorais/cli/main.py:

from chorais.cli.cli_output_wrapper import initialize_cli_output, get_cli_output
from chorais.natos import NatosEnvelopeType

def main(argv=None):
    parser = _build_parser()
    args = parser.parse_args(argv)
    
    # Initialize CLI output wrapper
    output_wrapper = initialize_cli_output(
        cli_name="chorais",
        output_format=getattr(args, 'output', None)  # From --output flag
    )
    
    # Route to command
    if args.command == "run":
        return handle_run(args)
    elif args.command == "registry":
        return handle_registry(args)
    ...

def handle_run(args):
    try:
        # Execute command
        result = execute_chord_file(args.path)
        
        # Get wrapper and output result
        wrapper = get_cli_output()
        wrapper.print_success(
            data={"result": result},
            envelope_type=NatosEnvelopeType.OUTPUT_JSON,
            execution_id=f"chorais-run-{result['id']}"
        )
        return 0
    except Exception as e:
        wrapper = get_cli_output()
        wrapper.print_error(
            error_type=type(e).__name__,
            error_message=str(e),
            error_details={"file": args.path}
        )
        return 1
"""

# ============================================================================
# EXAMPLE 2: Using Different Output Formats
# ============================================================================

"""
Test different output formats:

$ chorais run program.chord
=== output.json ===

Metadata:
  execution_id: chorais-run-001
  created_at: 2026-09-08T14:00:00Z

Output:
  result: ok
  status: completed

Trace Hash: a1b2c3d4e5f6g7h8
Envelope ID: env-12345

$ CHORAIS_OUTPUT_FORMAT=json chorais run program.chord
{
  "natos_version": "1.0.0",
  "envelope_kind": "output",
  "envelope_type": "output.json",
  "id": "env-12345",
  "trace_hash": "a1b2c3d4e5f6g7h8",
  "created_at": "2026-09-08T14:00:00Z",
  "metadata": {
    "execution_id": "chorais-run-001"
  },
  "payload": {
    "result": "ok",
    "status": "completed"
  }
}

$ CHORAIS_OUTPUT_FORMAT=yaml chorais run program.chord
natos_version: '1.0.0'
envelope_kind: output
envelope_type: output.json
id: env-12345
trace_hash: a1b2c3d4e5f6g7h8
created_at: '2026-09-08T14:00:00Z'
metadata:
  execution_id: chorais-run-001
payload:
  result: ok
  status: completed
"""

# ============================================================================
# EXAMPLE 3: Using Fragments for Metadata
# ============================================================================

"""
Adding fragments to envelopes for additional metadata:

from chorais.natos import NatosFragment

def handle_registry_inspect(args):
    wrapper = get_cli_output()
    
    try:
        registry_entry = load_registry_entry(args.id)
        
        # Create metadata fragments
        governance_fragment = NatosFragment(
            fragment_kind="governance",
            data={
                "policy_version": "1.0.0",
                "enforcement_level": "strict",
                "audit_required": True
            }
        )
        
        provenance_fragment = NatosFragment(
            fragment_kind="provenance",
            data={
                "source": "registry",
                "timestamp": "2026-09-08T14:00:00Z",
                "version": registry_entry["version"]
            }
        )
        
        # Output with fragments
        wrapper.print_success(
            data=registry_entry,
            envelope_type=NatosEnvelopeType.REGISTRY_PERSONA,
            execution_id=f"registry-inspect-{args.id}",
            fragments={
                "governance": governance_fragment,
                "provenance": provenance_fragment
            }
        )
        return 0
    except Exception as e:
        wrapper.print_error(
            error_type="RegistryError",
            error_message=f"Failed to inspect {args.id}",
            error_details={"id": args.id}
        )
        return 1
"""

# ============================================================================
# EXAMPLE 4: Adding --output Flag to Parser
# ============================================================================

"""
In _build_parser():

def _build_parser():
    parser = argparse.ArgumentParser()
    
    # Global --output flag
    parser.add_argument(
        '--output',
        choices=['text', 'json', 'yaml'],
        help=(
            'Output format. '
            'Precedence: --output > CHORAIS_OUTPUT_FORMAT env > default (text). '
            'Default: text'
        )
    )
    
    subparsers = parser.add_subparsers(dest='command')
    
    # run subcommand
    run_parser = subparsers.add_parser('run', help='Run Chord file')
    run_parser.add_argument('path', help='Path to .chord file')
    run_parser.add_argument('--encoding', default='utf-8')
    
    # registry subcommand
    registry_parser = subparsers.add_parser('registry', help='Registry commands')
    registry_subparsers = registry_parser.add_subparsers(dest='registry_command')
    
    registry_inspect = registry_subparsers.add_parser('inspect')
    registry_inspect.add_argument('--type', choices=['persona', 'provider'])
    registry_inspect.add_argument('--id')
    
    return parser
"""

# ============================================================================
# EXAMPLE 5: Error Handling Pattern
# ============================================================================

"""
Recommended error handling pattern:

def handle_command(args):
    wrapper = get_cli_output()
    
    try:
        # Validate input
        if not validate_input(args):
            wrapper.print_error(
                error_type="ValidationError",
                error_message="Invalid input parameters",
                error_details={"args": vars(args)}
            )
            return 1
        
        # Execute command
        result = execute_command(args)
        
        # Output success
        wrapper.print_success(
            data=result,
            envelope_type=NatosEnvelopeType.OUTPUT_JSON,
            execution_id=generate_execution_id()
        )
        return 0
        
    except FileNotFoundError as e:
        wrapper.print_error(
            error_type="FileNotFound",
            error_message=str(e),
            error_details={"file": getattr(args, 'path', None)}
        )
        return 2
        
    except PermissionError as e:
        wrapper.print_error(
            error_type="PermissionDenied",
            error_message=str(e),
            error_details={"file": getattr(args, 'path', None)}
        )
        return 3
        
    except Exception as e:
        wrapper.print_error(
            error_type=type(e).__name__,
            error_message=str(e),
            error_details={"traceback": traceback.format_exc()}
        )
        return 1
"""

# ============================================================================
# EXAMPLE 6: Cognition CLI Integration
# ============================================================================

"""
In chorais/cli/main.py main():

from chorais.cli.cognition_integration import (
    register_cognition_subcommand,
    handle_cognition_command
)

def _build_parser():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest='command')
    
    # Register cognition subcommand
    cognition_parser = register_cognition_subcommand(subparsers)
    
    return parser

def main(argv=None):
    parser = _build_parser()
    args = parser.parse_args(argv)
    
    # Initialize output wrapper
    output_wrapper = initialize_cli_output(
        cli_name="chorais",
        output_format=getattr(args, 'output', None)
    )
    
    # Route to command
    if args.command == "cognition":
        return handle_cognition_command(args)
    elif args.command == "run":
        return handle_run(args)
    # ... other commands
"""

# ============================================================================
# EXAMPLE 7: Output Envelope Type Selection
# ============================================================================

"""
Selecting appropriate envelope types by command:

Command                  → Envelope Type
================================================
chorais run              → output.json or runtime.success
chorais exec-scena       → output.json or runtime.error
chorais registry list    → registry.inspection
chorais registry inspect → registry.persona / registry.provider
chorais trace inspect    → language.trace
chorais debug            → output.text
chorais cognition run    → output.json
chorais cognition trace  → language.trace

Error cases always use: runtime.error
"""

# ============================================================================
# EXAMPLE 8: Environment Variable Usage
# ============================================================================

"""
Setting CHORAIS_OUTPUT_FORMAT for different use cases:

# For scripting/automation (structured data)
export CHORAIS_OUTPUT_FORMAT=json
chorais run program.chord > result.json
python -c "import json; data = json.load(open('result.json'))"

# For debugging (pretty text)
export CHORAIS_OUTPUT_FORMAT=text
chorais run program.chord

# For YAML tools
export CHORAIS_OUTPUT_FORMAT=yaml
chorais run program.chord | yq '.payload.result'

# CLI flag overrides environment
export CHORAIS_OUTPUT_FORMAT=text
chorais run program.chord --output json  # Uses json despite env var
"""

# ============================================================================
# EXAMPLE 9: Testing Output Format
# ============================================================================

"""
Test the wrapper in a Python REPL:

from chorais.cli.cli_output_wrapper import CLIOutputWrapper, OutputFormat
from chorais.natos import NatosEnvelopeType, NatosFragment

# Create wrapper
wrapper = CLIOutputWrapper(output_format="json")

# Create fragment
fragment = NatosFragment(
    fragment_kind="test",
    data={"test_id": "123"}
)

# Output success
output = wrapper.output_success(
    data={"status": "ok"},
    envelope_type=NatosEnvelopeType.OUTPUT_JSON,
    execution_id="test-001",
    fragments={"test": fragment}
)

print(output)

# Output error
error_output = wrapper.output_error(
    error_type="ValueError",
    error_message="Invalid value"
)

print(error_output)

# Change format
wrapper.output_format = OutputFormat.TEXT
text_output = wrapper.output_success(data={"status": "ok"})
print(text_output)
"""

# ============================================================================
# EXAMPLE 10: Deterministic Output for Replay
# ============================================================================

"""
Using fixed execution IDs for deterministic replay:

from chorais.natos import ExecutionIdentity, ExecutionIdentityResolver

def handle_replay_command(args):
    wrapper = get_cli_output()
    
    # Load original execution
    original_execution = load_execution(args.execution_id)
    
    # Create deterministic identity
    resolver = ExecutionIdentityResolver()
    replay_identity = resolver.from_existing(
        execution_id=args.execution_id,
        create_replay=True  # Adds play_id
    )
    
    try:
        # Re-execute
        result = replay_execution(original_execution)
        
        # Output with same execution ID (for determinism)
        wrapper.print_success(
            data={
                "original_id": args.execution_id,
                "replay_status": "verified",
                "result": result,
                "determinism_check": "passed"
            },
            envelope_type=NatosEnvelopeType.RUNTIME_REPLAY,
            execution_id=args.execution_id  # Use same ID!
        )
        return 0
    except Exception as e:
        wrapper.print_error(
            error_type="ReplayError",
            error_message=str(e),
            error_details={"execution_id": args.execution_id}
        )
        return 1
"""

print(__doc__)
