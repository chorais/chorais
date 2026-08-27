from __future__ import annotations

from sutarti.engine.runtime import SutartiEngine
from sutarti.engine.telemetry.runtime import TelemetryRuntime
from sutarti.ir import IRExecutionMapper, IRRegistry


def _transform_ir_definition(ir_id: str, *, ir_type: str = "mapping", payload: dict[str, object] | None = None) -> dict[str, object]:
    return {
        "ir_id": ir_id,
        "ir_version": "1.0.0",
        "ir_type": ir_type,
        "ir_visibility": "public",
        "ir_metadata": {
            "ir_description": "IR transforms golden contract.",
            "ir_tags": ["z-tag", "a-tag", "a-tag"],
            "ir_capabilities": ["execute", "execute"],
            "ir_constraints": ["single_path", "deterministic_only", "single_path"],
            "ir_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "ir_nodes": [
            {"node_id": "map.one", "node_type": "mapping", "node_metadata": {"mapping": {"ok": True}}},
            {"node_id": "start.one", "node_type": "start", "node_metadata": {}},
            {"node_id": "dead.one", "node_type": "mapping", "node_metadata": {}},
            {"node_id": "end.one", "node_type": "end", "node_metadata": {}},
            {"node_id": "map.one", "node_type": "mapping", "node_metadata": {"mapping": {"stable": "yes"}}},
        ],
        "ir_edges": [
            {"source": "start.one", "transition": "next", "target": "map.one"},
            {"source": "start.one", "transition": "next", "target": "map.one"},
            {"source": "map.one", "transition": "next", "target": "end.one"},
            {"source": "dead.one", "transition": "next", "target": "end.one"},
        ],
        "ir_payload": payload
        or {
            "constants": [
                {"key": "beta", "value": 2},
                {"key": "alpha", "value": 1},
            ],
            "visibility": {"mode": "public", "exported": True},
        },
    }


def test_golden_ir_transforms_registry_and_hash_stability() -> None:
    telemetry = TelemetryRuntime()
    left = IRRegistry(telemetry=telemetry)
    right = IRRegistry(telemetry=TelemetryRuntime())

    left_contract = left.load_from_memory(_transform_ir_definition("sutarti.ir.transforms.golden"))
    right_contract = right.load_from_memory(_transform_ir_definition("sutarti.ir.transforms.golden"))

    assert left_contract.ir_hash == right_contract.ir_hash
    assert "folded_constants" in dict(left_contract.ir_payload)
    assert "constants" not in dict(left_contract.ir_payload)
    assert "semantic_bindings" in dict(left_contract.ir_payload)
    node_ids = [node.node_id for node in left_contract.ir_nodes]
    assert "dead.one" not in node_ids
    assert any(event["message"] == "ir diff computed" for event in telemetry.logger.events)


def test_golden_ir_transforms_engine_and_execution_mapper_integration() -> None:
    engine = SutartiEngine()
    engine.bootstrap()
    contract = engine.state.ir_registry.load_from_memory(
        _transform_ir_definition(
            "sutarti.ir.transforms.engine",
            ir_type="scena-call",
            payload={
                "scena_id": "sutarti.bootstrap.scena",
                "constants": [{"key": "alpha", "value": 1}],
                "visibility": {"mode": "public", "exported": True},
            },
        )
    )

    mapper = IRExecutionMapper(telemetry=engine.telemetry, transformer=engine.state.ir_transform_runtime)
    mapped = mapper.map_request(contract)
    transform_route_result = engine.route(
        "ir_transform_execution",
        {"ir_id": "sutarti.ir.transforms.engine"},
        logical_time=10,
        source_instance="sutarti.local",
    )

    assert "ir_transform" in mapped
    assert mapped["ir_transform"]["after_hash"] == mapped["ir_hash"]
    assert transform_route_result["ir_id"] == "sutarti.ir.transforms.engine"
    assert transform_route_result["ir_transform"]["after_hash"] == transform_route_result["ir_hash"]
