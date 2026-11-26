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

Batch P P3 (authority: P-R5 P3 commencement + P-R6 D3/D4/Additional
Constraint; charter §6.3; DECOR-X.9.1): CLI persistence and trace retrieval.
The shared core gains the optional ``trace_collector`` out-parameter — when
provided, the engine's finalised deterministic trace is exported through the
engine's own public ``finalize`` API (trace flow remains authoritative and
centralised, P-R4 D1); absence of the collector (every non-CLI caller,
including ChorusExecutor) preserves the path exactly. The CLI handlers
persist the per-run trace artefact (the evidence object, D3) — by default
under ``outputs/traces/`` (the D4 dedicated runtime-output location; runtime
evidence ≠ test evidence; never under ``tests/results/``), with the optional
``--trace-out`` override for operator control — and
``chorais cognition trace --trace-hash <hash>`` retrieves a persisted
artefact by trace-hash identity, re-verifying the trace-hash ↔ trace-content
chains from the stored content before anything is emitted (Additional
Constraint: retrieval must be trace-hash-driven).

ECOS-D:5 supersession (authority: AD-ECOS-D-5-CS-01; certified-surface gate
satisfied): the prior D2 statement — "No CLI Mode B work and no transport
construction (D2 unchanged)" — is superseded for the handler layer.
``chorais cognition run --provider`` now constructs a real provider
transport at the handler-layer transport boundary
(``chorais.cli.provider_transport``) and invokes the installed provider
surface through the shared delegated-provider execution mechanism
(``chorais.runtime.delegated_provider``), with loud model resolution and
registry-availability gating. This module's shared core
(``run_cognition_delegation``) still constructs no transports; absence of
``provider_transport`` preserves the deterministic path byte-for-byte.
Installed-surface reachability remains P4's responsibility (D5).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping, Sequence, Tuple

from chorais.cli.error_formatter import format_cli_error_output
from chorais.cli.provider_transport import (
    CLI_STAGE_ID,
    activate_ollama_production_backend,
    build_cli_delegation_request,
    build_cli_provider_context,
    build_cli_provider_transport,
)
from chorais.cli.versioning_integration import CLIVersioningIntegration

# Default actor reference (aligned with the Mode A harness default persona).
# PC-2 (ADR-0151): references resolve against the exact declared version; the
# stdlib persona is declared as Analyst@1.0.
DEFAULT_PERSONA_REFERENCE = "Analyst@1.0"

# ECOS-D:5: CLI_STAGE_ID's home moved to chorais.cli.provider_transport (the
# handler-layer transport boundary); it is re-exported here for seam parity
# with every consumer that imports it from this module.

REPO_ROOT = Path(__file__).resolve().parents[2]


# ============================================================================
# Per-run trace evidence (Batch P P3 — CLI persistence & trace retrieval)
# ============================================================================

