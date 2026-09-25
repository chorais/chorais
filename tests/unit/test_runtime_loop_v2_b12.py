from __future__ import annotations

from typing import Any, Mapping

import pytest

from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
from chorais.runtime.runtime_loop_v2 import (
    STATE_ACCUMULATING,
    STATE_EXECUTING,
    STATE_FAILED,
    STATE_PERSONA_GATED,
    STATE_PLANNED,
    STATE_PREPARED,
    STATE_ROUTED,
    STATE_SEALED,
    RuntimeLoopV2,
    RuntimeLoopV2Request,
)


def _request(
    *,
    persona_status: str = "active",
    allowed_capabilities: list[str] | None = None,
    allowed_providers: list[str] | None = None,
    invocation_budget: int = 4,
    replay_mode: str = "STRICT_REPLAY",
    replay_reference: Mapping[str, Any] | None = None,
    route_candidates: Mapping[str, Any] | None = None,
    execution_intent: Mapping[str, Any] | None = None,
    determinism_profile: Mapping[str, Any] | Any | None = None,
    allow_degraded_routes: bool = False,
    invocation_overrides: list[Mapping[str, Any]] | None = None,
) -> RuntimeLoopV2Request:
    invocations = invocation_overrides or [
        {
            "id": "invoke.a",
            "candidate_capabilities": ["cap.alpha", "cap.beta"],
            "candidate_providers": ["provider.z", "provider.a"],
            "input": {"k": "a"},
        },
        {
            "id": "invoke.b",
            "candidate_capabilities": ["cap.alpha"],
            "candidate_providers": ["provider.a"],
            "after": ["invoke.a"],
            "input": {"k": "b"},
        },
    ]
    execution_intent_value = {"intent_id": "intent.b12.runtime_loop"} if execution_intent is None else execution_intent
    determinism_profile_value = {"profile_id": "determinism.v2.default"} if determinism_profile is None else determinism_profile

    return RuntimeLoopV2Request(
        execution_intent=execution_intent_value,
        effective_ir={
            "invocations": invocations,
        },
        runtime_context={"determinism_seed": "seed-b12"},
        determinism_profile=determinism_profile_value,
        persona_context={
            "persona_id": "persona.runtime@1.0",
            "status": persona_status,
            "policy": {
                "version": "policy-v2",
                "allowed_capabilities": allowed_capabilities or ["cap.alpha"],
                "allowed_providers": allowed_providers or ["provider.a", "provider.z"],
                "allow_degraded_routes": allow_degraded_routes,
            },
        },
        route_candidates=route_candidates or {},
        invocation_budget=invocation_budget,
        replay_mode=replay_mode,
        replay_reference=replay_reference or {},
    )


def _provider_invoker(envelope: Mapping[str, Any]) -> Mapping[str, Any]:
    invocation_id = str(envelope.get("invocation_id") or "")
    provider_id = str(envelope.get("provider_id") or "")
    return {
        "invocation": invocation_id,
        "provider": provider_id,
        "payload": envelope.get("input") or {},
    }


def _replay_reference_from_result(result: Any) -> Mapping[str, Any]:
    evidence = result.result_envelope.get("determinism_evidence", {})
    return {
        "route_plan_digest": result.replay_envelope.get("route_plan_digest"),
        "transition_digest_chain": result.replay_envelope.get("transition_digest_chain"),
        "execution_order_vector": evidence.get("execution_order_vector", []),
        "output_digest": result.replay_envelope.get("output_digest"),
        "final_state_hash": result.replay_envelope.get("final_state_hash"),
    }


def test_runtime_loop_v2_state_machine_success_path() -> None:
    loop = RuntimeLoopV2()
    result = loop.run(request=_request(), provider_invoker=_provider_invoker)

    assert result.state == STATE_SEALED
    assert result.phase_timeline == (
        STATE_PREPARED,
        STATE_PERSONA_GATED,
        STATE_ROUTED,
        STATE_PLANNED,
        STATE_EXECUTING,
        STATE_ACCUMULATING,
        STATE_SEALED,
    )
    assert result.errors == ()


def test_runtime_loop_v2_is_deterministic_for_equivalent_inputs() -> None:
    loop = RuntimeLoopV2()
    req = _request()
    first = loop.run(request=req, provider_invoker=_provider_invoker)
    second = loop.run(request=req, provider_invoker=_provider_invoker)

    assert first.run_id == second.run_id
    assert first.result_envelope == second.result_envelope
    assert first.replay_envelope == second.replay_envelope
    assert first.debug_envelope == second.debug_envelope


def test_persona_enforcement_fails_closed_for_inactive_persona() -> None:
    loop = RuntimeLoopV2()
    result = loop.run(request=_request(persona_status="inactive"), provider_invoker=_provider_invoker)

    assert result.state == STATE_FAILED
    assert result.errors
    assert result.errors[0].code == "E-PERSONA-INACTIVE"


