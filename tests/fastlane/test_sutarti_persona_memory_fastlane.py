from __future__ import annotations

from sutarti.engine.execution.executor import ExecutorRuntime
from sutarti.engine.runtime import SutartiEngine
from sutarti.persona import PersonaExecutionAdapter, PersonaMemoryAdapter, PersonaRegistry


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


def _memory_entry() -> dict[str, object]:
    return {
        "memory_id": "mem.bootstrap.alpha",
        "persona_id": "sutarti.bootstrap",
        "memory_type": "short_term",
        "memory_visibility": "shared",
        "memory_payload": {"topic": "alpha"},
        "logical_time": 1,
    }


def _steps() -> list[dict[str, object]]:
    return [{"step_id": "step.persona.memory", "step_version": "1.0.0", "depends_on": []}]


def test_fastlane_minimal_persona_memory_write_read() -> None:
    adapter = PersonaMemoryAdapter()
    adapter.write(_memory_entry())

    assert adapter.read("mem.bootstrap.alpha").persona_id == "sutarti.bootstrap"


def test_fastlane_minimal_persona_execution_with_memory() -> None:
    registry = PersonaRegistry()
    registry.load_from_memory(_persona_definition())
    adapter = PersonaExecutionAdapter(registry=registry, memory=PersonaMemoryAdapter())

    result = adapter.execute(
        ExecutorRuntime(),
        persona_id="sutarti.bootstrap",
        steps=_steps(),
        logical_time=1,
        memory_operations=[{"operation": "write", "entry": _memory_entry()}],
    )

    assert result["persona_memory_state"][0]["memory_id"] == "mem.bootstrap.alpha"


def test_fastlane_engine_bootstrap_loads_persona_memory() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    assert engine.state.persona_memory is not None
