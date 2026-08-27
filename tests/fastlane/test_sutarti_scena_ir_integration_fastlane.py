from __future__ import annotations

from sutarti.engine.execution.executor import ExecutorRuntime
from sutarti.ir import IRExecutionMapper, IRRegistry, IRScenaMapper
from sutarti.scena import ScenaExecutionAdapter, ScenaRegistry


def _scena_definition(scena_id: str) -> dict[str, object]:
    return {
        "scena_id": scena_id,
        "scena_version": "1.0.0",
        "scena_type": "flow",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Fastlane scena-ir scena.",
            "scena_tags": ["fastlane"],
            "scena_capabilities": ["execute"],
            "scena_constraints": ["deterministic_only"],
            "scena_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "scena_nodes": [
            {"node_id": "start.fast", "node_type": "start", "node_metadata": {}},
            {"node_id": "map.fast", "node_type": "mapping", "node_metadata": {"mapping": {"state": "ok"}}},
            {"node_id": "end.fast", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start.fast": {"next": "map.fast"},
            "map.fast": {"next": "end.fast"},
        },
    }


def _ir_definition(ir_id: str, *, ir_type: str = "mapping", payload: dict[str, object] | None = None) -> dict[str, object]:
    return {
        "ir_id": ir_id,
        "ir_version": "1.0.0",
        "ir_type": ir_type,
        "ir_visibility": "public",
        "ir_metadata": {
            "ir_description": "Fastlane scena-ir ir.",
            "ir_tags": ["fastlane"],
            "ir_capabilities": ["execute"],
            "ir_constraints": ["deterministic_only"],
            "ir_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "ir_nodes": [
            {"node_id": "start.ir", "node_type": "start", "node_metadata": {}},
            {"node_id": "map.ir", "node_type": "mapping", "node_metadata": {"mapping": {"state": "ok"}}},
            {"node_id": "end.ir", "node_type": "end", "node_metadata": {}},
        ],
        "ir_edges": [
            {"source": "start.ir", "transition": "next", "target": "map.ir"},
            {"source": "map.ir", "transition": "next", "target": "end.ir"},
        ],
        "ir_payload": payload or {"visibility": {"mode": "public", "exported": True}},
    }


def test_fastlane_minimal_scena_to_ir_invocation() -> None:
    scena_registry = ScenaRegistry()
    ir_registry = IRRegistry()
    scena_registry.load_from_memory(_scena_definition("sutarti.fastlane.scena.ir"))
    ir_registry.load_from_memory(_ir_definition("sutarti.fastlane.ir.scena"))

    adapter = ScenaExecutionAdapter(
        registry=scena_registry,
        ir_registry=ir_registry,
        ir_execution_mapper=IRExecutionMapper(),
    )

    result = adapter.execute(
        ExecutorRuntime(),
        scena_id="sutarti.fastlane.scena.ir",
        ir_request={"ir_id": "sutarti.fastlane.ir.scena", "metadata": {"visibility": {"mode": "public", "exported": True}}},
    )

    assert result["scena_ir"]["envelope_hash"]


def test_fastlane_minimal_ir_to_scena_invocation() -> None:
    scena_registry = ScenaRegistry()
    ir_registry = IRRegistry()
    scena_registry.load_from_memory(_scena_definition("sutarti.fastlane.target.scena"))
    contract = ir_registry.load_from_memory(
        _ir_definition(
            "sutarti.fastlane.ir.to.scena",
            ir_type="scena-call",
            payload={"scena_id": "sutarti.fastlane.target.scena", "visibility": {"mode": "public", "exported": True}},
        )
    )

    mapped = IRScenaMapper(scena_registry=scena_registry).map_contract(contract)

    assert mapped["scena_id"] == "sutarti.fastlane.target.scena"
    assert mapped["scena_ir"]["envelope_hash"]
