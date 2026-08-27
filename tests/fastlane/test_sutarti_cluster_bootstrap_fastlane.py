from __future__ import annotations

from sutarti.cluster import ClusterAdapter, ClusterRegistry
from sutarti.engine.runtime import SutartiEngine


def _minimal_cluster_definition(cluster_id: str) -> dict[str, object]:
    return {
        "cluster_id": cluster_id,
        "cluster_version": "1.0.0",
        "routing_strategy": "primary_first",
        "allow_cycles": False,
        "cluster_metadata": {
            "cluster_description": "Minimal deterministic cluster.",
            "cluster_tags": ["fastlane", "cluster"],
            "cluster_capabilities": ["route", "execute"],
            "cluster_constraints": ["deterministic_only"],
            "cluster_telemetry_metadata": {"visibility": {"mode": "public", "exported": True}},
        },
        "nodes": [
            {
                "node_id": "cluster.primary",
                "node_role": "primary",
                "node_capabilities": ["execute", "execute_persona"],
                "node_constraints": ["deterministic_only"],
                "node_metadata": {"zone": "core"},
            }
        ],
        "edges": [],
    }


def test_fastlane_minimal_cluster_routing() -> None:
    registry = ClusterRegistry()
    topology = registry.load_from_memory(_minimal_cluster_definition("sutarti.cluster.fastlane"))
    adapter = ClusterAdapter(registry=registry)

    context = adapter.route_request(
        cluster_id=topology.cluster_id,
        request={
            "cluster_id": topology.cluster_id,
            "route_kind": "persona",
            "persona_id": "sutarti.bootstrap",
            "metadata": {"visibility": {"mode": "public", "exported": True}},
        },
        logical_time=1,
        source="fastlane",
    )

    assert context["node_id"] == "cluster.primary"
    assert context["cluster_envelope"]["envelope_hash"]


def test_fastlane_minimal_persona_cluster_invocation() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    result = engine.route(
        "cluster_execution",
        {
            "cluster_id": "sutarti.bootstrap.cluster",
            "route_kind": "persona",
            "persona_id": "sutarti.bootstrap",
            "steps": [{"step_id": "persona.fastlane.step", "step_version": "1.0.0", "depends_on": []}],
            "persona_metadata": {"visibility": {"mode": "public", "exported": True}},
        },
        logical_time=2,
        source_instance="instance-a",
    )

    assert result["persona_id"] == "sutarti.bootstrap"
    assert result["cluster"]["cluster_id"] == "sutarti.bootstrap.cluster"
