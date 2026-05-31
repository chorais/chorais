from __future__ import annotations

import unittest

from chorais.runtime.mcp.client import InMemoryMCPTransport, MCPClientV1
from chorais.runtime.mcp.errors import MCPIntegrationError
from chorais.runtime.mcp.tool_wrappers import MCPProviderBackedWorkspaceAdapter, MCPProviderConfig
from chorais.runtime.runtime_classes import CapabilityProfile, PersonaRuntimeContext, RuntimeClock


class TestMCPWrappersX1360(unittest.TestCase):
    def _context(self, *, tool_id: str) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=(tool_id,), providers=("mcp.default",)),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
        )

    def _adapter(self) -> MCPProviderBackedWorkspaceAdapter:
        transport = InMemoryMCPTransport()
        transport.register_provider(
            provider_id="mcp.default",
            tools=[
                {
                    "name": "mcp_llm_generate",
                    "capability": "llm.generate",
                    "required_parameters": ["prompt"],
                    "optional_parameters": ["max_tokens"],
                }
            ],
            handler=lambda request: {
                "result": {"text": f"echo:{request['tool_input']['prompt']}"},
                "metadata": {"provider_roundtrip": "ok"},
            },
        )
        client = MCPClientV1(transport=transport)
        return MCPProviderBackedWorkspaceAdapter(
            client=client,
            providers={
                "mcp.default": MCPProviderConfig(
                    provider_id="mcp.default",
                    provider_name="MCP Default",
                    provider_version="1.0.0",
                    enabled=True,
                )
            },
        )

    def test_discover_provider_includes_capabilities(self) -> None:
        adapter = self._adapter()
        discovered = adapter.discover_provider("mcp.default", context=self._context(tool_id="llm_generate"))
        self.assertIsNotNone(discovered)
        metadata = discovered["metadata"]
        self.assertIn("llm.generate", metadata["capabilities"])

    def test_execute_tool_success_with_replay_and_binding(self) -> None:
        adapter = self._adapter()
        payload = adapter.execute_tool(
            tool_id="llm_generate",
            provider_id="mcp.default",
            arguments={"prompt": "hello"},
            context=self._context(tool_id="llm_generate"),
        )
        self.assertEqual(payload["execution_status"], "success")
        self.assertEqual(payload["provider_binding"]["capability"], "llm.generate")
        self.assertEqual(payload["replay_metadata"]["capability"], "llm.generate")

    def test_execute_rejects_undeclared_parameters(self) -> None:
        adapter = self._adapter()
        with self.assertRaises(MCPIntegrationError) as raised:
            adapter.execute_tool(
                tool_id="llm_generate",
                provider_id="mcp.default",
                arguments={"prompt": "hello", "temperature": 0.1},
                context=self._context(tool_id="llm_generate"),
            )
        self.assertEqual(raised.exception.error_code, "runtime.schema.invalid_arguments")

    def test_execute_capability_mismatch(self) -> None:
        adapter = self._adapter()
        with self.assertRaises(MCPIntegrationError) as raised:
            adapter.execute_tool(
                tool_id="embed",
                provider_id="mcp.default",
                arguments={"texts": ["x"]},
                context=self._context(tool_id="embed"),
            )
        self.assertEqual(raised.exception.error_code, "runtime.binding.capability_mismatch")


if __name__ == "__main__":
    unittest.main()