# D4 (P-R6): the default deterministic artefact location — a dedicated runtime
# output location, NOT under tests/results/ (governance/test artefacts). The
# repository carries no pre-existing outputs/ convention, so the D4 conceptual
# name is adopted; runtime evidence lives here and is distinct from test
# evidence (tests/results/, tracked).
# P4 (P-R7): the location root is the working directory (cwd-rooted, matching
# build_runtime_hub()'s cwd workspace-overlays convention) so an installed
# distribution writes runtime evidence beside the operator's working state
# instead of inside site-packages; the D4 location name is unchanged.
DEFAULT_TRACE_DIR = Path.cwd() / "outputs" / "traces"
TRACE_ARTEFACT_KIND = "cognition_run_trace"
TRACE_ARTEFACT_VERSION = 1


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
    from chorais.execution.admission import RuntimeRegistryHubBuilder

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
    provider_transport: Any = None,
    delegation_request: Any = None,
    actor_type: str = "persona",
    execution_id: str = "",
    trace_id: str | None = None,
    runtime_hub: Any = None,
    repo_root: Path | None = None,
    trace_collector: dict[str, Any] | None = None,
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

    Batch P P2 (authority: P-R3 commencement + P-R4 D1/D2; P-S2/A3.2;
    DECOR-X.9.1; charter §6.2): the shared core carries the optional
    host-owned ``provider_transport`` across the bridge following the
    existing transport-carrying precedent
    (``PersonaExecutor._invoke_cognition_delegation``). Absence of transport
    preserves the deterministic path; presence of transport enables the
    provider-backed governed route within the existing authoritative
    pipeline. ECOS-D:5 (authority: AD-ECOS-D-5-CS-01) supersedes the prior
    D2 statement for the handler layer: ``chorais cognition run --provider``
    constructs the transport at the handler-layer boundary
    (``chorais.cli.provider_transport``) and may pass the pre-built
    ``delegation_request`` so the transport closure and this core share one
    delegation identity. This core still constructs no transports; absence
    of ``provider_transport``/``delegation_request`` preserves the
    deterministic path byte-for-byte.

    Batch P P3 (authority: P-R5 P3 commencement + P-R6 D3/D4 + Additional
    Constraint; charter §6.3; DECOR-X.9.1): the core gains the optional
    ``trace_collector`` out-parameter — when provided, the engine's finalised
    deterministic trace is exported through the engine's own public
    ``finalize`` API for CLI-side per-run evidence persistence (D3: the
    artefact is the evidence object). Trace flow remains authoritative and
    centralised (P-R4 D1); the collector only reads. Absence of the collector
    (every non-CLI caller, including ChorusExecutor) preserves the path
    exactly — the response and envelope are identical with and without it.
    """
    from cognition.engine.runtime import CognitionEngineRuntime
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

    if delegation_request is None:
        # ECOS-D:5: request construction lives in the handler-layer boundary
        # module (chorais.cli.provider_transport) so a handler-built request
        # and this core's request are identical by construction (one identity
        # source). The guards above already validated identity/actor_type;
        # build_cli_delegation_request re-validates them idempotently.
        request = build_cli_delegation_request(
            query=query,
            actor_reference=actor_reference,
            provider=provider,
            actor_type=actor_type_value,
            execution_id=execution_id,
            trace_id=trace_id,
        )
    else:
        # ECOS-D:5 (AD-ECOS-D-5-CS-01): the handler layer pre-builds the
        # request and passes the same object to the transport closure and
        # this core.
        request = delegation_request

    envelope = PersonaExecutor._materialise_delegation_request(request)
    runtime = CognitionEngineRuntime()
    response_envelope = runtime.execute_delegation(
        envelope.to_dict(),
        repo_root=repo_root or REPO_ROOT,
        runtime_hub=runtime_hub if runtime_hub is not None else build_runtime_hub(),
        provider_transport=provider_transport,
    )
    response = PersonaExecutor._dematerialise_delegation_response(
        response_envelope, request
    )
    if trace_collector is not None:
        # P3 (D3): export the engine's finalised deterministic trace through
        # the engine's own public finalize API — trace flow remains
        # authoritative and centralised (P-R4 D1); the collector only reads.
        _export_engine_trace(runtime, execution_id, trace_collector)
    return response, response_envelope


# ============================================================================
# Per-run trace evidence persistence & retrieval (Batch P P3; D3/D4 +
# Additional Constraint — retrieval is trace-hash-driven)
# ============================================================================


def _canonicalize_trace_payload(value: Any) -> Any:
    """Mirror of ``DeterministicTraceEngine._canonicalize`` (engine.py L131–138).

    Sorted-dict canonicalisation with tuples collapsed to lists — applied to
    exported event payloads so the stored content hashes exactly as the
    engine's canonical stream does.
    """
    if isinstance(value, Mapping):
        return {
            str(k): _canonicalize_trace_payload(value[k])
            for k in sorted(value.keys(), key=str)
        }
    if isinstance(value, list):
        return [_canonicalize_trace_payload(v) for v in value]
    if isinstance(value, tuple):
        return [_canonicalize_trace_payload(v) for v in value]
    return value


def _export_engine_trace(
    runtime: Any, execution_id: str, collector: dict[str, Any]
) -> None:
    """Export the engine's finalised deterministic trace into ``collector``.

    Reads through the engine's own public ``finalize`` API (pure: the same
    events re-finalise to the same canonical hash — the orchestrator already
    finalised once inside ``execute``). The exported event shape mirrors
    ``DeterministicTraceEngine.finalize``'s canonical stream exactly
    (cognition/trace/engine.py L93–105).
    """
    trace = runtime.trace.finalize(execution_id)
    collector["execution_id"] = trace.execution_id
    collector["canonical_hash"] = trace.canonical_hash
    collector["events"] = [
        {
            "event_index": event.event_index,
            "stage": event.stage,
            "subsystem": event.subsystem,
            "event_type": event.event_type,
            "payload": _canonicalize_trace_payload(event.payload),
            "determinism_hash": event.determinism_hash,
        }
        for event in trace.events
    ]


def _engine_stream_hash(events: Sequence[Mapping[str, Any]]) -> str:
    """Recompute the engine trace canonical hash from exported event content.

    Mirrors ``DeterministicTraceEngine.finalize``'s canonical-stream hashing
    (cognition/trace/engine.py L93–105) so stored content can be re-verified
    against the engine trace hash at retrieval time.
    """
    canonical_stream = [
        {
            "event_index": event["event_index"],
            "stage": event["stage"],
            "subsystem": event["subsystem"],
            "event_type": event["event_type"],
            "payload": _canonicalize_trace_payload(event["payload"]),
            "determinism_hash": event["determinism_hash"],
        }
        for event in events
    ]
    stream_json = json.dumps(canonical_stream, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(stream_json.encode("utf-8")).hexdigest()


def _verify_envelope_chain(response_envelope: Mapping[str, Any]) -> bool:
    """Recompute the envelope chain: sha256(canonical payload json) == trace_hash.

    Mirrors ``CognitionEngineRuntime._delegation_response_envelope``
    (cognition/engine/runtime.py) exactly — default JSON separators,
    ``default=str`` — so the envelope's trace hash is provably the hash of
    its own payload content.
    """
    recorded = str(response_envelope.get("trace_hash", "") or "")
    if not recorded:
        return False
    payload = response_envelope.get("payload")
    recomputed = hashlib.sha256(
        json.dumps(payload, sort_keys=True, default=str).encode()
    ).hexdigest()
    return recomputed == recorded


def _engine_trace_reference(payload: Any) -> str:
    """The engine trace reference carried on the response (``payload.traces``)."""
    payload_traces = payload.get("traces") if isinstance(payload, Mapping) else None
    if isinstance(payload_traces, (list, tuple)):
        for entry in payload_traces:
            if isinstance(entry, str) and entry.strip():
                return entry.strip()
    return ""


def persist_run_trace_artefact(
    response_envelope: Mapping[str, Any],
    *,
    execution_id: str,
    actor_reference: str,
    actor_type: str,
    engine_trace: Mapping[str, Any] | None,
    out_path: str | Path | None = None,
) -> Path:
    """Persist the per-run trace evidence object (Batch P P3; D3/D4).

    The artefact is the evidence object (D3): the REAL delegation response
    envelope as received across the boundary (R1 — no re-wrapping) plus the
    engine's finalised deterministic trace content, with both trace-hash ↔
    trace-content chains verified from the content itself at write time.
    A chain that does not hold fails loudly — nothing is persisted as
    evidence unverified (Additional Constraint; governance posture: never
    silently).)

    Default location (D4): ``DEFAULT_TRACE_DIR/<execution_id>.json`` — works
    without additional arguments; ``out_path`` (the ``--trace-out`` flag)
    overrides for operator control. Runtime evidence is written here — never
    under ``tests/results/`` (D4: those are governance/test artefacts);
    runtime evidence ≠ test evidence.
    """
    safe_execution_id = str(execution_id or "").strip()
    if (
        not safe_execution_id
        or "/" in safe_execution_id
        or "\\" in safe_execution_id
        or safe_execution_id in (".", "..")
        or Path(safe_execution_id).name != safe_execution_id
    ):
        raise ValueError(
            "trace artefact persistence requires a path-safe non-empty "
            f"execution id (got {execution_id!r})"
        )

    if not _verify_envelope_chain(response_envelope):
        raise ValueError(
            "response-envelope trace chain does not verify: "
            "sha256(canonical payload json) != envelope trace_hash — the "
            "trace-hash ↔ trace-content chain must hold before persistence"
        )

    payload = response_envelope.get("payload")
    engine_trace_hash = _engine_trace_reference(payload)

    events: list[dict[str, Any]] = []
    engine_canonical_hash = ""
    if engine_trace is not None:
        engine_canonical_hash = str(engine_trace.get("canonical_hash", "") or "")
        raw_events = engine_trace.get("events", [])
        if isinstance(raw_events, (list, tuple)):
            events = [
                dict(event) for event in raw_events if isinstance(event, Mapping)
            ]

    engine_chain_present = bool(engine_trace_hash)
    engine_chain_verified: bool | None = None
    if engine_chain_present:
        recomputed = _engine_stream_hash(events) if events else ""
        engine_chain_verified = bool(
            events
            and engine_canonical_hash == engine_trace_hash
            and recomputed == engine_trace_hash
        )
        if not engine_chain_verified:
            raise ValueError(
                "engine trace chain does not verify: the finalised deterministic "
                "trace content does not hash to the engine trace reference "
                "carried on the response — the trace-hash ↔ trace-content "
                "chain must hold before persistence"
            )

    artefact: dict[str, Any] = {
        "artefact_kind": TRACE_ARTEFACT_KIND,
        "artefact_version": TRACE_ARTEFACT_VERSION,
        "execution_id": safe_execution_id,
        "actor_reference": str(actor_reference),
        "actor_type": str(actor_type),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "trace_hashes": {
            "envelope_trace_hash": str(response_envelope.get("trace_hash", "") or ""),
            "engine_trace_hash": engine_trace_hash,
        },
        "chain": {
            "envelope_chain": {
                "present": True,
                "verified": True,
                "mechanism": (
                    "sha256(json.dumps(response_envelope.payload, sort_keys=True, "
                    "default=str)) == response_envelope.trace_hash "
                    "(cognition/engine/runtime.py _delegation_response_envelope)"
                ),
            },
            "engine_chain": {
                "present": engine_chain_present,
                "verified": engine_chain_verified,
                "mechanism": (
                    "sha256(canonical event stream json) == engine trace hash "
                    "(cognition/trace/engine.py DeterministicTraceEngine.finalize)"
                ),
            },
        },
        "response_envelope": dict(response_envelope),
        "engine_trace": {
            "canonical_hash": engine_canonical_hash,
            "events": events,
        },
    }

    destination = (
        Path(out_path)
        if out_path is not None
        else DEFAULT_TRACE_DIR / f"{safe_execution_id}.json"
    )
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        json.dumps(artefact, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return destination


def _verify_artefact_chains(artefact: Mapping[str, Any]) -> None:
    """Re-verify both recorded chains from the stored content (loud on breakage).

    The recorded ``chain`` booleans are NEVER trusted at retrieval: both
    chains are recomputed from the stored response envelope and stored event
    content. The engine chain additionally must agree with the reference
    carried on the stored response — the full trace-hash ↔ trace-content
    chain, end to end.
    """
    envelope = artefact.get("response_envelope")
    if not isinstance(envelope, Mapping) or not _verify_envelope_chain(envelope):
        raise ValueError(
            "retrieval refused: the stored response-envelope trace chain does "
            "not verify against the stored content — the trace-hash ↔ "
            "trace-content chain is broken and content is never emitted "
            "unverified"
        )
    hashes = artefact.get("trace_hashes")
    engine_hash = (
        str(hashes.get("engine_trace_hash", "") or "")
        if isinstance(hashes, Mapping)
        else ""
    )
    if not engine_hash:
        return
    payload = envelope.get("payload")
    referenced = _engine_trace_reference(payload)
    if referenced and referenced != engine_hash:
        raise ValueError(
            "retrieval refused: the stored engine trace hash disagrees with "
            "the trace reference carried on the stored response — the "
            "trace-hash ↔ trace-content chain is broken and content is never "
            "emitted unverified"
        )
    engine_trace = artefact.get("engine_trace")
    events = (
        engine_trace.get("events", [])
        if isinstance(engine_trace, Mapping)
        else []
    )
    recomputed = _engine_stream_hash(events) if events else ""
    if not events or recomputed != engine_hash:
        raise ValueError(
            "retrieval refused: the stored engine trace chain does not verify "
            "against the stored event content — the trace-hash ↔ trace-content "
            "chain is broken and content is never emitted unverified"
        )


def retrieve_run_trace_artefact(
    *, trace_hash: str, trace_root: str | Path | None = None
) -> Tuple[Path, dict[str, Any]]:
    """Retrieve one persisted per-run trace artefact by trace-hash identity.

    Retrieval is trace-hash-driven (Additional Constraint, P-R6): the hash is
    matched against each artefact's recorded engine trace hash and
    response-envelope trace hash. Chains are re-verified from the stored
    content before the artefact is returned; no match, ambiguity, or a
    broken chain fails loudly (ambiguity is never silently resolved).
    """
    requested = str(trace_hash or "").strip()
    if not requested:
        raise ValueError(
            "trace retrieval requires a non-empty --trace-hash "
            "(retrieval is trace-hash-driven)"
        )
    root = Path(trace_root) if trace_root is not None else DEFAULT_TRACE_DIR
    if not root.is_dir():
        raise ValueError(f"trace artefact store not found: {root}")
    matches: list[tuple[Path, dict[str, Any]]] = []
    for path in sorted(root.glob("*.json")):
        try:
            candidate = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if (
            not isinstance(candidate, Mapping)
            or candidate.get("artefact_kind") != TRACE_ARTEFACT_KIND
        ):
            continue
        hashes = candidate.get("trace_hashes")
        if not isinstance(hashes, Mapping):
            continue
        if requested in (
            str(hashes.get("engine_trace_hash", "") or ""),
            str(hashes.get("envelope_trace_hash", "") or ""),
        ):
            matches.append((path, dict(candidate)))
    if not matches:
        raise ValueError(
            f"no persisted trace artefact matches trace-hash {requested!r} "
            f"under {root}"
        )
    if len(matches) > 1:
        listed = ", ".join(str(path) for path, _ in matches)
        raise ValueError(
            f"trace-hash {requested!r} matches multiple persisted artefacts "
            f"({listed}) — ambiguity is never silently resolved"
        )
    path, artefact = matches[0]
    _verify_artefact_chains(artefact)
    return path, artefact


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
    """Handle ``chorais cognition run <query>`` — delegated cognition.

    P3 (D3/D4): the per-run trace artefact (the evidence object) is persisted
    before emission — by default at the deterministic default location, or
    the ``--trace-out`` path when given. A persistence or chain failure fails
    loudly through the standard CLI error surface.
    """
    try:
        vc = (
            version_context
            if version_context is not None
            else CLIVersioningIntegration.create_version_context(args)
        )
        cluster_reference = getattr(args, "cluster", None)
        actor_reference = cluster_reference if cluster_reference else args.persona
        actor_type = "cluster" if cluster_reference else "persona"
        trace_collector: dict[str, Any] = {}
        # ECOS-D:5 (AD-ECOS-D-5-CS-01): handler-layer provider transport
        # construction. With --provider unset, core_kwargs is exactly the
        # pre-ECOS-D:5 call — the deterministic path is unchanged
        # byte-for-byte. With --provider set, the handler builds the real
        # runtime hub, the delegation request (one identity source shared
        # with the core), the real execution context and the transport
        # (loud resolution gates: model required, registry availability
        # checked) and passes all three across the seam.
        provider_name = (getattr(args, "provider", "") or "").strip()
        model_name = (getattr(args, "model", "") or "").strip()
        if model_name and not provider_name:
            raise ValueError(
                "--model requires --provider: model selection parameterises "
                "an explicitly requested provider invocation (loud "
                "resolution; no silent default)"
            )
        core_kwargs: dict[str, Any] = {
            "query": args.query,
            "actor_reference": actor_reference,
            "actor_type": actor_type,
            "provider": provider_name,
            "execution_id": vc.execution_id,
            "trace_id": vc.trace_id,
            "trace_collector": trace_collector,
        }
        if provider_name:
            hub = build_runtime_hub()
            if provider_name == "ollama":
                # AD2-WP2 (ALPHA-DEMO:2): opt-in production-transport
                # activation for the DP-7 provider route. Loud failure when
                # CHORAIS_OLLAMA_ENDPOINT is absent; every other provider
                # name keeps the unchanged registry-availability gate.
                activate_ollama_production_backend(hub)
            delegation_request = build_cli_delegation_request(
                query=args.query,
                actor_reference=actor_reference,
                provider=provider_name,
                actor_type=actor_type,
                execution_id=vc.execution_id,
                trace_id=vc.trace_id,
            )
            provider_context = build_cli_provider_context(
                hub,
                execution_id=vc.execution_id,
                actor_reference=actor_reference,
                actor_type=actor_type,
            )
            transport = build_cli_provider_transport(
                provider_name=provider_name,
                model_name=model_name,
                request=delegation_request,
                context=provider_context,
            )
            core_kwargs["runtime_hub"] = hub
            core_kwargs["provider_transport"] = transport
            core_kwargs["delegation_request"] = delegation_request
        response, response_envelope = run_cognition_delegation(**core_kwargs)
        persist_run_trace_artefact(
            response_envelope,
            execution_id=vc.execution_id,
            actor_reference=actor_reference,
            actor_type=actor_type,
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
                stage_id="cli.cognition.run",
                context={"error_type": type(exc).__name__},
            )
        )
        return 1


def _augment_snapshot_with_stdlib_scope(snapshot: Mapping[str, Any], kind: str) -> dict[str, Any]:
    """Annotate a category snapshot with the stdlib resolution scope (R-06).

    The CLI hub is built from workspace overlays only; actor resolution
    falls back to the stdlib scope inside the single resolver path at
    execution time (cognition run resolves e.g. ``analyst@1.0.0`` there).
    Reporting ``entry_count: 0`` without that scope tells the operator no
    personas/clusters are resolvable, which contradicts observed execution.
    The augmentation is additive and truthful: hub entries and stdlib scope
    entries are reported separately with explicit source labels; nothing is
    folded together and nothing is invented.
    """
    augmented = json.loads(json.dumps(dict(snapshot)))  # deep copy — do not mutate the hub's cached snapshot
    payload = augmented.get("payload")
    if not isinstance(payload, dict):
        return augmented
    entries: list[dict[str, Any]] = []
    scope_error: str | None = None
    try:
        from cognition.registry.resolve import _load_stdlib_registry

        registry = _load_stdlib_registry(repo_root=REPO_ROOT)
        pool = registry.personas if kind == "persona" else registry.clusters
        entries = [
            {"id": key, "source": "stdlib"} for key in sorted(pool)
        ]
    except FileNotFoundError as exc:
        scope_error = str(exc)
    except Exception as exc:  # truthful degradation, never fabricated state
        scope_error = f"{type(exc).__name__}: {exc}"
    payload["stdlib_scope"] = {
        "entry_count": len(entries),
        "entries": entries,
        **({"error": scope_error} if scope_error else {}),
    }
    payload["resolution_note"] = (
        "entry_count reflects hub-registered entries only. Execution resolves "
        "actors via the single resolver path (hub first, stdlib fallback); "
        "stdlib_scope lists the stdlib actors that fallback can resolve."
    )
    return augmented


def handle_cognition_inspect(args: argparse.Namespace) -> int:
    """Handle ``chorais cognition inspect`` — real registry inspection.

    Backed exclusively by the hub's own snapshot surfaces
    (``get_persona_snapshot`` / ``get_cluster_snapshot`` /
    ``get_provider_snapshot``); no fabricated registry data.

    AL5-WP2 (DEMO-AL:5, R-06): personas and clusters are additionally
    annotated with the stdlib resolution scope that the single resolver
    path actually uses at execution time, so the inspect surface reflects
    the executing actor source instead of contradicting it.
    """
    try:
        hub = build_runtime_hub()
        if args.artifact == "personas":
            snapshot = _augment_snapshot_with_stdlib_scope(
                hub.get_persona_snapshot(), kind="persona"
            )
        elif args.artifact == "clusters":
            snapshot = _augment_snapshot_with_stdlib_scope(
                hub.get_cluster_snapshot(), kind="cluster"
            )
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


def handle_cognition_trace(args: argparse.Namespace) -> int:
    """Handle ``chorais cognition trace`` — trace-hash-driven evidence retrieval.

    Batch P P3 (P-R6 D3 + Additional Constraint): the flag is the retrieval
    mechanism, the artefact is the evidence object. Retrieval is driven by
    trace-hash identity; both recorded chains are re-verified from the stored
    content before anything is emitted. No match, ambiguity, or a broken
    chain fails loudly through the standard CLI error surface.
    """
    try:
        source_path, artefact = retrieve_run_trace_artefact(
            trace_hash=args.trace_hash,
            trace_root=getattr(args, "trace_root", None),
        )
        emitted = dict(artefact)
        emitted["retrieval"] = {
            "source_path": str(source_path),
            "verified_at_retrieval": True,
            "retrieved_at": datetime.now(timezone.utc).isoformat(),
        }
        fmt = str(getattr(args, "output_format", "json") or "json")
        if fmt == "text":
            chain = artefact.get("chain", {})
            envelope_chain = chain.get("envelope_chain", {})
            engine_chain = chain.get("engine_chain", {})
            engine_trace = artefact.get("engine_trace", {})
            events = (
                engine_trace.get("events", [])
                if isinstance(engine_trace, Mapping)
                else []
            )
            trace_hashes = artefact.get("trace_hashes", {})
            print(f"artefact_kind={artefact.get('artefact_kind', '')}")
            print(f"source_path={source_path}")
            print(f"execution_id={artefact.get('execution_id', '')}")
            print(f"actor_reference={artefact.get('actor_reference', '')}")
            print(f"actor_type={artefact.get('actor_type', '')}")
            print(
                f"envelope_trace_hash={trace_hashes.get('envelope_trace_hash', '') if isinstance(trace_hashes, Mapping) else ''}"
            )
            print(
                f"engine_trace_hash={trace_hashes.get('engine_trace_hash', '') if isinstance(trace_hashes, Mapping) else ''}"
            )
            print(
                f"chain_envelope={'VERIFIED' if envelope_chain.get('verified') else 'BROKEN'}"
            )
            engine_state = (
                "NOT_PRESENT"
                if not engine_chain.get("present")
                else ("VERIFIED" if engine_chain.get("verified") else "BROKEN")
            )
            print(f"chain_engine={engine_state}")
            print(f"engine_events={len(events)}")
            for event in events:
                print(
                    f"event[{int(event['event_index']):04d}] stage={event['stage']} "
                    f"subsystem={event['subsystem']} type={event['event_type']} "
                    f"determinism_hash={event['determinism_hash']}"
                )
            return 0
        if fmt == "yaml":
            try:
                import yaml

                print(yaml.dump(emitted, default_flow_style=False, sort_keys=True))
                return 0
            except ImportError:
                # Run-path alignment: fall back to canonical JSON.
                pass
        print(json.dumps(emitted, sort_keys=True, indent=2))
        return 0
    except Exception as exc:
        print(
            format_cli_error_output(
                exc,
                stage_id="cli.cognition.trace",
                context={
                    "error_type": type(exc).__name__,
                    "trace_hash": str(getattr(args, "trace_hash", "")),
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
    if args.cognition_command == "trace":
        return handle_cognition_trace(args)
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
    run_parser.add_argument(
        "--model",
        default="",
        help=(
            "Model name for the --provider invocation (ECOS-D:5: required "
            "with --provider — loud resolution, no silent default; fails "
            "loudly when given without --provider)"
        ),
    )
    run_parser.add_argument(
        "--trace-out",
        default=None,
        help=(
            "Optional user-specified path for the per-run trace artefact "
            "(default: the artefact is written by default to "
            "<repo>/outputs/traces/<execution_id>.json — Batch P P3; runtime "
            "evidence, never under tests/results/)"
        ),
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

    trace_parser = cognition_subparsers.add_parser(
        "trace",
        help="Retrieve a persisted per-run trace artefact by trace-hash identity.",
        description=(
            "Trace-hash-driven retrieval of persisted per-run cognition trace "
            "evidence (Batch P P3): locates the artefact whose recorded engine "
            "trace hash or response-envelope trace hash matches --trace-hash, "
            "re-verifies the trace-hash ↔ trace-content chains from the stored "
            "content, and emits the evidence. No match, ambiguity, or a broken "
            "chain fails loudly."
        ),
    )
    trace_parser.add_argument(
        "--trace-hash",
        required=True,
        help=(
            "Trace hash driving retrieval (the engine trace canonical hash "
            "carried in payload.traces, or the response-envelope trace hash)"
        ),
    )
    trace_parser.add_argument(
        "--trace-root",
        default=None,
        help="Artefact-store root (default: <repo>/outputs/traces)",
    )

    return cognition_parser