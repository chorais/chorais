from __future__ import annotations

from sutarti.cluster import ClusterExecutionRuntime, ClusterRegistry
from sutarti.engine.runtime import SutartiEngine
from sutarti.engine.telemetry.runtime import TelemetryRuntime


def _cluster_definition(cluster_id: str) -> dict[str, object]:
    return {
        "cluster_id": cluster_id,
        "cluster_version": "1.0.0",
        "routing_strategy": "stable_hash",
        "allow_cycles": False,
        "cluster_metadata": {
            "cluster_description": "Deterministic cluster execution contract.",
            "cluster_tags": ["cluster", "sutarti", "execution", "golden"],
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
                "node_id": "cluster.gateway",
                "node_role": "gateway",
                "node_capabilities": ["execute", "execute_persona", "execute_scena"],
                "node_constraints": ["deterministic_only"],
                "node_metadata": {"weight": 75, "zone": "ingress"},
            },
            {
                "node_id": "cluster.worker.1",
                "node_role": "worker",
                "node_capabilities": ["execute", "execute_ir", "execute_scena"],
                "node_constraints": ["deterministic_only"],
                "node_metadata": {"weight": 50, "zone": "edge"},
            },
        ],
        "edges": [
            {"source": "cluster.primary", "target": "cluster.gateway"},
            {"source": "cluster.primary", "target": "cluster.worker.1"},
            {"source": "cluster.gateway", "target": "cluster.worker.1"},
        ],
    }


def test_golden_cluster_execution_runtime_deterministic_envelope() -> None:
    registry = ClusterRegistry()
    topology = registry.load_from_memory(_cluster_definition("sutarti.cluster.execution.golden"))
    runtime = ClusterExecutionRuntime(registry=registry)

    request = {
        "cluster_id": topology.cluster_id,
        "route_kind": "mixed",
        "persona_id": "sutarti.bootstrap",
        "scena_id": "sutarti.bootstrap.scena",
        "ir_id": "sutarti.bootstrap.ir",
        "scheduling_strategy": "phase_order",
        "failover_strategy": "next_eligible",
        "retry_strategy": "bounded_linear",
        "load_balancing_strategy": "weighted_sorted",
        "max_attempts": 3,
        "metadata": {"visibility": {"mode": "public", "exported": True}},
    }

    first = runtime.execute(cluster_id=topology.cluster_id, request=request, logical_time=3, source="golden")
    second = runtime.execute(cluster_id=topology.cluster_id, request=request, logical_time=4, source="golden")

    assert first["cluster_id"] == topology.cluster_id
    assert first["execution_order"] == ["persona", "scena", "ir"]
    assert first["retry_plan"] == ["attempt_1", "attempt_2", "attempt_3"]
    assert first["cluster_execution_envelope"]["envelope_hash"] == second["cluster_execution_envelope"]["envelope_hash"]


def test_golden_cluster_execution_engine_integration() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    result = engine.route(
        "cluster_execution",
        {
            "cluster_id": "sutarti.bootstrap.cluster",
            "route_kind": "persona",
            "persona_id": "sutarti.bootstrap",
            "steps": [{"step_id": "persona.exec.step", "step_version": "1.0.0", "depends_on": []}],
            "cluster_request": {
                "cluster_id": "sutarti.bootstrap.cluster",
                "route_kind": "persona",
                "scheduling_strategy": "phase_order",
                "failover_strategy": "next_eligible",
                "retry_strategy": "bounded_linear",
                "load_balancing_strategy": "weighted_sorted",
                "max_attempts": 2,
                "metadata": {"visibility": {"mode": "public", "exported": True}},
            },
            "persona_metadata": {"visibility": {"mode": "public", "exported": True}},
        },
        logical_time=8,
        source_instance="instance-a",
    )

    assert result["cluster"]["cluster_id"] == "sutarti.bootstrap.cluster"
    assert result["cluster"]["cluster_execution_envelope"]["envelope_hash"]
    assert result["cluster"]["retry_strategy"] == "bounded_linear"


def test_golden_cluster_execution_telemetry_events() -> None:
    telemetry = TelemetryRuntime()
    registry = ClusterRegistry(telemetry=telemetry)
    topology = registry.load_from_memory(_cluster_definition("sutarti.cluster.execution.telemetry"))
    runtime = ClusterExecutionRuntime(registry=registry, telemetry=telemetry)

    context = runtime.execute(
        cluster_id=topology.cluster_id,
        request={
            "cluster_id": topology.cluster_id,
            "route_kind": "ir",
            "ir_id": "sutarti.bootstrap.ir",
            "scheduling_strategy": "phase_order",
            "failover_strategy": "next_eligible",
            "retry_strategy": "bounded_linear",
            "load_balancing_strategy": "weighted_sorted",
            "metadata": {"visibility": {"mode": "public", "exported": True}},
        },
        logical_time=11,
        source="telemetry",
    )

    assert context["cluster_execution_envelope"]["envelope_hash"]
    messages = [event.get("message", "") for event in telemetry.logger.events]
    assert "cluster dispatch resolved" in messages
    assert "cluster scheduling resolved" in messages
    assert "cluster failover resolved" in messages
    assert "cluster retry resolved" in messages
    assert "cluster execution resolved" in messages
