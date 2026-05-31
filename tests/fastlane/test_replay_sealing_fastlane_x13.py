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


class ReplayMalformedWorkspaceAdapter(ProviderBackedWorkspaceAdapter):
    def execute_tool(self, *, tool_id, provider_id, arguments, context):
        if tool_id == "llm_generate":
            return {
                "execution_status": "success",
                "output_payload": {"text": "ok"},
                "output_metadata": {"tool_name": "llm_generate"},
                "replay_metadata": {"tool_input": {"prompt": "x"}},
            }
        return super().execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)


class TestReplaySealingFastlaneX13(unittest.TestCase):
    def _context(self) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Fastlane",
            correlation_id="corr-fastlane-replay",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=("llm_generate",), providers=("provider.default",)),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-fastlane",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-fastlane",
        )

    def _request(self) -> ToolInvocationRequest:
        return ToolInvocationRequest(
            tool_id="llm_generate",
            provider_id="provider.default",
            arguments={"prompt": "hello"},
            stage_id="stage-1",
            invocation_index=0,
            call_kind="tool",
            persona_id="Persona@Fastlane",
            policies={"stage": {}, "tool": {"allowed": True}},
            redaction_metadata=None,
        )

    def test_replay_metadata_fields_and_provider_metadata_present(self) -> None:
        invoker = DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=ProviderBackedWorkspaceAdapter()),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
            enforce_tool_replay_metadata=True,
        )
        result = invoker.invoke(self._request(), context=self._context(), state=RuntimeState(current_stage_id="stage-1"))
        self.assertTrue(result.success)
        replay = result.output["replay_metadata"]
        self.assertIn("tool_input", replay)
        self.assertIn("tool_output", replay)
        self.assertIn("tool_error", replay)
        self.assertEqual(replay["provider_name"], "Provider Default")
        self.assertEqual(replay["provider_version"], "1.0.0")

    def test_strict_replay_malformed_envelope_detected(self) -> None:
        invoker = DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=ReplayMalformedWorkspaceAdapter()),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
            enforce_tool_replay_metadata=True,
        )
        result = invoker.invoke(self._request(), context=self._context(), state=RuntimeState(current_stage_id="stage-1"))
        self.assertFalse(result.success)
        self.assertEqual(result.error["code"], "runtime.tool.schema_error")
        self.assertEqual(result.error["error_type"], "schema_error")


if __name__ == "__main__":
    unittest.main()
