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
        "persona_description": "Deterministic bootstrap persona for persona-scena integration.",
        "capabilities": ["execute"],
        "constraints": ["deterministic_only", "single_persona"],
        "safety_rules": ["require_capability_execute", "require_deterministic_execution", "require_public_metadata", "require_version_match"],
        "verification_rules": ["verify_contract_hash", "verify_execution_request"],
        "metadata": {"visibility": {"mode": "public", "exported": True}},
    }


def _scena_definition(scena_id: str) -> dict[str, object]:
    return {
        "scena_id": scena_id,
        "scena_version": "1.0.0",
        "scena_type": "orchestration",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Deterministic scena for persona-scena integration.",
            "scena_tags": ["persona", "scena"],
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
                    "steps": [{"step_id": "step.persona.invoke", "step_version": "1.0.0", "depends_on": []}],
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


def test_golden_persona_to_scena_invocation_and_envelope_identity() -> None:
    telemetry = TelemetryRuntime()
    persona_registry = PersonaRegistry()
    persona_registry.load_from_memory(_persona_definition())
    scena_registry = ScenaRegistry(telemetry=telemetry)
    scena_registry.load_from_memory(_scena_definition("sutarti.persona.scena.golden"))

    scena_adapter = ScenaExecutionAdapter(registry=scena_registry, telemetry=telemetry)
    adapter = PersonaExecutionAdapter(registry=persona_registry, scena=scena_adapter)

    result = adapter.execute(
        ExecutorRuntime(),
        persona_id="sutarti.bootstrap",
        steps=[{"step_id": "step.persona.root", "step_version": "1.0.0", "depends_on": []}],
        logical_time=4,
        metadata={"visibility": {"mode": "public", "exported": True}},
        scena_request={
            "scena_id": "sutarti.persona.scena.golden",
            "metadata": {"visibility": {"mode": "public", "exported": True}},
            "decision_inputs": {},
        },
    )

    assert result["persona_scena"]["scena_id"] == "sutarti.persona.scena.golden"
    assert result["persona_scena"]["integration_envelope"]["envelope_hash"]
    assert result["envelope"]["metadata"]["persona_scena"]["envelope_hash"] == result["persona_scena"]["integration_envelope"]["envelope_hash"]
    assert any(event["message"] == "persona->scena invocation validated" for event in telemetry.logger.events)


def test_golden_scena_to_persona_invocation_and_telemetry() -> None:
    telemetry = TelemetryRuntime()
    persona_registry = PersonaRegistry()
    scena_registry = ScenaRegistry(telemetry=telemetry)
    persona_registry.load_from_memory(_persona_definition())
    scena_registry.load_from_memory(_scena_definition("sutarti.scena.persona.golden"))

    persona_adapter = PersonaExecutionAdapter(registry=persona_registry)
    scena_adapter = ScenaExecutionAdapter(registry=scena_registry, telemetry=telemetry)

    result = scena_adapter.execute(
        ExecutorRuntime(),
        scena_id="sutarti.scena.persona.golden",
        logical_time=5,
        metadata={"visibility": {"mode": "public", "exported": True}},
        persona_adapter=persona_adapter,
        persona_id="sutarti.bootstrap",
    )

    assert any(node["status"] == "persona_invoked" for node in result["scena_nodes_executed"])
    assert any(event["message"] == "scena->persona invocation validated" for event in telemetry.logger.events)


def test_golden_engine_routes_cover_persona_scena_execution() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    engine.state.scena_registry.load_from_memory(_scena_definition("sutarti.engine.persona.scena"))

    persona_to_scena = engine.route(
        "persona_to_scena_execution",
        {
            "persona_id": "sutarti.bootstrap",
            "persona_version": "1.0.0",
            "steps": [{"step_id": "step.persona.root", "step_version": "1.0.0", "depends_on": []}],
            "scena_id": "sutarti.engine.persona.scena",
            "scena_version": "1.0.0",
            "scena_metadata": {"visibility": {"mode": "public", "exported": True}},
        },
        logical_time=6,
        source_instance="instance-a",
    )
    scena_to_persona = engine.route(
        "scena_to_persona_execution",
        {
            "scena_id": "sutarti.engine.persona.scena",
            "scena_metadata": {"visibility": {"mode": "public", "exported": True}},
        },
        logical_time=7,
        source_instance="instance-a",
    )

    assert persona_to_scena["persona_id"] == "sutarti.bootstrap"
    assert scena_to_persona["scena_id"] == "sutarti.engine.persona.scena"
    assert any(event["message"] == "engine route executed" for event in engine.telemetry.logger.events)


def test_golden_ir_transform_stub_with_persona_scena_path() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    result = engine.route(
        "ir_transform_execution",
        {"ir_id": "sutarti.bootstrap.ir"},
        logical_time=8,
        source_instance="instance-a",
    )

    assert result["ir_id"] == "sutarti.bootstrap.ir"
    assert result["ir_transform"]["after_hash"] == result["ir_hash"]