def test_routing_fails_when_persona_disallows_capability() -> None:
    loop = RuntimeLoopV2()
    result = loop.run(
        request=_request(allowed_capabilities=["cap.unused"]),
        provider_invoker=_provider_invoker,
    )

    assert result.state == STATE_FAILED
    assert result.errors
    assert result.errors[0].code == "E-ROUTE-NO-ROUTE"


def test_degraded_route_selected_deterministically() -> None:
    loop = RuntimeLoopV2()
    invocations = [
        {
            "id": "invoke.a",
            "candidate_capabilities": ["cap.primary.blocked"],
            "candidate_providers": ["provider.primary.blocked"],
            "degraded_capabilities": ["cap.alpha"],
            "degraded_providers": ["provider.a"],
            "allow_degraded_route": True,
            "input": {"k": "a"},
        }
    ]
    request = _request(
        allow_degraded_routes=True,
        invocation_overrides=invocations,
        allowed_capabilities=["cap.alpha"],
        allowed_providers=["provider.a"],
    )

    first = loop.run(request=request, provider_invoker=_provider_invoker)
    second = loop.run(request=request, provider_invoker=_provider_invoker)

    assert first.state == STATE_SEALED
    assert second.state == STATE_SEALED
    assert first.debug_envelope["route_decisions"] == second.debug_envelope["route_decisions"]
    assert first.debug_envelope["route_decisions"][0]["route_key"] == "cap.alpha:provider.a"


def test_degraded_route_rejected_when_persona_forbids() -> None:
    loop = RuntimeLoopV2()
    invocations = [
        {
            "id": "invoke.a",
            "candidate_capabilities": ["cap.primary.blocked"],
            "candidate_providers": ["provider.primary.blocked"],
            "degraded_capabilities": ["cap.alpha"],
            "degraded_providers": ["provider.a"],
            "allow_degraded_route": True,
            "input": {"k": "a"},
        }
    ]
    request = _request(
        allow_degraded_routes=False,
        invocation_overrides=invocations,
        allowed_capabilities=["cap.alpha"],
        allowed_providers=["provider.a"],
    )

    result = loop.run(request=request, provider_invoker=_provider_invoker)
    assert result.state == STATE_FAILED
    assert result.errors[0].code == "E-ROUTE-NO-ROUTE"


def test_invocation_budget_is_enforced() -> None:
    loop = RuntimeLoopV2()
    result = loop.run(request=_request(invocation_budget=1), provider_invoker=_provider_invoker)

    assert result.state == STATE_FAILED
    assert result.errors
    assert result.errors[0].code == "E-RUNTIME-VALIDATION"


def test_provider_error_is_mapped_to_canonical_error_surface() -> None:
    loop = RuntimeLoopV2()

    def raising_provider(_: Mapping[str, Any]) -> Mapping[str, Any]:
        raise RuntimeError("provider down")

    result = loop.run(request=_request(), provider_invoker=raising_provider)

    assert result.state == STATE_FAILED
    assert result.errors
    assert result.errors[0].code == "E-PROVIDER-INVOKE"


def test_error_metadata_contains_required_fields_for_all_error_families() -> None:
    loop = RuntimeLoopV2()

    provider_failure = loop.run(
        request=_request(),
        provider_invoker=lambda _: (_ for _ in ()).throw(RuntimeError("boom")),
    )
    persona_failure = loop.run(
        request=_request(persona_status="inactive"),
        provider_invoker=_provider_invoker,
    )
    intake_failure = loop.run(
        request=_request(execution_intent={}),
        provider_invoker=_provider_invoker,
    )

    for result in (provider_failure, persona_failure, intake_failure):
        assert result.errors
        metadata = result.errors[0].metadata
        assert "origin_phase" in metadata
        assert "transition_id" in metadata
        assert "route_id" in metadata
        assert "determinism_profile_id" in metadata


def test_error_metadata_is_stable_across_repeated_runs() -> None:
    loop = RuntimeLoopV2()
    request = _request(persona_status="inactive")
    first = loop.run(request=request, provider_invoker=_provider_invoker)
    second = loop.run(request=request, provider_invoker=_provider_invoker)

    assert first.errors and second.errors
    assert first.errors[0].metadata == second.errors[0].metadata


def test_intake_missing_field_returns_deterministic_error() -> None:
    loop = RuntimeLoopV2()
    result = loop.run(
        request=_request(execution_intent={}),
        provider_invoker=_provider_invoker,
    )

    assert result.state == STATE_FAILED
    assert result.errors[0].code == "E-RUNTIME-INTAKE-MISSING-INTENT"


