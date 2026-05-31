from __future__ import annotations

import unittest

from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.runtime_classes import CapabilityProfile, PersonaRuntimeContext, RuntimeClock


class FakeProviderWorkspace:
    def __init__(self) -> None:
        self.tool_calls = []
        self.discovery = {
            "openai": {
                "supported_tools": ["tool-a", "tool-b"],
                "supported_models": ["gpt-4.1", "gpt-5"],
                "supports_streaming": True,
                "supports_structured_output": True,
                "metadata": {"tier": "prod"},
            }
        }
        self.raise_on_execute = False

    def execute_tool(self, *, tool_id, provider_id, arguments, context):
        self.tool_calls.append((tool_id, provider_id, dict(arguments), context.persona_id))
        if self.raise_on_execute:
            raise RuntimeError("backend down")
        return {"ok": True, "tool_id": tool_id, "provider_id": provider_id}

    def discover_provider(self, provider_id: str, *, context):
        return self.discovery.get(provider_id)


class TestProviderAdapterX544B(unittest.TestCase):
    def _context(self) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=("tool-a", "tool-b"), providers=("openai",)),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
        )

    def test_resolve_capabilities_is_deterministic(self) -> None:
        adapter = DefaultProviderAdapter(workspace_adapter=FakeProviderWorkspace())
        context = self._context()

        caps_a = adapter.resolve_capabilities("openai", context=context)
        caps_b = adapter.resolve_capabilities("openai", context=context)

        self.assertEqual(caps_a, caps_b)
        self.assertEqual(caps_a.supported_models[0], "gpt-4.1")

    def test_bind_target_uses_capabilities_and_hint(self) -> None:
        adapter = DefaultProviderAdapter(workspace_adapter=FakeProviderWorkspace())
        target = adapter.bind_target(
            provider_id="openai",
            tool_id="tool-a",
            call_kind="tool",
            context=self._context(),
            request_metadata={"model_id": "gpt-5"},
        )

        self.assertEqual(target.provider_id, "openai")
        self.assertEqual(target.model_id, "gpt-5")

    def test_bind_target_rejects_unsupported_tool(self) -> None:
        adapter = DefaultProviderAdapter(workspace_adapter=FakeProviderWorkspace())
        with self.assertRaises(ValueError):
            adapter.bind_target(
                provider_id="openai",
                tool_id="tool-z",
                call_kind="tool",
                context=self._context(),
                request_metadata={},
            )

    def test_invoke_normalizes_success(self) -> None:
        adapter = DefaultProviderAdapter(workspace_adapter=FakeProviderWorkspace())
        target = adapter.bind_target(
            provider_id="openai",
            tool_id="tool-a",
            call_kind="tool",
            context=self._context(),
            request_metadata={},
        )
        result = adapter.invoke(target=target, arguments={"x": 1}, context=self._context())

        self.assertTrue(result.success)
        self.assertEqual(result.normalized_output["ok"], True)
        self.assertEqual(len(result.canonical_errors), 0)

    def test_invoke_canonicalizes_workspace_error(self) -> None:
        ws = FakeProviderWorkspace()
        ws.raise_on_execute = True
        adapter = DefaultProviderAdapter(workspace_adapter=ws)
        target = adapter.bind_target(
            provider_id="openai",
            tool_id="tool-a",
            call_kind="tool",
            context=self._context(),
            request_metadata={},
        )
        result = adapter.invoke(target=target, arguments={"x": 1}, context=self._context())

        self.assertFalse(result.success)
        self.assertEqual(result.canonical_errors[0]["code"], "runtime.tool.invocation_failed")
        self.assertEqual(result.canonical_errors[0]["origin"], "workspace_adapter")


if __name__ == "__main__":
    unittest.main()
