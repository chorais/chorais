from __future__ import annotations

from sutarti.cluster import ClusterExecutionRuntime, ClusterRegistry


def _minimal_cluster_definition(cluster_id: str) -> dict[str, object]:
    return {
        "cluster_id": cluster_id,
        "cluster_version": "1.0.0",
        "routing_strategy": "primary_first",
        "allow_cycles": False,
        "cluster_metadata": {
            "cluster_description": "Minimal deterministic cluster execution.",
            "cluster_tags": ["fastlane", "cluster", "execution"],
            "cluster_capabilities": ["route", "execute"],
            "cluster_constraints": ["deterministic_only"],
            "cluster_telemetry_metadata": {"visibility": {"mode": "public", "exported": True}},
        },
        "nodes": [
            {
                "node_id": "cluster.primary",
                "node_role": "primary",
                "node_capabilities": ["execute", "execute_persona", "execute_scena", "execute_ir"],
                "node_constraints": ["deterministic_only"],
                "node_metadata": {"weight": 100, "zone": "core"},
            }
        ],
        "edges": [],
    }


def test_fastlane_minimal_cluster_execution_runtime() -> None:
    registry = ClusterRegistry()
    topology = registry.load_from_memory(_minimal_cluster_definition("sutarti.cluster.execution.fastlane"))
    runtime = ClusterExecutionRuntime(registry=registry)

    context = runtime.execute(
        cluster_id=topology.cluster_id,
        request={
            "cluster_id": topology.cluster_id,
            "route_kind": "persona",
            "persona_id": "sutarti.bootstrap",
            "scheduling_strategy": "single_pass",
            "retry_strategy": "none",
            "metadata": {"visibility": {"mode": "public", "exported": True}},
        },
        logical_time=2,
        source="fastlane",
    )

    assert context["node_id"] == "cluster.primary"
    assert context["retry_plan"] == ["attempt_1"]
    assert context["execution_order"] == ["execution"]
    assert context["cluster_execution_envelope"]["envelope_hash"]
