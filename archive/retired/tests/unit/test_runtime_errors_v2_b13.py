from __future__ import annotations

from typing import Any, Mapping

from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
from chorais.runtime.runtime_loop_v2 import RuntimeLoopV2, RuntimeLoopV2Request


def _request(
    *,
    replay_mode: str = "STRICT_REPLAY",
    replay_reference: Mapping[str, Any] | None = None,
    persona_status: str = "active",
    allow_degraded_routes: bool = False,
    invocations: list[Mapping[str, Any]] | None = None,
    execution_intent: Mapping[str, Any] | None = None,
    allowed_compensating_actions: list[str] | None = None,
) -> RuntimeLoopV2Request:
    base_invocations = invocations or [
        {
            "id": "invoke.a",
            "candidate_capabilities": ["cap.alpha"],
            "candidate_providers": ["provider.a"],
            "input": {"payload": "x"},
        }
    ]
    return RuntimeLoopV2Request(
        execution_intent=execution_intent or {"intent_id": "intent.b13"},
        effective_ir={"invocations": base_invocations},
        runtime_context={"determinism_seed": "seed-b13"},
        determinism_profile={"profile_id": "det.v2.b13"},
        persona_context={
            "persona_id": "persona.b13@1.0",
            "status": persona_status,
            "policy": {
                "version": "policy-b13",
                "allowed_capabilities": ["cap.alpha"],
                "allowed_providers": ["provider.a", "provider.b"],
                "allow_degraded_routes": allow_degraded_routes,
                "allow_recovery": True,
                "allowed_compensating_actions": allowed_compensating_actions or ["notify"],
            },
        },
        route_candidates={},
        invocation_budget=4,
        replay_mode=replay_mode,
        replay_reference=replay_reference or {},
    )


def _provider_invoker_success(envelope: Mapping[str, Any]) -> Mapping[str, Any]:
    return {
        "provider": str(envelope.get("provider_id") or ""),
        "invocation": str(envelope.get("invocation_id") or ""),
    }


def test_error_propagation_envelope_has_required_deterministic_metadata() -> None:
    loop = RuntimeLoopV2()

    def provider_fail(_: Mapping[str, Any]) -> Mapping[str, Any]:
        raise RuntimeError("provider failed")

    result = loop.run(request=_request(), provider_invoker=provider_fail)
    assert result.state == "FAILED"
    assert result.errors
    envelope = result.errors[0].metadata

    assert envelope["code"].startswith("E-PROVIDER-")
    assert "origin_phase" in envelope
    assert "transition_id" in envelope
    assert "route_id" in envelope
    assert "determinism_profile_id" in envelope
    assert "recovery_action" in envelope


def test_recovery_semantics_deterministic_fallback_route() -> None:
    loop = RuntimeLoopV2()

    def provider_with_fallback(envelope: Mapping[str, Any]) -> Mapping[str, Any]:
        provider_id = str(envelope.get("provider_id") or "")
        if provider_id == "provider.a":
            raise RuntimeError("primary down")
        return {"provider": provider_id, "invocation": str(envelope.get("invocation_id") or "")}

    request = _request(
        invocations=[
            {
                "id": "invoke.a",
                "candidate_capabilities": ["cap.alpha"],
                "candidate_providers": ["provider.a"],
                "input": {
                    "payload": "x",
                    "recovery_fallback_providers": ["provider.b"],
                },
            }
        ]
    )
    result = loop.run(request=request, provider_invoker=provider_with_fallback)

    assert result.state == "SEALED"
    recovery_events = [
        event for event in result.debug_envelope.get("invocation_events", []) if event.get("kind") == "recovery_applied"
    ]
    assert recovery_events
    assert recovery_events[0]["recovery_action"] == "DETERMINISTIC_FALLBACK_ROUTE"


def test_degraded_route_recovery_semantics_and_persona_policy_compliance() -> None:
    loop = RuntimeLoopV2()
    invocations = [
        {
            "id": "invoke.a",
            "candidate_capabilities": ["cap.denied"],
            "candidate_providers": ["provider.denied"],
            "degraded_capabilities": ["cap.alpha"],
            "degraded_providers": ["provider.a"],
            "allow_degraded_route": True,
            "input": {"payload": "x"},
        }
    ]

    allowed = loop.run(
        request=_request(invocations=invocations, allow_degraded_routes=True),
        provider_invoker=_provider_invoker_success,
    )
    denied = loop.run(
        request=_request(invocations=invocations, allow_degraded_routes=False),
        provider_invoker=_provider_invoker_success,
    )

    assert allowed.state == "SEALED"
    assert denied.state == "FAILED"
    assert denied.errors[0].code == "E-ROUTE-NO-ROUTE"