def test_intake_malformed_field_returns_deterministic_error() -> None:
    loop = RuntimeLoopV2()
    result = loop.run(
        request=_request(determinism_profile=[]),  # type: ignore[arg-type]
        provider_invoker=_provider_invoker,
    )

    assert result.state == STATE_FAILED
    assert result.errors[0].code == "E-RUNTIME-INTAKE-INVALID"


def test_intake_missing_determinism_profile_id_returns_deterministic_error() -> None:
    loop = RuntimeLoopV2()
    result = loop.run(
        request=_request(determinism_profile={}),
        provider_invoker=_provider_invoker,
    )

    assert result.state == STATE_FAILED
    assert result.errors[0].code == "E-RUNTIME-INTAKE-MISSING-DETERMINISM-PROFILE"
    metadata = result.errors[0].metadata
    assert metadata["origin_phase"] == STATE_PREPARED
    assert metadata["transition_id"] == ""
    assert metadata["route_id"] == ""
    assert metadata["determinism_profile_id"] == ""
    assert metadata["metadata"]["field"] == "determinism_profile.profile_id"


def test_replay_and_debug_envelopes_include_required_fields() -> None:
    loop = RuntimeLoopV2()
    result = loop.run(request=_request(), provider_invoker=_provider_invoker)

    assert result.state == STATE_SEALED
    replay = result.replay_envelope
    debug = result.debug_envelope

    for key in (
        "schema_version",
        "run_id",
        "input_hash",
        "route_plan_digest",
        "transition_digest_chain",
        "final_state_hash",
        "output_digest",
    ):
        assert key in replay

    for key in ("schema_version", "run_id", "phase_timeline", "route_decisions", "invocation_events", "distributed_events"):
        assert key in debug


def test_strict_replay_equivalence() -> None:
    loop = RuntimeLoopV2()
    baseline = loop.run(request=_request(), provider_invoker=_provider_invoker)
    replay_reference = _replay_reference_from_result(baseline)

    replay = loop.run(
        request=_request(replay_mode="STRICT_REPLAY", replay_reference=replay_reference),
        provider_invoker=_provider_invoker,
    )
    assert replay.state == STATE_SEALED
    assert replay.errors == ()


def test_validating_replay_digest_comparison() -> None:
    loop = RuntimeLoopV2()
    baseline = loop.run(request=_request(), provider_invoker=_provider_invoker)
    replay_reference = dict(_replay_reference_from_result(baseline))
    replay_reference["output_digest"] = "mismatch"

    replay = loop.run(
        request=_request(replay_mode="VALIDATING_REPLAY", replay_reference=replay_reference),
        provider_invoker=_provider_invoker,
    )
    assert replay.state == STATE_FAILED
    assert replay.errors[0].code == "E-REPLAY-VALIDATION-MISMATCH"


def test_replay_persona_reenforcement() -> None:
    loop = RuntimeLoopV2()
    baseline = loop.run(request=_request(), provider_invoker=_provider_invoker)
    replay_reference = _replay_reference_from_result(baseline)

    replay = loop.run(
        request=_request(
            replay_mode="STRICT_REPLAY",
            replay_reference=replay_reference,
            persona_status="inactive",
        ),
        provider_invoker=_provider_invoker,
    )
    assert replay.state == STATE_FAILED
    assert replay.errors[0].code == "E-PERSONA-INACTIVE"


# ---------------------------------------------------------------------------
# Batch L (L-R1): hybrid replay contract — full-envelope replay tests.
# Digest-only references (above) bypass ReplayValidationPipeline; full-envelope
# references run the complete pipeline and remain subject to digest comparison.
# ---------------------------------------------------------------------------


def _full_envelope_replay_reference(result: Any) -> dict[str, Any]:
    """Build a full-envelope replay reference from a sealed baseline result.

    Carries the complete replay pipeline surface: persona metadata, IR
    (EffectiveIR), runtime envelope, digests, provenance, transitions, and
    execution order.
    """
    evidence = result.result_envelope.get("determinism_evidence", {})
    return {
        # Digest fields — enforced by _enforce_replay_mode after sealing.
        "route_plan_digest": result.replay_envelope.get("route_plan_digest"),
        "transition_digest_chain": result.replay_envelope.get("transition_digest_chain"),
        "execution_order_vector": evidence.get("execution_order_vector", []),
        "output_digest": result.replay_envelope.get("output_digest"),
        "final_state_hash": result.replay_envelope.get("final_state_hash"),
        "error_chain_digest": result.replay_envelope.get("error_chain_digest"),
        # Pipeline envelope components — validated by ReplayValidationPipeline.
        "scena": {
            "scena_id": "scena.b12.replay",
            "version": "1.0.0",
            "transitions": [
                {"transition_id": "t1", "from_state": "invoke.a", "to_state": "invoke.b"},
            ],
        },
        "governance": {"posture": {"level": "strict"}, "profiles": {}},
        "persona": {
            "persona_id": "persona.runtime@1.0",
            "version": "1.0.0",
            "profile": {},
        },
        "registry": {
            "entries": {
                "cap.alpha": {"name": "cap.alpha"},
            },
        },
        "effective_ir": {
            "ir_id": "ir.b12.replay",
            "tool_map": {
                "invoke.a": {"name": "invoke.a"},
            },
        },
        # Runtime envelope + provenance binding (deterministic carried surface).
        "runtime_envelope": {
            "schema_version": result.replay_envelope.get("schema_version"),
            "run_id": result.run_id,
        },
        "provenance": {
            "determinism_profile_id": "determinism.v2.default",
            "persona_id": "persona.runtime@1.0",
        },
    }


