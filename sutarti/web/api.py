"""
Sutarti HTTP API wrapper - exposes Sutarti runtime via REST endpoints.

Provides:
- /api/execute - Run Chord files or persona-based execution
- /api/health - Health check
- /api/ready - Readiness probe
- /api/registry/local - Local registry access
- /api/registry/distributed - Distributed registry access
- /api/registry/export - Export registry
- /api/registry/merge - Merge registry from peer
- /api/observe - Observability events
- /api/telemetry/summary - Truthful telemetry aggregation from runtime state
- /api/mesh/topology - Runtime-derived truthful topology (AL4-WP-4)
- /api/performance/summary - Evidence-based performance summary (AL4-WP-5)
- /api/presence - Mesh node presence
- /api/cluster/join - Join mesh
- /api/cluster/leave - Leave mesh
"""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any
from fastapi import Depends, FastAPI, HTTPException, Request, Response, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sutarti.web.error_formatter import raise_api_error
from pydantic import BaseModel
import json
from datetime import datetime, timezone
import uuid

from ..runtime.core import SutartiRuntime, RuntimeMode, HealthStatus
from .governance import GovernanceSurface, evidence_map
from .performance import build_performance_evidence
from .telemetry import build_telemetry_summary
from .topology import build_topology

# AL3-WP-2 (DEMO-AL:3, A-2): the four HITL-2 WebSocket channels
# (/ws/presence, /ws/observability, /ws/registry, /ws/cluster) and their
# handler module (sutarti/web/websocket_handlers.py) were ARCHIVED under
# Q1 (AD-AL3-WP1-REVIEW-01): no runtime producer and no strategic consumer
# existed. Estate: archive/DEMO-ALIGNMENT/sutarti/web/websocket_handlers.py
# (restoration instructions in AL3-WP2-ARCHIVE-REGISTER.md). /ws/live — the
# governed live channel with real runtime producers and subscription RBAC —
# is retained.


# ========== Actor catalogs (Presence ask surface) ==========

def list_stdlib_personas() -> list[dict[str, Any]]:
    """Enumerate the stdlib persona catalog for the Personas ask surface.

    Uses the same stdlib registry loader the single resolver path (R5) uses,
    so every listed reference is resolvable by ``/api/execute`` — the catalog
    is never broader than what execution can actually delegate (AP-1).
    """
    from cognition.registry.resolve import _load_stdlib_registry
    from chorais.cli.cognition_integration import REPO_ROOT

    registry = _load_stdlib_registry(repo_root=REPO_ROOT)
    entries: list[dict[str, Any]] = []
    for key in sorted(registry.personas):
        artifact = registry.get_persona(key)
        name_part, _, version_part = key.rpartition("@")
        namespace, _, _local = name_part.partition(".")
        display = getattr(artifact, "name", None) or _local
        entries.append(
            {
                "reference": key,
                "name": str(display),
                "namespace": namespace,
                "version": version_part,
            }
        )
    return entries


def registry_inspect() -> dict[str, Any]:
    """Replicate ``chorais registry inspect`` output against the running workspace.

    Sutarti runs with cwd at the repo root, so loading with workspace_roots=[cwd]
    yields exactly the CLI's view of the merged registry (stdlib + workspace +
    plugins). Keys match the CLI result verbatim for drop-in equivalence.
    """
    from pathlib import Path

    from chorais.cli.registry_loader import load_registry

    loader = load_registry(workspace_roots=[str(Path.cwd())])
    entries_by_namespace: dict[str, list[dict[str, Any]]] = {}
    for namespace in ("stdlib", "workspace", "plugins"):
        ns_entries = loader.get_entries_by_namespace(namespace)
        if ns_entries:
            entries_by_namespace[namespace] = [e.to_dict() for e in ns_entries]
    return {
        "registry_type": "local",
        "total_entries": len(loader.get_all_entries()),
        "summary": loader.get_summary(),
        "entries_by_namespace": entries_by_namespace,
    }


def plugin_catalogue() -> dict[str, Any]:
    """Registry-derived plugin catalogue (DEMO-AL:1-P6-OPEN-01 D-2).

    Derived exclusively from the merged registry's ``plugins`` namespace —
    the same load that powers ``/api/registry/inspect`` (Registry State,
    P6-AC-1). The origin has NO plugin-runtime state (no UI service, health,
    or hot-reload surface), so no such field is asserted for any plugin:
    absent truth is omitted, never synthesised (DA-P1).
    """
    from pathlib import Path

    from chorais.cli.registry_loader import load_registry

    loader = load_registry(workspace_roots=[str(Path.cwd())])
    plugins = [e.to_dict() for e in loader.get_entries_by_namespace("plugins")]
    return {
        "source": "registry",
        "count": len(plugins),
        "plugins": plugins,
    }


