from __future__ import annotations

from sutarti.cluster import ClusterAdapter, ClusterRegistry
from sutarti.engine.runtime import SutartiEngine
from sutarti.engine.telemetry.runtime import TelemetryRuntime


def _cluster_definition(cluster_id: str, *, strategy: str = "stable_hash") -> dict[str, object]:
    return {
        "cluster_id": cluster_id,
        "cluster_version": "1.0.0",
        "routing_strategy": strategy,
        "allow_cycles": False,
        "cluster_metadata": {
            "cluster_description": "Deterministic cluster bootstrap contract.",
            "cluster_tags": ["cluster", "sutarti", "golden"],
            "cluster_capabilities": ["route", "execute"],
            "cluster_constraints": ["deterministic_only"],
            "cluster_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "nodes": [
            {
                "node_id": "cluster.primary",
                "node_role": "primary",
                "node_capabilities": ["execute", "execute_persona", "execute_scena", "execute_ir"],
                "node_constraints": ["deterministic_only"],
                "node_metadata": {"weight": 100, "zone": "core"},
            },
            {
                "node_id": "cluster.worker.1",
                "node_role": "worker",
                "node_capabilities": ["execute", "execute_ir", "execute_scena"],
                "node_constraints": ["deterministic_only"],
                "node_metadata": {"weight": 50, "zone": "edge"},
            },
            {
                "node_id": "cluster.gateway",
                "node_role": "gateway",
                "node_capabilities": ["execute", "execute_persona"],
                "node_constraints": ["deterministic_only"],
                "node_metadata": {"weight": 75, "zone": "ingress"},
            },
        ],
        "edges": [
            {"source": "cluster.primary", "target": "cluster.worker.1"},
            {"source": "cluster.primary", "target": "cluster.gateway"},
            {"source": "cluster.gateway", "target": "cluster.worker.1"},
        ],
    }


def test_golden_cluster_registry_load_and_hash() -> None:
    telemetry = TelemetryRuntime()
    registry = ClusterRegistry(telemetry=telemetry)
    topology = registry.load_from_memory(_cluster_definition("sutarti.cluster.golden"))

    assert topology.cluster_hash
    assert registry.cluster_hash("sutarti.cluster.golden") == topology.cluster_hash
    assert any(event["message"] == "cluster loaded" for event in telemetry.logger.events)


def test_golden_cluster_routing_deterministic_selection() -> None:
    registry = ClusterRegistry()
    topology = registry.load_from_memory(_cluster_definition("sutarti.cluster.route.golden", strategy="stable_hash"))
    adapter = ClusterAdapter(registry=registry)

    first = adapter.route_request(
        cluster_id=topology.cluster_id,
        request={
            "cluster_id": topology.cluster_id,
            "route_kind": "persona",
            "persona_id": "sutarti.bootstrap",
            "metadata": {"visibility": {"mode": "public", "exported": True}},
        },
        logical_time=1,
        source="golden",
    )
    second = adapter.route_request(
        cluster_id=topology.cluster_id,
        request={
            "cluster_id": topology.cluster_id,
            "route_kind": "persona",
            "persona_id": "sutarti.bootstrap",
            "metadata": {"visibility": {"mode": "public", "exported": True}},
        },
        logical_time=2,
        source="golden",
    )

    assert first["node_id"] == second["node_id"]
    assert first["cluster_envelope"]["envelope_hash"] == second["cluster_envelope"]["envelope_hash"]


def test_golden_engine_cluster_route_scena_execution() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    result = engine.route(
        "cluster_execution",
        {
            "cluster_id": "sutarti.bootstrap.cluster",
            "route_kind": "scena",
            "scena_id": "sutarti.bootstrap.scena",
            "scena_metadata": {"visibility": {"mode": "public", "exported": True}},
            "decision_inputs": {},
        },
        logical_time=7,
        source_instance="instance-a",
    )

    assert result["scena_id"] == "sutarti.bootstrap.scena"
    assert result["cluster"]["cluster_id"] == "sutarti.bootstrap.cluster"
    assert result["envelope"]["metadata"]["cluster"]["cluster_id"] == "sutarti.bootstrap.cluster"


def test_golden_cluster_telemetry_events() -> None:
    telemetry = TelemetryRuntime()
    registry = ClusterRegistry(telemetry=telemetry)
    registry.load_from_memory(_cluster_definition("sutarti.cluster.telemetry.golden"))
    adapter = ClusterAdapter(registry=registry, telemetry=telemetry)

    context = adapter.route_request(
        cluster_id="sutarti.cluster.telemetry.golden",
        request={
            "cluster_id": "sutarti.cluster.telemetry.golden",
            "route_kind": "mixed",
            "persona_id": "sutarti.bootstrap",
            "scena_id": "sutarti.bootstrap.scena",
            "ir_id": "sutarti.bootstrap.ir",
            "metadata": {"visibility": {"mode": "public", "exported": True}},
        },
        logical_time=5,
        source="telemetry",
    )

    assert context["cluster_envelope"]["envelope_hash"]
    messages = [event["message"] for event in telemetry.logger.events]
    assert "cluster loaded" in messages
    assert "cluster route resolved" in messages
