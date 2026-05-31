from __future__ import annotations

import unittest

from chorais.runtime import (
    CapabilityProfile,
    DefaultProviderAdapter,
    DefaultToolGovernanceEnforcer,
    DefaultToolInvoker,
    PersonaRuntimeContext,
    ProviderBackedWorkspaceAdapter,
    RuntimeClock,
    RuntimeState,
    ToolInvocationRequest,
)


class ReplayMissingWorkspaceAdapter(ProviderBackedWorkspaceAdapter):
    def execute_tool(self, *, tool_id, provider_id, arguments, context):
        if tool_id == "llm_generate":
            return {
                "execution_status": "success",
                "output_payload": {"text": "ok"},
                "output_metadata": {"tool_name": "llm_generate"},
            }
        return super().execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)


class TestToolInvokerFastlaneX13(unittest.TestCase):
    def _context(self) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Fastlane",
            correlation_id="corr-fastlane-invoker",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=("llm_generate",), providers=("provider.default",)),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-fastlane",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-fastlane",
        )

    def _request(self, *, arguments: dict) -> ToolInvocationRequest:
        return ToolInvocationRequest(
            tool_id="llm_generate",
            provider_id="provider.default",
            arguments=arguments,
            stage_id="stage-1",
            invocation_index=0,
            call_kind="tool",
            persona_id="Persona@Fastlane",
            policies={"stage": {}, "tool": {"allowed": True}},
            redaction_metadata=None,
        )

    def test_deterministic_invocation_id_envelope_and_replay_sealing(self) -> None:
        invoker = DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=ProviderBackedWorkspaceAdapter()),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
            enforce_tool_replay_metadata=True,
        )
        context = self._context()
        request = self._request(arguments={"prompt": "stable"})
        one = invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
        two = invoker.invoke(request, context=context, state=RuntimeState(current_stage_id="stage-1"))
        self.assertTrue(one.success)
        self.assertTrue(two.success)
        self.assertEqual(one.output["output_metadata"]["invocation_id"], two.output["output_metadata"]["invocation_id"])
        self.assertEqual(one.output["replay_metadata"], one.output["replay_sealing_contract"])

    def test_strict_replay_mode_and_undeclared_parameter_rejection_and_error_typing(self) -> None:
        invoker = DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=ProviderBackedWorkspaceAdapter()),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
            enforce_tool_replay_metadata=True,
        )
        context = self._context()
        bad_args = invoker.invoke(
            self._request(arguments={"prompt": "x", "undeclared": 1}),
            context=context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertFalse(bad_args.success)
        self.assertEqual(bad_args.error["code"], "runtime.tool.invalid_arguments")
        self.assertEqual(bad_args.error["error_type"], "schema_error")

        strict_missing = DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=ReplayMissingWorkspaceAdapter()),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
            enforce_tool_replay_metadata=True,
        ).invoke(
            self._request(arguments={"prompt": "x"}),
            context=context,
            state=RuntimeState(current_stage_id="stage-1"),
        )
        self.assertFalse(strict_missing.success)
        self.assertEqual(strict_missing.error["code"], "runtime.tool.replay_metadata_missing")
        self.assertEqual(strict_missing.error["error_type"], "execution_error")


if __name__ == "__main__":
    unittest.main()
