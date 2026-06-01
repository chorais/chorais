from __future__ import annotations

from sutarti.engine.execution.executor import ExecutorRuntime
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


def _minimal_scena_definition() -> dict[str, object]:
    return {
        "scena_id": "sutarti.execution.graph.fastlane",
        "scena_version": "1.0.0",
        "scena_type": "flow",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Fastlane graph scena.",
            "scena_tags": ["graph", "fastlane"],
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


def _persona_invoke_scena_definition() -> dict[str, object]:
    return {
        "scena_id": "sutarti.execution.graph.fastlane.persona",
        "scena_version": "1.0.0",
        "scena_type": "orchestration",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Fastlane graph persona invoke scena.",
            "scena_tags": ["graph", "fastlane", "persona"],
            "scena_capabilities": ["execute"],
            "scena_constraints": ["deterministic_only"],
            "scena_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "scena_nodes": [
            {"node_id": "start.fp", "node_type": "start", "node_metadata": {}},
            {
                "node_id": "invoke.fp",
                "node_type": "persona_invoke",
                "node_metadata": {
                    "persona_id": "sutarti.bootstrap",
                    "steps": [{"step_id": "step.persona.fastlane.graph", "step_version": "1.0.0", "depends_on": []}],
                    "metadata": {"visibility": {"mode": "public", "exported": True}},
                },
            },
            {"node_id": "end.fp", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start.fp": {"next": "invoke.fp"},
            "invoke.fp": {"next": "end.fp"},
        },
    }


def test_fastlane_minimal_graph_execution() -> None:
    registry = ScenaRegistry()
    registry.load_from_memory(_minimal_scena_definition())
    result = ScenaExecutionAdapter(registry=registry).execute(
        ExecutorRuntime(),
        scena_id="sutarti.execution.graph.fastlane",
        logical_time=1,
        metadata={"visibility": {"mode": "public", "exported": True}},
    )

    assert result["scena_id"] == "sutarti.execution.graph.fastlane"
    assert bool(result["scena_node_envelopes"])


def test_fastlane_minimal_graph_persona_invocation() -> None:
    persona_registry = PersonaRegistry()
    persona_registry.load_from_memory(_persona_definition())
    scena_registry = ScenaRegistry()
    scena_registry.load_from_memory(_persona_invoke_scena_definition())
    persona_adapter = PersonaExecutionAdapter(registry=persona_registry)
    scena_adapter = ScenaExecutionAdapter(registry=scena_registry)

    result = scena_adapter.execute(
        ExecutorRuntime(),
        scena_id="sutarti.execution.graph.fastlane.persona",
        logical_time=1,
        metadata={"visibility": {"mode": "public", "exported": True}},
        persona_id="sutarti.bootstrap",
        persona_adapter=persona_adapter,
    )

    assert any(node["status"] == "persona_invoked" for node in result["scena_nodes_executed"])
