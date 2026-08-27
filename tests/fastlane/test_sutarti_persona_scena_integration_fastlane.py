from __future__ import annotations

from sutarti.engine.execution.executor import ExecutorRuntime
from sutarti.persona import PersonaExecutionAdapter, PersonaRegistry
from sutarti.scena import ScenaExecutionAdapter, ScenaRegistry


def _persona_definition() -> dict[str, object]:
    return {
        "persona_id": "sutarti.fastlane",
        "persona_version": "1.0.0",
        "persona_name": "Sutarti Fastlane Persona",
        "persona_description": "Minimal deterministic persona for fastlane persona-scena tests.",
        "capabilities": ["execute"],
        "constraints": ["deterministic_only"],
        "safety_rules": ["require_capability_execute"],
        "verification_rules": ["verify_execution_request"],
        "metadata": {"visibility": {"mode": "public", "exported": True}},
    }


def _scena_definition(scena_id: str) -> dict[str, object]:
    return {
        "scena_id": scena_id,
        "scena_version": "1.0.0",
        "scena_type": "orchestration",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Minimal deterministic scena for fastlane persona-scena tests.",
            "scena_tags": ["fastlane"],
            "scena_capabilities": ["execute"],
            "scena_constraints": ["deterministic_only"],
            "scena_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "scena_nodes": [
            {"node_id": "start", "node_type": "start", "node_metadata": {}},
            {
                "node_id": "invoke",
                "node_type": "persona_invoke",
                "node_metadata": {
                    "persona_id": "sutarti.fastlane",
                    "steps": [{"step_id": "step.invoke", "step_version": "1.0.0", "depends_on": []}],
                    "metadata": {"visibility": {"mode": "public", "exported": True}},
                },
            },
            {"node_id": "end", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start": {"next": "invoke"},
            "invoke": {"next": "end"},
        },
    }


def test_fastlane_minimal_persona_to_scena_invocation() -> None:
    persona_registry = PersonaRegistry()
    scena_registry = ScenaRegistry()
    persona_registry.load_from_memory(_persona_definition())
    scena_registry.load_from_memory(_scena_definition("sutarti.fastlane.scena"))

    adapter = PersonaExecutionAdapter(registry=persona_registry, scena=ScenaExecutionAdapter(registry=scena_registry))
    result = adapter.execute(
        ExecutorRuntime(),
        persona_id="sutarti.fastlane",
        steps=[{"step_id": "step.root", "step_version": "1.0.0", "depends_on": []}],
        scena_request={"scena_id": "sutarti.fastlane.scena", "metadata": {"visibility": {"mode": "public", "exported": True}}},
    )

    assert result["persona_scena"]["scena_id"] == "sutarti.fastlane.scena"


def test_fastlane_minimal_scena_to_persona_invocation() -> None:
    persona_registry = PersonaRegistry()
    scena_registry = ScenaRegistry()
    persona_registry.load_from_memory(_persona_definition())
    scena_registry.load_from_memory(_scena_definition("sutarti.fastlane.scena.persona"))

    scena_result = ScenaExecutionAdapter(registry=scena_registry).execute(
        ExecutorRuntime(),
        scena_id="sutarti.fastlane.scena.persona",
        metadata={"visibility": {"mode": "public", "exported": True}},
        persona_adapter=PersonaExecutionAdapter(registry=persona_registry),
        persona_id="sutarti.fastlane",
    )

    assert any(node["status"] == "persona_invoked" for node in scena_result["scena_nodes_executed"])
