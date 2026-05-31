from __future__ import annotations

import unittest

from chorais.runtime.mcp.client import InMemoryMCPTransport, MCPClientV1
from chorais.runtime.mcp.errors import MCPIntegrationError


class TestMCPClientX1360(unittest.TestCase):
    def test_list_tools_sorted_deterministically(self) -> None:
        transport = InMemoryMCPTransport()
        transport.register_provider(
            provider_id="mcp.default",
            tools=[
                {"name": "z_tool", "capability": "llm.generate"},
                {"name": "a_tool", "capability": "embed"},
            ],
            handler=lambda _request: {"result": {"ok": True}},
        )
        client = MCPClientV1(transport=transport)

        tools = client.list_tools(provider_id="mcp.default")
        self.assertEqual(tuple(item.name for item in tools), ("a_tool", "z_tool"))

    def test_invoke_buffers_stream_deterministically(self) -> None:
        transport = InMemoryMCPTransport()
        transport.register_provider(
            provider_id="mcp.default",
            tools=[{"name": "llm_generate", "capability": "llm.generate"}],
            handler=lambda _request: {
                "stream": [
                    {"index": 2, "text": "c"},
                    {"index": 0, "text": "a"},
                    {"index": 1, "text": "b"},
                ],
                "metadata": {"m": 1},
            },
        )
        client = MCPClientV1(transport=transport)

        result, metadata = client.invoke_tool(
            provider_id="mcp.default",
            tool_name="llm_generate",
            tool_input={"prompt": "x"},
            capability="llm.generate",
        )
        self.assertEqual(result["stream_text"], "abc")
        self.assertEqual(metadata["m"], 1)

    def test_unreachable_provider_mapped_to_provider_error(self) -> None:
        client = MCPClientV1(transport=InMemoryMCPTransport())
        with self.assertRaises(MCPIntegrationError) as raised:
            client.list_tools(provider_id="mcp.missing")
        self.assertEqual(raised.exception.error_code, "runtime.provider.unreachable")
        self.assertEqual(raised.exception.error_type, "provider_error")

    def test_strict_replay_metadata_rejects_malformed(self) -> None:
        transport = InMemoryMCPTransport()
        transport.register_provider(
            provider_id="mcp.default",
            tools=[{"name": "llm_generate", "capability": "llm.generate"}],
            handler=lambda _request: {
                "result": {"tool_output": {"text": "ok"}},
                "metadata": {"replay_metadata": {"tool_input": {"prompt": "x"}}},
            },
        )
        client = MCPClientV1(transport=transport, strict_replay_metadata=True)
        with self.assertRaises(MCPIntegrationError) as raised:
            client.invoke_tool(
                provider_id="mcp.default",
                tool_name="llm_generate",
                tool_input={"prompt": "x"},
                capability="llm.generate",
            )
        self.assertEqual(raised.exception.error_code, "runtime.replay.malformed_metadata")


if __name__ == "__main__":
    unittest.main()
