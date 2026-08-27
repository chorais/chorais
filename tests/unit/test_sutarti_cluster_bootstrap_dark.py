from __future__ import annotations

import pytest

from sutarti.cluster import ClusterAdapter, ClusterContractError, ClusterRegistry, ClusterRegistryError, ClusterSafetyError


def _valid_cluster_definition(cluster_id: str) -> dict[str, object]:
    return {
        "cluster_id": cluster_id,
        "cluster_version": "1.0.0",
        "routing_strategy": "stable_hash",
        "allow_cycles": False,
        "cluster_metadata": {
            "cluster_description": "Deterministic cluster bootstrap contract.",
            "cluster_tags": ["cluster", "sutarti", "dark"],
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
        ],
        "edges": [
            {"source": "cluster.primary", "target": "cluster.worker.1"},
        ],
    }


def test_dark_invalid_cluster_node_schema_rejected() -> None:
    definition = _valid_cluster_definition("sutarti.cluster.dark.node")
    definition["nodes"][0]["node_role"] = "invalid-role"

    with pytest.raises(ClusterContractError) as exc:
        ClusterRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-CLUSTER-NODE"


def test_dark_invalid_cluster_topology_unreachable_rejected() -> None:
    definition = _valid_cluster_definition("sutarti.cluster.dark.topology")
    definition["nodes"].append(
        {
            "node_id": "cluster.unreachable",
            "node_role": "secondary",
            "node_capabilities": ["execute"],
            "node_constraints": ["deterministic_only"],
            "node_metadata": {"weight": 25, "zone": "edge"},
        }
    )

    with pytest.raises(ClusterContractError) as exc:
        ClusterRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-CLUSTER-TOPOLOGY"


def test_dark_invalid_cluster_routing_strategy_rejected() -> None:
    definition = _valid_cluster_definition("sutarti.cluster.dark.strategy")
    definition["routing_strategy"] = "randomized"

    with pytest.raises(ClusterContractError) as exc:
        ClusterRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-CLUSTER-TOPOLOGY"


def test_dark_unsafe_cluster_operation_rejected() -> None:
    registry = ClusterRegistry()
    topology = registry.load_from_memory(_valid_cluster_definition("sutarti.cluster.dark.safety"))
    adapter = ClusterAdapter(registry=registry)

    with pytest.raises(ClusterSafetyError) as exc:
        adapter.route_request(
            cluster_id=topology.cluster_id,
            request={
                "cluster_id": topology.cluster_id,
                "route_kind": "persona",
                "persona_id": "sutarti.bootstrap",
                "metadata": {"secret": "do-not-allow", "visibility": {"mode": "public", "exported": True}},
            },
            logical_time=1,
            source="dark",
        )

    assert exc.value.envelope.code == "E-SUT-CLUSTER-SAFETY-METADATA"


def test_dark_tampered_cluster_hash_rejected() -> None:
    definition = _valid_cluster_definition("sutarti.cluster.dark.hash")
    definition["cluster_hash"] = "tampered"

    with pytest.raises(ClusterContractError) as exc:
        ClusterRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-CLUSTER-TOPOLOGY-HASH"


def test_dark_missing_cluster_lookup_rejected() -> None:
    adapter = ClusterAdapter(registry=ClusterRegistry())

    with pytest.raises(ClusterRegistryError) as exc:
        adapter.route_request(
            cluster_id="sutarti.cluster.unknown",
            request={
                "cluster_id": "sutarti.cluster.unknown",
                "route_kind": "persona",
                "persona_id": "sutarti.bootstrap",
                "metadata": {"visibility": {"mode": "public", "exported": True}},
            },
            logical_time=1,
            source="dark",
        )

    assert exc.value.envelope.code == "E-SUT-CLUSTER-REGISTRY"
