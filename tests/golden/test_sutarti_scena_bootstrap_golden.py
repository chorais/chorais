from __future__ import annotations

from sutarti.engine.execution.executor import ExecutorRuntime
from sutarti.engine.runtime import SutartiEngine
from sutarti.engine.telemetry.runtime import TelemetryRuntime
from sutarti.persona import PersonaExecutionAdapter, PersonaRegistry
from sutarti.scena import ScenaExecutionAdapter, ScenaRegistry


def _persona_definition() -> dict[str, object]:
    return {
        "persona_id": "sutarti.bootstrap",
        "persona_version": "1.0.0",
        "persona_name": "Sutarti Bootstrap Persona",
        "persona_description": "Deterministic bootstrap persona for engine execution.",
        "capabilities": ["execute"],
        "constraints": ["deterministic_only", "single_persona"],
        "safety_rules": [
            "require_capability_execute",
            "require_deterministic_execution",
            "require_public_metadata",
            "require_version_match",
        ],
        "verification_rules": ["verify_contract_hash", "verify_execution_request"],
        "metadata": {"visibility": {"mode": "public", "exported": True}},
    }


def _flow_scena_definition() -> dict[str, object]:
    return {
        "scena_id": "sutarti.bootstrap.scena.flow",
        "scena_version": "1.0.0",
        "scena_type": "flow",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Deterministic flow scena.",
            "scena_tags": ["bootstrap", "flow"],
            "scena_capabilities": ["execute"],
            "scena_constraints": ["deterministic_only"],
            "scena_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "scena_nodes": [
            {"node_id": "start.flow", "node_type": "start", "node_metadata": {}},
            {"node_id": "map.flow", "node_type": "mapping", "node_metadata": {"mapping": {"state": "mapped"}}},
            {"node_id": "end.flow", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start.flow": {"next": "map.flow"},
            "map.flow": {"next": "end.flow"},
        },
    }


def _ir_scena_definition() -> dict[str, object]:
    return {
        "scena_id": "sutarti.bootstrap.scena.ir",
        "scena_version": "1.0.0",
        "scena_type": "mapping",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Deterministic IR invoke scena.",
            "scena_tags": ["bootstrap", "ir"],
            "scena_capabilities": ["execute"],
            "scena_constraints": ["deterministic_only"],
            "scena_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "scena_nodes": [
            {"node_id": "start.ir", "node_type": "start", "node_metadata": {}},
            {"node_id": "invoke.ir", "node_type": "ir_invoke", "node_metadata": {"ir_reference": "ir.stub"}},
            {"node_id": "end.ir", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start.ir": {"next": "invoke.ir"},
            "invoke.ir": {"next": "end.ir"},
        },
    }


def _persona_scena_definition() -> dict[str, object]:
    return {
        "scena_id": "sutarti.bootstrap.scena.persona",
        "scena_version": "1.0.0",
        "scena_type": "orchestration",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Deterministic persona invoke scena.",
            "scena_tags": ["bootstrap", "persona"],
            "scena_capabilities": ["execute"],
            "scena_constraints": ["deterministic_only"],
            "scena_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "scena_nodes": [
            {"node_id": "start.persona", "node_type": "start", "node_metadata": {}},
            {
                "node_id": "invoke.persona",
                "node_type": "persona_invoke",
                "node_metadata": {
                    "persona_id": "sutarti.bootstrap",
                    "steps": [{"step_id": "step.persona.scena", "step_version": "1.0.0", "depends_on": []}],
                    "metadata": {"visibility": {"mode": "public", "exported": True}},
                },
            },
            {"node_id": "end.persona", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start.persona": {"next": "invoke.persona"},
            "invoke.persona": {"next": "end.persona"},
        },
    }


def _steps() -> list[dict[str, object]]:
    return [{"step_id": "step.persona.root", "step_version": "1.0.0", "depends_on": []}]


def test_golden_deterministic_scena_load_and_hash() -> None:
    left = ScenaRegistry().load_from_memory(_flow_scena_definition())
    right = ScenaRegistry().load_from_memory(_flow_scena_definition())

    assert left.scena_hash == right.scena_hash


