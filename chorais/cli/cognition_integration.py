"""Chorais Cognition Mode (ADR-0092 Mode B) — S7 uplift.

Authoritative registered Mode B surface per R7: cognition through Chorais.
This module owns the thin runtime-backed cognition command family wired into
the standard CLI setup (``chorais/cli/main.py``):

  chorais cognition run <query> --persona <ref> [--provider <name>]
  chorais cognition inspect {personas,clusters,providers}

R8 (one cognition implementation, one runtime, one bridge): the shared
delegation core (``run_cognition_delegation``) builds the D-3 boundary
request, materialises it through the authoritative NATOS constructor
(``PersonaExecutor._materialise_delegation_request``), crosses the ONE
delegation bridge (``CognitionEngineRuntime.execute_delegation``) with the
runtime hub passed through (R5), and dematerialises the response through the
authoritative loud validator (``PersonaExecutor._dematerialise_delegation_response``).
Mode A (``cognition/cli/main.py``) remains the clean-room developer harness
and is unchanged.

S7 disposition (M.4.3 authorisation package §2; S7 clarification binding):
fabricated handlers, fabricated traces, fabricated registry output and
fabricated replay paths from the pre-uplift surface are removed, not
preserved. The fabricated ``explain``/``trace``/``replay`` commands had no
real capability behind them (explain is a query variant of run; traces ride
``DelegationResponse.traces`` in run's output; replay is Chorais-runtime
owned — ``chorais run --mode replay`` — and D-7 forbids replay from
re-delegating). ``--cluster`` (Batch O O4 entry wiring, O1 route
materialisation): cluster actor delegation is offered — the A1
cluster-authorisation lift and O-R11 commencement supersede the §16.25.2
deferral for cluster actors; the bridge accepts the cluster actor and
executes it through the materialised cluster route (work stream O1: member
resolution → orchestrator pipeline; stdlib clusters declare no member
personas and fail loudly at member resolution). Arbiter actors remain
deferred at the entry.
Per-command ``--output`` is superseded by the standard global
``--output-format`` flag.

Identity carriage (D-8, ratified as DR-1): identity is computed Chorais-side
via the authoritative identity owner (``compute_delegation_identity``). A CLI
invocation is a fresh execution, so its delegation counter is 1 — the first
delegated crossing, mirroring DR-1's fresh-context semantics. The facade
echoes the counter/identity pair verbatim; the CLI never re-derives it.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Mapping, Tuple

from chorais.cli.error_formatter import format_cli_error_output
from chorais.cli.versioning_integration import CLIVersioningIntegration

# Default actor reference (aligned with the Mode A harness default persona).
DEFAULT_PERSONA_REFERENCE = "analyst@1.0.0"

# Canonical stage identifier for the CLI delegation ingress.
CLI_STAGE_ID = "cognition.cli"

REPO_ROOT = Path(__file__).resolve().parents[2]


# ============================================================================
# Runtime-backed context assembly (R7 Mode B responsibilities)
# ============================================================================


def build_runtime_hub() -> Any:
    """Build the runtime registry hub for the CLI ingress (R5/R7).

    Mirrors the proven ``workspace-overlays`` live pattern: workspace overlays
    from the current working directory. Actor resolution still falls back to
    the stdlib scope inside the single resolver path when the hub does not
    carry the requested actor.
    """
    from chorais.execution.discovery import RuntimeRegistryHubBuilder

    return (
        RuntimeRegistryHubBuilder()
        .with_workspace_overlays(workspace_roots=[str(Path.cwd().resolve())])
        .build()
    )


# ============================================================================
# Shared delegation core (R8: one cognition implementation, one bridge)
# ============================================================================


def run_cognition_delegation(
    *,
    query: str,
    actor_reference: str,
    provider: str = "",
    actor_type: str = "persona",
    execution_id: str = "",
    trace_id: str | None = None,
    runtime_hub: Any = None,
    repo_root: Path | None = None,
) -> Tuple[Any, Mapping[str, Any]]:
    """Execute one delegated cognitive actor through the ADR-0092 bridge.

    This is the single shared execution core for Mode B: both the query
    command and the file-ergonomics command route through it (R8).

    Returns the dematerialised ``DelegationResponse`` and the real NATOS
    delegation response envelope dict as received across the boundary.
    Failures are loud (contract validation, resolution, identity, echo).

    Note (recorded for DR-S7-1): the CLI ingress does not consult the
    authored ``DelegationProfile`` — DR-S3 ruled profile consultation for the
    workflow seam, where the authored PersonaIR is on-path. The CLI command
    is itself the explicit delegation request; policy consultation for this
    ingress is raised as a decision request in the S7 report.
    """
    from cognition.delegation import ActorType, DelegationRequest
    from cognition.engine.runtime import CognitionEngineRuntime
    from chorais.natos.execution_identity import compute_delegation_identity
    from chorais.runtime.persona_executor import PersonaExecutor

    execution_id = str(execution_id or "").strip()
    if not execution_id:
        # Seam parity (persona_executor.py: loud identity requirement).
        raise ValueError(
            "delegation requires a non-empty execution identity"
        )

    actor_type_value = str(actor_type or "persona").strip().lower()
    if actor_type_value not in ("persona", "cluster"):
        raise ValueError(
            "actor_type must be 'persona' or 'cluster' at the CLI entry "
            f"(got {actor_type_value!r}; arbiter actors remain deferred)"
        )

    counter = 1
    context_values: dict[str, Any] = {
        "execution_id": execution_id,
        "trace_id": trace_id,
    }
    execution_parameters: dict[str, Any] = {
        "requested_provider": provider,
    }
    identity = compute_delegation_identity(
        execution_id=execution_id,
        stage_id=CLI_STAGE_ID,
        actor_reference=actor_reference,
        actor_type=actor_type_value,
        context_values=context_values,
        execution_parameters=execution_parameters,
        delegation_counter=counter,
    )

    request = DelegationRequest(
        execution_id=execution_id,
        stage_id=CLI_STAGE_ID,
        actor_reference=actor_reference,
        actor_type=ActorType(actor_type_value),
        # Canonical task input, verbatim (DR-S6-2 lineage).
        query=query,
        context=context_values,
        runtime_metadata={
            "provider": provider,
            "delegation_counter": counter,
            "delegation_identity": identity,
        },
        # D-5: read-only governance envelope — the CLI carries none; memory
        # persistence activation is M.5 work (Ruling 11), so no references.
        governance_metadata={},
        memory_references=(),
        execution_parameters=execution_parameters,
    )

    envelope = PersonaExecutor._materialise_delegation_request(request)
    response_envelope = CognitionEngineRuntime().execute_delegation(
        envelope.to_dict(),
        repo_root=repo_root or REPO_ROOT,
        runtime_hub=runtime_hub if runtime_hub is not None else build_runtime_hub(),
    )
    response = PersonaExecutor._dematerialise_delegation_response(
        response_envelope, request
    )
    return response, response_envelope


# ============================================================================
# Output emission (live chorais CLI alignment)
# ============================================================================


def emit_delegation_response(
    response: Any,
    response_envelope: Mapping[str, Any],
    *,
    output_format: str = "json",
) -> None:
    """Emit the REAL delegation response envelope (no re-wrapping).

    json/yaml print the response envelope as received across the boundary;
    text prints minimal key=value lines in the Mode A harness style. No V2
    wrapping and no fabricated fragments (R1: one delegation representation).
    """
    fmt = str(output_format or "json")
    if fmt == "text":
        outputs = response.outputs
        output_value = outputs.get("output") if isinstance(outputs, Mapping) else None
        if not isinstance(output_value, str):
            output_value = json.dumps(outputs, sort_keys=True, default=str)
        print(f"execution_id={response.execution_id}")
        print(f"actor_reference={response.actor_reference}")
        print(f"output={output_value}")
        print(f"trace_hash={response_envelope.get('trace_hash', '')}")
        return
    if fmt == "yaml":
        try:
            import yaml

            print(yaml.dump(dict(response_envelope), default_flow_style=False, sort_keys=True))
            return
        except ImportError:
            # Run-path alignment: fall back to canonical JSON.
            pass
    print(json.dumps(dict(response_envelope), sort_keys=True, indent=2))


# ============================================================================
# Command handlers
# ============================================================================


def handle_cognition_run(
    args: argparse.Namespace, version_context: Any = None
) -> int:
    """Handle ``chorais cognition run <query>`` — delegated cognition."""
    try:
        vc = (
            version_context
            if version_context is not None
            else CLIVersioningIntegration.create_version_context(args)
        )
        cluster_reference = getattr(args, "cluster", None)
        response, response_envelope = run_cognition_delegation(
            query=args.query,
            actor_reference=cluster_reference if cluster_reference else args.persona,
            actor_type="cluster" if cluster_reference else "persona",
            provider=getattr(args, "provider", "") or "",
            execution_id=vc.execution_id,
            trace_id=vc.trace_id,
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
                stage_id="cli.cognition.run",
                context={"error_type": type(exc).__name__},
            )
        )
        return 1


def handle_cognition_inspect(args: argparse.Namespace) -> int:
    """Handle ``chorais cognition inspect`` — real registry inspection.

    Backed exclusively by the hub's own snapshot surfaces
    (``get_persona_snapshot`` / ``get_cluster_snapshot`` /
    ``get_provider_snapshot``); no fabricated registry data.
    """
    try:
        hub = build_runtime_hub()
        if args.artifact == "personas":
            snapshot = hub.get_persona_snapshot()
        elif args.artifact == "clusters":
            snapshot = hub.get_cluster_snapshot()
        else:
            snapshot = hub.get_provider_snapshot()
        print(json.dumps(dict(snapshot), sort_keys=True, indent=2))
        return 0
    except Exception as exc:
        print(
            format_cli_error_output(
                exc,
                stage_id="cli.cognition.inspect",
                context={
                    "error_type": type(exc).__name__,
                    "artifact": str(getattr(args, "artifact", "")),
                },
            )
        )
        return 1


def handle_cognition_command(
    args: argparse.Namespace, version_context: Any = None
) -> int:
    """Route ``chorais cognition`` subcommands (exit-code convention)."""
    if args.cognition_command == "run":
        return handle_cognition_run(args, version_context)
    if args.cognition_command == "inspect":
        return handle_cognition_inspect(args)
    print(
        format_cli_error_output(
            ValueError(f"unknown cognition subcommand: {args.cognition_command}"),
            stage_id="cli.cognition",
            context={"error_type": "ValueError"},
        )
    )
    return 1


# ============================================================================
# Registration (standard CLI setup)
# ============================================================================


def register_cognition_subcommand(subparsers: Any) -> argparse.ArgumentParser:
    """Register the ``cognition`` command group into the standard CLI setup.

    Called by ``chorais/cli/main.py::_build_parser``. The grammar carries the
    bridge-native semantics only: single-actor query execution (one actor per
    delegation — bridge granularity) and registry inspection.
    """
    cognition_parser = subparsers.add_parser(
        "cognition",
        help="Cognition engine operations via the ADR-0092 delegation bridge.",
        description=(
            "Chorais Cognition Mode (ADR-0092 Mode B): delegate cognitive "
            "actors through the Chorais↔Cognition delegation boundary.\n"
            "\n"
            "run      — delegate a query to a persona or cluster actor\n"
            "inspect  — inspect the registry surfaces cognition resolves against"
        ),
    )
    cognition_subparsers = cognition_parser.add_subparsers(
        dest="cognition_command", required=True
    )

    run_parser = cognition_subparsers.add_parser(
        "run",
        help="Delegate a query to a persona or cluster actor through the bridge.",
        description=(
            "Build a runtime-backed delegation request (Chorais-side identity), "
            "cross the ADR-0092 bridge to the cognition engine, and emit the "
            "real delegation response envelope."
        ),
    )
    run_parser.add_argument("query", help="Canonical task query for the delegated actor")
    actor_group = run_parser.add_mutually_exclusive_group()
    actor_group.add_argument(
        "--persona",
        default=DEFAULT_PERSONA_REFERENCE,
        help=(
            "Persona actor reference (name@version; default "
            f"{DEFAULT_PERSONA_REFERENCE}). One actor per delegation."
        ),
    )
    actor_group.add_argument(
        "--cluster",
        default=None,
        help=(
            "Cluster actor reference (name@version or path:manifest; Batch O "
            "O4 entry wiring / O1 route materialisation — accepted at the "
            "delegation entry and executed through the materialised cluster "
            "route; stdlib clusters declare no member personas and fail "
            "loudly at member resolution). Mutually exclusive with --persona."
        ),
    )
    run_parser.add_argument(
        "--provider",
        default="",
        help="Requested provider name (carried as an execution parameter)",
    )

    inspect_parser = cognition_subparsers.add_parser(
        "inspect",
        help="Inspect the registry surfaces cognition resolves against.",
        description=(
            "Real runtime-hub inspection: personas, clusters and providers as "
            "registered in the runtime registry hub."
        ),
    )
    inspect_parser.add_argument(
        "artifact",
        choices=["personas", "clusters", "providers"],
        help="Registry artifact to inspect",
    )

    return cognition_parser