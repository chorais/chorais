from __future__ import annotations

import unittest

from chorais.runtime.mcp.envelopes import chorais_to_mcp_envelope, mcp_to_chorais_success, parse_mcp_tool_response
from chorais.runtime.mcp.errors import MCPIntegrationError
from chorais.runtime.runtime_classes import ToolInvocationResult


class TestMCPEnvelopeMappingX1360(unittest.TestCase):
    def test_mcp_to_chorais_success_deterministic(self) -> None:
        one = mcp_to_chorais_success(
            provider_id="mcp.default",
            provider_name="MCP",
            provider_version="1.0.0",
            tool_id="llm_generate",
            capability="llm.generate",
            tool_input={"b": 2, "a": 1},
            mcp_tool_name="mcp_llm_generate",
            mcp_result={"y": 2, "x": 1},
            mcp_metadata={"z": 2, "a": 1},
        )
        two = mcp_to_chorais_success(
            provider_id="mcp.default",
            provider_name="MCP",
            provider_version="1.0.0",
            tool_id="llm_generate",
            capability="llm.generate",
            tool_input={"a": 1, "b": 2},
            mcp_tool_name="mcp_llm_generate",
            mcp_result={"x": 1, "y": 2},
            mcp_metadata={"a": 1, "z": 2},
        )
        self.assertEqual(one, two)
        self.assertEqual(one["replay_metadata"]["capability"], "llm.generate")

    def test_parse_malformed_mcp_response(self) -> None:
        with self.assertRaises(MCPIntegrationError) as raised:
            parse_mcp_tool_response({"metadata": {"x": 1}})
        self.assertEqual(raised.exception.error_code, "runtime.schema.invalid_envelope")

    def test_parse_mcp_error_response_maps_binding(self) -> None:
        with self.assertRaises(MCPIntegrationError) as raised:
            parse_mcp_tool_response(
                {
                    "error": {
                        "code": "tool_not_found",
                        "message": "unknown tool",
                    }
                }
            )
        self.assertEqual(raised.exception.error_code, "runtime.binding.capability_mismatch")

    def test_chorais_to_mcp_success_and_error(self) -> None:
        success = ToolInvocationResult(
            tool_id="llm_generate",
            status="success",
            payload={
                "replay_metadata": {
                    "tool_output": {"text": "ok"},
                }
            },
        )
        mapped_success = chorais_to_mcp_envelope(success)
        self.assertIn("result", mapped_success)
        self.assertEqual(mapped_success["result"]["tool_output"]["text"], "ok")

        failure = ToolInvocationResult(
            tool_id="llm_generate",
            status="error",
            payload={},
            error={"code": "runtime.execution.invocation_failed", "message": "boom", "error_type": "execution_error"},
        )
        mapped_error = chorais_to_mcp_envelope(failure)
        self.assertIn("error", mapped_error)
        self.assertEqual(mapped_error["error"]["code"], "runtime.execution.invocation_failed")


if __name__ == "__main__":
    unittest.main()
