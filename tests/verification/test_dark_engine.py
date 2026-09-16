from __future__ import annotations

import pytest

from cognition.engine.exceptions import IOConstraintViolation, OrchestrationError, SchemaViolation
from cognition.engine.runtime import CognitionEngineRuntime
from cognition.io.validator import IOValidator
from cognition.persona.model import PersonaDefinition
from cognition.ui.trace_timeline import load_trace
from tests.verification._helpers import build_context, build_runtime_models


pytestmark = pytest.mark.integration


def test_dark_engine_invalid_persona_bundle_raises_schema_violation() -> None:
    with pytest.raises(SchemaViolation, match="Missing required persona field"):
        PersonaDefinition.load_from_dict({"persona_id": "broken"})


def test_dark_engine_governance_denied_execution_raises_orchestration_error() -> None:
    runtime = CognitionEngineRuntime()
    personas, cluster = build_runtime_models(runtime)
    context = build_context("governance denied")
    denied_context = type(context)(
        execution_id=context.execution_id,
        request_id=context.request_id,
        input_payload=context.input_payload,
        user_intent=context.user_intent,
        risk_level=context.risk_level,
        cluster_type=context.cluster_type,
        governance=type(context.governance)(
            profile_id=context.governance.profile_id,
            policy_version=context.governance.policy_version,
            rights={"execution_allowed": False},
        ),
        determinism_seed=context.determinism_seed,
        routing_metadata=context.routing_metadata,
        metadata=context.metadata,
    )

    with pytest.raises(OrchestrationError, match="Cognition runtime execute failed"):
        runtime.execute(cluster, personas, denied_context)


def test_dark_engine_io_validator_missing_required_field() -> None:
    validator = IOValidator()
    runtime = CognitionEngineRuntime()
    _, cluster = build_runtime_models(runtime)
    context = build_context("missing required")
    constrained_cluster = type(cluster)(
        cluster_id=cluster.cluster_id,
        version=cluster.version,
        cognition=cluster.cognition,
        config={"required_input_fields": ["query"]},
        persona_ids=cluster.persona_ids,
        weights=cluster.weights,
        hooks_config=cluster.hooks_config,
        memory_spec=cluster.memory_spec,
        governance_spec=cluster.governance_spec,
        metadata=cluster.metadata,
    )

    with pytest.raises(IOConstraintViolation, match="Missing required field 'query'"):
        validator.validate_input_payload(constrained_cluster, payload={}, context=context)


def test_dark_engine_corrupted_trace_payload() -> None:
    with pytest.raises((ValueError, OSError)):
        load_trace("/definitely/not/a/trace.json")
