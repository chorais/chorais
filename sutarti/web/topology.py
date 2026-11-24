"""Runtime-derived topology surface (AL4-WP-4, DEMO-AL:4).

Truthful mesh topology derived exclusively from the serving runtime's own
state (AL4-FABRIC-AC-1). The topology authority is the ``SutartiRuntime``
itself (AD-AL4-WP2-REVIEW-01 R-3): every rendered value traces to real
runtime sources — local node state, recorded peers, cluster membership,
declared cluster manifests, registry convergence — and every value with no
runtime producer renders as ``unknown`` or is omitted rather than invented
(AL4-FABRIC-AC-4, MP-6; DA-P1 — show reality, not possibility).

This module is a fresh runtime-derived implementation, not a revival of the
archived mesh estate: no archived implementation, endpoint skin, or
authorisation model is reinstated (AL4-FABRIC-AC-3, MP-1..MP-3). There is
deliberately no mutation pathway and no POST surface.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime
from pathlib import Path
from typing import Any

from ..runtime.core import SutartiRuntime


def _now_iso() -> str:
    return datetime.utcnow().isoformat() + "Z"


def _canonical_hash(payload: Any) -> str:
    """Deterministic hash over a JSON projection (sorted keys)."""
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()


def _node_hash(node: dict[str, Any]) -> str:
    """Hash over the node projection, excluding its own hash field."""
    projection = {k: v for k, v in node.items() if k != "deterministic_hash"}
    return _canonical_hash(projection)


def _local_health(runtime: SutartiRuntime) -> str:
    """Real lifecycle health; the pre-startup default is not a health claim."""
    value = getattr(runtime.health_status, "value", None)
    if value == "initializing":
        # No startup health determination has been made yet — unknown, not healthy.
        return "unknown"
    return value or "unknown"


def _declared_clusters() -> list[dict[str, Any]]:
    """Enumerate declared cluster manifests (workspace-overlay convention).

    Mirrors the origin's existing manifest scan: only manifests declaring
    non-empty ``persona_ids`` are offered. This is a declared-configuration
    source, not runtime membership — rendered separately from live nodes.
    """
    entries: list[dict[str, Any]] = []
    base = Path.cwd() / "clusters"
    if not base.is_dir():
        return entries
    for path in sorted(base.glob("*.json")):
        try:
            manifest = json.loads(path.read_text())
        except (OSError, json.JSONDecodeError):
            continue
        persona_ids = manifest.get("persona_ids") or []
        if not persona_ids:
            continue
        entries.append(
            {
                "cluster_id": manifest.get("cluster_id") or path.stem,
                "name": manifest.get("name") or path.stem,
                "persona_ids": list(persona_ids),
                "manifest_path": str(path),
            }
        )
    return entries


def _registry_convergence(runtime: SutartiRuntime) -> Any:
    """Real convergence status; unknown when unobservable."""
    getter = getattr(getattr(runtime, "distributed_registry", None), "get_convergence_status", None)
    if getter is None:
        return "unknown"
    try:
        status = getter()
    except Exception:
        return "unknown"
    return status if status is not None else "unknown"


def _build_node(
    node_id: str,
    *,
    is_local: bool,
    health: str,
    endpoint: str | None,
    last_heartbeat: str | None,
    created_at: str,
    updated_at: str,
    runtime_mode: str,
) -> dict[str, Any]:
    """Build one truthful MeshNode-compatible projection.

    Fields without a runtime producer (posture, trust rank, routing edges,
    capability inventory, certification/fastlane/provenance) are ``unknown``
    or omitted — never invented (R-5: rich fabric rejected until real
    producers exist).
    """
    node: dict[str, Any] = {
        "node_id": node_id,
        "node_name": node_id,  # no separate node-naming producer exists
        "node_health": health,
        "node_posture": "unknown",  # no posture producer (R-5)
        "node_trust_rank": "unknown",  # no trust producer (R-5)
        "node_capabilities": [],  # no node-level capability inventory producer
        "routing_edges_outbound": [],  # no routing-edge producer; edges never invented
        "routing_edges_inbound": [],
        "node_host": endpoint if endpoint else "unknown",
        "node_port": None,  # no port producer; schema deviation documented in design
        "node_labels": {"runtime_mode": runtime_mode},
        "last_heartbeat": last_heartbeat if last_heartbeat else None,
        "created_at": created_at,
        "updated_at": updated_at,
    }
    node["deterministic_hash"] = _node_hash(node)
    return node


def build_topology(runtime: SutartiRuntime) -> dict[str, Any]:
    """Build a truthful topology payload from real runtime state only.

    Nodes are the local runtime, recorded mesh peers, and any remaining
    cluster members (declared membership without a recorded presence render
    health ``unknown`` — membership is real, presence is not observable).
    """
    captured_at = _now_iso()
    unavailable: list[dict[str, str]] = []

    nodes: list[dict[str, Any]] = []

    # Local node — direct runtime state.
    local_heartbeat = None
    presence = getattr(runtime, "presence", None)
    if presence is not None:
        local_heartbeat = getattr(presence, "last_heartbeat", None)
    nodes.append(
        _build_node(
            runtime.node_id,
            is_local=True,
            health=_local_health(runtime),
            endpoint=getattr(runtime, "endpoint", None),
            last_heartbeat=local_heartbeat,
            created_at=runtime.startup_time if runtime.startup_time else "unknown",
            updated_at=local_heartbeat if local_heartbeat else "unknown",
            runtime_mode=runtime.runtime_mode.value,
        )
    )

    # Recorded peers — presence recorded via real join_mesh. Peer health is
    # stored verbatim at join time ("unknown": no heartbeat protocol exists)
    # and is rendered verbatim rather than upgraded (MP-2, MP-3).
    for peer_id, peer in runtime.mesh_peers.items():
        nodes.append(
            _build_node(
                peer_id,
                is_local=False,
                health=getattr(peer, "health_status", None) or "unknown",
                endpoint=getattr(peer, "endpoint", None),
                last_heartbeat=getattr(peer, "last_heartbeat", None),
                created_at="unknown",  # join time is not recorded by the runtime
                updated_at=getattr(peer, "last_heartbeat", None) or "unknown",
                runtime_mode=getattr(peer, "runtime_mode", None) or "unknown",
            )
        )

    # Cluster membership beyond self + recorded peers: real declared
    # membership, unobservable presence.
    represented = {runtime.node_id} | set(runtime.mesh_peers.keys())
    for member_id in sorted(runtime.cluster_membership - represented):
        nodes.append(
            _build_node(
                member_id,
                is_local=False,
                health="unknown",
                endpoint=None,
                last_heartbeat=None,
                created_at="unknown",
                updated_at="unknown",
                runtime_mode="unknown",
            )
        )

    # Fields with no producer anywhere in the runtime — recorded honestly.
    unavailable.extend(
        [
            {"field": "node_posture", "reason": "no runtime producer for node posture"},
            {"field": "node_trust_rank", "reason": "no runtime producer for trust ranking (R-5)"},
            {"field": "routing_edges_outbound", "reason": "no routing-edge producer; edges are never invented"},
            {"field": "routing_edges_inbound", "reason": "no routing-edge producer; edges are never invented"},
            {"field": "node_capabilities", "reason": "no node-level capability inventory producer"},
            {"field": "node_port", "reason": "no runtime producer for port; rendered as null"},
            {"field": "node_certification", "reason": "certification overlays rejected until real producers exist (R-5)"},
            {"field": "node_fastlane", "reason": "no runtime producer for fastlane state"},
            {"field": "node_provenance", "reason": "no runtime producer for node provenance chains"},
        ]
    )

    mesh_id = runtime.mesh_id if runtime.mesh_id else "unknown"
    topology: dict[str, Any] = {
        # MeshTopology contract fields (SPA mesh/adapter.ts)
        "topology_id": f"topology-{runtime.node_id}",
        "nodes": nodes,
        "captured_at": captured_at,
        # topology_hash is added after the payload below is final; nodes carry
        # their own deterministic hashes already.
        # Honest topology-level context (runtime-derived extras)
        "source": "runtime_state",
        "topology_authority": "SutartiRuntime",
        "mesh_id": mesh_id,
        "runtime_mode": runtime.runtime_mode.value,
        "edges_present": False,
        "edges_absent_reason": "no routing-edge producer exists at runtime; edges are never invented",
        "cluster_membership": sorted(runtime.cluster_membership),
        "cluster_manifests": _declared_clusters(),
        "registry_convergence": _registry_convergence(runtime),
        "unavailable": unavailable,
    }
    topology["topology_hash"] = _canonical_hash(
        {k: v for k, v in topology.items() if k != "topology_hash"}
    )
    return topology
