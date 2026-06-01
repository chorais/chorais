from __future__ import annotations

import pytest

from sutarti.engine.execution.executor import ExecutorRuntime
from sutarti.persona import PersonaExecutionAdapter, PersonaRegistry
from sutarti.persona.errors import PersonaContractError, PersonaSafetyError, PersonaVerificationError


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


def test_dark_tampered_persona_contract_rejected() -> None:
    definition = {**_persona_definition(), "contract_hash": "tampered"}

    with pytest.raises(PersonaContractError) as exc:
        PersonaRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-PER-CONTRACT-HASH"


def test_dark_invalid_persona_metadata_rejected() -> None:
    definition = _persona_definition()
    definition["metadata"] = {"visibility": {"mode": "private", "exported": False}}

    with pytest.raises(PersonaSafetyError) as exc:
        PersonaRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-PER-SAFETY-PRIVACY"


def test_dark_unsafe_persona_safety_rules_rejected() -> None:
    definition = _persona_definition()
    definition["safety_rules"] = ["unsafe_execution"]

    with pytest.raises(PersonaSafetyError) as exc:
        PersonaRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-PER-SAFETY-CONTRACT"


def test_dark_invalid_persona_execution_request_rejected() -> None:
    registry = PersonaRegistry()
    registry.load_from_memory(_persona_definition())
    adapter = PersonaExecutionAdapter(registry=registry)

    with pytest.raises(PersonaVerificationError) as exc:
        adapter.execute(ExecutorRuntime(), persona_id="sutarti.bootstrap", steps=[], logical_time=0)

    assert exc.value.envelope.code == "E-SUT-PER-VERIFY-REQUEST"


def test_dark_missing_persona_id_rejected() -> None:
    registry = PersonaRegistry()
    registry.load_from_memory(_persona_definition())
    adapter = PersonaExecutionAdapter(registry=registry)

    with pytest.raises(PersonaVerificationError) as exc:
        adapter.execute(ExecutorRuntime(), persona_id="", steps=_steps(), logical_time=0)

    assert exc.value.envelope.code == "E-SUT-PER-VERIFY-REQUEST"