def test_golden_deterministic_scena_execution_and_telemetry() -> None:
    left_telemetry = TelemetryRuntime()
    right_telemetry = TelemetryRuntime()
    left_registry = ScenaRegistry(telemetry=left_telemetry)
    right_registry = ScenaRegistry(telemetry=right_telemetry)
    left_registry.load_from_memory(_flow_scena_definition())
    right_registry.load_from_memory(_flow_scena_definition())

    left = ScenaExecutionAdapter(registry=left_registry, telemetry=left_telemetry).execute(
        ExecutorRuntime(),
        scena_id="sutarti.bootstrap.scena.flow",
        logical_time=3,
        metadata={"visibility": {"mode": "public", "exported": True}},
    )
    right = ScenaExecutionAdapter(registry=right_registry, telemetry=right_telemetry).execute(
        ExecutorRuntime(),
        scena_id="sutarti.bootstrap.scena.flow",
        logical_time=3,
        metadata={"visibility": {"mode": "public", "exported": True}},
    )

    assert left["envelope"]["claim_hash"] == right["envelope"]["claim_hash"]
    assert left["scena_nodes_executed"] == right["scena_nodes_executed"]
    assert any(event["message"] == "scena loaded" for event in left_telemetry.logger.events)
    assert any(event["message"] == "scena transition executed" for event in left_telemetry.logger.events)
    assert any(event["message"] == "scena execution executed" for event in left_telemetry.logger.events)


def test_golden_deterministic_scena_persona_integration() -> None:
    persona_registry = PersonaRegistry()
    persona_registry.load_from_memory(_persona_definition())
    scena_registry = ScenaRegistry()
    scena_registry.load_from_memory(_persona_scena_definition())
    persona_adapter = PersonaExecutionAdapter(registry=persona_registry)
    scena_adapter = ScenaExecutionAdapter(registry=scena_registry)
    persona_adapter.scena = scena_adapter

    result = persona_adapter.execute(
        ExecutorRuntime(),
        persona_id="sutarti.bootstrap",
        steps=_steps(),
        logical_time=4,
        scena_request={
            "scena_id": "sutarti.bootstrap.scena.persona",
            "metadata": {"visibility": {"mode": "public", "exported": True}},
        },
    )

    assert result["persona_scena"]["scena_id"] == "sutarti.bootstrap.scena.persona"
    assert result["envelope"]["metadata"]["scena"]["scena_id"] == "sutarti.bootstrap.scena.persona"
    assert any(node["status"] == "persona_invoked" for node in result["persona_scena"]["scena_nodes_executed"])


def test_golden_deterministic_scena_ir_integration_stubbed() -> None:
    registry = ScenaRegistry()
    registry.load_from_memory(_ir_scena_definition())

    result = ScenaExecutionAdapter(registry=registry).execute(
        ExecutorRuntime(),
        scena_id="sutarti.bootstrap.scena.ir",
        logical_time=2,
        metadata={"visibility": {"mode": "public", "exported": True}},
    )

    ir_node = next(node for node in result["scena_nodes_executed"] if node["node_type"] == "ir_invoke")
    assert ir_node["status"] == "ir_stubbed"
    assert ir_node["ir_reference"] == "ir.stub"


def test_golden_deterministic_engine_scena_execution() -> None:
    left_engine = SutartiEngine()
    right_engine = SutartiEngine()
    left_engine.bootstrap()
    right_engine.bootstrap()

    left = left_engine.route(
        "execution_to_substrate",
        {"scena_id": "sutarti.bootstrap.scena", "scena_metadata": {"visibility": {"mode": "public", "exported": True}}},
        logical_time=5,
        source_instance="instance-a",
    )
    right = right_engine.route(
        "execution_to_substrate",
        {"scena_id": "sutarti.bootstrap.scena", "scena_metadata": {"visibility": {"mode": "public", "exported": True}}},
        logical_time=5,
        source_instance="instance-a",
    )

    assert left["scena_id"] == "sutarti.bootstrap.scena"
    assert left["envelope"]["claim_hash"] == right["envelope"]["claim_hash"]
    assert any(event["message"] == "scena execution executed" for event in left_engine.telemetry.logger.events)
