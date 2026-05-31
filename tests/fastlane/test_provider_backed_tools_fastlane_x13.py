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


class TestProviderBackedToolsFastlaneX13(unittest.TestCase):
    def setUp(self) -> None:
        self.workspace = ProviderBackedWorkspaceAdapter()
        self.invoker = DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=self.workspace),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
            enforce_tool_replay_metadata=True,
        )

    def _context(self, tool_id: str, providers: tuple[str, ...] | None = None) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Fastlane",
            correlation_id="corr-fastlane-provider",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(
                tools=(tool_id,),
                providers=providers or ("provider.default", "provider.embedding-only", "provider.disabled", "provider.unknown"),
            ),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-fastlane",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-fastlane",
        )

    def _invoke(self, *, tool_id: str, arguments: dict, provider_id: str = "provider.default", providers: tuple[str, ...] | None = None):
        request = ToolInvocationRequest(
            tool_id=tool_id,
            provider_id=provider_id,
            arguments=arguments,
            stage_id="stage-1",
            invocation_index=0,
            call_kind="tool",
            persona_id="Persona@Fastlane",
            policies={"stage": {}, "tool": {"allowed": True}},
            redaction_metadata=None,
        )
        return self.invoker.invoke(
            request,
            context=self._context(tool_id, providers=providers),
            state=RuntimeState(current_stage_id="stage-1"),
        )

    def test_llm_embed_http_vector_retrieval_and_provider_metadata_determinism(self) -> None:
        llm = self._invoke(tool_id="llm_generate", arguments={"prompt": "hello"})
        self.assertTrue(llm.success)
        self.assertEqual(llm.output["provider_binding"]["provider_name"], "Provider Default")

        embed = self._invoke(tool_id="embed", arguments={"texts": ["a", "b"], "dimension": 3})
        self.assertTrue(embed.success)
        self.assertEqual(embed.output["output_payload"]["dimension"], 3)

        http = self._invoke(tool_id="http_fetch", arguments={"url": "https://example.com", "status_code": 200})
        self.assertTrue(http.success)

        vector = self._invoke(
            tool_id="vector_store_query",
            arguments={"query_vector": [1.0, 0.0], "items": [{"id": "b", "vector": [0.1, 0.0]}, {"id": "a", "vector": [0.9, 0.0]}]},
        )
        self.assertTrue(vector.success)
        self.assertEqual(vector.output["output_payload"]["results"][0]["id"], "a")

        retrieval = self._invoke(
            tool_id="retrieve",
            arguments={"query": "alpha", "documents": [{"id": "b", "text": "beta"}, {"id": "a", "text": "alpha"}]},
        )
        self.assertTrue(retrieval.success)
        self.assertEqual(retrieval.output["output_payload"]["results"][0]["id"], "a")

    def test_provider_error_mapping_and_deterministic_provider_selection(self) -> None:
        missing = self._invoke(
            tool_id="llm_generate",
            provider_id="provider.unknown",
            providers=("provider.unknown",),
            arguments={"prompt": "x"},
        )
        self.assertFalse(missing.success)
        self.assertEqual(missing.error["code"], "runtime.binding.provider_not_found")
        self.assertEqual(missing.error["error_type"], "binding_error")

        mismatch = self._invoke(
            tool_id="llm_generate",
            provider_id="provider.embedding-only",
            providers=("provider.embedding-only",),
            arguments={"prompt": "x"},
        )
        self.assertFalse(mismatch.success)
        self.assertEqual(mismatch.error["code"], "runtime.binding.capability_mismatch")

        disabled = self._invoke(
            tool_id="llm_generate",
            provider_id="provider.disabled",
            providers=("provider.disabled",),
            arguments={"prompt": "x"},
        )
        self.assertFalse(disabled.success)
        self.assertEqual(disabled.error["code"], "runtime.binding.provider_disabled")


if __name__ == "__main__":
    unittest.main()
