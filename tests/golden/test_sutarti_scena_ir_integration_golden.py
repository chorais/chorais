from __future__ import annotations

from sutarti.engine.execution.executor import ExecutorRuntime
from sutarti.engine.runtime import SutartiEngine
from sutarti.engine.telemetry.runtime import TelemetryRuntime
from sutarti.ir import IRExecutionMapper, IRRegistry, IRScenaMapper
from sutarti.scena import ScenaExecutionAdapter, ScenaRegistry


def _scena_definition(scena_id: str) -> dict[str, object]:
    return {
        "scena_id": scena_id,
        "scena_version": "1.0.0",
        "scena_type": "flow",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Deterministic scena for scena-ir integration.",
            "scena_tags": ["scena", "ir"],
            "scena_capabilities": ["execute"],
            "scena_constraints": ["deterministic_only"],
            "scena_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "scena_nodes": [
            {"node_id": "start.scena", "node_type": "start", "node_metadata": {}},
            {"node_id": "map.scena", "node_type": "mapping", "node_metadata": {"mapping": {"state": "ok"}}},
            {"node_id": "end.scena", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start.scena": {"next": "map.scena"},
            "map.scena": {"next": "end.scena"},
        },
    }


def _ir_definition(ir_id: str, *, ir_type: str = "mapping", payload: dict[str, object] | None = None) -> dict[str, object]:
    return {
        "ir_id": ir_id,
        "ir_version": "1.0.0",
        "ir_type": ir_type,
        "ir_visibility": "public",
        "ir_metadata": {
            "ir_description": "Deterministic IR for scena-ir integration.",
            "ir_tags": ["scena", "ir"],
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


def test_golden_scena_to_ir_invocation_and_envelope_identity() -> None:
    telemetry = TelemetryRuntime()
    scena_registry = ScenaRegistry(telemetry=telemetry)
    ir_registry = IRRegistry(telemetry=telemetry)

    scena_registry.load_from_memory(_scena_definition("sutarti.scena.ir.golden"))
    ir_registry.load_from_memory(_ir_definition("sutarti.ir.scena.golden"))

    adapter = ScenaExecutionAdapter(
        registry=scena_registry,
        telemetry=telemetry,
        ir_registry=ir_registry,
        ir_execution_mapper=IRExecutionMapper(telemetry=telemetry),
    )

    result = adapter.execute(
        ExecutorRuntime(),
        scena_id="sutarti.scena.ir.golden",
        logical_time=3,
        metadata={"visibility": {"mode": "public", "exported": True}},
        ir_request={"ir_id": "sutarti.ir.scena.golden", "metadata": {"visibility": {"mode": "public", "exported": True}}},
    )

    assert result["scena_ir"]["envelope_hash"]
    assert result["envelope"]["metadata"]["scena_ir"]["envelope_hash"] == result["scena_ir"]["envelope_hash"]
    assert any(event["message"] == "scena->ir invocation validated" for event in telemetry.logger.events)


def test_golden_ir_to_scena_mapping_and_envelope_identity() -> None:
    telemetry = TelemetryRuntime()
    scena_registry = ScenaRegistry(telemetry=telemetry)
    ir_registry = IRRegistry(telemetry=telemetry)

    scena_registry.load_from_memory(_scena_definition("sutarti.target.scena"))
    contract = ir_registry.load_from_memory(
        _ir_definition(
            "sutarti.ir.to.scena.golden",
            ir_type="scena-call",
            payload={"scena_id": "sutarti.target.scena", "visibility": {"mode": "public", "exported": True}},
        )
    )

    mapper = IRScenaMapper(telemetry=telemetry, scena_registry=scena_registry)
    mapped = mapper.map_contract(contract)

    assert mapped["scena_id"] == "sutarti.target.scena"
    assert mapped["scena_ir"]["envelope_hash"]
    assert mapped["scena_definition"]["scena_metadata"]["scena_ir"]["envelope_hash"] == mapped["scena_ir"]["envelope_hash"]
    assert any(event["message"] == "ir->scena invocation validated" for event in telemetry.logger.events)


def test_golden_engine_routes_cover_scena_ir_execution() -> None:
    engine = SutartiEngine()
    engine.bootstrap()
    engine.state.scena_registry.load_from_memory(_scena_definition("sutarti.engine.scena.ir"))
    engine.state.ir_registry.load_from_memory(_ir_definition("sutarti.engine.ir.scena"))
    engine.state.ir_registry.load_from_memory(
        _ir_definition(
            "sutarti.engine.ir.to.scena",
            ir_type="scena-call",
            payload={"scena_id": "sutarti.engine.scena.ir", "visibility": {"mode": "public", "exported": True}},
        )
    )

    scena_to_ir = engine.route(
        "scena_to_ir_execution",
        {
            "scena_id": "sutarti.engine.scena.ir",
            "scena_metadata": {"visibility": {"mode": "public", "exported": True}},
            "ir_id": "sutarti.engine.ir.scena",
        },
        logical_time=5,
        source_instance="instance-a",
    )
    ir_to_scena = engine.route(
        "ir_to_scena_execution",
        {"ir_id": "sutarti.engine.ir.to.scena"},
        logical_time=6,
        source_instance="instance-a",
    )

    assert scena_to_ir["scena_id"] == "sutarti.engine.scena.ir"
    assert scena_to_ir["scena_ir"]["envelope_hash"]
    assert ir_to_scena["scena_id"] == "sutarti.engine.scena.ir"


def test_golden_ir_transform_integration_with_scena_ir_path() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    transform = engine.route(
        "ir_transform_execution",
        {"ir_id": "sutarti.bootstrap.ir"},
        logical_time=7,
        source_instance="instance-a",
    )

    assert transform["ir_id"] == "sutarti.bootstrap.ir"
    assert transform["ir_transform"]["after_hash"] == transform["ir_hash"]
