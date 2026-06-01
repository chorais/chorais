from __future__ import annotations

import json
from pathlib import Path

from sutarti.engine.runtime import SutartiEngine
from sutarti.persona import PersonaExecutionAdapter, PersonaRegistry, PersonaVerifier
from sutarti.persona.errors import PersonaRegistryError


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
        "metadata": {
            "lane": "sutarti",
            "semantic_name": "persona.implementation.bootstrap",
            "visibility": {"mode": "public", "exported": True},
        },
    }


def _steps() -> list[dict[str, object]]:
    return [{"step_id": "step.persona", "step_version": "1.0.0", "depends_on": []}]


def test_golden_deterministic_persona_load_from_memory_and_disk() -> None:
    left_registry = PersonaRegistry()
    right_registry = PersonaRegistry()
    definition = _persona_definition()

    left = left_registry.load_from_memory(definition)
    right = right_registry.load_from_memory(definition)

    path = Path("/tmp/sutarti-persona-bootstrap.json")
    path.write_text(json.dumps(definition, sort_keys=True), encoding="utf-8")
    disk = left_registry.load_from_disk(str(path))

    assert left.contract_hash == right.contract_hash
    assert left.contract_hash == disk.contract_hash


def test_golden_deterministic_persona_execution_and_engine_integration() -> None:
    left_engine = SutartiEngine()
    right_engine = SutartiEngine()
    left_engine.bootstrap()
    right_engine.bootstrap()

    left = left_engine.route(
        "execution_to_substrate",
        {"steps": _steps(), "persona_id": "sutarti.bootstrap", "persona_metadata": {"visibility": {"mode": "public", "exported": True}}},
        logical_time=5,
        source_instance="instance-a",
    )
    right = right_engine.route(
        "execution_to_substrate",
        {"steps": _steps(), "persona_id": "sutarti.bootstrap", "persona_metadata": {"visibility": {"mode": "public", "exported": True}}},
        logical_time=5,
        source_instance="instance-a",
    )

    assert left["persona_id"] == "sutarti.bootstrap"
    assert left["envelope"]["claim_hash"] == right["envelope"]["claim_hash"]
    assert any(event["message"] == "persona execution executed" for event in left_engine.telemetry.logger.events)


def test_golden_deterministic_persona_safety_and_verification() -> None:
    registry = PersonaRegistry()
    contract = registry.load_from_memory(_persona_definition())
    verifier = PersonaVerifier()

    verifier.verify_contract(contract)

    assert contract.canonical_projection()["persona_id"] == "sutarti.bootstrap"


def test_golden_deterministic_persona_failure_envelopes() -> None:
    registry = PersonaRegistry()

    try:
        registry.lookup("missing")
    except PersonaRegistryError as first:
        left = first.envelope.to_dict()
    try:
        registry.lookup("missing")
    except PersonaRegistryError as second:
        right = second.envelope.to_dict()

    assert left == right
