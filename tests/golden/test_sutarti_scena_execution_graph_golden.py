from __future__ import annotations

from sutarti.engine.execution.executor import ExecutorRuntime
from sutarti.engine.runtime import SutartiEngine
from sutarti.engine.telemetry.runtime import TelemetryRuntime
from sutarti.persona import PersonaExecutionAdapter, PersonaRegistry
from sutarti.scena import ScenaExecutionAdapter, ScenaRegistry
from sutarti.scena.graph_builder import ScenaGraphBuilder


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
        "scena_id": "sutarti.execution.graph.flow",
        "scena_version": "1.0.0",
        "scena_type": "flow",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Execution graph flow scena.",
            "scena_tags": ["graph", "flow"],
            "scena_capabilities": ["execute"],
            "scena_constraints": ["deterministic_only"],
            "scena_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "scena_nodes": [
            {"node_id": "start.graph", "node_type": "start", "node_metadata": {}},
            {"node_id": "map.graph", "node_type": "mapping", "node_metadata": {"mapping": {"state": "ok"}}},
            {"node_id": "end.graph", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start.graph": {"next": "map.graph"},
            "map.graph": {"next": "end.graph"},
        },
    }


def _decision_scena_definition() -> dict[str, object]:
    return {
        "scena_id": "sutarti.execution.graph.decision",
        "scena_version": "1.0.0",
        "scena_type": "decision",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Execution graph decision scena.",
            "scena_tags": ["graph", "decision"],
            "scena_capabilities": ["execute"],
            "scena_constraints": ["deterministic_only"],
            "scena_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "scena_nodes": [
            {"node_id": "start.decide", "node_type": "start", "node_metadata": {}},
            {"node_id": "choose.decide", "node_type": "decision", "node_metadata": {"allowed_outcomes": ["allow", "deny"]}},
            {"node_id": "allow.map", "node_type": "mapping", "node_metadata": {"mapping": {"decision": "allow"}}},
            {"node_id": "deny.map", "node_type": "mapping", "node_metadata": {"mapping": {"decision": "deny"}}},
            {"node_id": "end.decide", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start.decide": {"next": "choose.decide"},
            "choose.decide": {"allow": "allow.map", "deny": "deny.map"},
            "allow.map": {"next": "end.decide"},
            "deny.map": {"next": "end.decide"},
        },
    }


