from __future__ import annotations

import unittest

from chorais.runtime.runtime_classes import CapabilityProfile, PersonaRuntimeContext, RuntimeClock, RuntimeState, ToolInvocationRequest
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer


class TestToolGovernanceX544C(unittest.TestCase):
    def _context(self, governance_metadata: dict | None = None) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=("tool-a",), providers=("openai",)),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            governance_metadata=governance_metadata or {},
        )

    def _request(self, *, tool_id: str = "tool-a", provider_id: str = "openai", args: dict | None = None) -> ToolInvocationRequest:
        return ToolInvocationRequest(
            tool_id=tool_id,
            provider_id=provider_id,
            arguments=args or {"text": "hello", "secret": "abc"},
            stage_id="stage-1",
            invocation_index=0,
            call_kind="tool",
            persona_id="Persona@Test",
            policies={"stage": {"max_tool_calls": 3}, "tool": {"allowed": True}},
            redaction_metadata={"secret": "restricted"},
        )

    def test_allowlist_and_denylist(self) -> None:
        enforcer = DefaultToolGovernanceEnforcer()
        disallowed = enforcer.validate_request(
            request=self._request(tool_id="tool-b"),
            context=self._context({"tool_allowlist": ["tool-a"]}),
            state=RuntimeState(current_stage_id="stage-1"),
            stage_policy={"max_tool_calls": 3},
            tool_policy={"allowed": True},
            provider_capabilities={},
        )
        denied = enforcer.validate_request(
            request=self._request(tool_id="tool-a"),
            context=self._context({"tool_denylist": ["tool-a"]}),
            state=RuntimeState(current_stage_id="stage-1"),
            stage_policy={"max_tool_calls": 3},
            tool_policy={"allowed": True},
            provider_capabilities={},
        )

        self.assertFalse(disallowed.allowed)
        self.assertEqual(disallowed.canonical_errors[0]["code"], "runtime.policy.tool_disallowed")
        self.assertFalse(denied.allowed)
        self.assertEqual(denied.canonical_errors[0]["code"], "runtime.policy.tool_disallowed")

    def test_provider_allowlist_enforced(self) -> None:
        enforcer = DefaultToolGovernanceEnforcer()
        decision = enforcer.validate_request(
            request=self._request(provider_id="anthropic"),
            context=self._context({"provider_allowlist": ["openai"]}),
            state=RuntimeState(current_stage_id="stage-1"),
            stage_policy={"max_tool_calls": 3},
            tool_policy={"allowed": True},
            provider_capabilities={},
        )

        self.assertFalse(decision.allowed)
        self.assertEqual(decision.canonical_errors[0]["code"], "runtime.policy.provider_disallowed")

    def test_argument_schema_validation(self) -> None:
        enforcer = DefaultToolGovernanceEnforcer()
        decision = enforcer.validate_request(
            request=self._request(args={"count": "x"}),
            context=self._context(),
            state=RuntimeState(current_stage_id="stage-1"),
            stage_policy={"max_tool_calls": 3},
            tool_policy={"allowed": True, "argument_constraints": {"required": ["count"], "properties": {"count": "int"}}},
            provider_capabilities={},
        )

        self.assertFalse(decision.allowed)
        self.assertEqual(decision.canonical_errors[0]["code"], "runtime.tool.invalid_arguments")

    def test_sensitive_data_detection(self) -> None:
        enforcer = DefaultToolGovernanceEnforcer()
        decision = enforcer.validate_request(
            request=self._request(args={"text": "my password is 123"}),
            context=self._context({"sensitive_patterns": ["password"]}),
            state=RuntimeState(current_stage_id="stage-1"),
            stage_policy={"max_tool_calls": 3},
            tool_policy={"allowed": True},
            provider_capabilities={},
        )

        self.assertFalse(decision.allowed)
        self.assertEqual(decision.canonical_errors[0]["code"], "runtime.policy.sensitive_data_blocked")

    def test_redaction_pre_and_post_flight(self) -> None:
        enforcer = DefaultToolGovernanceEnforcer()
        request = self._request(args={"text": "hello", "secret": "abc"})
        decision = enforcer.validate_request(
            request=request,
            context=self._context(),
            state=RuntimeState(current_stage_id="stage-1"),
            stage_policy={"max_tool_calls": 3},
            tool_policy={"allowed": True},
            provider_capabilities={},
        )
        self.assertEqual(decision.normalized_arguments["secret"], "[REDACTED]")

        sanitized = enforcer.sanitize_response(
            request=request,
            response_payload={"secret": "xyz", "ok": True},
            context=self._context(),
            stage_policy={},
            tool_policy={},
        )
        self.assertEqual(sanitized.output["secret"], "[REDACTED]")

    def test_determinism(self) -> None:
        enforcer = DefaultToolGovernanceEnforcer()
        request = self._request(args={"text": "hello", "secret": "abc"})
        kwargs = {
            "request": request,
            "context": self._context(),
            "state": RuntimeState(current_stage_id="stage-1"),
            "stage_policy": {"max_tool_calls": 3},
            "tool_policy": {"allowed": True},
            "provider_capabilities": {"supported_tools": ["tool-a"]},
        }
        a = enforcer.validate_request(**kwargs)
        b = enforcer.validate_request(**kwargs)
        self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main()
