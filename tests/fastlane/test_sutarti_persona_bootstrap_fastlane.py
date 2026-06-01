from __future__ import annotations

from sutarti.engine.execution.executor import ExecutorRuntime
from sutarti.persona import PersonaExecutionAdapter, PersonaRegistry, PersonaSafetyPolicy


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


def _steps() -> list[dict[str, object]]:
    return [{"step_id": "step.persona", "step_version": "1.0.0", "depends_on": []}]


def test_fastlane_minimal_persona_load() -> None:
    contract = PersonaRegistry().load_from_memory(_persona_definition())

    assert contract.persona_id == "sutarti.bootstrap"


def test_fastlane_minimal_persona_execution() -> None:
    registry = PersonaRegistry()
    registry.load_from_memory(_persona_definition())
    adapter = PersonaExecutionAdapter(registry=registry)

    result = adapter.execute(ExecutorRuntime(), persona_id="sutarti.bootstrap", steps=_steps(), logical_time=1)

    assert result["persona_id"] == "sutarti.bootstrap"


def test_fastlane_minimal_persona_safety_check() -> None:
    registry = PersonaRegistry()
    contract = registry.load_from_memory(_persona_definition())
    PersonaSafetyPolicy().enforce_contract(contract)

    assert contract.persona_version == "1.0.0"