def _persona_scena_definition() -> dict[str, object]:
    return {
        "scena_id": "sutarti.execution.graph.persona",
        "scena_version": "1.0.0",
        "scena_type": "orchestration",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Execution graph persona invoke scena.",
            "scena_tags": ["graph", "persona"],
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
                    "steps": [{"step_id": "step.persona.graph", "step_version": "1.0.0", "depends_on": []}],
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


def _ir_scena_definition() -> dict[str, object]:
    return {
        "scena_id": "sutarti.execution.graph.ir",
        "scena_version": "1.0.0",
        "scena_type": "mapping",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Execution graph IR invoke scena.",
            "scena_tags": ["graph", "ir"],
            "scena_capabilities": ["execute"],
            "scena_constraints": ["deterministic_only"],
            "scena_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "scena_nodes": [
            {"node_id": "start.ir", "node_type": "start", "node_metadata": {}},
            {"node_id": "invoke.ir", "node_type": "ir_invoke", "node_metadata": {"ir_reference": "ir.execution.graph.stub"}},
            {"node_id": "end.ir", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start.ir": {"next": "invoke.ir"},
            "invoke.ir": {"next": "end.ir"},
        },
    }


def test_golden_deterministic_graph_load_and_hash() -> None:
    left_registry = ScenaRegistry()
    right_registry = ScenaRegistry()
    contract_left = left_registry.load_from_memory(_flow_scena_definition())
    contract_right = right_registry.load_from_memory(_flow_scena_definition())

    left_graph = ScenaGraphBuilder().build(contract_left)
    right_graph = ScenaGraphBuilder().build(contract_right)

    assert left_graph.schema.graph_hash == right_graph.schema.graph_hash


def test_golden_deterministic_graph_execution_and_envelopes() -> None:
    telemetry_left = TelemetryRuntime()
    telemetry_right = TelemetryRuntime()
    left_registry = ScenaRegistry(telemetry=telemetry_left)
    right_registry = ScenaRegistry(telemetry=telemetry_right)
    left_registry.load_from_memory(_decision_scena_definition())
    right_registry.load_from_memory(_decision_scena_definition())

    left = ScenaExecutionAdapter(registry=left_registry, telemetry=telemetry_left).execute(
        ExecutorRuntime(),
        scena_id="sutarti.execution.graph.decision",
        logical_time=5,
        metadata={"visibility": {"mode": "public", "exported": True}},
        decision_inputs={"choose.decide": "allow"},
    )
    right = ScenaExecutionAdapter(registry=right_registry, telemetry=telemetry_right).execute(
        ExecutorRuntime(),
        scena_id="sutarti.execution.graph.decision",
        logical_time=5,
        metadata={"visibility": {"mode": "public", "exported": True}},
        decision_inputs={"choose.decide": "allow"},
    )

    assert left["envelope"]["claim_hash"] == right["envelope"]["claim_hash"]
    assert left["scena_node_envelopes"] == right["scena_node_envelopes"]
    assert left["scena_node_envelopes"][-1]["scena_transition_id"] == left["scena_terminal_transition_id"]
    assert any(event["message"] == "scena graph loaded" for event in telemetry_left.logger.events)
    assert any(event["message"] == "scena graph execution executed" for event in telemetry_left.logger.events)
    assert any(event["message"] == "scena branching resolved" for event in telemetry_left.logger.events)


def test_golden_deterministic_graph_persona_and_ir_integration() -> None:
    persona_registry = PersonaRegistry()
    persona_registry.load_from_memory(_persona_definition())
    scena_registry = ScenaRegistry()
    scena_registry.load_from_memory(_persona_scena_definition())
    scena_registry.load_from_memory(_ir_scena_definition())

    persona_adapter = PersonaExecutionAdapter(registry=persona_registry)
    scena_adapter = ScenaExecutionAdapter(registry=scena_registry)
    persona_adapter.scena = scena_adapter

    persona_result = scena_adapter.execute(
        ExecutorRuntime(),
        scena_id="sutarti.execution.graph.persona",
        logical_time=1,
        metadata={"visibility": {"mode": "public", "exported": True}},
        persona_id="sutarti.bootstrap",
        persona_adapter=persona_adapter,
    )
    ir_result = scena_adapter.execute(
        ExecutorRuntime(),
        scena_id="sutarti.execution.graph.ir",
        logical_time=1,
        metadata={"visibility": {"mode": "public", "exported": True}},
    )

    assert any(node["status"] == "persona_invoked" for node in persona_result["scena_nodes_executed"])
    ir_node = next(node for node in ir_result["scena_nodes_executed"] if node["node_type"] == "ir_invoke")
    assert ir_node["status"] == "ir_stubbed"


def test_golden_deterministic_engine_graph_execution() -> None:
    left_engine = SutartiEngine()
    right_engine = SutartiEngine()
    left_engine.bootstrap()
    right_engine.bootstrap()

    left = left_engine.route(
        "execution_to_substrate",
        {"scena_id": "sutarti.bootstrap.scena", "scena_metadata": {"visibility": {"mode": "public", "exported": True}}},
        logical_time=7,
        source_instance="instance-a",
    )
    right = right_engine.route(
        "execution_to_substrate",
        {"scena_id": "sutarti.bootstrap.scena", "scena_metadata": {"visibility": {"mode": "public", "exported": True}}},
        logical_time=7,
        source_instance="instance-a",
    )

    assert left["envelope"]["claim_hash"] == right["envelope"]["claim_hash"]
    assert left["graph_hash"] == right["graph_hash"]
