from __future__ import annotations

import unittest

from chorais.runtime.provider_adapter import ProviderCapabilities, ProviderInvocationEnvelope, ProviderTarget
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationRequest,
    to_canonical_json,
)
from chorais.runtime.tool_invoker import DefaultToolInvoker
from chorais.runtime.tool_governance import GovernanceDecision, SanitizedResponse


class RecordingProviderAdapter:
    def __init__(self) -> None:
        self.calls = []
        self.raise_in_bind = False
        self.fail_invoke = False

    def resolve_capabilities(self, provider_id, *, context):
        self.calls.append(("resolve", provider_id))
        return ProviderCapabilities(provider_id=provider_id, supported_tools=("tool-a",))

    def bind_target(self, *, provider_id, tool_id, call_kind, context, request_metadata):
        self.calls.append(("bind", provider_id, tool_id, call_kind, dict(request_metadata)))
        if self.raise_in_bind:
            raise ValueError("no binding")
        return ProviderTarget(provider_id=provider_id, resolved_tool_id=tool_id, backend_route=f"{provider_id}:{tool_id}")

    def invoke(self, *, target, arguments, context):
        self.calls.append(("invoke", target.provider_id, target.resolved_tool_id, dict(arguments)))
        if self.fail_invoke:
            return ProviderInvocationEnvelope(
                success=False,
                normalized_output=None,
                raw_response={"error": "boom"},
                canonical_errors=(
                    {
                        "severity": "error",
                        "code": "runtime.tool.invocation_failed",
                        "message": "boom",
                        "origin": "provider_adapter",
                        "metadata": {},
                    },
                ),
            )
        return ProviderInvocationEnvelope(success=True, normalized_output={"ok": True}, raw_response={"ok": True})


class RecordingGovernance:
    def __init__(self) -> None:
        self.calls = []
        self.preflight_allowed = True

    def validate_request(self, *, request, context, state, stage_policy, tool_policy, provider_capabilities):
        self.calls.append(("validate", request.tool_id, request.provider_id, dict(stage_policy), dict(tool_policy)))
        if not self.preflight_allowed:
            return GovernanceDecision(
                allowed=False,
                canonical_errors=(
                    {
                        "severity": "error",
                        "code": "runtime.policy.tool_disallowed",
                        "message": "blocked",
                        "origin": "tool_invoker",
                        "metadata": {},
                    },
                ),
                normalized_arguments={},
            )
        return GovernanceDecision(
            allowed=True,
            canonical_errors=(),
            normalized_arguments=dict(request.arguments),
        )

    def sanitize_response(self, *, request, response_payload, context, stage_policy, tool_policy):
        self.calls.append(("sanitize", request.tool_id, dict(response_payload)))
        out = dict(response_payload)
        if "secret" in out:
            out["secret"] = "[REDACTED]"
        return SanitizedResponse(output=out, redacted_fields=("secret",) if "secret" in response_payload else ())


