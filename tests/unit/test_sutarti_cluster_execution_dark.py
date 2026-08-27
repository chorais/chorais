from __future__ import annotations

import pytest

from sutarti.cluster import ClusterExecutionError, ClusterExecutionRuntime, ClusterRegistry


def _cluster_definition(cluster_id: str) -> dict[str, object]:
    return {
        "cluster_id": cluster_id,
        "cluster_version": "1.0.0",
        "routing_strategy": "primary_first",
        "allow_cycles": False,
        "cluster_metadata": {
            "cluster_description": "Deterministic cluster execution dark contract.",
            "cluster_tags": ["cluster", "sutarti", "execution", "dark"],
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
                "node_capabilities": ["execute", "execute_ir"],
                "node_constraints": ["deterministic_only"],
                "node_metadata": {"weight": 50, "zone": "edge"},
            },
        ],
        "edges": [{"source": "cluster.primary", "target": "cluster.worker.1"}],
    }


def test_dark_invalid_scheduling_strategy_rejected() -> None:
    registry = ClusterRegistry()
    topology = registry.load_from_memory(_cluster_definition("sutarti.cluster.execution.dark.scheduling"))
    runtime = ClusterExecutionRuntime(registry=registry)

    with pytest.raises(ClusterExecutionError) as exc:
        runtime.execute(
            cluster_id=topology.cluster_id,
            request={
                "cluster_id": topology.cluster_id,
                "route_kind": "persona",
                "persona_id": "sutarti.bootstrap",
                "scheduling_strategy": "randomized",
                "metadata": {"visibility": {"mode": "public", "exported": True}},
            },
        )

    assert exc.value.envelope.code == "E-SUT-CLUSTER-SCHED"


def test_dark_invalid_failover_strategy_rejected() -> None:
    registry = ClusterRegistry()
    topology = registry.load_from_memory(_cluster_definition("sutarti.cluster.execution.dark.failover"))
    runtime = ClusterExecutionRuntime(registry=registry)

    with pytest.raises(ClusterExecutionError) as exc:
        runtime.execute(
            cluster_id=topology.cluster_id,
            request={
                "cluster_id": topology.cluster_id,
                "route_kind": "scena",
                "scena_id": "sutarti.bootstrap.scena",
                "failover_strategy": "randomized",
                "metadata": {"visibility": {"mode": "public", "exported": True}},
            },
        )

    assert exc.value.envelope.code == "E-SUT-CLUSTER-FAILOVER"


def test_dark_invalid_retry_strategy_rejected() -> None:
    registry = ClusterRegistry()
    topology = registry.load_from_memory(_cluster_definition("sutarti.cluster.execution.dark.retry"))
    runtime = ClusterExecutionRuntime(registry=registry)

    with pytest.raises(ClusterExecutionError) as exc:
        runtime.execute(
            cluster_id=topology.cluster_id,
            request={
                "cluster_id": topology.cluster_id,
                "route_kind": "ir",
                "ir_id": "sutarti.bootstrap.ir",
                "retry_strategy": "exponential",
                "metadata": {"visibility": {"mode": "public", "exported": True}},
            },
        )

    assert exc.value.envelope.code == "E-SUT-CLUSTER-RETRY"


def test_dark_invalid_retry_bounds_rejected() -> None:
    registry = ClusterRegistry()
    topology = registry.load_from_memory(_cluster_definition("sutarti.cluster.execution.dark.retry.bounds"))
    runtime = ClusterExecutionRuntime(registry=registry)

    with pytest.raises(ClusterExecutionError) as exc:
        runtime.execute(
            cluster_id=topology.cluster_id,
            request={
                "cluster_id": topology.cluster_id,
                "route_kind": "persona",
                "persona_id": "sutarti.bootstrap",
                "retry_strategy": "bounded_linear",
                "max_attempts": 9,
                "metadata": {"visibility": {"mode": "public", "exported": True}},
            },
        )

    assert exc.value.envelope.code == "E-SUT-CLUSTER-RETRY"


def test_dark_invalid_load_balancing_strategy_rejected() -> None:
    registry = ClusterRegistry()
    topology = registry.load_from_memory(_cluster_definition("sutarti.cluster.execution.dark.lb"))
    runtime = ClusterExecutionRuntime(registry=registry)

    with pytest.raises(ClusterExecutionError) as exc:
        runtime.execute(
            cluster_id=topology.cluster_id,
            request={
                "cluster_id": topology.cluster_id,
                "route_kind": "persona",
                "persona_id": "sutarti.bootstrap",
                "load_balancing_strategy": "randomized",
                "metadata": {"visibility": {"mode": "public", "exported": True}},
            },
        )

    assert exc.value.envelope.code == "E-SUT-CLUSTER-LB"
