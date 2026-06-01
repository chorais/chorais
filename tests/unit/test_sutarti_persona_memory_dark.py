from __future__ import annotations

import pytest

from sutarti.engine.execution.executor import ExecutorRuntime
from sutarti.persona import PersonaExecutionAdapter, PersonaMemoryAdapter, PersonaRegistry
from sutarti.persona.memory_errors import (
    PersonaMemoryOperationError,
    PersonaMemorySafetyError,
    PersonaMemorySchemaError,
)
from sutarti.persona.errors import PersonaExecutionError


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


def test_dark_tampered_persona_memory_hash_rejected() -> None:
    with pytest.raises(PersonaMemorySchemaError) as exc:
        PersonaMemoryAdapter().write({**_memory_entry(), "memory_hash": "tampered"})

    assert exc.value.envelope.code == "E-SUT-PER-MEM-HASH"


def test_dark_forbidden_persona_memory_payload_rejected() -> None:
    with pytest.raises(PersonaMemorySafetyError) as exc:
        PersonaMemoryAdapter().write({**_memory_entry(), "memory_payload": {"secret": "token"}})

    assert exc.value.envelope.code == "E-SUT-PER-MEM-SAFETY-PRIVACY"


def test_dark_unsupported_persona_memory_operation_rejected() -> None:
    with pytest.raises(PersonaMemoryOperationError) as exc:
        PersonaMemoryAdapter().apply_operations([{"operation": "merge"}])

    assert exc.value.envelope.code == "E-SUT-PER-MEM-OP"


def test_dark_non_mapping_persona_memory_operation_rejected() -> None:
    registry = PersonaRegistry()
    registry.load_from_memory(_persona_definition())
    adapter = PersonaExecutionAdapter(registry=registry, memory=PersonaMemoryAdapter())

    with pytest.raises(PersonaExecutionError) as exc:
        adapter.execute(
            ExecutorRuntime(),
            persona_id="sutarti.bootstrap",
            steps=_steps(),
            logical_time=1,
            memory_operations=["invalid"],
        )

    assert exc.value.envelope.code == "E-SUT-PER-EXEC-MEMORY"
