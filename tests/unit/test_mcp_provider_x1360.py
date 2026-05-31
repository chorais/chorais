from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from chorais.runtime.intrinsic_tools import IntrinsicWorkspaceAdapter
from chorais.runtime.mcp.provider import MCPToolProviderV1
from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.provider_backed_tools import ProviderBackedWorkspaceAdapter
from chorais.runtime.runtime_classes import CapabilityProfile, PersonaRuntimeContext, RuntimeClock, RuntimeState
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.runtime.tool_invoker import DefaultToolInvoker


class _CombinedWorkspace:
    def __init__(self) -> None:
        self.intrinsic = IntrinsicWorkspaceAdapter()
        self.provider_backed = ProviderBackedWorkspaceAdapter()

    def discover_provider(self, provider_id: str, *, context: PersonaRuntimeContext):
        if provider_id.startswith("intrinsic"):
            return self.intrinsic.discover_provider(provider_id, context=context)
        return self.provider_backed.discover_provider(provider_id, context=context)

    def execute_tool(self, *, tool_id: str, provider_id: str, arguments, context: PersonaRuntimeContext):
        if provider_id.startswith("intrinsic"):
            return self.intrinsic.execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)
        return self.provider_backed.execute_tool(tool_id=tool_id, provider_id=provider_id, arguments=arguments, context=context)


class TestMCPProviderX1360(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.sample = self.root / "sample.txt"
        self.sample.write_text("hello", encoding="utf-8")

        invoker = DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=_CombinedWorkspace()),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
        )
        self.provider = MCPToolProviderV1(invoker=invoker)
        self.context = PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(
                tools=("file_read", "llm_generate"),
                providers=("intrinsic.local", "provider.default"),
            ),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
        )
        self.state = RuntimeState(current_stage_id="stage-1")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_list_tools_exposes_intrinsic_and_provider_backed(self) -> None:
        tools = self.provider.list_tools(context=self.context)
        names = {item["name"] for item in tools}
        self.assertIn("file_read", names)
        self.assertIn("llm_generate", names)
        by_name = {item["name"]: item for item in tools}
        self.assertEqual(by_name["file_read"]["capability"], "intrinsic.file_read")
        self.assertEqual(by_name["llm_generate"]["capability"], "llm.generate")

    def test_invoke_intrinsic_tool_via_mcp_provider(self) -> None:
        response = self.provider.invoke_tool(
            envelope={
                "tool_name": "file_read",
                "provider_id": "intrinsic.local",
                "tool_input": {"path": str(self.sample)},
            },
            context=self.context,
            state=self.state,
        )
        self.assertIn("result", response)
        self.assertIn("tool_output", response["result"])

    def test_invoke_provider_backed_tool_via_mcp_provider(self) -> None:
        response = self.provider.invoke_tool(
            envelope={
                "tool_name": "llm_generate",
                "provider_id": "provider.default",
                "tool_input": {"prompt": "hello"},
            },
            context=self.context,
            state=self.state,
        )
        self.assertIn("result", response)
        self.assertIn("metadata", response)
        self.assertEqual(response["metadata"]["status"], "success")

    def test_malformed_envelope_returns_schema_error(self) -> None:
        response = self.provider.invoke_tool(
            envelope={"tool_input": {}},
            context=self.context,
            state=self.state,
        )
        self.assertIn("error", response)
        self.assertEqual(response["error"]["code"], "runtime.schema.invalid_envelope")


if __name__ == "__main__":
    unittest.main()
