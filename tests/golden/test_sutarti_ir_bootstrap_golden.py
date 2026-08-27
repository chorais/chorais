from __future__ import annotations

from sutarti.engine.execution.executor import ExecutorRuntime
from sutarti.engine.runtime import SutartiEngine
from sutarti.engine.telemetry.runtime import TelemetryRuntime
from sutarti.ir import IRExecutionMapper, IRPersonaMapper, IRRegistry, IRScenaMapper
from sutarti.persona import PersonaExecutionAdapter, PersonaRegistry
from sutarti.scena import ScenaExecutionAdapter, ScenaRegistry


def _persona_definition() -> dict[str, object]:
    return {
        "persona_id": "sutarti.bootstrap",
        "persona_version": "1.0.0",
        "persona_name": "Sutarti Bootstrap Persona",
        "persona_description": "Deterministic bootstrap persona for IR integration.",
        "capabilities": ["execute"],
        "constraints": ["deterministic_only", "single_persona"],
        "safety_rules": ["require_capability_execute", "require_deterministic_execution", "require_public_metadata", "require_version_match"],
        "verification_rules": ["verify_contract_hash", "verify_execution_request"],
        "metadata": {"visibility": {"mode": "public", "exported": True}},
    }


def _scena_definition() -> dict[str, object]:
    return {
        "scena_id": "sutarti.execution.ir.scena",
        "scena_version": "1.0.0",
        "scena_type": "flow",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Deterministic scena for IR bootstrap.",
            "scena_tags": ["ir", "bootstrap"],
            "scena_capabilities": ["execute"],
            "scena_constraints": ["deterministic_only"],
            "scena_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "scena_nodes": [
            {"node_id": "start.ir.scena", "node_type": "start", "node_metadata": {}},
            {"node_id": "map.ir.scena", "node_type": "mapping", "node_metadata": {"mapping": {"state": "ok"}}},
            {"node_id": "end.ir.scena", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start.ir.scena": {"next": "map.ir.scena"},
            "map.ir.scena": {"next": "end.ir.scena"},
        },
    }


def _ir_definition(ir_id: str, ir_type: str, payload: dict[str, object] | None = None) -> dict[str, object]:
    return {
        "ir_id": ir_id,
        "ir_version": "1.0.0",
        "ir_type": ir_type,
        "ir_visibility": "public",
        "ir_metadata": {
            "ir_description": f"Deterministic {ir_type} IR.",
            "ir_tags": ["ir", "bootstrap"],
            "ir_capabilities": ["execute"],
            "ir_constraints": ["deterministic_only"],
            "ir_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "ir_nodes": [
            {"node_id": f"start.{ir_id}", "node_type": "start", "node_metadata": {}},
            {"node_id": f"map.{ir_id}", "node_type": "mapping", "node_metadata": {"mapping": {"state": "ok"}}},
            {"node_id": f"end.{ir_id}", "node_type": "end", "node_metadata": {}},
        ],
        "ir_edges": [
            {"source": f"start.{ir_id}", "transition": "next", "target": f"map.{ir_id}"},
            {"source": f"map.{ir_id}", "transition": "next", "target": f"end.{ir_id}"},
        ],
        "ir_payload": payload or {"visibility": {"mode": "public", "exported": True}},
    }


def test_golden_ir_load_lookup_and_hash() -> None:
    telemetry_left = TelemetryRuntime()
    telemetry_right = TelemetryRuntime()
    left_registry = IRRegistry(telemetry=telemetry_left)
    right_registry = IRRegistry(telemetry=telemetry_right)

    left_contract = left_registry.load_from_memory(_ir_definition("sutarti.execution.ir.load", "mapping"))
    right_contract = right_registry.load_from_memory(_ir_definition("sutarti.execution.ir.load", "mapping"))

    assert left_contract.ir_hash == right_contract.ir_hash
    assert left_registry.ir_hash("sutarti.execution.ir.load") == right_registry.ir_hash("sutarti.execution.ir.load")
    assert any(event["message"] == "ir loaded" for event in telemetry_left.logger.events)


def test_golden_ir_mapping_and_adapter_integration() -> None:
    telemetry = TelemetryRuntime()
    ir_registry = IRRegistry(telemetry=telemetry)
    mapping_contract = ir_registry.load_from_memory(_ir_definition("sutarti.execution.ir.map", "mapping"))
    persona_contract = ir_registry.load_from_memory(_ir_definition("sutarti.execution.ir.persona", "persona-call", {"persona_id": "sutarti.bootstrap"}))
    scena_contract = ir_registry.load_from_memory(_ir_definition("sutarti.execution.ir.scena", "scena-call", {"scena_id": "sutarti.execution.ir.scena"}))

    scena_mapper = IRScenaMapper(telemetry=telemetry)
    persona_mapper = IRPersonaMapper(telemetry=telemetry)
    execution_mapper = IRExecutionMapper(telemetry=telemetry)

    scena_projection = scena_mapper.map_contract(mapping_contract)
    persona_projection = persona_mapper.map_request(persona_contract)
    execution_projection = execution_mapper.map_request(scena_contract)

    assert scena_projection["scena_id"] == "sutarti.execution.ir.map.scena"
    assert persona_projection["persona_id"] == "sutarti.bootstrap"
    assert execution_projection["scena_id"] == "sutarti.execution.ir.scena"

    scena_registry = ScenaRegistry()
    scena_registry.load_from_memory(_scena_definition())
    scena_result = ScenaExecutionAdapter(
        registry=scena_registry,
        ir_registry=ir_registry,
        ir_execution_mapper=execution_mapper,
        telemetry=telemetry,
    ).execute(
        ExecutorRuntime(),
        scena_id="sutarti.execution.ir.scena",
        logical_time=5,
        metadata={"visibility": {"mode": "public", "exported": True}},
        ir_request={"ir_id": "sutarti.execution.ir.map"},
    )

    persona_registry = PersonaRegistry()
    persona_registry.load_from_memory(_persona_definition())
    persona_result = PersonaExecutionAdapter(
        registry=persona_registry,
        ir_registry=ir_registry,
        ir_execution_mapper=execution_mapper,
    ).execute(
        ExecutorRuntime(),
        persona_id="sutarti.bootstrap",
        steps=[{"step_id": "step.ir.bootstrap", "step_version": "1.0.0", "depends_on": []}],
        logical_time=7,
        metadata={"visibility": {"mode": "public", "exported": True}},
        ir_request={"ir_id": "sutarti.execution.ir.persona"},
    )

    engine = SutartiEngine()
    engine.bootstrap()
    engine.state.ir_registry.load_from_memory(_ir_definition("sutarti.execution.ir.engine", "scena-call", {"scena_id": "sutarti.bootstrap.scena"}))
    engine_result = engine.route(
        "ir_to_execution",
        {"ir_id": "sutarti.execution.ir.engine"},
        logical_time=9,
        source_instance="instance-a",
    )

    assert scena_result["ir_id"] == "sutarti.execution.ir.map"
    assert scena_result["envelope"]["metadata"]["ir"]["ir_id"] == "sutarti.execution.ir.map"
    assert persona_result["ir_id"] == "sutarti.execution.ir.persona"
    assert persona_result["envelope"]["metadata"]["ir"]["ir_id"] == "sutarti.execution.ir.persona"
    assert engine_result["ir_id"] == "sutarti.execution.ir.engine"
    assert any(event["message"] == "ir mapped to execution" for event in telemetry.logger.events)