class TestToolInvokerX544A(unittest.TestCase):
    def _context(
        self,
        *,
        tools: tuple[str, ...] = ("tool-a",),
        providers: tuple[str, ...] = ("openai",),
        governance_metadata: dict | None = None,
    ) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=tools, providers=providers),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            governance_metadata=governance_metadata or {},
        )

    def _state(self) -> RuntimeState:
        return RuntimeState(current_stage_id="stage-1")

    def _request(
        self,
        *,
        tool_id: str = "tool-a",
        provider_id: str = "openai",
        invocation_index: int = 0,
        stage_policy: dict | None = None,
    ) -> ToolInvocationRequest:
        return ToolInvocationRequest(
            tool_id=tool_id,
            provider_id=provider_id,
            arguments={"x": 1},
            stage_id="stage-1",
            invocation_index=invocation_index,
            call_kind="tool",
            persona_id="Persona@Test",
            policies={"stage": stage_policy or {}, "tool": {"allowed": True}},
            redaction_metadata={"x": "internal"},
        )

    def test_successful_invocation_happy_path(self) -> None:
        provider = RecordingProviderAdapter()
        governance = RecordingGovernance()
        invoker = DefaultToolInvoker(provider_adapter=provider, governance_enforcer=governance)

        result = invoker.invoke(self._request(), context=self._context(), state=self._state())

        self.assertTrue(result.success)
        self.assertEqual(result.output["ok"], True)
        self.assertEqual(provider.calls[0][0], "resolve")
        self.assertEqual(governance.calls[0][0], "validate")
        self.assertEqual(governance.calls[-1][0], "sanitize")

    def test_governance_preflight_block_skips_provider_calls(self) -> None:
        provider = RecordingProviderAdapter()
        governance = RecordingGovernance()
        governance.preflight_allowed = False
        invoker = DefaultToolInvoker(provider_adapter=provider, governance_enforcer=governance)

        result = invoker.invoke(self._request(), context=self._context(), state=self._state())

        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.policy.tool_disallowed")
        self.assertEqual([call[0] for call in provider.calls], ["resolve"])

    def test_provider_binding_failure_canonicalized(self) -> None:
        provider = RecordingProviderAdapter()
        provider.raise_in_bind = True
        invoker = DefaultToolInvoker(provider_adapter=provider, governance_enforcer=RecordingGovernance())
        result = invoker.invoke(self._request(), context=self._context(), state=self._state())

        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.tool.unsupported_capability")

    def test_provider_invocation_failure_canonicalized(self) -> None:
        provider = RecordingProviderAdapter()
        provider.fail_invoke = True
        invoker = DefaultToolInvoker(provider_adapter=provider, governance_enforcer=RecordingGovernance())
        result = invoker.invoke(self._request(), context=self._context(), state=self._state())

        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.tool.invocation_failed")

    def test_postflight_redaction_applied(self) -> None:
        provider = RecordingProviderAdapter()
        governance = RecordingGovernance()
        invoker = DefaultToolInvoker(provider_adapter=provider, governance_enforcer=governance)
        request = self._request()
        request = ToolInvocationRequest(
            tool_id=request.tool_id,
            provider_id=request.provider_id,
            arguments={"secret": "abc", "x": 1},
            stage_id=request.stage_id,
            invocation_index=request.invocation_index,
            call_kind=request.call_kind,
            persona_id=request.persona_id,
            policies=request.policies,
            redaction_metadata={"secret": "internal"},
        )

        result = invoker.invoke(request, context=self._context(), state=self._state())

        self.assertTrue(result.success)
        self.assertEqual(result.output["ok"], True)

    def test_trace_events_emitted_in_expected_order(self) -> None:
        invoker = DefaultToolInvoker(
            provider_adapter=RecordingProviderAdapter(),
            governance_enforcer=RecordingGovernance(),
        )
        state = self._state()
        result = invoker.invoke(self._request(), context=self._context(), state=state)

        kinds = [event["event_kind"] for event in result.events]
        self.assertEqual(
            kinds,
            [
                "tool_invocation_start",
                "tool_invocation_governance_preflight",
                "tool_invocation_provider_binding",
                "tool_invocation_provider_call",
                "tool_invocation_governance_postflight",
                "tool_invocation_end",
            ],
        )
        self.assertTrue(all(event["source"] == "tool_invoker" for event in result.events))
        self.assertGreaterEqual(state.logical_time, 6)

    def test_deterministic_across_runs(self) -> None:
        request = self._request()
        context = self._context()
        invoker_a = DefaultToolInvoker(provider_adapter=RecordingProviderAdapter(), governance_enforcer=RecordingGovernance())
        invoker_b = DefaultToolInvoker(provider_adapter=RecordingProviderAdapter(), governance_enforcer=RecordingGovernance())

        result_a = invoker_a.invoke(request, context=context, state=self._state())
        result_b = invoker_b.invoke(request, context=context, state=self._state())

        self.assertEqual(to_canonical_json(result_a), to_canonical_json(result_b))


if __name__ == "__main__":
    unittest.main()
