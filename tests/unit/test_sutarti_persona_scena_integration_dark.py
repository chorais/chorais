from __future__ import annotations

import pytest

from sutarti.engine.execution.executor import ExecutorRuntime
from sutarti.persona import PersonaExecutionAdapter, PersonaExecutionError, PersonaRegistry, PersonaVerificationError
from sutarti.scena import ScenaExecutionAdapter, ScenaExecutionError, ScenaRegistry, ScenaSafetyError


def _persona_definition() -> dict[str, object]:
    return {
        "persona_id": "sutarti.bootstrap",
        "persona_version": "1.0.0",
        "persona_name": "Sutarti Bootstrap Persona",
        "persona_description": "Deterministic bootstrap persona for persona-scena dark tests.",
        "capabilities": ["execute"],
        "constraints": ["deterministic_only", "single_persona"],
        "safety_rules": ["require_capability_execute", "require_deterministic_execution", "require_public_metadata", "require_version_match"],
        "verification_rules": ["verify_contract_hash", "verify_execution_request"],
        "metadata": {"visibility": {"mode": "public", "exported": True}},
    }


def _scena_definition(
    scena_id: str,
    *,
    transition_key: str = "next",
    step_id: str = "step.persona.invoke",
    persona_id: str = "sutarti.bootstrap",
) -> dict[str, object]:
    return {
        "scena_id": scena_id,
        "scena_version": "1.0.0",
        "scena_type": "orchestration",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Deterministic scena for dark persona-scena tests.",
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
                    "persona_id": persona_id,
                    "steps": [{"step_id": step_id, "step_version": "1.0.0", "depends_on": []}],
                    "metadata": {"visibility": {"mode": "public", "exported": True}},
                },
            },
            {"node_id": "end.persona", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start.persona": {transition_key: "invoke.persona"},
            "invoke.persona": {"next": "end.persona"},
        },
    }


def test_dark_invalid_persona_to_scena_invocation_rejected() -> None:
    persona_registry = PersonaRegistry()
    scena_registry = ScenaRegistry()
    persona_registry.load_from_memory(_persona_definition())
    scena_registry.load_from_memory(_scena_definition("sutarti.dark.persona.scena"))

    adapter = PersonaExecutionAdapter(registry=persona_registry, scena=ScenaExecutionAdapter(registry=scena_registry))

    with pytest.raises(PersonaExecutionError) as exc:
        adapter.execute(
            ExecutorRuntime(),
            persona_id="sutarti.bootstrap",
            steps=[{"step_id": "step.root", "step_version": "1.0.0", "depends_on": []}],
            scena_request={"metadata": {"visibility": {"mode": "public", "exported": True}}},
        )

    assert exc.value.envelope.code == "E-SUT-PER-EXEC-SCENA"


def test_dark_unsafe_persona_scena_operation_rejected() -> None:
    persona_registry = PersonaRegistry()
    scena_registry = ScenaRegistry()
    persona_registry.load_from_memory(_persona_definition())
    scena_registry.load_from_memory(_scena_definition("sutarti.dark.persona.scena.unsafe"))

    adapter = PersonaExecutionAdapter(registry=persona_registry, scena=ScenaExecutionAdapter(registry=scena_registry))

    with pytest.raises(PersonaExecutionError) as exc:
        adapter.execute(
            ExecutorRuntime(),
            persona_id="sutarti.bootstrap",
            steps=[{"step_id": "step.root", "step_version": "1.0.0", "depends_on": []}],
            scena_request={
                "scena_id": "sutarti.dark.persona.scena.unsafe",
                "metadata": {
                    "visibility": {"mode": "public", "exported": True},
                    "token_hint": "do-not-allow",
                },
            },
        )

    assert exc.value.envelope.code in {"E-SUT-PER-EXEC-SCENA", "E-SUT-PER-SCENA-SAFETY"}


def test_dark_nondeterministic_persona_to_scena_transition_rejected() -> None:
    persona_registry = PersonaRegistry()
    scena_registry = ScenaRegistry()
    persona_registry.load_from_memory(_persona_definition())
    with pytest.raises(ScenaSafetyError) as exc:
        scena_registry.load_from_memory(_scena_definition("sutarti.dark.persona.scena.nondet", transition_key="default"))

    assert exc.value.envelope.code == "E-SUT-SCENA-SAFETY-TRANSITION"


def test_dark_invalid_scena_to_persona_invocation_rejected() -> None:
    persona_registry = PersonaRegistry()
    scena_registry = ScenaRegistry()
    persona_registry.load_from_memory(_persona_definition())
    scena_registry.load_from_memory(_scena_definition("sutarti.dark.scena.persona", persona_id="sutarti.missing"))

    scena_adapter = ScenaExecutionAdapter(registry=scena_registry)
    persona_adapter = PersonaExecutionAdapter(registry=persona_registry)

    with pytest.raises(ScenaExecutionError) as exc:
        scena_adapter.execute(
            ExecutorRuntime(),
            scena_id="sutarti.dark.scena.persona",
            metadata={"visibility": {"mode": "public", "exported": True}},
            persona_adapter=persona_adapter,
            persona_id="sutarti.bootstrap",
        )

    assert exc.value.envelope.code in {"E-SUT-SCENA-PER-RETURN", "E-SUT-SCENA-EXEC-PERSONA", "E-SUT-SCENA-EXEC"}


def test_dark_tampered_persona_scena_envelope_rejected() -> None:
    runtime = PersonaExecutionAdapter(registry=PersonaRegistry()).persona_scena_runtime
    envelope = runtime.build_envelope(
        persona_id="sutarti.bootstrap",
        scena_id="sutarti.bootstrap.scena",
        persona_metadata={"visibility": {"mode": "public", "exported": True}},
        scena_metadata={"visibility": {"mode": "public", "exported": True}},
        scena_transition_metadata={"direction": "persona_to_scena"},
        persona_memory_metadata={},
    )
    envelope["persona_id"] = "tampered"

    with pytest.raises(PersonaVerificationError) as exc:
        runtime.verification.verify_envelope(envelope)

    assert exc.value.envelope.code == "E-SUT-PER-SCENA-VERIFY"