def test_compensating_actions_are_deterministic_and_persona_safe() -> None:
    loop = RuntimeLoopV2()

    def provider_fail(_: Mapping[str, Any]) -> Mapping[str, Any]:
        raise RuntimeError("provider failed")

    result = loop.run(
        request=_request(
            execution_intent={
                "intent_id": "intent.b13",
                "compensating_actions": ["notify", "forbidden"],
            },
            allowed_compensating_actions=["notify"],
        ),
        provider_invoker=provider_fail,
    )

    assert result.state == "FAILED"
    assert result.errors
    envelope = result.errors[0].metadata
    assert envelope["recovery_action"] == "COMPENSATING_ACTIONS_EXECUTED"
    assert envelope["metadata"]["compensating_actions"] == ["notify"]


def test_distributed_error_propagation_and_reconciliation() -> None:
    loop = RuntimeLoopV2()

    def provider_fail(_: Mapping[str, Any]) -> Mapping[str, Any]:
        raise RuntimeError("provider failed")

    result = loop.run(request=_request(), provider_invoker=provider_fail)
    assert result.state == "FAILED"
    assert "error_chain_digest" in result.replay_envelope

    distributed_events = result.debug_envelope.get("distributed_events", [])
    reconcile_events = [event for event in distributed_events if event.get("kind") == "distributed_error_reconcile"]
    assert reconcile_events


def test_strict_replay_error_equivalence() -> None:
    loop = RuntimeLoopV2()

    def provider_fail(_: Mapping[str, Any]) -> Mapping[str, Any]:
        raise RuntimeError("provider failed")

    baseline = loop.run(request=_request(), provider_invoker=provider_fail)
    ref = {
        "error_chain_digest": baseline.replay_envelope.get("error_chain_digest"),
        "error_codes": [error.code for error in baseline.errors],
    }
    replay = loop.run(
        request=_request(replay_mode="STRICT_REPLAY", replay_reference=ref),
        provider_invoker=provider_fail,
    )

    assert replay.state == "FAILED"
    assert not any(error.code == "E-REPLAY-STRICT-MISMATCH" for error in replay.errors)


def test_validating_replay_error_equivalence_mismatch() -> None:
    loop = RuntimeLoopV2()

    def provider_fail(_: Mapping[str, Any]) -> Mapping[str, Any]:
        raise RuntimeError("provider failed")

    baseline = loop.run(request=_request(), provider_invoker=provider_fail)
    ref = {
        "error_chain_digest": baseline.replay_envelope.get("error_chain_digest"),
        "error_codes": ["E-PERSONA-INACTIVE"],
    }
    replay = loop.run(
        request=_request(replay_mode="VALIDATING_REPLAY", replay_reference=ref),
        provider_invoker=provider_fail,
    )

    assert replay.state == "FAILED"
    assert any(error.code == "E-REPLAY-VALIDATION-MISMATCH" for error in replay.errors)


def test_replay_persona_and_routing_enforcement_on_errors() -> None:
    loop = RuntimeLoopV2()
    replay = loop.run(
        request=_request(
            replay_mode="STRICT_REPLAY",
            replay_reference={"error_codes": ["E-PROVIDER-INVOKE"]},
            persona_status="inactive",
        ),
        provider_invoker=_provider_invoker_success,
    )

    assert replay.state == "FAILED"
    assert replay.errors[0].code == "E-PERSONA-INACTIVE"


def test_error_metadata_is_deterministic_across_equivalent_failures() -> None:
    loop = RuntimeLoopV2()

    def provider_fail(_: Mapping[str, Any]) -> Mapping[str, Any]:
        raise RuntimeError("provider failed")

    first = loop.run(request=_request(), provider_invoker=provider_fail)
    second = loop.run(request=_request(), provider_invoker=provider_fail)

    assert first.state == "FAILED" and second.state == "FAILED"
    assert first.errors and second.errors
    assert first.errors[0].metadata == second.errors[0].metadata


def test_distributed_error_helper_equivalence_function() -> None:
    hooks = DistributedRuntimeHooksV2()
    report = hooks.distributed_replay_error_equivalence(
        expected_error_codes=("E-PROVIDER-INVOKE",),
        actual_error_codes=("E-PROVIDER-INVOKE",),
    )
    assert report["equivalent"] is True


def test_distributed_error_family_prefix_is_canonical_e_dist() -> None:
    hooks = DistributedRuntimeHooksV2()
    envelope = hooks.distributed_failure_envelope(
        partition={"partition_id": 1},
        lease={"lease_id": "lease.a"},
        commit={"commit_id": "commit.a", "sequence_watermark": 0},
        canonical_error_envelope={},
    )
    assert str(envelope["distributed_error_code"]).startswith("E-DIST-")
