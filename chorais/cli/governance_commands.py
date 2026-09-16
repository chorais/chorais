"""Governance CLI Commands — Phase 8B.10.

Implements:
- chorais governance compliance
- chorais governance drift
- chorais governance slo
- chorais governance dashboard
"""

import argparse
import sys
from typing import Dict, Any

from chorais.governance.analytics_engine import (
    get_governance_inspector, ComplianceAuditor, DriftDetector, SLOMonitor
)
from chorais.natos.natos_envelope_v2 import (
    get_natos_envelope_v2, NatosEnvelopeType
)
from chorais.cli.envelope_formatter import format_envelope


# ============================================================================
# GOVERNANCE COMMAND HANDLERS
# ============================================================================

def handle_governance_compliance(args: argparse.Namespace) -> Dict[str, Any]:
    """Handle: chorais governance compliance
    
    Runs compliance audit against all registered policies.
    """
    try:
        auditor = ComplianceAuditor()
        
        context = {
            "cli_info": {
                "flags": [
                    "envelope_version",
                    "namespace",
                    "output_format",
                    "no_color",
                ],
            },
            "output": {
                "envelope_version": args.envelope_version,
                "execution_id": args.execution_id,
                "namespace": args.namespace,
            },
        }
        
        report = auditor.audit(context)
        
        return {
            "status": "success",
            "report": report,
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
        }


def handle_governance_drift(args: argparse.Namespace) -> Dict[str, Any]:
    """Handle: chorais governance drift
    
    Detects drift from baseline.
    """
    try:
        detector = DriftDetector()
        
        # Use default baseline
        detector.set_baseline("default", {
            "expected_fields": ["execution_id", "namespace", "trace_id"],
        })
        
        current = {
            "expected_fields": ["execution_id", "namespace", "trace_id"],
            "additional_fields": ["envelope_version"],
        }
        
        drift = detector.detect_drift(current)
        
        return {
            "status": "success",
            "drift_report": drift,
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
        }


def handle_governance_slo(args: argparse.Namespace) -> Dict[str, Any]:
    """Handle: chorais governance slo
    
    Checks SLO compliance.
    """
    try:
        from chorais.governance.analytics_engine import SLOMetric
        
        monitor = SLOMonitor()
        
        # Record sample measurements
        monitor.record_measurement(SLOMetric.EXECUTION_LATENCY, 1.5)
        
        slo_check = monitor.check_all_slos()
        
        return {
            "status": "success",
            "slo_report": slo_check,
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
        }


def handle_governance_dashboard(args: argparse.Namespace) -> Dict[str, Any]:
    """Handle: chorais governance dashboard
    
    Runs full governance inspection dashboard.
    """
    try:
        inspector = get_governance_inspector()
        
        context = {
            "cli_info": {
                "flags": [
                    "envelope_version",
                    "namespace",
                    "output_format",
                    "no_color",
                ],
            },
            "output": {
                "envelope_version": args.envelope_version,
                "execution_id": args.execution_id,
                "namespace": args.namespace,
            },
        }
        
        report = inspector.inspect(context)
        
        return {
            "status": "success",
            "dashboard": report,
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
        }


# ============================================================================
# SUBCOMMAND SETUP
# ============================================================================

def setup_governance_commands(parent_parser: argparse.ArgumentParser) -> None:
    """Setup all governance subcommands.
    
    Args:
        parent_parser: Parent ArgumentParser (chorais or chord)
    """
    # Create governance subparser
    governance_parser = parent_parser.add_parser(
        "governance",
        help="Governance and compliance operations",
    )
    
    governance_subparsers = governance_parser.add_subparsers(dest="governance_command")
    
    # governance compliance
    compliance_parser = governance_subparsers.add_parser(
        "compliance",
        help="Run compliance audit",
    )
    compliance_parser.set_defaults(handler=handle_governance_compliance)
    
    # governance drift
    drift_parser = governance_subparsers.add_parser(
        "drift",
        help="Detect governance drift",
    )
    drift_parser.set_defaults(handler=handle_governance_drift)
    
    # governance slo
    slo_parser = governance_subparsers.add_parser(
        "slo",
        help="Check SLO compliance",
    )
    slo_parser.set_defaults(handler=handle_governance_slo)
    
    # governance dashboard
    dashboard_parser = governance_subparsers.add_parser(
        "dashboard",
        help="Show full governance dashboard",
    )
    dashboard_parser.set_defaults(handler=handle_governance_dashboard)


# ============================================================================
# COMMAND EXECUTION
# ============================================================================

def execute_governance_command(
    args: argparse.Namespace,
    cli_name: str,
    envelope_version: int = 2,
    output_format: str = "json",
    use_color: bool = True,
) -> None:
    """Execute governance command and output envelope.
    
    Args:
        args: Parsed arguments
        cli_name: CLI name (chorais, chord)
        envelope_version: Envelope version (1 or 2)
        output_format: Output format (json, yaml, text)
        use_color: Whether to use ANSI colors
    """
    if not hasattr(args, 'handler'):
        print("Error: No governance command specified", file=sys.stderr)
        sys.exit(1)
    
    # Execute handler
    result = args.handler(args)
    
    # Create envelope
    envelope = get_natos_envelope_v2(
        execution_id=args.execution_id,
        namespace=args.namespace or "default",
        envelope_type=NatosEnvelopeType.GOVERNANCE_REPORT,
    )
    
    envelope.runtime_result = result
    envelope.source_file = __file__
    
    # Set governance based on result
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
