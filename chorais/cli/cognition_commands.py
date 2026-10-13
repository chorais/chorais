"""Chorais Cognition Mode — file ergonomics (ADR-0092 Mode B, S7 uplift).

Retains the Phase 8B.10 file ergonomics: ``chorais cognition run <file>``
delegates the file's content verbatim as the canonical task query through the
SAME shared delegation core the query command uses (R8: one cognition
implementation, one runtime, one delegation bridge).

S7 disposition (M.4.3 authorisation package §2; S7 clarification binding):
the stale Phase 8B.9 pseudo-envelope handlers (``CognitionSemanticPipeline``
/ ``CognitionIntegrationRegistry`` — Stage 5 retirement targets) are replaced
by the ADR-0092 delegation bridge; the fabricated explain/inspect surfaces
are removed, not preserved; the NATOS V2 display wrapping is removed —
delegation output is the real V1 delegation response envelope (R1: one
delegation representation).

Registration: the authoritative ``chorais cognition`` registration lives in
``chorais/cli/cognition_integration.py`` (``register_cognition_subcommand``,
wired by ``chorais/cli/main.py``). ``setup_cognition_commands`` is retained
here as the unwired alternate registration surface (R6: files not retired;
argparse rejects a second ``cognition`` subparser; final disposition at S5).
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from chorais.cli.cognition_integration import (
    emit_delegation_response,
    persist_run_trace_artefact,
    run_cognition_delegation,
)
from chorais.cli.error_formatter import format_cli_error_output
from chorais.cli.versioning_integration import CLIVersioningIntegration


def handle_cognition_file_run(
    args: argparse.Namespace, version_context: Any = None
) -> int:
    """Handle ``cognition run <file>`` — delegate the file's content as the query.

    File content travels verbatim as the canonical task query (M-S9: preserve
    verbatim). Missing or unreadable files fail loudly through the standard
    CLI error surface.

    P3 (D3/D4): the per-run trace artefact (the evidence object) is persisted
    before emission — by default at the deterministic default location, or
    the ``--trace-out`` path when given (the wired registration carries the
    flag; this retained unwired surface relies on the default).
    """
    try:
        file_path = Path(args.file)
        content = file_path.read_text(encoding="utf-8")
        vc = (
            version_context
            if version_context is not None
            else CLIVersioningIntegration.create_version_context(args)
        )
        trace_collector: dict[str, Any] = {}
        response, response_envelope = run_cognition_delegation(
            query=content,
            actor_reference=args.persona,
            provider=getattr(args, "provider", "") or "",
            execution_id=vc.execution_id,
            trace_id=vc.trace_id,
            trace_collector=trace_collector,
        )
        persist_run_trace_artefact(
            response_envelope,
            execution_id=vc.execution_id,
            actor_reference=args.persona,
            actor_type="persona",
            engine_trace=trace_collector,
            out_path=getattr(args, "trace_out", None),
        )
        emit_delegation_response(
            response,
            response_envelope,
            output_format=getattr(args, "output_format", "json") or "json",
        )
        return 0
    except Exception as exc:
        print(
            format_cli_error_output(
                exc,
                stage_id="cli.cognition.file_run",
                context={
                    "error_type": type(exc).__name__,
                    "file": str(getattr(args, "file", "")),
                },
            )
        )
        return 1


def setup_cognition_commands(parent_parser: argparse._SubParsersAction) -> None:
    """Register the file-ergonomics cognition surface (retained, unwired).

    The authoritative ``chorais cognition`` registration is
    ``cognition_integration.register_cognition_subcommand`` (wired by
    ``chorais/cli/main.py``); argparse rejects a second ``cognition``
    subparser, so this surface remains the retained alternate registration
    (R6) whose final disposition is S5.
    """
    cognition_parser = parent_parser.add_parser(
        "cognition",
        help="Cognition file ergonomics (delegation bridge; see cognition_integration)",
    )
    cognition_subparsers = cognition_parser.add_subparsers(
        dest="cognition_command", required=True
    )
    run_parser = cognition_subparsers.add_parser(
        "run",
        help="Delegate a file's content as the cognition query",
    )
    run_parser.add_argument(
        "file", help="File whose content becomes the delegated query"
    )
    run_parser.add_argument(
        "--persona",
        default="analyst@1.0.0",
        help="Persona actor reference (one actor per delegation)",
    )
    run_parser.add_argument(
        "--provider",
        default="",
        help="Requested provider name (carried as an execution parameter)",
    )
    run_parser.set_defaults(handler=handle_cognition_file_run)