def list_declared_clusters() -> list[dict[str, Any]]:
    """Enumerate declared cluster manifests with member personas.

    Only manifests declaring non-empty ``persona_ids`` are listed: stdlib
    clusters declare no membership and fail loudly at member resolution, so
    they are not offered as runnable. Scanned cwd-rooted ``clusters/`` (the
    workspace-overlay convention matching ``build_runtime_hub``).
    """
    entries: list[dict[str, Any]] = []
    base = Path.cwd() / "clusters"
    if not base.is_dir():
        return entries
    for manifest in sorted(base.glob("*.json")):
        try:
            payload = json.loads(manifest.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(payload, dict):
            continue
        members = payload.get("persona_ids")
        if not isinstance(members, list) or not members:
            continue
        cluster_id = str(payload.get("cluster_id") or manifest.stem)
        entries.append(
            {
                "reference": f"path:clusters/{manifest.name}",
                "id": cluster_id,
                "name": cluster_id,
                "version": str(payload.get("version") or "1.0.0"),
                "members": [str(member) for member in members],
                "description": str(payload.get("description") or ""),
            }
        )
    return entries


# ========== WS-9 A-1: demonstration Chord fixture discovery ==========

# WS-9 A-1 (AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-
# IMPLEMENTATION-COMMISSION-01): the server-side allow-list of approved
# demonstration Chord fixtures. Every entry is an existing, tracked fixture;
# nothing is uploaded and no client-supplied path is ever resolved — the
# browser can only select an identifier from THIS list, and only the listed
# relative path is ever opened. Entries whose file is absent from the serving
# workspace are omitted truthfully: the catalog is never broader than what
# execution can actually run (AP-1). Fixture identities were verified through
# the accepted production bootstrap (``chord.bootstrap.run_chord.run_chord_file``):
# the golden corpus executes deterministically with no provider, the
# breakthrough fixture raises the documented fail-closed Ollama governance
# refusal when CHORAIS_OLLAMA_ENDPOINT is unset, and the dark corpus fixture
# fails closed at lowering with a canonical ChordIRError.
DEMO_CHORD_FIXTURE_ALLOWLIST: tuple[tuple[str, str, str, str], ...] = (
    (
        "tests/fixtures/chorus/minimal.chord",
        "minimal.chord",
        "golden",
        "Minimal deterministic Chord execution through the canonical production bootstrap.",
    ),
    (
        "tests/fixtures/cluster/ws6a_cluster_execution.chord",
        "ws6a_cluster_execution.chord",
        "cluster",
        "Accepted WS6-A cluster execution with member attribution.",
    ),
    (
        "tests/fixtures/cluster/ws6b_cluster_three_member.chord",
        "ws6b_cluster_three_member.chord",
        "cluster",
        "Three-member deterministic arbitration with non-selected contribution preservation (WS6-B).",
    ),
    (
        "tests/fixtures/cluster/ws6a_cluster_execution_live.chord",
        "ws6a_cluster_execution.chord (live)",
        "cluster",
        "Live-variant of ws6a_cluster_execution.chord: declared 'ollama' provider and member questions carry the demo question (inputs.query). Requires CHORAIS_OLLAMA_ENDPOINT (fail-closed refusal when unset) and a non-empty demo question; sends the declared model verbatim.",
    ),
    (
        "tests/fixtures/cluster/ws6b_cluster_three_member_live.chord",
        "ws6b_cluster_three_member.chord (live)",
        "cluster",
        "Live-variant of ws6b_cluster_three_member.chord: declared 'ollama' provider and member questions carry the demo question (inputs.query). Requires CHORAIS_OLLAMA_ENDPOINT (fail-closed refusal when unset) and a non-empty demo question; sends the declared model verbatim.",
    ),
    (
        "tests/fixtures/cluster/ws6d_cluster_cce_live.chord",
        "ws6d_cluster_cce_live.chord (live)",
        "cluster",
        "Live-variant cluster exercising CCE ranking arbitration (WS6-D D4b): members emit typed verdict/score documents, ranking policy highest_rank_to_typed_decision, fail-explicit conflict resolution. Requires CHORAIS_OLLAMA_ENDPOINT (fail-closed refusal when unset) and a non-empty demo question; non-convergence is presented truthfully.",
    ),
    (
        "tests/fixtures/cluster/ws6d_cluster_cce_live_guided.chord",
        "ws6d_cluster_cce_live_guided.chord (live)",
        "cluster",
        "Guided-rubric variant of ws6d_cluster_cce_live.chord: identical CCE ranking machinery, but member io_schema fields carry authored rubric descriptions (commit to one of democracy/technocracy/undecided; justify any neutral score). The rubric reaches the model via the verbatim WS5-C prompt instruction; the native wire format stays shape-only. Preserves the unguided sibling as a like-for-like control. Requires CHORAIS_OLLAMA_ENDPOINT (fail-closed refusal when unset) and a non-empty demo question; divergence or non-convergence is presented truthfully under fail_explicit.",
    ),
    (
        "tests/fixtures/cluster/ws6d_cluster_cce_live_stdlib.chord",
        "ws6d_cluster_cce_live_stdlib.chord (live)",
        "cluster",
        "Standard-library-mirror variant of ws6d_cluster_cce_live_guided.chord: identical CCE ranking machinery, but the member personas mirror the standard-library Analyst@1.0 (deductive, weighted, can_score) and DevilsAdvocate@1.0 (adversarial, pass_through) cognition verbatim as local declarations (true uses-inclusion of std-lib personas is not available on the current lowering contract; recorded as a future concern). Config customisation is confined to persona-distinct CCE rubric io_schemas (verdict/score/grounds, each persona's rubric written in its own voice) — the only per-member prompt lever inside a fixture. Tests whether distinct member prompts break the identical-hedge 0.5/neutral tie. Requires CHORAIS_OLLAMA_ENDPOINT (fail-closed refusal when unset) and a non-empty demo question; divergence or non-convergence is presented truthfully under fail_explicit.",
    ),
    (
        "tests/fixtures/cluster/ws6d_cluster_both_live.chord",
        "ws6d_cluster_both_live.chord (live)",
        "cluster",
        "Live-variant cluster combining Equal-Voice weighted majority (Analyst weight 2, Skeptic weight 1, dissent veto) with CCE ranking arbitration (WS6-D both-mode). Requires CHORAIS_OLLAMA_ENDPOINT (fail-closed refusal when unset) and a non-empty demo question; non-convergence is presented truthfully.",
    ),
    (
        "tests/fixtures/wsle/language_features/dark/d01_duplicate_let.chord",
        "d01_duplicate_let.chord",
        "dark",
        "Dark fixture: duplicate lexical binding fails closed at lowering with a canonical ChordIRError.",
    ),
    (
        "tests/fixtures/breakthrough/sky_blue.chord",
        "sky_blue.chord",
        "governance",
        "Declares provider 'ollama'; raises the documented fail-closed governance refusal when CHORAIS_OLLAMA_ENDPOINT is unset (no provider substitution).",
    ),
)


def list_demo_chord_fixtures() -> list[dict[str, Any]]:
    """Enumerate the allow-listed demonstration Chord fixtures (WS-9 A-1).

    Read-only discovery for the Presence /demo fixture picker: identifiers
    come exclusively from ``DEMO_CHORD_FIXTURE_ALLOWLIST``, paths are resolved
    against the serving process working directory, and non-existent entries
    are omitted rather than synthesised (AP-1). The returned ``path`` values
    are the allow-listed relative paths themselves — the only strings
    ``/api/execute`` will ever accept from this surface.
    """
    entries: list[dict[str, Any]] = []
    for rel_path, name, category, description in DEMO_CHORD_FIXTURE_ALLOWLIST:
        resolved = Path.cwd() / rel_path
        if not resolved.is_file():
            continue
        entries.append(
            {
                "id": rel_path,
                "name": name,
                "path": rel_path,
                "description": description,
                "category": category,
            }
        )
    return entries


# ========== Request/Response Models ==========

class ExecuteRequest(BaseModel):
    """Request to execute a Chord file or persona."""
    chord_file: str | None = None
    persona: str | None = None
    scenario: str | None = None
    query: str | None = None
    # AD2-WP3 (ALPHA-DEMO:2): governed congregation delegation fields. When
    # actor_reference and provider are supplied (no chord_file), the request
    # routes through the certified delegated-cognition pipeline. Existing
    # chord-file behaviour is unchanged when these fields are absent.
    actor_reference: str | None = None
    actor_type: str | None = None
    provider: str | None = None
    model: str | None = None


class ExecuteResponse(BaseModel):
    """Response from execute endpoint."""
    exec_id: str
    status: str
    result: dict[str, Any] | None = None
    error: str | None = None


class HealthResponse(BaseModel):
    """Response from health endpoint."""
    node_id: str
    instance_id: str
    health_status: str
    timestamp: str
    health_checks: dict[str, bool]
    mesh_connectivity: dict[str, Any]
    active_executions: int


class RegistrySnapshotResponse(BaseModel):
    """Response from registry snapshot endpoint."""
    snapshot_timestamp: str
    node_id: str
    entries: dict[str, Any]
    content_hash: str


class PresenceResponse(BaseModel):
    """Response from presence endpoint."""
    node_id: str
    instance_id: str
    runtime_mode: str
    health_status: str
    version: str
    mesh_id: str | None = None
    endpoint: str | None = None
    last_heartbeat: str | None = None
    capabilities: list[str]


class MeshJoinRequest(BaseModel):
    """Request to join mesh."""
    peer_node_id: str
    peer_endpoint: str


class MeshJoinResponse(BaseModel):
    """Response from mesh join."""
    status: str
    peer_node_id: str
    cluster_size: int
    timestamp: str


class MeshLeaveResponse(BaseModel):
    """Response from mesh leave."""
    status: str
    node_id: str
    timestamp: str


class RegistryExportRequest(BaseModel):
    """Request to export registry."""
    object_type: str | None = None


class RegistryMergeRequest(BaseModel):
    """Request to merge registry snapshot."""
    snapshot: dict[str, Any]


# ========== API Factory ==========

def create_sutarti_api(
    runtime: SutartiRuntime,
    artifacts_dir: str | Path | None = None,
    governance_dir: str | Path | None = None,
) -> FastAPI:
    """
    Create FastAPI app with all Sutarti endpoints.
    
    Args:
        runtime: SutartiRuntime instance
        artifacts_dir: trace-artefact directory for the live bridge's
            real artifacts channel (default ``outputs/traces/``)
        governance_dir: .fugue governance-corpus root for the DPI-WP-1
            read-only governance/provenance surface (default ``.fugue``
            resolved against the process working directory)
    
    Returns:
        FastAPI application
    """
    app = FastAPI(
        title="Sutarti API",
        description="Distributed execution runtime API",
        version="1.0.0",
    )

    # WS-1 (DEMO-AL:1, CAND-0146 P1+P2): the governed security estate. ONE
    # session model, ONE CSRF model, ONE authentication authority, ONE
    # rate-limit engine, ONE middleware — all policy-driven from
    # ``sutarti.web.security`` (defaults <- ~/.chorais/security.yaml <-
    # SUTARTI_CORS_ORIGINS env). This replaces the pre-consolidation CORS-only
    # posture (AD2-WP3): the operator origin is no longer authoritative when
    # unauthenticated (WS1-AC-1), and /api/shutdown + /api/cluster/proxy are
    # reachable only through the governed path (WS1-AC-2).
    from .security import (
        ApiTokenStore,
        OperatorAuthMiddleware,
        OperatorAuthService,
        OperatorSessionStore,
        RateLimitEngine,
        authenticate_websocket,
        build_auth_router,
        describe_security_mechanisms,
        load_security_policy,
    )
    # WS-3 (CAND-0146 P3): the unified authorisation layer. Enforcement is
    # declared per-route from the SAME published classification
    # (ROUTE_PERMISSIONS) so the surface's authorisation posture is one
    # inspectable artefact (WS3-AC-1/AC-5).
    from .authorisation import ROUTE_PERMISSIONS, require_permission
    from chorais.web.rbac import Permission

    policy = load_security_policy()
    store = OperatorSessionStore(policy)
    auth_service = OperatorAuthService(policy)
    limiter = RateLimitEngine(policy.rate_limit)
    # AL3-WP-3 Stream A: governed CLI API-token authority. Lazily loaded from
    # auth.api_tokens_file — app construction creates no credential material.
    token_store = ApiTokenStore(policy.auth.api_tokens_file)

    # Middleware order: the LAST add_middleware call is outermost. CORS is
    # added after the auth middleware so the browser's OPTIONS preflight is
    # answered by CORS before it can reach the auth gate.
    app.add_middleware(
        OperatorAuthMiddleware,
        policy=policy,
        store=store,
        limiter=limiter,
        token_store=token_store,
    )
    app.include_router(
        build_auth_router(policy, store, auth_service, token_store=token_store)
    )

    # AD2-WP3 / D1 (ALPHA-DEMO:2) inheritance: the Presence UI calls this API
    # cross-origin in development mode; origins/credentials are policy, and a
    # wildcard origin force-disables credentials (never a fabricated security
    # claim — AP-1).
    app.add_middleware(
        CORSMiddleware,
        allow_origins=list(policy.cors.allow_origins),
        allow_credentials=policy.cors.allow_credentials,
        allow_methods=list(policy.cors.allow_methods),
        allow_headers=list(policy.cors.allow_headers),
    )

    @app.get(
        "/api/security/policy",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def security_policy_view() -> dict[str, Any]:
        """Effective security posture (Configuration Evidence surface, WS1-AC-6).

        Auth-gated: /api/ is protected and this path is not exempt, so only an
        authenticated operator can inspect the mechanisms that govern them.
        WS-3: also publishes the route -> permission classification and the
        role-store posture (WS3-AC-5)."""
        return {
            "policy": policy.to_dict(),
            "mechanisms": describe_security_mechanisms(),
            "route_permissions": {
                f"{method} {path}": permission.value
                for (method, path), permission in sorted(ROUTE_PERMISSIONS.items())
            },
            "role_store": auth_service.role_manager.describe(),
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

    # ========== AD2-WP3-OPS: Live operator surfaces (ALPHA-DEMO:2) ==========
    # The operator demonstration backend is this sutarti process: real
    # execution + real observability on a single origin. The bridge publishes
    # real runtime state onto the shared chorais.web.live machinery (AP-4
    # reuse); WS transport, subscriptions, throttling and the polling
    # fallback are the existing certified machinery, unmounted in the web
    # app (W6) and mounted here for the demonstration posture.
    from .live import SutartiLiveBridge, now_iso
    from chorais.web.live.websocket import get_websocket_live_manager
    from chorais.web.live.polling import get_polling_handler

    bridge = SutartiLiveBridge(runtime, artifacts_dir=artifacts_dir)

    @app.on_event("startup")
    async def _publish_initial_live_state() -> None:
        """Publish the real initial snapshot so polling consumers receive
        truthful state immediately instead of an empty channel."""
        bridge.attach_loop(asyncio.get_running_loop())
        await bridge.publish_initial_state()

    @app.websocket("/ws/live")
    async def live_websocket(websocket: WebSocket) -> None:
        """Live data WebSocket (shared machinery, demonstration posture).

        Handshake requires an authenticated operator session (WS-1: BaseHTTP
        middleware does not cover websocket scopes, so the gate is explicit).
        WS-3 (WS3-AC-4): the authenticated session is passed through, closing
        the former session=None posture — subscription authorisation now
        runs in the live manager through the unified layer
        (chorais.web.rbac) against the session's resolved roles.
        Deny-by-default: unknown channels grant nothing."""
        session = authenticate_websocket(websocket, store, policy)
        if session is None:
            await websocket.close(code=1008)
            return
        client_id = websocket.query_params.get("client_id") or (
            f"sutarti-{uuid.uuid4().hex[:12]}"
        )
        await get_websocket_live_manager().handle_connection(
            websocket, client_id, session=session
        )

    @app.get(
        "/api/live/{channel}",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def live_poll(channel: str) -> Response:
        """Polling fallback: last real event on the channel.

        204 when no real event exists yet — never a fabricated payload
        (AP-1)."""
        payload = await get_polling_handler().get_latest_event(channel)
        if payload is None:
            return Response(status_code=204)
        return Response(content=payload, media_type="application/json")

    @app.get(
        "/api/telemetry/summary",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def telemetry_summary() -> dict[str, Any]:
        """Truthful telemetry aggregation from real runtime state (AL4-WP-1).

        Counts are derived exclusively from the serving runtime's
        observability log and execution state; unobservable values render
        as ``unknown`` and the unmounted engine telemetry estate is
        reported as not-wired rather than substituted (AL4-T1/T2/T5).
        """
        return build_telemetry_summary(runtime)

    @app.get(
        "/api/mesh/topology",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def mesh_topology() -> dict[str, Any]:
        """Runtime-derived truthful topology (AL4-WP-4).

        The topology authority is the serving ``SutartiRuntime`` itself
        (AD-AL4-WP2-REVIEW-01 R-3): nodes, membership, manifests and
        convergence derive exclusively from runtime state; values without
        producers render as ``unknown`` and are never invented. GET-only —
        no mutation pathway exists (MP-1..MP-6, AL4-FABRIC-AC-1..9). The
        route path is shared with the archived mesh estate, but no archived
        implementation, POST surface, or caller-posted topology is revived.
        """
        return build_topology(runtime)

    @app.get(
        "/api/performance/summary",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def performance_summary() -> dict[str, Any]:
        """Evidence-based performance summary (AL4-WP-5).

        Every displayed figure is an observed value or an arithmetic
        derivation over observed values, labelled with its derivation;
        metrics without runtime producers are declared unavailable rather
        than invented (AL4-PERF-AC-1..8, R-5, DA-P1). GET-only, READ-governed.
        """
        return build_performance_evidence(runtime, traces_dir=artifacts_dir)

    @app.get(
        "/api/runtime/summary",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def runtime_summary() -> dict[str, Any]:
        """Real runtime summary (health-derived) for the operator dashboard."""
        summary = bridge.build_runtime_summary().to_dict()["data"]
        summary["node_id"] = runtime.node_id
        # AL5-WP2 (R-04): genuinely running executions, not the retained
        # record corpus.
        summary["active_executions"] = runtime.active_execution_count()
        return summary

    @app.get(
        "/api/runtime/artifacts",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def runtime_artifacts() -> dict[str, Any]:
        """Real trace-artefact listing for the operator dashboard."""
        return {
            "artifacts": bridge.list_artifacts(),
            "timestamp": now_iso(),
        }

    @app.get(
        "/api/personas",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def personas_catalog() -> dict[str, Any]:
        """Stdlib persona catalog for the Personas ask surface."""
        try:
            return {
                "personas": list_stdlib_personas(),
                "timestamp": now_iso(),
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    @app.get(
        "/api/clusters",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def clusters_catalog() -> dict[str, Any]:
        """Declared cluster manifests with member personas for cluster runs."""
        try:
            return {
                "clusters": list_declared_clusters(),
                "timestamp": now_iso(),
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    @app.get(
        "/api/demo/chord-fixtures",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def demo_chord_fixtures() -> dict[str, Any]:
        """Allow-listed demonstration Chord fixtures (WS-9 A-1).

        Read-only discovery for the Presence /demo fixture picker (WS-9
        A-1, AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-
        IMPLEMENTATION-COMMISSION-01). Identifiers come exclusively from
        the server-side ``DEMO_CHORD_FIXTURE_ALLOWLIST``; the client never
        supplies a filesystem path, nothing is uploaded, and execution
        admission is untouched. Entries whose fixture file does not exist
        in the serving process working directory are omitted rather than
        synthesised (AP-1: no fabricated fixtures).
        """
        try:
            return {
                "fixtures": list_demo_chord_fixtures(),
                "timestamp": now_iso(),
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    @app.get(
        "/api/runtime/artifacts/{name}",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def runtime_artifact_content(name: str) -> dict[str, Any]:
        """Real content of a single trace artefact for drill-down."""
        artifact = bridge.get_artifact(name)
        if artifact is None:
            raise HTTPException(status_code=404, detail="Artifact not found")
        return {
            "artifact": artifact,
            "timestamp": now_iso(),
        }

    # ========== Health & Status Endpoints ==========
    
    @app.get("/api/health")
    async def get_health() -> dict[str, Any]:
        """Health check endpoint."""
        return runtime.get_health()
    
    @app.get("/api/ready")
    async def get_ready() -> dict[str, Any]:
        """Readiness probe - returns 200 if ready, 503 if not."""
        health = runtime.get_health()
        if health.get("health_status") == "healthy":
            return {"status": "ready"}
        else:
            raise HTTPException(status_code=503, detail="Service not ready")
    
    # ========== Execution Endpoints ==========
    
    @app.post(
        "/api/execute",
        dependencies=[Depends(require_permission(Permission.EXECUTE))],
    )
    async def execute(request: ExecuteRequest) -> ExecuteResponse:
        """Execute a Chord file or persona-based execution."""
        # AD2-WP3-OPS (ALPHA-DEMO:2): the runtime call is blocking (real
        # provider latency can reach the 600 s transport timeout); running it
        # on the event loop would starve WS heartbeats and polling, making
        # AC-P35-1 (execution observed from initiation through completion)
        # impossible. Offload to the executor (Charter §6 execution plumbing).
        loop = asyncio.get_running_loop()
        bridge.attach_loop(loop)
        try:
            result = await loop.run_in_executor(
                None,
                lambda: runtime.execute(
                    chord_file=request.chord_file,
                    persona=request.persona,
                    scenario=request.scenario,
                    query=request.query,
                    actor_reference=request.actor_reference,
                    actor_type=request.actor_type,
                    provider=request.provider,
                    model=request.model,
                ),
            )
        except Exception as e:
            # Real failure path: the runtime error observability event has
            # already produced the failed execution event via the bridge
            # callback (real source) — nothing fabricated here (AP-1).
            raise_api_error(
                e,
                stage_id="web.api.execute",
                context={"endpoint": "/api/execute", "error_type": type(e).__name__}
            )
        # Real completion/failure publication from the actual result dict.
        await bridge.publish_execution_result(result)
        return ExecuteResponse(
            exec_id=result.get("exec_id", "unknown"),
            status="completed",
            result=result,
        )
    
    # ========== Registry Endpoints - Local ==========

    @app.get(
        "/api/registry/inspect",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def registry_inspect_endpoint() -> dict[str, Any]:
        """``chorais registry inspect`` equivalent for the Providers surface."""
        try:
            result = registry_inspect()
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
        result["timestamp"] = now_iso()
        return result

    @app.get(
        "/api/runtime/plugins",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def list_runtime_plugins() -> dict[str, Any]:
        """Registry-derived plugin catalogue (P6 D-2, Registry State).

        Per-plugin runtime detail (UI service, health, hot-reload state) does
        not exist on the operator origin and is not synthesised: clients
        render Unknown for anything beyond the catalogue entries.
        """
        try:
            result = plugin_catalogue()
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
        result["timestamp"] = now_iso()
        return result

    @app.get(
        "/api/registry/local",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def get_local_registry() -> dict[str, Any]:
        """Explicit unimplemented signal (AD-P7-REVIEW-01 ruling D-D).

        No truthful runtime source exists for local registry family
        enumeration on the operator origin in DEMO-AL:1. Truthful absence
        is preferred to placeholder behaviour: this surface reports 501
        with a structured signal rather than a fabricated empty payload.
        """
        raise HTTPException(
            status_code=501,
            detail={
                "error": "not_implemented",
                "endpoint": "/api/registry/local",
                "implemented": False,
                "node_id": runtime.node_id,
                "registry_type": "local",
                "reason": (
                    "Local registry family enumeration is not implemented on "
                    "the operator origin. No truthful runtime source exists "
                    "for this surface in DEMO-AL:1; truthful absence is "
                    "preferred to placeholder behaviour."
                ),
                "authority": "AD-P7-REVIEW-01 ruling D-D (2026-11-24)",
            },
        )
    
    # ========== Registry Endpoints - Distributed ==========
    
    @app.get(
        "/api/registry/distributed",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def get_distributed_registry() -> RegistrySnapshotResponse:
        """Get distributed registry snapshot."""
        try:
            snapshot = runtime.distributed_registry.create_snapshot()
            return RegistrySnapshotResponse(
                snapshot_timestamp=snapshot.snapshot_timestamp,
                node_id=snapshot.node_id,
                entries=snapshot.entries,
                content_hash=snapshot.content_hash,
            )
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.post(
        "/api/registry/export",
        dependencies=[Depends(require_permission(Permission.CONFIGURE))],
    )
    async def export_registry(request: RegistryExportRequest) -> dict[str, Any]:
        """Explicit unimplemented signal (AD-DEMO-AL2-COMPOSITE-01 ruling Q4).

        No truthful export implementation exists on the operator origin.
        The prior response claimed ``status: exported`` without any export
        work being performed — a fabricated-success claim inconsistent with
        DA-P1. The claim is removed: this surface reports 501 with a
        structured signal, matching the ``/api/registry/local`` posture
        (AD-P7-REVIEW-01 ruling D-D). A2-lineage re-route recorded via Q4.
        """
        raise HTTPException(
            status_code=501,
            detail={
                "error": "not_implemented",
                "endpoint": "/api/registry/export",
                "implemented": False,
                "node_id": runtime.node_id,
                "object_type": request.object_type,
                "reason": (
                    "Registry export is not implemented on the operator "
                    "origin. No truthful runtime source exists for this "
                    "surface; the prior fabricated success response was "
                    "removed under AD-DEMO-AL2-COMPOSITE-01 ruling Q4 "
                    "(DA-P1: success must never be claimed without work "
                    "performed). Truthful absence is preferred to "
                    "placeholder behaviour."
                ),
                "authority": "AD-DEMO-AL2-COMPOSITE-01 ruling Q4 (2026-11-24)",
            },
        )
    
    @app.post(
        "/api/registry/merge",
        dependencies=[Depends(require_permission(Permission.CONFIGURE))],
    )
    async def merge_registry(request: RegistryMergeRequest) -> dict[str, Any]:
        """Explicit unimplemented signal (AD-DEMO-AL2-COMPOSITE-01 ruling Q4).

        No truthful merge implementation exists on the operator origin.
        The prior response claimed ``status: merged`` without any merge
        work being performed — a fabricated-success claim inconsistent with
        DA-P1. The claim is removed: this surface reports 501 with a
        structured signal, matching the ``/api/registry/local`` posture
        (AD-P7-REVIEW-01 ruling D-D). A2-lineage re-route recorded via Q4.
        """
        raise HTTPException(
            status_code=501,
            detail={
                "error": "not_implemented",
                "endpoint": "/api/registry/merge",
                "implemented": False,
                "node_id": runtime.node_id,
                "reason": (
                    "Registry merge is not implemented on the operator "
                    "origin. No truthful runtime source exists for this "
                    "surface; the prior fabricated success response was "
                    "removed under AD-DEMO-AL2-COMPOSITE-01 ruling Q4 "
                    "(DA-P1: success must never be claimed without work "
                    "performed). Truthful absence is preferred to "
                    "placeholder behaviour."
                ),
                "authority": "AD-DEMO-AL2-COMPOSITE-01 ruling Q4 (2026-11-24)",
            },
        )
    
    # ========== Observability Endpoints ==========
    
    @app.get(
        "/api/observe",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def get_observability(
        tail: int = 50,
        filter_type: str | None = None,
    ) -> dict[str, Any]:
        """Get observability events."""
        try:
            events = runtime.observability_log
            
            # Filter if specified
            if filter_type:
                events = [e for e in events if filter_type in e.event_type]
            
            # Tail
            events = events[-tail:]
            
            return {
                "node_id": runtime.node_id,
                "event_count": len(events),
                "events": [e.to_dict() for e in events],
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    # ========== Presence Endpoints ==========
    
    @app.get(
        "/api/presence",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def get_presence() -> PresenceResponse:
        """Get this node's presence information.

        AL3-WP-2 (DEMO-AL:3, B-2/R-11): this GET previously mutated
        ``runtime.presence.last_heartbeat`` as a read side effect. Reads no
        mutate; the heartbeat field reflects whatever the runtime last
        recorded (None until a producer writes it).

        AL5-WP2 (DEMO-AL:5, R-07): health_status is taken from the live
        runtime state, not the presence snapshot. The stored RuntimePresence
        is captured during startup before health_status reaches HEALTHY, so
        presenting it verbatim rendered a permanent "initializing" state
        while /api/health reported healthy."""
        presence = dict(runtime.presence.to_dict())
        presence["health_status"] = runtime.health_status.value
        return PresenceResponse(**presence)
    
    @app.get(
        "/api/presence/cluster",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def get_cluster_presence() -> dict[str, Any]:
        """Get presence of all nodes in cluster."""
        return {
            "mesh_id": runtime.mesh_id,
            "local_node": runtime.node_id,
            "cluster_members": list(runtime.cluster_membership),
            "peer_presence": {
                peer_id: peer.to_dict()
                for peer_id, peer in runtime.mesh_peers.items()
            },
            "timestamp": datetime.utcnow().isoformat(),
        }
    
    # ========== Cluster (Mesh) Endpoints ==========
    
    @app.post(
        "/api/cluster/join",
        dependencies=[Depends(require_permission(Permission.CONFIGURE))],
    )
    async def join_cluster(request: MeshJoinRequest) -> MeshJoinResponse:
        """Join mesh cluster."""
        try:
            if runtime.runtime_mode != RuntimeMode.MESH:
                raise HTTPException(status_code=400, detail="Not in mesh mode")
            
            result = runtime.join_mesh(
                request.peer_node_id,
                request.peer_endpoint,
            )
            return MeshJoinResponse(**result)
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.post(
        "/api/cluster/leave",
        dependencies=[Depends(require_permission(Permission.CONFIGURE))],
    )
    async def leave_cluster() -> MeshLeaveResponse:
        """Leave mesh cluster."""
        try:
            result = runtime.leave_mesh()
            return MeshLeaveResponse(**result)
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.get(
        "/api/cluster/list",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def list_cluster_members() -> dict[str, Any]:
        """List all cluster members with their presence info."""
        members = []
        
        # Add local node
        members.append({
            "node_id": runtime.node_id,
            "instance_id": runtime.instance_id,
            "endpoint": runtime.endpoint,
            "runtime_mode": runtime.runtime_mode.value,
            "health_status": runtime.health_status.value,
            "is_local": True,
        })
        
        # Add peer nodes
        for peer_id, peer_presence in runtime.mesh_peers.items():
            members.append({
                "node_id": peer_id,
                "instance_id": peer_presence.instance_id,
                "endpoint": peer_presence.endpoint,
                "runtime_mode": peer_presence.runtime_mode,
                "health_status": peer_presence.health_status,
                "is_local": False,
            })
        
        return {
            "mesh_id": runtime.mesh_id,
            "local_node_id": runtime.node_id,
            "member_count": len(members),
            "members": sorted(members, key=lambda m: m["node_id"]),
            "timestamp": datetime.utcnow().isoformat(),
        }
    
    @app.post(
        "/api/cluster/proxy",
        dependencies=[Depends(require_permission(Permission.EXECUTE))],
    )
    async def proxy_request(request: Request) -> dict[str, Any]:
        """Proxy a request to another cluster node."""
        try:
            body = await request.json()
            peer_node_id = body.get("peer_node_id")
            method = body.get("method", "GET").upper()
            path = body.get("path", "")
            data = body.get("data")
            
            # Find peer endpoint
            peer_endpoint = None
            for peer_id, peer_presence in runtime.mesh_peers.items():
                if peer_id == peer_node_id:
                    peer_endpoint = peer_presence.endpoint
                    break
            
            if not peer_endpoint:
                raise HTTPException(status_code=404, detail=f"Peer node {peer_node_id} not found")
            
            # AL3-WP-2 (DEMO-AL:3, A-3/R-03): the proxy previously forwarded
            # no authentication material, so a proxied request arrived at the
            # peer as an unauthenticated request — an authority-path bypass
            # (the caller's EXECUTE permission was enforced here but not at
            # the peer). The operator's session cookie and CSRF header are
            # now forwarded so the peer enforces its own WS-3 posture.
            forward_headers: dict[str, str] = {}
            cookie = request.headers.get("cookie")
            if cookie:
                forward_headers["cookie"] = cookie
            csrf = request.headers.get("x-csrf-token")
            if csrf:
                forward_headers["x-csrf-token"] = csrf
            if not forward_headers:
                raise HTTPException(
                    status_code=401,
                    detail="Proxy requires operator authentication material to forward",
                )
            
            # Make proxy request
            import httpx
            async with httpx.AsyncClient() as client:
                if method == "GET":
                    resp = await client.get(f"{peer_endpoint}{path}", headers=forward_headers)
                elif method == "POST":
                    resp = await client.post(f"{peer_endpoint}{path}", json=data, headers=forward_headers)
                else:
                    raise HTTPException(status_code=400, detail=f"Unsupported method: {method}")
                
                return {
                    "status": "proxied",
                    "peer_node_id": peer_node_id,
                    "peer_endpoint": peer_endpoint,
                    "response": resp.json(),
                    "timestamp": datetime.utcnow().isoformat(),
                }
        except HTTPException:
            # AL3-WP-2 (DEMO-AL:3, B-4/R-13): deliberate 4xx responses raised
            # inside the try are re-raised verbatim; previously the blanket
            # handler rewrapped them as 500, destroying response fidelity.
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.post(
        "/api/shutdown",
        dependencies=[Depends(require_permission(Permission.ADMIN_ACTION))],
    )
    async def shutdown() -> dict[str, Any]:
        """Shutdown the runtime server.

        AL5-WP2 (R-02): after the runtime teardown completes, the uvicorn
        server handle (installed on app.state by ``sutarti start``) is
        signalled to exit, so the process actually terminates. Uvicorn
        finishes serving this in-flight response first, then shuts down
        gracefully. Apps constructed without a server handle (TestClient
        suites) are unaffected — the signal is a no-op there.
        """
        try:
            result = runtime.shutdown()
            server = getattr(app.state, "uvicorn_server", None)
            if server is not None:
                server.should_exit = True
            return {
                "status": "shutting_down",
                "node_id": runtime.node_id,
                "timestamp": datetime.utcnow().isoformat(),
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    # ========== Diagnostics Endpoints ==========
    
    @app.get(
        "/api/diagnostics",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def get_diagnostics() -> dict[str, Any]:
        """Get detailed diagnostics."""
        return {
            "node_id": runtime.node_id,
            "instance_id": runtime.instance_id,
            "runtime_mode": runtime.runtime_mode.value,
            "health_status": runtime.health_status.value,
            "mesh_id": runtime.mesh_id,
            "startup_time": runtime.startup_time,
            "cluster_members": sorted(runtime.cluster_membership),
            # AL5-WP2 (R-04): genuinely running executions.
            "active_executions": runtime.active_execution_count(),
            "observability_events": len(runtime.observability_log),
            "registry_convergence": runtime.distributed_registry.get_convergence_status(),
        }
    
    # ========== WebSocket Endpoints ==========

    # AL3-WP-2 (DEMO-AL:3, A-2): the four HITL-2 WebSocket endpoints were
    # archived under Q1 (AD-AL3-WP1-REVIEW-01) — no runtime producer and no
    # strategic consumer existed, so the classify-or-archive ruling resolves
    # to ARCHIVE (AL3-P7/AL3-P13 compliant). The removed registration block
    # is preserved verbatim in AL3-WP2-ARCHIVE-REGISTER.md for restoration.
    # /ws/live remains: it is classified (("WS", "/ws/live") -> READ),
    # session-gated, RBAC-checked per subscription, and backed by real
    # runtime producers via the live manager.
    #
    # WS-1 invariant unchanged: any future /ws/* handshake must require an
    # authenticated operator session (BaseHTTPMiddleware does not cover
    # websocket scopes; the gate is explicit and precedes accept()).
    
    # ========== Presence REST API Endpoints (HITL-2) ==========
    
    @app.get(
        "/api/presence/nodes",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def get_presence_nodes() -> dict[str, Any]:
        """Get all node presence data.

        AL3-WP-2 (DEMO-AL:3, B-1/R-12): every field is the recorded runtime
        value or None — no fabricated health defaults, no invented
        heartbeat timestamps, no empty-dict stubs presented as state."""
        return {
            "node_id": runtime.node_id,
            "nodes": {
                pid: {
                    "node_id": pid,
                    "node_health": peer.health_status,
                    "node_runtime_state": getattr(peer, 'runtime_state', None),
                    "node_registry_state": getattr(peer, 'registry_state', None),
                    "node_observability_state": getattr(peer, 'observability_state', None),
                    "last_heartbeat": peer.last_heartbeat,
                    "timestamp": datetime.utcnow().isoformat(),
                }
                for pid, peer in runtime.mesh_peers.items()
            },
            "timestamp": datetime.utcnow().isoformat(),
        }
    
    @app.get(
        "/api/presence/nodes/{node_id}",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def get_presence_node(node_id: str) -> dict[str, Any]:
        """Get specific node presence data.

        AL3-WP-2 (DEMO-AL:3, B-1/R-12): the local node reports its real
        runtime health, real heartbeat field and real state summaries; the
        previous hardcoded-healthy stub with an invented timestamp and
        empty-dict state is removed. Unknown remains where no producer
        exists (peers joined without a heartbeat exchange render None)."""
        if node_id == runtime.node_id:
            # Local node — real runtime state, no stubs.
            return {
                "node_id": runtime.node_id,
                "node_health": runtime.health_status.value,
                "node_runtime_state": {
                    "runtime_mode": runtime.runtime_mode.value,
                    # AL5-WP2 (R-04): genuinely running executions.
                    "active_executions": runtime.active_execution_count(),
                },
                "node_registry_state": {
                    "distributed_families": sorted(runtime.distributed_registry.distributed_entries),
                },
                "node_observability_state": {
                    "event_count": len(runtime.observability_log),
                },
                "last_heartbeat": runtime.presence.last_heartbeat,
                "timestamp": datetime.utcnow().isoformat(),
            }
        elif node_id in runtime.mesh_peers:
            peer = runtime.mesh_peers[node_id]
            return {
                "node_id": node_id,
                "node_health": peer.health_status,
                "node_runtime_state": getattr(peer, 'runtime_state', None),
                "node_registry_state": getattr(peer, 'registry_state', None),
                "node_observability_state": getattr(peer, 'observability_state', None),
                "last_heartbeat": peer.last_heartbeat,
                "timestamp": datetime.utcnow().isoformat(),
            }
        else:
            raise HTTPException(status_code=404, detail=f"Node not found: {node_id}")
    
    @app.get(
        "/api/presence/health",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def get_presence_health() -> dict[str, Any]:
        """Get presence health summary.

        AD2-WP3.3 (AP-1): node health is now derived from actual peer
        health status (previously only the local node was counted
        healthy); ``avg_response_time_ms`` was a hardcoded constant with
        no measurement source and is removed rather than fabricated.
        """
        nodes = runtime.cluster_membership | {runtime.node_id}
        peers = {p.node_id: p for p in runtime.mesh_peers.values()}

        # AL3-WP-2 (DEMO-AL:3, B-1/R-12): nodes are bucketed by their real
        # health value. Health states without a HEALTHY/DEGRADED/UNHEALTHY
        # producer value (e.g. peers joined but never observed, value
        # "unknown", or local INITIALISING/SHUTTING_DOWN) are reported
        # truthfully as unknown_nodes — never folded into degraded or
        # unhealthy, and never assumed healthy.
        healthy_count = 0
        degraded_count = 0
        unhealthy_count = 0
        unknown_count = 0
        for node_id in nodes:
            if node_id == runtime.node_id:
                health_value: str | None = runtime.health_status.value
            else:
                peer = peers.get(node_id)
                health_value = peer.health_status if peer is not None else None
            if health_value == "healthy":
                healthy_count += 1
            elif health_value == "degraded":
                degraded_count += 1
            elif health_value == "unhealthy":
                unhealthy_count += 1
            else:
                unknown_count += 1

        return {
            "total_nodes": len(nodes),
            "healthy_nodes": healthy_count,
            "degraded_nodes": degraded_count,
            "unhealthy_nodes": unhealthy_count,
            "unknown_nodes": unknown_count,
            "last_update": datetime.utcnow().isoformat(),
        }
    
    @app.get(
        "/api/presence/observability",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def get_presence_observability() -> dict[str, Any]:
        """Get presence observability summary.

        AD2-WP3.3 (AP-1): previously reported ``events_per_second``,
        ``error_rate`` and ``average_latency_ms`` as hardcoded constants
        with no measurement source; they are removed rather than fabricated.
        ``total_events`` is real (observability log length).
        """
        return {
            "total_events": len(runtime.observability_log),
            "last_update": datetime.utcnow().isoformat(),
        }

    # ========== DPI-WP-1: Demonstration Provenance Integrity surface ==========
    # Read-only visibility over the allow-listed governance corpus (.fugue)
    # and the provenance corpus (outputs/traces), plus the recorded evidence
    # chains (DPI-WP-1-COMMISSION-01). GET-only; every response self-describes
    # as visibility_only with an empty authority_actions set (DPI-AC-5/AC-8).
    # Mounted last before the SPA so API routes take precedence.
    surface = GovernanceSurface.from_defaults(
        fugue_root=governance_dir,
        traces_dir=artifacts_dir,
    )

    @app.get(
        "/api/governance/index",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def governance_index() -> dict[str, Any]:
        """DPI-A corpus overview (DPI-WP-1-COMMISSION-01)."""
        listing = surface.list_records(limit=1)
        return {
            **listing,
            "record_classes": ["authority", "session-log", "programme", "state", "report"],
            "allow_listed_roots": ["history", "programmes", "state", "report"],
            "excluded_roots": ["work", "future"],
            "description": "Read-only, allow-listed visibility over the governance "
                           "record corpus. Records are displayed verbatim; nothing is "
                           "inferred, synthesised, or writable (T-1..T-5).",
        }

    @app.get(
        "/api/governance/records",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def governance_records(
        record_class: str | None = None,
        programme: str | None = None,
        limit: int = 100,
        offset: int = 0,
    ) -> dict[str, Any]:
        """List allow-listed governance records (filterable)."""
        return surface.list_records(
            record_class=record_class, programme=programme, limit=limit, offset=offset
        )

    @app.get(
        "/api/governance/records/{record_id:path}",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def governance_record_detail(record_id: str) -> dict[str, Any]:
        """Read one governance record (immutable corpus, served verbatim)."""
        body = surface.read_record(record_id)
        if body.get("error") == "record_not_found":
            raise HTTPException(status_code=404, detail=body)
        return body

    @app.get(
        "/api/governance/evidence-map",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def governance_evidence_map() -> dict[str, Any]:
        """DPI-C: recorded Claim -> Evidence -> Artefact -> Authority chains."""
        return evidence_map(surface)

    @app.get(
        "/api/provenance/traces",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def provenance_traces(limit: int = 100, offset: int = 0) -> dict[str, Any]:
        """DPI-B: index of recorded execution traces (outputs/traces)."""
        return surface.list_traces(limit=limit, offset=offset)

    @app.get(
        "/api/provenance/traces/{trace_id}",
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def provenance_trace_detail(trace_id: str) -> dict[str, Any]:
        """DPI-B: one recorded execution trace, rendered verbatim."""
        body = surface.read_trace(trace_id)
        if body.get("error") in ("trace_not_found", "trace_unparsable"):
            raise HTTPException(status_code=404, detail=body)
        return body

    # ========== AD2-WP3.1: Operator surface reachable through the platform ==========
    # Serve the Presence SPA (built into chorais/web/static by the Presence
    # build) from this origin so the operator/end-user surfaces are reachable
    # through the running platform (AC-P31-1). Mounted last so API and WS
    # routes registered above take precedence.
    static_dir = Path(__file__).resolve().parents[2] / "chorais" / "web" / "static"
    if static_dir.is_dir():
        app.mount("/", StaticFiles(directory=str(static_dir), html=True), name="static")

    return app