def test_full_envelope_replay_reference_passes_validation_pipeline() -> None:
    loop = RuntimeLoopV2()
    baseline = loop.run(request=_request(), provider_invoker=_provider_invoker)
    replay_reference = _full_envelope_replay_reference(baseline)

    replay = loop.run(
        request=_request(replay_mode="STRICT_REPLAY", replay_reference=replay_reference),
        provider_invoker=_provider_invoker,
    )

    assert replay.state == STATE_SEALED
    assert replay.errors == ()
    # Sealed digests must match the full-envelope reference digests.
    assert replay.replay_envelope["route_plan_digest"] == baseline.replay_envelope["route_plan_digest"]
    assert replay.replay_envelope["output_digest"] == baseline.replay_envelope["output_digest"]
    assert replay.replay_envelope["final_state_hash"] == baseline.replay_envelope["final_state_hash"]


def test_full_envelope_replay_reference_rejects_invalid_envelope() -> None:
    loop = RuntimeLoopV2()
    baseline = loop.run(request=_request(), provider_invoker=_provider_invoker)
    replay_reference = _full_envelope_replay_reference(baseline)
    # Full-envelope mode must route through the pipeline: dropping the required
    # scena.transitions field forces a pipeline validation error.
    replay_reference["scena"] = {"scena_id": "scena.b12.replay", "version": "1.0.0"}

    replay = loop.run(
        request=_request(replay_mode="STRICT_REPLAY", replay_reference=replay_reference),
        provider_invoker=_provider_invoker,
    )

    assert replay.state == STATE_FAILED
    assert replay.errors[0].code == "E-REPLAY-VALIDATION-FAILED"
    validation_errors = replay.errors[0].metadata["metadata"]["validation_errors"]
    assert any(error["code"] == "E-REPLAY-VAL-SCENA-REQUIRED" for error in validation_errors)


def test_full_envelope_replay_reference_digest_mismatch_still_enforced() -> None:
    loop = RuntimeLoopV2()
    baseline = loop.run(request=_request(), provider_invoker=_provider_invoker)
    replay_reference = dict(_full_envelope_replay_reference(baseline))
    replay_reference["output_digest"] = "tampered-digest"

    replay = loop.run(
        request=_request(replay_mode="VALIDATING_REPLAY", replay_reference=replay_reference),
        provider_invoker=_provider_invoker,
    )

    assert replay.state == STATE_FAILED
    assert replay.errors[0].code == "E-REPLAY-VALIDATION-MISMATCH"
    mismatches = replay.errors[0].metadata["metadata"]["mismatches"]
    assert mismatches["output_digest"]["expected"] == "tampered-digest"


def test_distributed_hooks_are_deterministic() -> None:
    hooks = DistributedRuntimeHooksV2()
    events = (
        {"invocation_id": "invoke.b", "batch_id": 1, "sequence_index": 1},
        {"invocation_id": "invoke.a", "batch_id": 0, "sequence_index": 0},
    )

    first = hooks.run(
        run_id="runv2-abc",
        persona_id="persona.runtime@1.0",
        route_signature="invoke.a:cap.alpha:provider.a|invoke.b:cap.alpha:provider.a",
        sequence_watermark=1,
        state_hash="statehash",
        invocation_events=events,
    )
    second = hooks.run(
        run_id="runv2-abc",
        persona_id="persona.runtime@1.0",
        route_signature="invoke.a:cap.alpha:provider.a|invoke.b:cap.alpha:provider.a",
        sequence_watermark=1,
        state_hash="statehash",
        invocation_events=events,
    )

    assert first == second
    assert first.replay_collector["invocation_order"] == ["invoke.a", "invoke.b"]


@pytest.mark.unit
def test_runtime_loop_v2_execution_order_vector_is_stable() -> None:
    loop = RuntimeLoopV2()
    result = loop.run(request=_request(), provider_invoker=_provider_invoker)
    evidence = result.result_envelope["determinism_evidence"]

    assert evidence["execution_order_vector"] == ["invoke.a", "invoke.b"]
